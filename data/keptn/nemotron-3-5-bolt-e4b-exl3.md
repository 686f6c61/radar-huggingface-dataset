# keptn/nemotron-3.5-bolt-e4b-exl3

## Resumen

Nemotron 3.5 Bolt E4B EXL3 es una cuantización de 4 y 6 bits por peso del modelo multimodal NVIDIA Nemotron 3.5 Bolt E4B, publicada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA 4. El modelo base es un transformer multimodal (texto, imagen, vídeo y audio) de NVIDIA con decodificación especulativa mediante el drafter DFlash de la propia NVIDIA. Esta ficha describe la variante cuantizada, no el modelo original en BF16.

La relevancia de esta publicación es doble: por un lado, demuestra que es posible comprimir un modelo multimodal de 4B efectivos hasta 7,45-8,33 GiB manteniendo una calidad cercana al original (KL medio de 0,00266 en el archivo de 6,0 bpw frente a 0,00054 del BF16); por otro, es una de las pocas alternativas optimizadas para hardware AMD (RDNA 4, ROCm) mediante el formato EXL3-V3 con trellis y codebook, un nicho tradicionalmente desatendido frente a las soluciones para CUDA.

El contexto es de 65.536 tokens, con una arquitectura que solo mantiene KV cache en 24 de sus 42 capas (las 18 últimas leen la caché de las capas 22 y 23), lo que reduce el consumo de memoria del KV pool a 9,22 GiB para 8 secuencias completas en una sola tarjeta. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, vídeo, audio) con decodificación especulativa DFlash |
| Parametros totales | no disponible (modelo base E4B, 4B efectivos según nomenclatura) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis 4,07 bpw (mixta, 3,0-6,0 bits por capa) y 6,0 bpw (uniforme); activaciones int8 a8g128; lm_head int8; embedding por capa 5-bit; token embedding bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.rad` (EXL3-V3, exclusivo del motor radiance) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de NVIDIA que procesa texto, imagen, vídeo y audio, con 42 capas de las cuales solo 24 almacenan KV cache; las 18 capas finales reutilizan la caché de las capas 22 y 23, una técnica de compartición de KV que reduce drásticamente el coste de memoria en contextos largos. Incorpora el drafter DFlash de NVIDIA, un modelo especulativo de 5 capas cuantizado a int8 con una escala f16 por cada 128 pesos, que genera 7 tokens borrador por paso (entrenado sobre bloques de 8).

La cuantización EXL3-V3 aplica pesos trellis con codebook `mad` a las capas lineales de los bloques transformer. El archivo de 4,07 bpw es una mezcla de precisión variable por capa (entre 3,0 y 6,0 bits), mientras que el de 6,0 bpw usa 6,0 bits en todas las capas. Las activaciones se cuantizan a int8 en pasos de prefill de 512 filas o más. La tabla de embedding por capa es de 5 bits con una transformada de Hadamard de 128 puntos y una escala bf16 por cada 128 pesos; ambas tablas se mantienen en memoria de host. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de texto, imagen, vídeo y audio en el mismo pipeline (`image-text-to-text`).
- Modo thinking opcional: desactivado por defecto según la plantilla de NVIDIA, activable por petición mediante `chat_template_kwargs` con `enable_thinking: true`.
- Tool calling y function calling: probado explícitamente en la model card tanto en el archivo de 4,07 bpw como en el de 6,0 bpw.
- Soporte de rol de sistema (`system role`) en la plantilla de chat.
- Decodificación especulativa integrada con el drafter DFlash para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Procesamiento de audio y vídeo además de imagen, según los inputs declarados.

## Casos de uso

- Asistente multimodal en local sobre GPU AMD: el modelo puede gestionar conversaciones con imagen, audio y vídeo en una Radeon AI PRO R9700 de 32 GB, un escenario viable para entornos de desarrollo y prototipado sin depender de CUDA.
- Atención al cliente con contexto largo: los 65.536 tokens de ventana y las 8 secuencias concurrentes con KV cache completo permiten mantener conversaciones multi-turno extensas con historial de imágenes o documentos adjuntos.
- Análisis de documentos con imágenes y audio: la entrada multimodal permite procesar capturas, diagramas o grabaciones dentro de un mismo flujo, con tool calling para consultar APIs externas.
- Generación de código asistida con herramientas: el soporte de function calling verificado permite integrar el modelo en pipelines de agentes que invocan compiladores, linters o servicios de CI/CD.
- Despliegue en dos tarjetas para mayor throughput: con `tp: 2` y P2P activado se alcanzan 414,3 tokens/s en decodificación de un solo stream y 785 tokens/s agregados con 4 streams, adecuado para servir a varios usuarios.
- Prototipado de agentes multi-paso con razonamiento: el modo thinking activable por petición permite alternar entre respuestas rápidas y razonamiento extendido según la tarea, útil en flujos de resolución de problemas con pasos intermedios.
- Evaluación de cuantizaciones en hardware AMD: el par de archivos (4,07 y 6,0 bpw) con métricas KL publicadas sirve como referencia para estudiar el impacto de la cuantización mixta en modelos multimodales.

## Benchmarks y rendimiento

Calidad medida como distancia KL al original BF16 sobre las 80 preguntas de MT-Bench (ambos turnos, 42.283 tokens de respuesta, thinking desactivado):

| Archivo | Tamano | KL medio | Acuerdo top-1 |
|---|---:|---:|---:|
| BF16 original (i8 KV) | 17,03 GiB | 0,00054 | 99,3% |
| `nemotron-3.5-bolt-e4b-i8g` (baseline 8-bit) | 12,85 GiB | 0,00294 | 98,4% |
| EXL3 6,0 bpw | 8,33 GiB | 0,00266 | 98,5% |
| EXL3 4,07 bpw | 7,45 GiB | 0,0208 | 95,9% |
| `nemotron-3.5-bolt-e4b-a4` (baseline 4-bit) | 11,52 GiB | 0,0534 | 93,7% |

Rendimiento en Radeon AI PRO R9700 a 300 W con radiance 2.3.0, archivo de 6,0 bpw, KV i8, 7 tokens borrador, contexto 65.536, 8 secuencias y thinking desactivado (BetterBench 0.6.1, temperatura 0,7, mediana de tokens por segundo):

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Decodificación, un stream | 307,4 | 414,3 |
| Prefill a 24k tokens | 9.453 | 14.589 |
| 4 streams, total | 608 | 785 |

## Requisitos de hardware

- VRAM estimada: pesos de 4,48 GiB (4,07 bpw) o 5,35 GiB (6,0 bpw) en una tarjeta; 2,77 GiB o 3,20 GiB por tarjeta en configuración de dos GPUs.
- KV cache: 9,22 GiB en una tarjeta o 4,61 GiB por tarjeta con dos, para 65.536 tokens y 8 secuencias con KV i8 (524.288 tokens en total).
- GPU recomendadas: Radeon AI PRO R9700 (32 GB, RDNA 4) probada oficialmente; se requiere hardware AMD RDNA 4 con ROCm.
- Cabe en GPU de consumo: no hay datos de pruebas en GPUs de consumo; el requisito declarado es de 32 GB por tarjeta.
- Despliegue: exclusivamente mediante el motor radiance 2.3.0 o superior, disponible como imagen Docker `stilldeadcode/radiance:2.3.0`. No es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato `.rad`.
- Latencia y throughput: 307,4 tokens/s de decodificación en una tarjeta y 414,3 en dos; prefill de 9.453 y 14.589 tokens/s a 24k de contexto respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E4B EXL3 (esta ficha) | 4B efectivos | 65.536 | `.rad` EXL3-V3 | OpenMDW 1.1 | AMD RDNA 4 |
| Nemotron 3.5 Bolt E4B BF16 (original) | 4B efectivos | 65.536 | safetensors | OpenMDW 1.1 | NVIDIA/AMD |
| Nemotron 3.5 Bolt E4B i8g (baseline 8-bit) | 4B efectivos | 65.536 | `.rad` | OpenMDW 1.1 | AMD RDNA 4 |
| Nemotron 3.5 Bolt E4B a4 (baseline 4-bit) | 4B efectivos | 65.536 | `.rad` | OpenMDW 1.1 | AMD RDNA 4 |

No se dispone de información sobre otros modelos multimodales comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: el archivo de 4,07 bpw tiene un KL medio de 0,0208 (38 veces el del BF16) y un acuerdo top-1 del 95,9%, lo que puede afectar a tareas sensibles a la precisión.
- El formato `.rad` es propietario del motor radiance; no se puede cargar en ecosistemas estándar como transformers, vLLM o llama.cpp, lo que limita la portabilidad.
- Dependencia de hardware AMD RDNA 4 y ROCm: no funciona en GPUs NVIDIA ni en generaciones anteriores de AMD.
- El drafter DFlash solo opera con 7 tokens borrador (fue entrenado con bloques de 8); configurar otro valor puede degradar la especulación.
- El modo thinking está desactivado por defecto; su activación por petición debe gestionarse explícitamente en la plantilla de chat.
- La licencia OpenMDW 1.1 debe revisarse para uso comercial; la model card la declara como `other` con enlace al archivo LICENSE.
- No se han publicado datos sobre sesgos, idiomas soportados ni tasas de alucinación en la información disponible.
- Las métricas de rendimiento se han medido en un entorno concreto (Radeon AI PRO R9700 a 300 W, radiance 2.3.0, BetterBench 0.6.1); otros entornos pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-exl3
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo base con DFlash: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- Version BF16 del cuantizador: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-bf16
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
