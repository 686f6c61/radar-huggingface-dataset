# jackhan-amd/Index-Translate-2B-MXFP4

## Resumen

Index-Translate-2B-MXFP4 es una cuantización experimental del modelo de traducción IndexTeam/Index-Translate-2B, publicada por el usuario jackhan-amd. El checkpoint aplica cuantización OCP MXFP4 (W4A4) mediante AMD Quark 0.12.post1 sobre los pesos originales en BF16, reduciendo el tamaño de los safetensors de 4,55 GB a 2,53 GB. El modelo base es un transformer especializado en traducción con pipeline `image-text-to-text`, lo que indica capacidad de procesar entradas multimodales (texto e imagen) para tareas de traducción.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantización de 4 bits (MXFP4) pensado para aceleradores AMD (ROCm, AITER), y por otro advierte de una regresión de calidad conocida y documentada por el propio autor. No se trata de un checkpoint equivalente al BF16 original: en pruebas de humo con JSON en coreano, el modelo cuantizado emitió valores de cadena en chino en lugar de coreano, mientras que el BF16 emitió coreano. Esta ficha debe leerse como una evaluación de un artefacto de cuantización, no de un modelo listo para producción.

El modelo tiene 1.587.711.296 parámetros reales según safetensors y se distribuye bajo licencia Apache-2.0, conservando los ficheros de licencia del modelo original. La fecha de creación del repositorio es el 2 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backend Hy Transformers, tag `qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 1.587.711.296 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (las pruebas se hicieron con `--max-model-len 4096`, sin validar el contexto máximo upstream) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, grupos de 32, W4A4, round-to-nearest, activaciones dinámicas MXFP4); checkpoint de precisión mixta |
| Idiomas soportados | no disponible (la model card menciona pruebas con coreano e inglés, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2.532.063.408 bytes incluyendo escalas) |

## Arquitectura y entrenamiento

El modelo base IndexTeam/Index-Translate-2B es un transformer multimodal (pipeline `image-text-to-text`, tag de arquitectura `qwen3_5`) orientado a traducción. Esta ficha corresponde a una cuantización, no a un reentrenamiento: no hay datos nuevos de entrenamiento ni ajuste fino. La cuantización se realizó con AMD Quark 0.12.post1, con pesos round-to-nearest y activaciones de entrada MXFP4 dinámicas (W4A4), sin calibración, AWQ ni GPTQ. Se cuantizaron 186 pesos lineales; embeddings, cabeza de salida, módulos de visión, normas, convoluciones y estado recurrente conservan su precisión original, por lo que es un checkpoint de precisión mixta y no todos los tensores son de 4 bits. Los tensores preservados se verificaron byte a byte y los checksums están en `quantization_report.json`.

La innovación técnica relevante no está en el modelo sino en el runtime: el autor incluye un `runtime_patch.py` que corrige una incompatibilidad entre el kernel nativo AITER MXFP4 de vLLM (que asume entrada 2D) y el backend Hy Transformers (que pasa tensores 3D). El parche aplana las dimensiones iniciales antes del mismo GEMM nativo y restaura la forma de salida, sin cambiar la precisión ni sustituir por una ruta emulada. El entorno probado es AMD Instinct MI355X, TP1, vLLM 0.33.0+rocm100, Torch 2.13.0+rocm10.0.0 y Transformers 5.20.2, con una imagen Docker fijada por digest.

## Capacidades

- Traducción de texto: el pipeline declarado es `translation`; la model card muestra peticiones de traducción de valores de cadena en JSON preservando claves, placeholders y números.
- Procesamiento image-text-to-text: el tag de pipeline indica entrada multimodal con imagen y texto, aunque la model card no detalla el uso de la rama de visión.
- Generación de JSON estructurado: las pruebas de humo validan sintaxis JSON, claves, recuento y placeholders.
- Modo de pensamiento configurable: las peticiones de traducción de Index usan `enable_thinking=false` a través de la plantilla de chat del tokenizer.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: parcialmente evidenciadas (inglés y coreano en las pruebas), sin lista oficial de idiomas.
- Capacidades especiales: cuantización MXFP4 nativa para aceleradores AMD con kernels AITER; no se documentan visión, audio ni otras modalidades más allá del tag image-text-to-text.

## Casos de uso

- Traducción de valores de cadena en ficheros JSON de localización: el modelo se probó traduciendo valores de un JSON preservando claves, placeholders y números, lo que encaja en pipelines de i18n. Requiere validación previa porque la cuantización puede alterar el idioma de salida (regresión conocida con coreano).
- Evaluación de cuantización MXFP4 en hardware AMD: sirve como banco de pruebas para medir el impacto de W4A4 con Quark y los kernels AITER en Instinct MI355X antes de adoptar el formato en otros modelos.
- Despliegue de bajo coste en GPUs AMD con ROCm: el checkpoint reducido (2,53 GB frente a 4,55 GB) permite servir el modelo con vLLM sobre ROCm usando el parche de compatibilidad incluido.
- Prototipado de traducción multimodal: al declarar pipeline image-text-to-text, puede usarse para explorar traducción asistida por imagen (por ejemplo, traducir texto presente en capturas), aunque la model card no valida esta ruta.
- Generación de JSON traducido en flujos automatizados: con decodificación greedy determinista (`temperature=0`) y plantilla de chat, puede integrarse en tareas por lotes donde la estructura del JSON importa más que la fluidez.
- Investigación sobre sensibilidad a prompts en modelos cuantizados: la model card documenta que un prompt explícito con el idioma objetivo ("Target language: Korean...") produjo coreano en un fixture concreto, lo que lo convierte en un caso de estudio sobre robustez de instrucciones tras cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye métricas de throughput de motor y una validación de humo de 18 casos construidos, que el propio autor advierte que no constituyen un benchmark de calidad de traducción.

| Motor por lotes | Tokens/s salida BF16 | Tokens/s salida MXFP4 | Ratio |
|---|---:|---:|---:|
| C1 | 397,9 | 340,4 | 0,86x |
| C8 | 1522,7 | 1412,6 | 0,93x |

Estas cifras son medianas de dos observaciones cortas tras warmup, con longitudes reales de salida y EOS, en MI355X. El autor indica que no establecen una aceleración general ni un SLA de producción; la primera observación C8 se excluyó por carga perezosa de ASM. TraceLens detectó replay de grafo subregistrado, por lo que no se ofrece ninguna afirmación de eficiencia por capa.

Validación de ida y vuelta (commit `ef2f38667b58d366f3e51fcd3912b35fd5a2bad0`): descarga en caché distinta, verificación SHA256 de cada safetensors, carga y generación de nuevo en MI355X. Salidas idénticas 18/18; preservación de sintaxis, claves, recuento y placeholder de JSON: verdadero; valores de cadena solo en coreano: falso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint pesa 2,53 GB en safetensors; con overhead de runtime, caché KV y activaciones, el consumo real será mayor y depende de la longitud de contexto y del número de secuencias.
- GPU recomendadas: AMD Instinct MI355X es la única plataforma validada por el autor (TP1, ROCm 10.0). No se documentan pruebas en otras GPU.
- ¿Cabe en GPU de consumo? No disponible: no se han publicado pruebas en GPUs consumer (Radeon, RTX). El soporte MXFP4/AITER está orientado a Instinct con ROCm.
- Opciones de despliegue: vLLM 0.33.0+rocm100 con la imagen fijada `docker.io/vllm/vllm-openai-rocm@sha256:4fcd39b758b660c4e9c345c021e2ea8f0ccdb31e3c32507d676cc3005ae83fba` más `runtime_patch.py`; requiere `VLLM_ROCM_USE_AITER=1`. Los parámetros de servicio usados en las pruebas fueron `--tensor-parallel-size 1 --dtype auto --max-model-len 4096 --max-num-batched-tokens 8192 --max-num-seqs 16 --gpu-memory-utilization 0.80 --enable-prefix-caching --enable-chunked-prefill --language-model-only`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 340,4 tokens/s de salida en C1 y 1412,6 tokens/s en C8 en MI355X con MXFP4, según las mediciones del autor (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Index-Translate-2B-MXFP4 (esta ficha) | 1.587.711.296 | no disponible (probado a 4096) | MXFP4 W4A4, precisión mixta | Apache-2.0 | Hugging Face, 35 descargas, 0 likes |
| IndexTeam/Index-Translate-2B (BF16 original) | no disponible en la información | no disponible | BF16 | Apache-2.0 | Hugging Face (modelo base) |
| Otras alternativas de traducción de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es contra el BF16 original: el cuantizado ocupa un 55,7 % del tamaño (2,53 GB frente a 4,55 GB), rinde entre 0,86x y 0,93x en throughput de salida según las pruebas del autor y presenta una regresión de calidad documentada en la salida de idioma para JSON en coreano. No se dispone de datos de benchmarks de calidad que permitan comparar con otros modelos de traducción de tamaño similar.

## Limitaciones y advertencias

- Regresión de calidad conocida: el prompt original de JSON en coreano produjo valores de cadena mixtos en chino/coreano con MXFP4, mientras que BF16 produjo coreano. El autor declara explícitamente que este checkpoint no es equivalente en calidad al BF16.
- Sensibilidad a prompts: un prompt distinto con el idioma objetivo explícito produjo coreano en un único fixture; es una observación puntual, no una corrección general.
- La cuantización MXFP4 puede cambiar redacción y significado; la suite de 18 casos construidos no es un benchmark de calidad de traducción, ni una evaluación humana, ni una garantía de contexto largo, ni prueba de precisión sin cambios.
- Sin datos de sesgos conocidos, riesgo de alucinación específico ni evaluación de seguridad en la información disponible.
- Contexto máximo no validado: las pruebas usaron 4096 tokens solo por conveniencia; el límite upstream no se comprobó.
- Lista de idiomas no declarada; el soporte multilingüe solo está evidenciado de forma parcial en las pruebas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se conservan los ficheros de licencia del modelo original y se debe consultar la model card upstream para uso previsto y limitaciones.
- Dependencia de un parche de runtime no oficial (`runtime_patch.py`) y de una imagen Docker fijada por digest; el parche es una corrección de compatibilidad, no una optimización de rendimiento demostrada.
- Throughput medido solo en MI355X con observaciones cortas; no constituye un SLA de producción.
- No hay soporte documentado para GPUs consumer ni para llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackhan-amd/Index-Translate-2B-MXFP4
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B
- Revisión original del modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B/tree/9bc08445315723eb9b77d1b93505915eb03c3f01
- Fichero de parche de runtime: https://huggingface.co/jackhan-amd/Index-Translate-2B-MXFP4 (descarga de `runtime_patch.py` desde el repo)
- Informe de cuantización: `quantization_report.json` dentro del repositorio
- Resultados de validación: `validation_results.json` y `validation_smoke.json` dentro del repositorio
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código o demos adicionales.
