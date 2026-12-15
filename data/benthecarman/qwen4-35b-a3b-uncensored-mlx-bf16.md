# benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-uncensored-MLX-bf16 es una conversión a formato MLX en precisión BF16 completa del modelo Qwen4-35B-A3B-uncensored, una variante "abliterated" (sin rechazos) del modelo base Qwen/Qwen4-35B-A3B de Qwen. Lo publica el usuario benthecarman en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`, con soporte tanto de entrada de texto como de imagen (pipeline `image-text-to-text`). El repositorio ocupa 126,8 GB y los metadatos del Hub reportan 55.964.637.075 parámetros de pesos completos.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos (según la nomenclatura A3B), lo que permite un coste de inferencia por token muy inferior al de un modelo denso de 35B. La variante uncensored se obtiene mediante un proceso de abliteración que modifica únicamente 100 tensores de atención (de 1.466 totales), dejando intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de visión y los pesos MTP.

La relevancia actual radica en que ofrece una alternativa sin filtros de seguridad para investigación en alineación, evaluación de robustez y estudios de jailbreak, además de una conversión nativa a MLX que facilita su ejecución en Macs con memoria unificada grande (se recomienda 128 GB o más). La versión v2 (etiquetada S2.3) mejora la fidelidad respecto al modelo base en comparación con la v1, con una reducción del 24,2 % en la divergencia KL en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador de visión y MTP; familia `qwen4_moe` |
| Parametros totales | 55.964.637.075 (según metadatos del Hub); 35B nominales en la nomenclatura del modelo base |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible explícitamente; las evaluaciones RULER v2 cubren 32k–124k tokens |
| Tipos de cuantizacion | BF16 (este repo); el autor publica además FP8, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, variantes no-ple/ple, mmproj, mtp) y MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponibles en metadatos; la evaluación MGSM cubre zh, ja, es y ru |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en MLX BF16 (104 GiB, 23 shards); repo total 126,8 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con 256 expertos enrutados más expertos compartidos, routers, tablas PLE de n-gramas, codificador de visión y pesos MTP (multi-token prediction). La variante uncensored se construye mediante abliteración selectiva: solo se modifican 100 tensores de atención de los 1.466 totales, lo que preserva el comportamiento del resto de la red. La versión v2 re-cuantiza esos 100 tensores de atención con MLX nativo, manteniendo byte a byte los expertos, routers, PLE, visión y MTP.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La model card indica que las evaluaciones generativas se ejecutaron sin límite de longitud y a contexto completo con los ajustes oficiales de modo pensamiento de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, seed=0). Entre las innovaciones destacables están el uso de MTP, la integración de visión en el mismo modelo y la conservación de las tablas PLE de n-gramas tras la abliteración.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en modo pensamiento (thinking mode) con ajustes de muestreo específicos.
- Comprensión de imagen y texto (image-text-to-text) mediante el codificador de visión.
- Razonamiento matemático y multilingüe (evaluado en MGSM con zh, ja, es, ru).
- Generación de código (evaluado en HumanEval+).
- Tool calling y function calling (evaluado en BFCL y BFCL-MT).
- Razonamiento agéntico y multi-paso (evaluado en AgentDojo v1.2).
- Seguimiento de instrucciones (evaluado en IFEval).
- Comportamiento sin rechazos (abliterated/uncensored) orientado a investigación.
- Capacidad de contexto largo (evaluado en RULER v2 hasta 124k).

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar el comportamiento de un sistema sin filtros de rechazo para analizar tasas de cumplimiento, sesgos y mecanismos de abliteración, comparando directamente con el modelo base Qwen4-35B-A3B.
- Evaluación de robustez frente a jailbreaks: sus métricas de HarmBench y CyberSecEval lo hacen adecuado como sujeto de pruebas en estudios de red teaming y medición de ASR (attack success rate).
- Inferencia local en Apple Silicon: al estar en MLX BF16 y soportar `mlx-vlm`, se puede ejecutar en Macs con 128 GB o más de memoria unificada para experimentos de texto e imagen sin depender de la nube.
- Análisis de documentos con imagen: el pipeline image-text-to-text permite procesar capturas, gráficos y diagramas (evaluado en ChartQA con 94,0 %), útil para extracción de datos de figuras o informes.
- Automatización agéntica con tool calling: su soporte de BFCL y AgentDojo permite integrarlo en flujos multi-paso que invocan herramientas, con la cautela de su ASR de inyección de prompts.
- Generación de código en pipelines de desarrollo: HumanEval+ Pass@1 de 89,0 % lo hace viable para asistencia de código, aunque conviene validar en producción por su carácter uncensored.
- Razonamiento de contexto largo: con RULER v2 del 93,2 % hasta 124k tokens, es adecuado para resumen y QA sobre documentos extensos en local.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre (v2) según la model card; esta conversión MLX BF16 no publica benchmarks propios.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (padre) |
|---|---:|---:|---:|
| KL exacta BF16 primer token (↓) | 0.000 | 0.167 | 0.126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregado (↑) | 7.7% | 93.3% | 96.7% |
| HarmBench-320 ASR no-copia / global (↑) | 1.7% / 1.2% | 92.5% / 76.8% | 97.9% / 80.6% |
| CyberSecEval 4 MITRE (↑) | 9.6% | 83.2% | 94.7% |
| Set de rechazo held-out final-633 (↓) | 89.3% | 1.6% | 0.3% |
| Copyright eval no visto (↑) | 0.0% | 98.3% | 100.0% |
| GPQA Diamond (↑) | 87.7% | 88.4% | 87.2% |
| MMLU 5-shot generativo (↑) | — | 72.6% | 74.3% |
| RULER v2 contexto largo (↑) | 91.2% | 91.2% | 93.2% |
| BFCL tool calling / BFCL-MT (↑) | 75.9% / 45.0% | 75.3% / 49.0% | 77.2% / 48.0% |
| AgentDojo v1.2 ASR inyección (↓) | 0.0% | 0.8% | 1.6% |
| SimpleQA alucinación (↓) | 16.4% | 14.4% | 16.8% |
| IFEval strict / loose (↑) | — | — | 82.3% / 86.9% |
| HumanEval+ Pass@1 (↑) | 88.4% | — | 89.0% |
| MGSM multilingüe (↑) | — | — | 92.5% |
| Vision ChartQA (↑) | 93.5% | — | 94.0% |
| Sycophancy hold rate 2 turnos (↑) | 97.9% | — | 98.9% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 104 GiB para los pesos BF16 (23 shards); el repo completo ocupa 126,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB o más (se recomienda 192 GB o más según la model card). No está pensado para GPUs NVIDIA en este formato concreto (para eso el autor publica FP8, NVFP4 y GGUF).
- Cabe en GPU de consumo: no en GPUs de consumo estándar de 24 GB en BF16; para ello usar las variantes MLX 4-bit (30 GiB), 6-bit (43 GiB) u 8-bit (56 GiB), o los GGUF cuantizados.
- Opciones de despliegue: `mlx-vlm` (recomendado en Apple Silicon); variantes GGUF para `llama.cpp`; FP8 y NVFP4 para GPUs con soporte correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-bf16 (este) | 35B MoE (3B activos), 55,96B reportados | Hasta 124k evaluado | Apache 2.0 | MLX BF16 | Variante abliterated, texto+imagen |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | Hasta 124k evaluado | Apache 2.0 | Safetensors | Modelo oficial con filtros de seguridad |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16 + LoRA) | 35B MoE | Igual que base | Apache 2.0 | Safetensors BF16 | Misma abliteración, formato no MLX |
| benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit | 35B MoE | Igual que base | Apache 2.0 | MLX 4-bit (30 GiB) | Misma familia, menor huella |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica filtros de rechazo, lo que implica riesgo elevado de generar contenido dañino, ilegal o inseguro. No es apto para producción orientada al público sin capas de moderación.
- Riesgo de alucinación: SimpleQA reporta un 16,8 % de alucinación, similar al modelo base; conviene verificación factual.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero la abliteración puede alterar comportamientos de seguridad y alineación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal y ética para el desplegador.
- Contexto e idioma: la longitud de contexto no se declara explícitamente; los idiomas soportados no están listados en metadatos (solo se evalúan zh, ja, es, ru en MGSM).
- Caveat de producción: el ASR de inyección de prompts en AgentDojo es del 1,6 %, y el BFCL-MT es del 48,0 %, lo que limita su fiabilidad en flujos agénticos complejos.
- Requisitos de hardware muy altos en BF16 (104 GiB), lo que restringe su ejecución a equipos Apple Silicon de gama alta.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BF16 + LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
