# Blackfrost-AI/Cyber-Frost-35B-DFlash2

## Resumen

Cyber-Frost-35B-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa de tipo DFlash2, desarrollado por Blackfrost-AI como complemento del modelo principal Cyber-Frost-35B, un fine-tune de Qwen4-35B-A3B orientado a ciberseguridad. No se trata de un modelo generativo autónomo, sino de un acelerador de inferencia que propone tokens candidatos para que el modelo objetivo los verifique en paralelo, reduciendo la latencia de generación sin alterar la distribución de salida del modelo grande.

El modelo emplea una arquitectura de 5 capas GQA con ventana deslizante, convoluciones causales agrupadas y un selector de candidatos top-16, con un tamaño efectivo de 395 millones de parámetros en BF16 (754 MB). Se inicializa mediante *warm-start* exacto desde RadixArk/Qwen4-35B-A3B-Dflash2 y se entrena con 23.991 trayectorias on-policy generadas por el propio Cyber-Frost-35B, cubriendo dominios de ciberseguridad, coding, STEM y uso de herramientas.

Su relevancia radica en que acelera la familia Cyber-Frost-35B en despliegues SGLang con contexto de hasta 1M tokens, logrando según la model card un *speedup* compuesto de 1,61× frente a inferencia sin especulación y mejorando el rendimiento en concurrencia (BS=8) frente al draft stock de Qwen4. Es un componente de infraestructura, no un modelo para uso directo vía API de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2: 5 capas GQA con sliding window, convoluciones causales agrupadas y selector de candidatos top-16 |
| Parametros totales | 395.158.784 (aprox. 395 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el draft; el modelo objetivo soporta hasta 1.048.576 tokens en SGLang |
| Tipos de cuantizacion | BF16 (pesos del draft); el modelo objetivo dispone de variantes BF16, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sglang) |

## Arquitectura y entrenamiento

El draft model sigue el diseño DFlash2 de RadixArk: cinco capas de atención GQA con ventana deslizante de 2048 tokens, convoluciones causales agrupadas para capturar dependencias locales y un selector top-16 que elige los candidatos más probables por bloque. El bloque especulativo es de tamaño 8 (*block-8*), lo que permite proponer hasta 8 tokens por paso de verificación. La inicialización se realizó con *warm-start* estricto (`strict=True`) sobre los 81 tensores canónicos del draft stock RadixArk/Qwen4-35B-A3B-Dflash2.

El entrenamiento se ejecutó con SpecForge durante 3 épocas (2.249 pasos) sobre 4 GPU B300 con paralelismo de datos DP=2 y dos servidores de captura de hidden states SGLang TP=1 sobre Mooncake. El dataset consistió en 23.991 trayectorias on-policy puras generadas por Cyber-Frost-35B (55,06 M tokens, sin errores), balanceadas en reverse engineering y bug hunting (5K), ciberseguridad ofensiva y defensiva (5K), coding/SWE (5K), STEM (4K), razonamiento general (3K) y uso de herramientas/agentes (2K). Se usó learning rate 1,5e-4 con schedule coseno, `lk_lambda`, término `selector` y `dpace(0.5)`, con `target_layer_ids=[19, 23, 27, 31, 35]` correspondientes a las capas del modelo objetivo de las que se extraen hidden states.

## Capacidades

- Decodificación especulativa por bloques de 8 tokens con verificación paralela en el modelo objetivo.
- Aceleración de inferencia en dominios especializados: ciberseguridad ofensiva/defensiva, reverse engineering, bug hunting, coding/SWE, STEM, razonamiento general y tool calling.
- Compatibilidad *drop-in* con toda la familia Cyber-Frost-35B (BF16, FP8, NVFP4) en SGLang.
- Soporte de contexto largo en el modelo objetivo (hasta 1M tokens) con draft de ventana deslizante de 2048.
- Integración con parsers de razonamiento y tool calling de Qwen4 en SGLang (`--reasoning-parser qwen4`, `--tool-call-parser qwen4`).
- No genera respuestas de forma autónoma: su función es proponer tokens candidatos, no producir texto final.
- No dispone de capacidades multimodales ni de audio declaradas.

## Casos de uso

- Aceleración de inferencia en producción de Cyber-Frost-35B: se despliega junto al modelo objetivo en SGLang con `--speculative-algorithm DFLASH`, reduciendo latencia de generación en tareas de ciberseguridad y coding según la model card hasta 2,00× en STEM a temperatura 0 y 1,43× en coding.
- Servicio de análisis de malware y reverse engineering: el draft está entrenado sobre 5K trayectorias de RE y bug hunting, por lo que las propuestas especulativas se alinean con la distribución de salida del modelo en ese dominio y maximizan la tasa de aceptación.
- Asistente de pentesting y respuesta a incidentes: con prompts de ciberseguridad ofensiva y defensiva, el modelo acelera la generación de explicaciones técnicas y comandos manteniendo la coherencia del modelo grande.
- Generación de código en pipelines CI/CD: la compatibilidad con tool calling y con el parser de Qwen4 permite integrar el modelo en flujos de revisión automática de parches y análisis de vulnerabilidades con menor latencia.
- Despliegue con contexto largo en análisis de logs o documentos técnicos extensos: el modelo objetivo admite hasta 1M tokens y el draft acelera la decodificación en esas ventanas sin degradar la calidad de la salida verificada.
- Servicio concurrente multiusuario: en régimen BS=8 con temperatura 1,0 el draft alcanza 1.581 tok/s (1,19× frente a no-spec y +31% frente al stock DFlash2), lo que lo hace adecuado para endpoints con varias peticiones simultáneas.
- Evaluación comparativa de drafts en infraestructura SGLang: sirve como referencia para medir el impacto de la adaptación de dominio en la tasa de aceptación de tokens especulativos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en B300 TP=1, BF16, contexto 1M, SGLang, 768 tokens máximos y CUDA graphs activados:

