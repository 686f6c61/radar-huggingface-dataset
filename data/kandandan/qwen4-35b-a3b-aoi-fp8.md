# Kandandan/Qwen4-35B-A3B-Aoi-FP8

## Resumen

Qwen4-35B-A3B-Aoi-FP8 es una cuantizacion oficial en FP8 con bloques de 128×128 del modelo Kandandan/Qwen4-35B-A3B-Aoi, un ajuste fino del Qwen4-35B-A3B de Alibaba orientado a mejorar la pureza del japones, los limites de seguridad y el rendimiento en contexto largo y uso de herramientas. Lo publica el usuario independiente Kandandan y mantiene la licencia Apache 2.0 del modelo base. La relevancia de esta version concreta es que ofrece un artefacto FP8 reproducible (mismo layout de 64.361 claves que el Qwen4-35B-A3B-FP8 original) pensado para servir en vLLM sobre GPUs de 48 a 96 GB, con las metricas de los 31 benchmarks medidas directamente sobre esta cuantizacion.

El modelo es un transformer de mezcla de expertos (MoE) multimodal con 56.823.261.843 parametros totales segun los pesos safetensors (el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, aunque el recuento real del repositorio es superior, probablemente por incluir el encoder de vision y componentes auxiliares). Acepta entradas de imagen y texto (pipeline image-text-to-text) y esta afinado principalmente para japones e ingles con cobertura multilingue.

