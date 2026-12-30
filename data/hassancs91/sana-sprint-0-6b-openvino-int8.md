# hassancs91/sana-sprint-0.6b-openvino-int8

## Resumen

Sana-Sprint 0.6B OpenVINO INT8 es una conversión del modelo de generación de imágenes Sana-Sprint 0.6B de NVIDIA, empaquetada en formato OpenVINO con cuantización de pesos a 8 bits (NNCF `int8_asym`) para ejecutarse íntegramente en CPU sin GPU. El repositorio lo publica el usuario hassancs91 (canal One Bit Less) y no entrena ni ajusta nada: redistribuye el modelo oficial con un cambio de formato y compresión.

La relevancia es práctica: el pipeline completo ocupa 3,42 GB y consta de tres piezas —el codificador de texto Gemma 2 2B IT (2,62 GB), el transformador principal Sana-Sprint 0.6B (0,60 GB) y el decodificador DC-AE f32c32 SANA 1.1 (0,16 GB)—, lo que permite generar imágenes de 1024 × 1024 px en dos pasos sobre un procesador de escritorio con una latencia medida de entre 4,4 y 10,2 segundos y un pico de RAM de 4,38 a 7,65 GB. Es, por tanto, una alternativa viable para entornos sin GPU o con GPU limitada.