| Regimen | Sin especulacion | DFlash2 stock | Cyber-Frost-35B-DFlash2 | Mean AL |
|---|---:|---:|---:|---:|
| STEM (T=0,0, BS=1) | 299,3 tok/s | 590,3 (1,97×) | 598,2 tok/s (2,00×) | 3,75 |
| Coding (T=0,0, BS=1) | 299,1 tok/s | 418,7 (1,40×) | 426,5 tok/s (1,43×) | 2,71 |
| Cyber (T=0,0, BS=1) | 295,0 tok/s | 376,2 (1,28×) | 403,6 tok/s (1,37×, +7% vs stock) | 2,55 |
| Coding (T=1,0, BS=1) | 135,5 tok/s | 138,7 (1,02×) | 361,0 tok/s (2,66×) | 2,67 |
| STEM (T=1,0, BS=1) | 296,8 tok/s | 545,2 (1,84×) | 549,0 tok/s (1,85×) | 3,48 |
| Cyber (T=1,0, BS=1) | 296,6 tok/s | 388,7 (1,31×) | 377,3 tok/s (1,27×) | 2,49 |
| Concurrencia (BS=8, T=1,0) | 1.328,7 tok/s | 1.211,3 (0,91×) | 1.581,0 tok/s (1,19×, +31% vs stock) | 3,05 |
| Compuesto vs sin especulacion | 1,00× | — | 1,61× (7/7 regímenes) | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este draft model, ya que su evaluación se centra en throughput y tasa de aceptación de tokens especulativos.

## Requisitos de hardware

- VRAM del draft: aproximadamente 0,8 GB en BF16 (754 MB de pesos más overhead de KV cache del draft).
- VRAM del modelo objetivo: depende de la variante; BF16 de un 35B-A3B requiere del orden de 70 GB, FP8 alrededor de 35 GB y NVFP4 alrededor de 18-20 GB, más KV cache para el contexto configurado.
- GPU de referencia en la model card: NVIDIA B300 con TP=1.
- Cabe en GPU consumer para el draft (cualquier GPU con más de 2 GB libres), pero el modelo objetivo de 35B requiere GPUs de datacenter o configuraciones multi-GPU para contexto largo.
- Despliegue recomendado: SGLang con `--speculative-algorithm DFLASH` y `--speculative-draft-model-path` apuntando a este repo; también se puede usar el subdirectorio `dflash2/` incluido en los repos de Cyber-Frost-35B.
- Throughput observado: hasta 598,2 tok/s en STEM a BS=1 y 1.581 tok/s en BS=8 según la model card.
- No se documentan requisitos para llama.cpp, Ollama o TGI; la librería declarada es sglang.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (compuesto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-DFlash2 | 395 M (draft) | Ventana 2048 en draft; 1M en objetivo | 1,61× vs sin especulación | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (stock) | no disponible | no disponible | 1,23× vs sin especulación (según model card) | Apache 2.0 | Hugging Face |
| CF-DSpark v1 (scratch) | no disponible | no disponible | Inferior al stock en varios regímenes | no disponible | no disponible |
| CF-DSpark v2 (warm) | no disponible | no disponible | 1,23× vs sin especulación | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo funciona como draft de decodificación especulativa en SGLang; no puede usarse como chatbot ni vía API estándar de texto.
- Dependencia estricta del modelo objetivo Cyber-Frost-35B (y sus variantes FP8/NVFP4); no es compatible con otros modelos Qwen4 sin reentrenamiento.
- El *speedup* depende del régimen: en Cyber a T=1,0 rinde 377,3 tok/s frente a 388,7 del stock, es decir, ligeramente por debajo en ese régimen concreto.
- La ventana deslizante de 2048 tokens del draft limita la tasa de aceptación en contextos muy largos, aunque el modelo objetivo soporte 1M tokens.
- No se han publicado evaluaciones de sesgos, alucinación ni seguridad del draft; hereda los riesgos del modelo base Cyber-Frost-35B.
- El entrenamiento se realizó sobre trayectorias on-policy del propio modelo, lo que puede introducir sesgo hacia el estilo y distribución de ese modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación independiente de los benchmarks publicados.
- Aunque la licencia es Apache 2.0, conviene verificar la cadena de atribución upstream (Qwen/Qwen4-35B-A3B y RadixArk) antes de uso comercial.
- No se declaran idiomas soportados; la cobertura multilingüe del draft no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo base Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Draft stock Qwen4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Evidencias de benchmark: subdirectorio `evidence/` del repositorio (championship_summary.txt, bench_dflash2_v2.json, bench_dspark_v2.json, baseline_stock_dflash2_vs_nospec.log)
- Checksums: archivo `SHA256SUMS` del repositorio
- Licencia: archivo `LICENSE` del repositorio
