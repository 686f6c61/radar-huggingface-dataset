# manyuan97/SPAR-4B-RL-LIBERO-Fast

## Resumen

SPAR-4B-RL-LIBERO-Fast es un checkpoint de 4B parámetros derivado de Qwen/Qwen3.5-4B, desarrollado por Meituan Robotics (autor del repositorio en el Hub: manyuan97), orientado a robótica encarnada como agente nativo de uso de robots. Corresponde a la etapa 3 del ciclo de entrenamiento descrito en el informe técnico SPAR: RL online multi-turno sobre el conjunto LIBERO, con un modo de control reactivo sin cadena de razonamiento (0-CoT Fast) que emite directamente JSON con deltas de efector final (ΔEEF).

El modelo no añade cabezas de acción ni modifica el vocabulario del backbone: reutiliza íntegramente el espacio de tokens de Qwen3.5-4B, preservando los 24 tensores `linear_attn.A_log` en float32. Es relevante porque demuestra que un backbone de 4B sin alteraciones puede alcanzar el 99,55 % en LIBERO-2000 y el 81,94 % en LIBERO-Pro OOD, ejecutándose a 22,15 Hz (45,15 ms) sobre una única RTX 5090D con salida JSON estándar y sin cambios en el parser.

El checkpoint está publicado bajo licencia Apache 2.0, en formato safetensors para la librería transformers, con una longitud de contexto operativa de 32.768 tokens según el comando de servicio con vLLM. El tamaño del repositorio es de 9,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B con 24 capas Gated DeltaNet y 8 capas Full-Attention; sin cabezas de acción adicionales ni modificación de vocabulario |
| Parámetros totales | 4.539.265.536 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio con `--max-model-len 32768`) |
| Tipos de cuantización | No disponible en esta variante; el autor referencia variantes Compact y Compact-NVFP4 para edge |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza como backbone Qwen3.5-4B sin modificar, con 24 capas Gated DeltaNet (atención lineal) y 8 capas de Full-Attention. Los 24 tensores `linear_attn.A_log` se conservan en float32 para mantener la precisión de la dinámica de decaimiento. No se añaden cabezas de acción ni se realizan cirugías de vocabulario: la salida de acciones se expresa como JSON dentro del espacio de tokens nativo.

El checkpoint corresponde a la etapa 3 del ciclo SPAR (Stage 3 — Online Multi-Turn RL), entrenada con RL online multi-turno sobre LIBERO con protocolo JSON estándar y modo 0-CoT Fast. En este modo el modelo emite una cadena de razonamiento vacía entre etiquetas think y a continuación el JSON con ΔEEF. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El título del informe técnico asocia el trabajo a un escalado desde pre-entrenamiento hasta despliegue en tiempo real.

## Capacidades

- Generación de acciones robóticas nativas en formato JSON con deltas de efector final (ΔEEF) para manipulación en LIBERO.
- Control reactivo cero-CoT (0-CoT Fast): respuesta directa sin cadena de razonamiento, pensada para latencia baja en tiempo real.
- Agente multi-turno: entrenado con RL online multi-turno, adecuado para bucles cerrados de control con retroalimentación entre pasos.
- Percepción visual: pipeline image-text-to-text, con entrada de imágenes y texto.
- Salida en JSON estándar sin modificación de parser, compatible con endpoints de servidor OpenAI-like (endpoints_compatible).
- Uso como base para tareas de razonamiento visual general: el autor reporta una evaluación agregada de 16 benchmarks VLM (59.214 muestras).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación cerrada en LIBERO: el checkpoint sirve directamente para el bucle de evaluación cerrada con `MODE=fast` y el script `examples/eval/eval_libero.sh`, dado que está entrenado específicamente en ese entorno.
- Despliegue en tiempo real sobre un único acelerador: con 22,15 Hz (45,15 ms) en una RTX 5090D, es viable un bucle de control a tasa de cámara para tareas de manipulación.
- Agente robótico con bucle multi-turno: su entrenamiento con RL multi-turno permite integrarlo en políticas que observan, actúan y corrigen en pasos sucesivos.
- Investigación en generalización OOD: con 89,21 % en LIBERO-Plus (7 perturbaciones) y 81,94 % en LIBERO-Pro (4 perturbaciones), sirve como referencia para estudiar robustez ante variaciones de entorno.
- Benchmarking de modelos VLM en robótica: el informe reporta 71,31 % en 16 benchmarks VLM (59.214 muestras), útil como punto de comparación para backbones de 4B en tareas visuales generales.
- Integración vía vLLM: con `--dtype bfloat16 --enable-prefix-caching` y `--max-model-len 32768`, puede servirse como endpoint HTTP y conectarse a clientes externos de control robótico.
- Referencia para destilación y edge deployment: el autor publica variantes Compact y Compact-NVFP4 que alcanzan 37,73 Hz (26,50 ms), y este checkpoint Fast actúa como baseline de precisión frente a ellas.
- Estudio de protocolos de salida: al no modificar el parser ni el vocabulario, es un caso de referencia para evaluar cómo un modelo de propósito general emite acciones estructuradas en JSON.

