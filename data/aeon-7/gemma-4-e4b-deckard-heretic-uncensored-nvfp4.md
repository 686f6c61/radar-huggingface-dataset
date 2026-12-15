# AEON-7/Gemma-4-E4B-DECKARD-HERETIC-Uncensored-NVFP4

## Resumen

Gemma-4-E4B-DECKARD-HERETIC-Uncensored-NVFP4 es un modelo borrador (*drafter*) de decodificación especulativa EAGLE, derivado de Gemma 4 E4B y cuantizado a NVFP4 AWQ con NVIDIA ModelOpt 0.42.0 por el usuario AEON-7. No es un modelo generativo autónomo: su función es acelerar la inferencia del modelo objetivo Gemma-4-31B-it-DECKARD-HERETIC-Uncensored-NVFP4 mediante decodificación especulativa de 5 tokens por paso.

El modelo se apoya en la arquitectura Gemma 4 con 42 capas (35 de ventana deslizante y 7 de atención completa), tamaño oculto de 2560, 8 cabezas de atención (2 cabezas KV), vocabulario de 262.144 tokens y una ventana máxima de 131.072 tokens. El checkpoint ocupa 9,6 GB en disco y está optimizado específicamente para GPUs NVIDIA Blackwell (SM 12.1), en particular la DGX Spark (GB10) con 128 GB de memoria unificada.

Su relevancia actual radica en que permite acelerar modelos de 31B en hardware de escritorio o estaciones compactas Blackwell, un escenario donde la latencia de decodificación autoregresiva es el cuello de botella principal. El modelo base del que deriva ha sido sometido a un proceso de eliminación de rechazos (*abliteration*) y conserva capacidad de razonamiento con modo *thinking*, visión y *tool calling*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (E4B EAGLE Drafter), transformer con atención híbrida ventana deslizante / atención completa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 AWQ (NVIDIA ModelOpt 0.42.0), FP8 KV cache |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 42 (35 sliding-window + 7 full-attention) |
| Tamano oculto | 2560 |
| Cabezas de atencion | 8 (2 KV heads), head_dim=256, global_head_dim=512 |
| Ventana deslizante | 512 tokens |
| Vocabulario | 262.144 tokens |
| Tamano del checkpoint | 9,6 GB |
| Modelo objetivo | AEON-7/Gemma-4-31B-it-DECKARD-HERETIC-Uncensored-NVFP4 |
| Modelo base | DavidAU/gemma-4-E4B-it-The-DECKARD-Expresso-Universe-HERETIC-UNCENSORED-Thinking |

## Arquitectura y entrenamiento

El modelo es un *drafter* EAGLE (EAGLE for Blackwell) construido sobre Gemma 4 E4B. La arquitectura combina 35 capas con atención de ventana deslizante de 512 tokens y 7 capas con atención global completa, lo que reduce el coste computacional en secuencias largas manteniendo acceso a contexto global en puntos clave. El tamaño oculto es de 2560, con 8 cabezas de atención y 2 cabezas KV, y un `head_dim` de 256 (512 en las capas globales).

La cuantización se realizó con NVIDIA ModelOpt 0.42.0 en formato NVFP4 AWQ, un esquema de 4 bits nativo para GPUs Blackwell (SM 12.1) que reduce el peso del checkpoint a 9,6 GB. El modelo deriva de una variante *abliterated* del Gemma 4 E4B original, en la que se han eliminado los mecanismos de rechazo (*refusal removal*) y que conserva el modo de razonamiento con etiquetas think. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Decodificación especulativa EAGLE: genera hasta 5 tokens candidatos por paso para que el modelo objetivo los verifique, acelerando la inferencia.
- Generación de texto y razonamiento, heredados del modelo base Gemma 4 E4B con modo *thinking*.
- Capacidad multimodal de visión (image-text-to-text), según las etiquetas del repositorio.
- Soporte de *tool calling* y *function calling* (parser `gemma4` en vLLM).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades de programación y matemáticas (etiquetas `coding`, `reasoning`).
- Contexto largo de hasta 131.072 tokens con *chunked prefill* y *prefix caching*.
- Modelo sin censura (*uncensored*, *refusal-removed*): no aplica filtros de rechazo en las respuestas.

## Casos de uso

- Aceleración de inferencia de modelos 31B en DGX Spark: el drafter se combina con el modelo objetivo Gemma-4-31B-DECKARD en vLLM para reducir la latencia de decodificación en hardware Blackwell de memoria unificada, donde la decodificación autoregresiva es el cuello de botella.
- Servicio de chat de producción con API compatible con OpenAI: el despliegue mediante vLLM expone un endpoint `/v1/chat/completions` con *tool calling* y *reasoning parser* activados, adecuado para integrar en aplicaciones existentes sin cambios de cliente.
- Asistentes de código en pipelines de CI/CD: el modelo objetivo asistido por el drafter puede generar y revisar código con *tool calling*, integrándose en flujos de revisión automática de *pull requests*.
- Atención al cliente multi-turno con contexto largo: la ventana de 131.072 tokens permite mantener conversaciones extensas con historial completo y documentos de referencia sin truncar.
- Análisis de documentos e imágenes: la capacidad de visión del modelo base permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo flujo.
- Agentes autónomos multi-paso: el soporte de *function calling* y razonamiento con etiquetas think permite encadenar llamadas a herramientas en tareas de planificación y ejecución.
- Evaluación de modelos sin censura en investigación: útil para estudiar comportamientos de modelos *abliterated* y comparar tasas de rechazo frente a variantes alineadas.