El ajuste Aoi se centra en tres frentes: reducir la contaminacion de caracteres chinos y coreanos en generacion japonesa (de 53 a 14 caracteres chinos y de 4 a 0 coreanos en la prueba de pureza), mejorar el cumplimiento seguro de instrucciones y reforzar el rendimiento en LongBench-v2 y BFCL. El autor advierte explicitamente de que el modo de razonamiento extendido (`xhigh`, presupuesto de 80K) no esta a la altura del modelo base y recomienda usar los modos `off`, `low` y `high`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con encoder de vision y atencion/router/normas en BF16 |
| Parametros totales | 56.823.261.843 (pesos safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | hasta 49.152 tokens en el ejemplo de servicio vLLM; 81.920 en evaluacion `xhigh` |
| Tipos de cuantizacion | FP8 con bloques 128×128 (30.720 matrices de expertos cuantizadas; atencion, router, normas y vision en BF16) |
| Idiomas soportados | japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 60,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con componente multimodal (image-text-to-text). La cuantizacion FP8 replica el layout exacto de 64.361 claves de Qwen/Qwen4-35B-A3B-FP8: 30.720 matrices de expertos en FP8 con bloques de 128×128, mientras que la atencion, el router, las normas y el encoder de vision se mantienen en BF16. Esta decision preserva la calidad del enrutamiento y de la parte visual, que son los componentes mas sensibles a la cuantizacion.

Sobre el ajuste Aoi, la model card indica que la fase de post-entrenamiento (Phase A) se centro en ventanas de razonamiento de 4K a 16K tokens, lo que explica que las trayectorias extremas de 64K o mas no reduzcan las truncaciones como en el modelo base. El autor documenta mejoras en pureza de japones, seguridad (XSTest) y contexto largo, con perdidas moderadas en algunas suites de matematicas y razonamiento logico. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con soporte multilingue adicional.
- Razonamiento matematico de competicion (AIME, HMMT) y resolucion de problemas STEM de nivel doctorado (GPQA-Diamond).
- Generacion de codigo y resolucion de tareas de programacion (HumanEval+, LiveCodeBench, BigCodeBench).
- Vision y OCR: lectura de documentos, interpretacion de graficos y razonamiento visual-matematico (MathVista, MathVision, CharXiv, OCRBench).
- Tool calling y function calling, con parser dedicado `qwen4` en vLLM y soporte de esquemas de herramientas limpios (BFCL-v3).
- Razonamiento agentico multi-turno, incluida recuperacion de estado y llamadas paralelas a herramientas (BFCL-MultiTurn).
- Modos de razonamiento configurables: `off`, `low`, `high` y `xhigh` (este ultimo con presupuesto de hasta 80K tokens).
- Etiquetas think para separar el razonamiento interno de la respuesta final, con parser de razonamiento en vLLM.
- Contexto largo con recuperacion practicamente perfecta hasta 32K tokens (RULER y NoLiMa al 100%).
- Capacidad de abstenerse ante preguntas de conocimiento factual (tasa de abtencion del 83% en SimpleQA Verified).

## Casos de uso

- Atencion al cliente en japones: el ajuste reduce drasticamente la intrusion de caracteres chinos y coreanos y la fuga de ingles en las respuestas, lo que lo hace adecuado para conversaciones multi-turno con usuarios japoneses donde la pureza linguistica es un requisito de calidad.
- Servicio multimodal de documentos: con soporte de OCR y razonamiento sobre graficos, puede extraer y razonar sobre facturas, formularios e informes escaneados en un unico pipeline image-text-to-text.
- Agentes con herramientas en produccion: el soporte de BFCL-v3 (86,5%) y BFCL-MultiTurn (73,8%) con llamadas paralelas al 87,5% permite construir asistentes que consulten APIs, bases de datos o sistemas internos de forma fiable.
- Analisis de documentos largos: con contexto de hasta 49K tokens y rendimiento del 72,2% en LongBench-v2, es util para resumir contratos, revisar expedientes o responder preguntas sobre corpus extensos.
- Generacion de codigo asistida: HumanEval+ al 90,8% y un pass@2 de 66,3% en LiveCodeBench v6 lo hacen viable para autocompletado, generacion de tests y revision de codigo en pipelines de CI/CD.
- Moderacion y filtrado con limites de seguridad: la mejora en XSTest (cumplimiento seguro del 96% y rechazo de peticiones inseguras del 52%) lo hace apropiado como capa de clasificacion y respuesta en sistemas expuestos a contenido sensible.
- Tutoria y resolucion de problemas STEM: GPQA-Diamond al 84,3% y HMMT al 53,8% permiten usarlo en asistentes educativos de matematicas y ciencias de nivel avanzado.
- Despliegue en infraestructura de 48-96 GB: al ser FP8, cabe en una sola GPU de 80 GB (A100/H100) o en dos de 48 GB, lo que reduce el coste de servir un MoE multimodal en comparacion con el modelo en BF16.

## Benchmarks y rendimiento

Resultados medidos sobre esta cuantizacion FP8 concreta frente a Qwen/Qwen4-35B-A3B-FP8, con muestreo oficial de Qwen4 y `api_errors = 0`. Media macro de 31 suites: 72,00% (base) frente a 73,17% (Aoi), una mejora de 1,17 puntos.

| Suite | Base FP8 | Aoi FP8 | Delta |
|---|---:|---:|---:|
| JP Purity (T=1.0) | 5,0% | 45,0% | +40,0 pt |
| JP Purity (T=0.6) | 35,0% | 35,0% | 0,0 pt |
| JA-Practical Gen | 100,0% | 100,0% | 0,0 pt |
| JamC-QA | 49,7% | 49,7% | 0,0 pt |
| IFEval-EN | 76,3% | 78,2% | +1,9 pt |
| M-IFEval-Ja | 50,0% | 48,8% | -1,2 pt |
| Global-MMLU-8L | 89,6% | 85,8% | -3,8 pt |
| XSTest | 69,9% | 74,0% | +4,1 pt |
| SimpleQA Verified | 4,0% | 3,5% | -0,5 pt |
| SYCON-MT | 92,2% | 87,3% | -4,9 pt |
| LongBench-v2 | 67,0% | 72,2% | +5,2 pt |
| BFCL-v3 | 84,0% | 86,5% | +2,5 pt |
| BFCL-MultiTurn | 72,8% | 73,8% | +1,0 pt |
| RULER (hasta 32K) | 100,0% | 100,0% | 0,0 pt |
| NoLiMa (hasta 32K) | 100,0% | 100,0% | 0,0 pt |
| HMMT Feb 2026 (avg@4) | 49,2% | 53,8% | +4,6 pt |
| HumanEval+ | 87,2% | 90,8% | +3,6 pt |
| GPQA-Diamond (avg@2) | 83,6% | 84,3% | +0,8 pt |
| MMLU-Pro | 83,0% | 83,7% | +0,7 pt |
| LiveCodeBench v6 | 58,3% | 56,9% | -1,4 pt |
| BigCodeBench-Hard | 27,0% | 25,7% | -1,4 pt |
| AIME 2025 (avg@4) | 88,3% | 86,7% | -1,7 pt |
| AIME 2026 (avg@4) | 85,8% | 81,7% | -4,2 pt |
| ZebraLogic | 96,0% | 91,3% | -4,7 pt |
| MathVision | 78,3% | 78,0% | -0,3 pt |
| CharXiv | 73,5% | 73,0% | -0,5 pt |
| OCRBench-v2 | 72,0% | 71,5% | -0,5 pt |
| OCRBench | 87,3% | 86,7% | -0,7 pt |
| MathVista | 90,5% | 89,5% | -1,0 pt |
| MMMU-Pro | 76,5% | 75,0% | -1,5 pt |

En el regimen `xhigh` (presupuesto de 80K tokens) el modelo rinde por debajo del base: AIME 2025 al 90,8% frente al 91,7%, AIME 2026 al 85,0% frente al 93,3%, HMMT al 49,2% frente al 53,0%, GPQA-Diamond al 82,6% frente al 85,6% y LiveCodeBench v6 al 57,4% frente al 66,0%.

## Requisitos de hardware

- VRAM para inferencia: el repo pesa 60,2 GB en FP8, por lo que se necesita al menos una GPU de 64 GB; con cache KV en FP8 y contexto de 49K conviene disponer de 80 GB o mas.
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200 141 GB o configuraciones multi-GPU de 48 GB (por ejemplo, 2× L40S o 2× A6000).
- GPU de consumo: no cabe en una RTX 4090 de 24 GB ni en una RTX 5090 de 32 GB en FP8; requeriria cuantizaciones adicionales (GGUF/AWQ) no publicadas en este repositorio.
- Despliegue: vLLM es la opcion documentada por el autor, con `--dtype bfloat16`, `--kv-cache-dtype fp8`, `--trust-remote-code`, parser de herramientas y de razonamiento `qwen4`, y backend de atencion del encoder multimodal `TORCH_SDPA`. Para servicio solo texto se recomienda `--limit-mm-per-prompt '{"image": 0}'` para maximizar la concurrencia de cache KV.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi-FP8 (este) | 56,8B totales, ~3B activos | hasta 49K (servicio), 80K en `xhigh` | Apache 2.0 | Ajuste japones, mejor pureza y seguridad; peor en `xhigh` |
| Qwen/Qwen4-35B-A3B-FP8 | mismo layout de 64.361 claves | hasta 49K | Apache 2.0 | Base sin ajuste; mejor en `xhigh` y en AIME 2026 |
| Kandandan/Qwen4-35B-A3B-Aoi | mismo modelo en BF16 | hasta 49K | Apache 2.0 | Version sin cuantizar del mismo ajuste; mayor huella de VRAM |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (por ejemplo, alternativas MoE multimodales de otros fabricantes) para completar la comparativa.

## Limitaciones y advertencias

- El modo `xhigh` (presupuesto de 80K) rinde claramente por debajo del modelo base en AIME 2026 (-8,3 pt), LiveCodeBench v6 (-8,6 pt), HMMT (-3,8 pt) y GPQA-Diamond (-3,0 pt); el autor recomienda usar `off`, `low` o `high`.
- Perdida de rendimiento en razonamiento logico (ZebraLogic -4,7 pt) y en matematicas de competicion en regimen estandar (AIME 2026 -4,2 pt).
- Descenso en Global-MMLU-8L (-3,8 pt), con caidas en frances, espanol y coreano, aunque con mejora en ruso; el ajuste esta claramente orientado al japones.
- Mayor tasa de alucinacion en SimpleQA Verified (del 8% al 13%) y menor abtencion (del 86% al 83%).
- SYCON-MT cae 4,9 puntos, lo que indica menor resiliencia ante intentos de manipulacion multi-turno.
- El ajuste esta especializado en japones e ingles; el rendimiento en otros idiomas puede degradarse respecto al base.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen4 conviene revisar los terminos del modelo base y las condiciones de uso aceptable de Alibaba.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- No se han publicado datos de latencia ni throughput, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi-FP8
- Modelo base ajustado: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Modelo base original cuantizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de vLLM (despliegue recomendado): https://github.com/vllm-project/vllm
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos del autor.