## Benchmarks y rendimiento

| Benchmark | SPAR-4B-RL-LIBERO-Fast |
|---|---|
| LIBERO-2000 Overall | 99,55 % (1.991 / 2.000) |
| LIBERO-Plus (7 perturbaciones OOD) | 89,21 % (1.248 / 1.399) |
| LIBERO-Pro (4 perturbaciones OOD) | 81,94 % (1.565 / 1.910) |
| 16-Benchmark VLM (59.214 muestras) | 71,31 % |
| Velocidad en una RTX 5090D (`2×256` LIBERO, SPAREdge4B NVFP4) | 22,15 Hz (45,15 ms) |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Parámetros totales de 4,54B; en bfloat16 el peso ocupa aproximadamente 9,1 GB, equivalente al tamaño del repositorio.
- VRAM estimada para inferencia en bfloat16: entorno a 9-12 GB contando pesos y caché KV, con la longitud de contexto operativa de 32.768 tokens. No se proporciona una medición oficial de VRAM pico.
- GPU recomendada en los datos del autor: una única RTX 5090D para 22,15 Hz (45,15 ms) en configuración `2×256` LIBERO con SPAREdge4B NVFP4.
- Cabe en GPU de consumo de gama alta con 16-24 GB de VRAM en cuantizaciones bajas o en bfloat16 con contexto reducido; no se aportan mediciones oficiales para RTX 4090, A100 o H100.
- Opciones de despliegue: vLLM (>= 0.34.0 recomendado para preservar `A_log` en FP32) con `--dtype bfloat16 --enable-prefix-caching --max-model-len 32768`; librería transformers; integración mediante endpoints compatibles con la API de OpenAI. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,15 ms por paso (22,15 Hz) en RTX 5090D; las variantes Compact y Compact-NVFP4 alcanzan 26,50 ms (37,73 Hz).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-4B-RL-LIBERO-Fast | 4,54B | 32.768 tokens | 99,55 % LIBERO-2000; 81,94 % LIBERO-Pro; 22,15 Hz | Apache 2.0 | Hugging Face (manyuan97) |
| SPAR-4B-RL-LIBERO-Compact | No disponible | No disponible | Hasta 37,73 Hz (26,50 ms) según el autor | No disponible | Hugging Face (manyuan97) |
| SPAR-4B-RL-LIBERO-Compact-NVFP4 | No disponible | No disponible | Hasta 37,73 Hz (26,50 ms) según el autor | No disponible | Hugging Face (manyuan97) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en esta ficha | No disponible para tareas robóticas | No disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de datos de otros modelos robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint especializado en LIBERO y en el protocolo JSON de ΔEEF; su comportamiento fuera de ese entorno de control o de ese esquema de salida no está documentado.
- El modo 0-CoT Fast suprime la cadena de razonamiento, lo que reduce la latencia pero puede degradar la calidad en tareas que requieran deliberación.
- Las métricas OOD muestran una caída frente a LIBERO-2000 (89,21 % en LIBERO-Plus y 81,94 % en LIBERO-Pro), indicativa de sensibilidad a perturbaciones fuera de distribución.
- El endurecimiento contra perturbaciones físicas reales (sensores ruidosos, latencias de actuador, cambios de iluminación) no se documenta; las evaluaciones son de simulación.
- La conservación en float32 de los tensores `linear_attn.A_log` es crítica; usar versiones antiguas de vLLM puede alterar la precisión del modelo, según advierte el autor.
- No se han publicado datos sobre sesgos, cobertura idiomática ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y sus términos deben verificarse si se redistribuye o se modifica.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Fast
- Página del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- PDF del informe técnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Colección SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar
- Variante Compact: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Compact
- Variante Compact-NVFP4: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Compact-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
