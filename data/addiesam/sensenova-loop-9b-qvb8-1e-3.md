# addiesam/SenseNova-Loop-9B-QVB8-1e-3

## Resumen

SenseNova-Loop-9B-QVB8-1e-3 es un paquete de pesos cuantizados del modelo multimodal SenseNova-Loop-9B de SenseNova, comprimido con el formato propietario QVB8 desarrollado por el investigador independiente Addie Sam. No se trata de un modelo nuevo, sino de una versión comprimida del checkpoint original en bf16 que solo puede cargarse mediante el motor de inferencia QVB8, ya que no es compatible con `transformers` ni con otros motores convencionales.

La innovación principal del formato es la compresión con cota L∞ certificada: para cada peso restaurado, el error absoluto máximo respecto al valor original en bf16 queda garantizado por debajo de tau = 0.001. Este enfoque contrasta con la cuantización tradicional, que optimiza el error medio (perplejidad o benchmarks) pero puede dejar pesos individuales con desviaciones grandes que provocan fallos puntuales en la generación. El paquete ocupa 7.6 GB en disco y el motor decodifica los pesos en la GPU dentro de sus propios kernels CUDA, de modo que el modelo se ejecuta con una huella de VRAM cercana a ese tamaño.

El modelo base SenseNova-Loop-9B es un modelo de imagen-texto a texto (image-text-to-text) con arquitectura de torre de visión más un modelo de lenguaje, según se desprende del pipeline declarado y de la mención a una torre de visión no comprimida almacenada en `model.safetensors`. La información disponible sobre el modelo base es limitada: no se detallan la arquitectura interna, el número de tokens de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; torre de visión + modelo de lenguaje) |
| Parametros totales | 460.243.056 (según safetensors del paquete) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QVB8 con tau = 0.001; 258 tensores comprimidos, media de 6.32 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QVB8 (safetensors para la torre de visión); no cargable en transformers |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base SenseNova-Loop-9B más allá de su naturaleza multimodal (image-text-to-text) y de la presencia de una torre de visión. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea alguna variante como atención lineal o decodificación especulativa. Tampoco se detallan los datos de entrenamiento: número de tokens, composición del corpus, uso de RLHF o DPO.

El proceso de compresión sí está documentado. Cada matriz de pesos se empaqueta con un ancho de bits por fila y se verifica tras el empaquetado: el error máximo entre el valor restaurado y el peso original en bf16 se registra por tensor en `manifest.json` (campo `max_err`), y ningún tensor supera tau = 0.001. El empaquetado no utiliza datos de calibración y depende únicamente de los pesos. La torre de visión no se comprime: se almacenan los pesos originales en bf16 dentro de `model.safetensors`, de modo que las características de imagen son exactas y el paquete es autocontenido. Se incluye además `escape_tables.json`, que permite al motor leer solo la tabla fp16 en ejecuciones fp16 para acelerar la decodificación.

## Capacidades

- Generación de texto e interacción conversacional multi-turno, según el pipeline declarado (conversational).
- Procesamiento de imagen y texto de entrada (image-text-to-text), con torre de visión en bf16 sin comprimir.
- Capacidades de razonamiento y código: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Caché KV comprimida (QVB8 KV Cache) en el motor, que permite ejecuciones de contexto largo que no cabrían en memoria con un motor estándar.

## Casos de uso

- Despliegue de un modelo multimodal en hardware de gama consumer: el paquete de 7.6 GB y la decodificación en GPU del motor QVB8 permiten ejecutar un modelo de imagen-texto a texto con una huella de VRAM cercana al tamaño del archivo, en lugar del checkpoint bf16 completo.
- Procesamiento de documentos con imágenes en entornos con memoria limitada: la torre de visión en bf16 exacta y la caché KV comprimida permiten manejar entradas visuales y contextos largos en una sola GPU pequeña.
- Experimentación con compresión certificada: útil para investigadores que quieran evaluar el impacto de una cota L∞ estricta (tau = 0.001) frente a cuantizaciones que optimizan el error medio.
- Comparación de motores de inferencia: sirve para medir diferencias de salida entre el motor QVB8 y ejecuciones fp16/bf16 del modelo original, dado que el propio autor advierte que las respuestas no serán idénticas por la no asociatividad de las operaciones en GPU.
- Prototipado de asistentes conversacionales con entrada de imagen: el pipeline conversacional permite construir demos multi-turno que aceptan imágenes y texto.
- Investigación sobre robustez de la cuantización: el registro de `max_err` por tensor en `manifest.json` facilita analizar qué capas concentran mayor error y cómo afecta a la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7.6 GB, cercana al tamaño del paquete en disco, según el autor, gracias a la decodificación de pesos en los kernels CUDA del motor QVB8.
- GPU recomendadas: no disponibles de forma explícita; el autor menciona la necesidad de probar en más generaciones de GPU.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: exclusivamente el motor QVB8 (versión v1.3.0 o posterior). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-QVB8-1e-3 (este paquete) | 460.243.056 (según safetensors) | No disponible | QVB8, 7.6 GB | Apache-2.0 | Solo QVB8 |
| SenseNova-Loop-9B-QVB8-5e-4 | No disponible | No disponible | QVB8, 8.7 GB | Apache-2.0 | Solo QVB8 |
| sensenova/SenseNova-Loop-9B (original) | No disponible | No disponible | bf16 | Apache-2.0 | transformers y otros |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. La única comparación posible es con el propio modelo base y con el otro paquete QVB8 del mismo autor, que ofrece una cota más estricta (tau = 5e-4) a cambio de 1.1 GB adicionales.

## Limitaciones y advertencias

- El paquete no carga en `transformers` ni en otros motores: requiere el motor QVB8 v1.3.0 o posterior, lo que limita la portabilidad y añade dependencia de un proyecto de un único desarrollador.
- La cota L∞ cubre únicamente los pesos almacenados; no garantiza que las respuestas del modelo sean idénticas a las del original ni correctas. Diferencias en motores, tamaños de lote u orden de operaciones en coma flotante producen salidas ligeramente distintas.
- El autor documenta que cuantizaciones que optimizan el error medio pueden producir fallos puntuales (palabras erróneas o caracteres de otro idioma) que las métricas medias no reflejan; este formato mitiga ese riesgo, pero no lo elimina por completo.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base, hereda los sesgos de este.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantía alguna y remite al README del motor para el descargo completo de responsabilidad.
- El número de parámetros reportado por safetensors (460 millones) no concuerda con la denominación "9B" del modelo base; conviene verificar la composición real del paquete antes de planificar el despliegue.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/addiesam/SenseNova-Loop-9B-QVB8-1e-3
- Paquete alternativo (tau = 5e-4): https://huggingface.co/addiesam/SenseNova-Loop-9B-QVB8-5e-4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Motor QVB8: https://github.com/addiesam/qvb8
- Release del motor v1.3.0: https://github.com/addiesam/qvb8/releases/tag/v1.3.0
- Paper: Sam, Chi Ngai. *Certified L∞-Bounded Compression for AI Models, I: The Contract and the Virtual-Band Index*. https://doi.org/10.5281/zenodo.23815007
- Patrocinio del autor: https://github.com/sponsors/addiesam
