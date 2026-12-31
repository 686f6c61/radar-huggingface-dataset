# kabe0515/tsumugi-gemma4-12b-gguf

## Resumen

`kabe0515/tsumugi-gemma4-12b-gguf` es un espejo sin modificar de los pesos en formato GGUF del modelo `TrevorJS/gemma-4-12B-it-uncensored`, que a su vez deriva de `google/gemma-4-12B-it` (familia Gemma 4 de Google). Lo publica el usuario kabe0515 con el objetivo de reunir en un único repositorio los dos ficheros (cuantización Q8_0 y proyector multimodal `mmproj`) que necesita el sistema de memoria a largo plazo TSUMUGI, construido sobre llama.cpp.

El modelo es multimodal de tipo image-text-to-text con 11.907.350.576 parámetros (aproximadamente 11,9 mil millones), conversacional y con soporte declarado para japonés e inglés. El repositorio ocupa 12,8 GB y las descargas registradas en el momento de la consulta son 788.

Su relevancia es acotada pero práctica: ofrece una cuantización Q8_0 lista para usar con llama.cpp y un `mmproj` en F16 que habilita la entrada de imágenes, con hashes SHA-256 publicados para verificar la integridad. No aporta cambios de pesos ni entrenamiento adicional, por lo que sus capacidades son las del modelo base derivado. La licencia del repositorio es Apache 2.0, mientras que el código y los gates del proyecto TSUMUGI en GitHub usan PolyForm Noncommercial 1.0.0 (no comercial), una distinción importante para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), arquitectura Gemma 4; detalles internos (capas, atención, tipo de atención) no disponibles |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (fichero principal); proyector multimodal `mmproj` en F16 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 (pesos); PolyForm Noncommercial 1.0.0 para el código y gates de TSUMUGI en GitHub |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Ficheros publicados:

| Fichero | Tamano (bytes) | SHA-256 |
|---|---|---|
| `trevorjs-gemma4-12b-q8_0.gguf` | 12.669.645.792 | `0c7d49686a027a4951ca9155a79af59cb927a12e2b06e9a5c6b3fdfcf6a28dcb` |
| `trevorjs-gemma4-12b-mmproj-f16.gguf` | 122.031.488 | `4e6b41dc645ecf1109464d592e7269030e737bcffaaeba51c8e8d5c17c842d49` |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia Gemma 4 de Google, en su variante instruct (`gemma-4-12B-it`), según indica la model card. La información disponible no detalla el número de capas, el mecanismo de atención, la dimensión del estado oculto ni si la arquitectura incorpora atención lineal o alguna innovación concreta de la familia. El pipeline declarado es image-text-to-text, es decir, el modelo acepta texto e imágenes como entrada y genera texto; el proyector multimodal `trevorjs-gemma4-12b-mmproj-f16.gguf` es la pieza que integra la codificación visual con el decodificador de lenguaje en llama.cpp.

Este repositorio es un espejo sin cambios en los pesos: no hubo entrenamiento adicional, ajuste fino, RLHF ni DPO por parte de kabe0515. El modelo intermedio `TrevorJS/gemma-4-12B-it-uncensored` sí implica una modificación respecto a `google/gemma-4-12B-it`, descrita como "uncensored" en su nombre, pero los datos sobre el método empleado para esa modificación (datasets, número de tokens, técnica de alineación) no están disponibles en la información proporcionada. Tampoco se dispone de datos sobre la composición del dataset de entrenamiento del modelo original ni sobre el número total de tokens utilizados.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Entrada de imágenes junto con texto (pipeline image-text-to-text, con proyector `mmproj` en F16).
- Comprensión y generación en japonés e inglés declarados en los metadatos.
- Capacidad de seguir instrucciones propias de variante instruct.
- Razonamiento, generación de código, matemáticas y otras habilidades específicas: no se documentan en la información disponible.
- Soporte de tool calling o function calling: no disponible.
- Capacidad de agentes, razonamiento multi-paso o modo de pensamiento: no disponible.
- Capacidades de audio, vídeo o visión de vídeo: no disponible (solo image-text-to-text).

## Casos de uso