No es un pipeline autocontenido de `diffusers` ni de `optimum-intel`: no incluye `model_index.json`, ni planificador, ni codificador de imagen. Los archivos están preparados para la aplicación NoGPU Images, del mismo autor, que orquesta las tres partes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (Sana-Sprint, transformer + codificador de texto Gemma 2 + decodificador DC-AE), convertido a OpenVINO |
| Parametros totales | 0,6B en el transformador principal; el codificador de texto es Gemma 2 2B IT; el decodificador es DC-AE f32c32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | Peso int8 asimetrico (NNCF `int8_asym`) en transformador y codificador de texto; decodificador cuantizado con `nncf.quantize` a computo int8 |
| Idiomas soportados | Ingles (en) |
| Licencia | other: apache-2.0-mit-and-gemma-terms-of-use (incluye Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | OpenVINO (`.xml` y `.bin`); no dispone de safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

No hay entrenamiento propio en esta publicación: el autor declara explícitamente que no se ha entrenado, ajustado ni fusionado nada. El contenido es el modelo oficial Sana-Sprint 0.6B de NVIDIA con su codificador de texto Gemma 2 2B IT (Google) y el decodificador DC-AE f32c32 SANA 1.1 (MIT Han Lab), todo tomado de la descarga original de `Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers`.

Los cambios técnicos aplicados son tres: conversión de PyTorch (safetensors) a OpenVINO con optimum-intel 2.4.1; compresión de pesos a 8 bits con NNCF (`int8_asym`) en el tranformador y en el codificador de texto, dejando el cálculo en coma flotante; y cuantización del decodificador con `nncf.quantize`, calibrada a partir de 32 latentes generados con 32 prompts distintos (128 ejemplos tras dividirlos en cuartos), de modo que el decodificador también calcula en 8 bits. Esta última optimización reduce tamaño y tiempo pero altera ligeramente los píxeles. El modelo base Sana-Sprint está documentado en el artículo arXiv:2503.09641 y en el repositorio `NVlabs/Sana`; el detalle de los datos de entrenamiento y la composición del dataset no está disponible en la información proporcionada.

## Capacidades

- Generación de imágenes (pipeline `text-to-image`) a partir de una instrucción en inglés.
- Resolución de 1024 × 1024 px con muestreo en dos pasos, según las mediciones del autor.
- Inferencia exclusivamente en CPU mediante OpenVINO; el uso de GPU es innecesario y en las pruebas el uso de GPU fue del 0 %.
- Codificación de instrucciones mediante Gemma 2 2B IT cuantizado a 8 bits en pesos.
- Decodificación latente-a-píxel con DC-AE f32c32 en cómputo int8.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe limitado al inglés (idioma declarado: en).

## Casos de uso

- Generación de imágenes en equipos sin GPU: el paquete de 3,42 GB corre sobre CPU con OpenVINO y evita la dependencia de CUDA o de VRAM dedicada; adecuado para portátiles, servidores sin acelerador y estaciones de escritorio con gráficos integrados.
- Prototipado rápido de ideas visuales: con 4,8 s de mediana para prompts nuevos y 4,4 s repitiendo el prompt con otra semilla (Core Ultra 9 285K, 24 núcleos), permite iterar decenas de variantes en pocos minutos sin coste de nube.
- Aplicaciones de escritorio offline que integran generación de imágenes mediante la librería OpenVINO y el flujo de NoGPU Images, sin conexión a servicios externos.
- Procesamiento por lotes de tarjetas, ilustraciones o fondos en inglés sobre hardware convencional, aprovechando el pico de RAM contenido (4,38 GB en el modo de bajo consumo).
- Escenarios con restricciones de memoria: el modo de bajo consumo del autor mantiene el codificador de texto fuera de RAM mientras trabajan las otras dos piezas, con 4,38 GB de pico y 10,2 s para prompt nuevo.
- Evaluación comparativa de cuantización: los archivos `CHANGES.md`, `SHA256SUMS.txt` y los scripts en `conversion/` permiten reproducir la conversión y medir el impacto de la cuantización del decodificador en la calidad de los píxeles.
- Uso en CI o tests de integración que necesiten comprobar pipelines de imagen en máquinas sin GPU, con tiempos acotados y sin dependencias de controladores gráficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la información disponible. El autor solo aporta mediciones de velocidad y memoria en su propio equipo (Intel Core Ultra 9 285K, 24 núcleos, 32 GB DDR5, Windows 11, 1024 × 1024 px, 2 pasos, archivos ya cargados en caché, medido el 2026-12-28):

| Escenario | Tiempo | Pico de RAM |
|---|---|---|
| Prompt nuevo cada vez, las tres partes en RAM (ajuste rápido) | 4,8 s (mediana; 4,73–4,86 s) | 7,65 GB |
| Mismo prompt con nueva semilla, modo de bajo consumo | 4,4 s (mediana; 4,0–4,5 s) | 4,38 GB |
| Prompt nuevo cada vez, modo de bajo consumo | 10,2 s (mediana; 10,09–10,23 s) | 4,68 GB |
| Arranque en frío hasta la primera imagen en disco | 10,3–10,6 s | 4,38 o 7,65 GB |

## Requisitos de hardware

- VRAM: no aplica; la ejecución es en CPU y el autor indica que la GPU permaneció al 0 % durante las pruebas.
- RAM estimada: pico de 7,65 GB con las tres partes cargadas simultáneamente; pico de 4,38–4,68 GB en el modo de bajo consumo que no mantiene el codificador de texto en RAM junto con las otras dos partes. Conviene disponer al menos de 8 GB de RAM libre.
- GPU recomendadas: no disponibles ni necesarias. El modelo está diseñado y medido para CPU.
- Cabe en GPU de consumo: no procede; el formato OpenVINO de este repositorio está orientado a CPU.
- Opciones de despliegue: OpenVINO (probado con la versión 2026.5.1) cargando cada parte con `openvino.Core().read_model(folder + "/<part>/openvino_model.xml")`; la orquestación de los pasos, el texto de instrucción previo y el ruido están implementados en la aplicación NoGPU Images. No es una pipeline lista de `diffusers`, `optimum-intel`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,8 s por imagen en prompt nuevo y 4,4 s repitiendo prompt en la configuración de bajo consumo (equipo de referencia indicado arriba, 24 hilos en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|---|
| Sana-Sprint 0.6B OpenVINO INT8 (este) | 0,6B en el transformer + Gemma 2 2B IT + DC-AE | No aplica; 1024 × 1024 px en 2 pasos | 4,4–10,2 s por imagen en CPU (Core Ultra 9 285K) | other (Apache-2.0 + MIT + términos Gemma) | Hugging Face, 3,42 GB | OpenVINO `.xml`/`.bin` |
| Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers | 0,6B en el transformer + Gemma 2 2B + DC-AE | 1024 × 1024 px | No disponible en la información | Según su página | Hugging Face | PyTorch / safetensors |
| Otras alternativas text-to-image cuantizadas a int8 para CPU | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Las comparativas con modelos cuantizados equivalentes de esta categoría no están disponibles en la información proporcionada; el único comparable directo documentado es el modelo base en PyTorch, del que no se han recuperado métricas en la búsqueda.

## Limitaciones y advertencias

- Es una conversión, no un modelo nuevo: el autor no entrena, ajusta ni fusiona nada y no existe respaldo de NVIDIA, Google ni MIT Han Lab.
- La cuantización del decodificador a cómputo int8 se calibra con 128 ejemplos derivados de 32 prompts, por lo que la fidelidad de los píxeles se degrada ligeramente respecto al modelo original; no hay evaluación cuantitativa publicada de esa pérdida.
- No es un pipeline autocontenido: no incluye `model_index.json`, planificador ni codificador de imagen, y no funciona directamente en `diffusers` o `optimum-intel`; requiere la aplicación NoGPU Images o una implementación propia de los pasos y del texto de instrucción.
- Idioma limitado al inglés; no hay datos sobre sesgos, ni de contenido, ni de robustez frente a prompts adversarios.
- Riesgo de reproducción de sesgos y estereotipos propio de los modelos de difusión; no se ha publicado evaluación específica.
- Restricciones de licencia: el codificador de texto es Gemma 2 2B IT, sujeto a Gemma Terms of Use, incluidas las restricciones de uso de la sección 3.2 y a la Gemma Prohibited Use Policy; cualquier uso comercial o distribuido debe revisarse a la luz de esas condiciones, además de Apache-2.0 y MIT para los otros componentes.
- Carácter experimental de la publicación: 0 descargas y 0 likes en la fecha de consulta, repositorio creado el 29 de diciembre de 2026 y sin auditoría independiente.
- No se proporcionan resultados de benchmark de calidad de imagen que permitan verificar la preservación de la calidad tras la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hassancs91/sana-sprint-0.6b-openvino-int8
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Codificador de texto original: https://huggingface.co/google/gemma-2-2b-it
- Decodificador original: https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers
- Artículo SANA-Sprint: https://arxiv.org/abs/2503.09641
- Código oficial de Sana: https://github.com/NVlabs/Sana
- Aplicación NoGPU Images: https://github.com/hassancs91/nogpu-images
- Scripts de conversión: https://github.com/hassancs91/nogpu-images/tree/main/conversion
- Canal One Bit Less: https://www.youtube.com/@onebitless