## Benchmarks y rendimiento

Rendimiento medido en NVIDIA DGX Spark (GB10, SM 12.1, 128 GB memoria unificada) con el modelo objetivo 31B DECKARD AWQ_FULL y este drafter E4B, 5 tokens especulativos y 300 tokens máximos por petición:

| Concurrencia | Tok/s agregado | Tok/s por petición | Latencia media (300 tok) |
|---:|---:|---:|---:|
| 1 | 7,6 | 8,9 | 39,4 s |
| 2 | 21,7 | 10,8 | 27,7 s |
| 4 | 42,7 | 10,7 | 28,1 s |

El autor reporta cero errores en todas las ejecuciones de prueba y escalado lineal del rendimiento con la concurrencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,6 GB solo para el drafter; el despliegue completo requiere además el modelo objetivo de 31B (el autor indica dejar headroom en memoria unificada, con `--gpu-memory-utilization` en 0,6-0,7).
- GPU recomendadas: NVIDIA Blackwell SM 12.1, en particular DGX Spark (GB10, 128 GB memoria unificada). El formato NVFP4 AWQ está optimizado para estas GPUs.
- Cabe en GPU consumer: no disponible; el formato NVFP4 y las etiquetas `sm_121a` y `grace-blackwell` apuntan a hardware Blackwell específico, no a RTX 4090 u otras arquitecturas anteriores.
- Opciones de despliegue: vLLM 0.19.1 con tres parches obligatorios (`eagle_patched.py`, `serving_chat_patched.py`, `modelopt_patched.py`), imagen Docker `ghcr.io/aeon-7/vllm-spark-gemma4-nvfp4-awq:latest`, configuración mediante Docker Compose con `--speculative-config` y `--quantization modelopt`.
- Latencia y throughput: ver tabla de benchmarks (7,6 tok/s agregado con concurrencia 1; 42,7 tok/s con concurrencia 4).
- Ajustes recomendados: `--kv-cache-dtype fp8`, `--max-model-len 131072`, `--max-num-seqs 4`, `--enable-chunked-prefill`, `--enable-prefix-caching`, variables `VLLM_TEST_FORCE_FP8_MARLIN=1`, `VLLM_MARLIN_USE_ATOMIC_ADD=1`, `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`, `TORCH_MATMUL_PRECISION=high`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-DECKARD-HERETIC-Uncensored-NVFP4 | no disponible | 131.072 | NVFP4 AWQ | Apache 2.0 | Hugging Face (AEON-7) |
| Gemma-4-31B-it-DECKARD-HERETIC-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 AWQ | no disponible | Hugging Face (AEON-7) |
| DavidAU/gemma-4-E4B-it-The-DECKARD-Expresso-Universe-HERETIC-UNCENSORED-Thinking | no disponible | no disponible | no disponible | no disponible | Hugging Face (DavidAU) |

No se dispone de datos de benchmarks comparativos con otros drafters EAGLE ni con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador: no está pensado para generar respuestas finales de forma autónoma, sino para asistir al modelo objetivo 31B en decodificación especulativa.
- Requiere tres parches específicos de vLLM 0.19.1 para funcionar; sin ellos la decodificación especulativa con Gemma 4 no está soportada.
- Dependencia estricta de hardware Blackwell (SM 12.1): el formato NVFP4 AWQ no es portable a GPUs Ampere o Ada sin reconversión.
- Solo soporta inglés; el multilingüismo no está garantizado.
- Modelo *uncensored* y *abliterated*: no aplica filtros de rechazo, lo que implica riesgo de generar contenido inapropiado en producción y la necesidad de controles externos.
- Riesgo de alucinación inherente al modelo base Gemma 4 E4B, agravado por la eliminación de mecanismos de rechazo.
- En memoria unificada (DGX Spark), `--gpu-memory-utilization` por encima de ~0,8 provoca *page thrashing* en el pool compartido CPU+GPU; con decodificación especulativa los buffers de verificación no se contabilizan en la fracción, por lo que hay que dejar margen adicional.
- Licencia Apache 2.0 en el checkpoint, pero el modelo base proviene de una cadena de derivaciones (*HERETIC*, *DECKARD*) cuyas condiciones de uso comercial conviene verificar en los repositorios originales.
- El recuento de parámetros no está verificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Gemma-4-E4B-DECKARD-HERETIC-Uncensored-NVFP4
- Modelo objetivo: https://huggingface.co/AEON-7/Gemma-4-31B-it-DECKARD-HERETIC-Uncensored-NVFP4
- Modelo base: https://huggingface.co/DavidAU/gemma-4-E4B-it-The-DECKARD-Expresso-Universe-HERETIC-UNCENSORED-Thinking
- Repositorio GitHub con parches vLLM: https://github.com/AEON-7/Gemma-4-31B-DECKARD-HERETIC-Uncensored-NVFP4
- Imagen Docker: ghcr.io/aeon-7/vllm-spark-gemma4-nvfp4-awq:latest