- Asistente conversacional en japonés e inglés con memoria a largo plazo en local: el proyecto TSUMUGI está diseñado para este escenario y este repositorio reúne los dos ficheros requeridos (Q8_0 y `mmproj`), de modo que la integración en llama.cpp es directa y verificable mediante SHA-256.
- Atención de clientes con entrada mixta de texto e imágenes: al ser un modelo multimodal image-text-to-text, puede recibir capturas de pantalla, fotos de producto o documentos escaneados junto con preguntas; es adecuado para entornos donde los datos no pueden salir de la máquina.
- Procesamiento de documentos escaneados en japonés con salida en inglés o viceversa: el soporte declarado para ambos idiomas es útil para traducir o resumir contenidos a partir de imágenes.
- Despliegue local con llama.cpp en infraestructura sin GPU de gama alta o con GPU de insuficiente VRAM para FP16: la cuantización Q8_0 reduce el peso a unos 12,67 GB, viable en GPUs de 16 GB o superiores.
- Laboratorios de investigación que necesitan reproducibilidad: los SHA-256 publicados permiten validar que el fichero descargado es el exacto redistribuido, sin modificaciones en los pesos.
- Experimentación con una variante "uncensored" de Gemma 4 en entornos no comerciales: para documentar diferencias de comportamiento frente al modelo instruct original; a tener en cuenta que el código en GitHub es no comercial.
- Evaluación rápida de un modelo de 12 mil millones de parámetros multimodal como base para asistentes con contexto conversacional en un portátil con GPU de 16 a 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,7 GB para el fichero Q8_0; a ello se suman el `mmproj` en F16 (122 MB) y el espacio de caché KV, que depende de la longitud de contexto y de la arquitectura interna (no disponible).
- GPU recomendadas: GPUs con al menos 16 GB de VRAM para Q8_0 con margen (RTX 4080 Super, RTX 4090, RTX 5080, RTX A6000, L40S, A100, H100). Con GPUs de 12 GB la cuantización Q8_0 no cabe íntegramente y habría que recurrir a cuantizaciones menores no publicadas en este repositorio.
- Compatibilidad con GPU de consumo: sí, con modelos de 16 GB o más. En 8 GB o 12 GB no cabe en Q8_0, y este repositorio no ofrece alternativas Q4 o Q5.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con llama.cpp (por ejemplo llama-server) y endpoints compatibles según la etiqueta `endpoints_compatible`. No se indica que se hayan probado vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kabe0515/tsumugi-gemma4-12b-gguf` (este) | 11,9 B | No disponible | Si (image-text-to-text) | Apache 2.0 (codigo TSUMUGI: PolyForm Noncommercial) | GGUF Q8_0 + mmproj en Hugging Face |
| `TrevorJS/gemma-4-12B-it-uncensored` | 11,9 B | No disponible | Si | No disponible | Hugging Face (modelo base de este espejo) |
| `google/gemma-4-12B-it` | 11,9 B | No disponible | Si | Apache 2.0 | Hugging Face (modelo original) |
| Otros modelos de 12 B con GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

La única diferencia verificable entre los tres primeros es el empaquetado (el espejo redistribuye la cuantización Q8_0 y el `mmproj` sin cambios) y la licencia declarada del proyecto TSUMUGI del que forma parte. No se dispone de comparativas con otros modelos de tamaño o tarea similares en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Al derivar de un modelo etiquetado como "uncensored", el filtrado de contenido sensible puede ser menor que en la versión instruct original; conviene auditar salidas antes de exponer el modelo a usuarios finales.
- Riesgo de alucinación: al ser un modelo de lenguaje de 11,9 B parámetros sin datos de evaluación publicados en este repositorio, no se dispone de mediciones de fidelidad; en uso productivo se recomienda validación humana en tareas factuales.
- Restricción de licencia: la model card indica expresamente que el código y los gates de TSUMUGI en GitHub se publican bajo PolyForm Noncommercial 1.0.0, que prohíbe el uso comercial; los pesos en este repositorio son Apache 2.0, pero si se integra el proyecto TSUMUGI completo debe revisarse la licencia del código antes de desplegar en producción comercial.
- Contexto y longitud máxima: no disponibles, así que no se puede garantizar ningún uso con ventanas largas sin medirlo previamente.
- Idiomas: solo japonés e inglés declarados; los resultados en castellano u otros idiomas no están verificados.
- Formato: este repositorio solo publica Q8_0 y `mmproj` en F16. Si el entorno tiene menos de 16 GB de VRAM, no es posible cuantizar a partir de este repositorio sin obtener antes los pesos base en safetensors.
- Fichero de modelo "uncensored": el proceso de modificación del modelo base no está documentado aquí, por lo que se desconoce qué capacidades o alineación se hayan podido degradar.
- El firmware de inferencia (llama.cpp) determina el soporte real de la modalidad imagen; conviene verificar que la versión instalada soporta `mmproj` de Gemma 4.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kabe0515/tsumugi-gemma4-12b-gguf
- Modelo base intermedio: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Codigo y gates de TSUMUGI (PolyForm Noncommercial 1.0.0): https://github.com/kabedayo/tsumugi-llamacpp
