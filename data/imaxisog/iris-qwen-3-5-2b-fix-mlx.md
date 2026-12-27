# ImAXISOG/iris-qwen-3.5-2b-fix-mlx

## Resumen
Iris Fix add-on for Fast (Mac) es un adaptador LoRA en formato MLX que se acopla a `iris-qwen-3.5-2b-mlx`, el modelo "Fast" de la suite Iris orientada a correccion gramatical y de escritura en local. No es un modelo autonomo: sin el modelo base no funciona, y el autor lo distribuye como un unico archivo safetensors de 168 MB con SHA-256 verificable. Se publica bajo licencia Apache 2.0 y hereda el linaje de Qwen 3.5 2B de Alibaba.

Su proposito es mejorar la deteccion de errores de ortografia, gramatica y puntuacion respecto al modelo Fast original, manteniendo el texto del usuario y el tono cuando la entrada ya es correcta. Desde Iris 0.17.0 la aplicacion descarga el archivo automaticamente en Mac con Apple silicon; no requiere gestion manual.

Resulta relevante por su enfoque de despliegue en dispositivo: inferencia local sobre Apple silicon mediante `mlx`, sin enviar texto a la nube y con un adaptador de bajo coste (168 MB) sobre un modelo de 2B. La informacion publicada no incluye pipeline declarado, numero de descargas ni resultados de benchmarks.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128) sobre un transformer de la familia Qwen 3.5, en formato MLX |
| Parametros totales | No disponible (el adaptador pesa 168 MB; los parametros del modelo base no se indican) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin cuantizar de forma explicita) |
| Idiomas soportados | Ingles y hindi (incluye hinglish con traduccion al ingles en el entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en layout propietario de Iris (`iris-qwen-3.5-2b-fix-v1.safetensors`, 168 MB); existe variante GGUF para Windows |

## Arquitectura y entrenamiento
El archivo es un adaptador LoRA de rango 128 entrenado sobre el modelo Fast de Iris y dispuestos como un par de matrices delgadas junto a cada capa del modelo base. El layout es propio de Iris: `mlx-lm` no puede cargarlo tal cual, ya que no sigue el formato estandar de adaptadores LoRA. El modelo base, `iris-qwen-3.5-2b-mlx`, deriva de Qwen 3.5 2B de Alibaba, por lo que la arquitectura subyacente es un transformer de 2B con licencia Apache 2.0.

El conjunto de entrenamiento consiste en mensajes cortos correctos y las mismas frases con errores introducidos, junto con pares de hindi y hinglish con su equivalente en ingles. Los datos fueron generados con modelos de IA y programas y no se han publicado. No se indica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO posterior. El adaptador no modifica los pesos del modelo base: Fast permanece intacto y, si el archivo falta o esta danado, Iris sigue operando con Fast sin el complemento.

## Capacidades
- Correccion de ortografia, gramatica y puntuacion en mensajes cortos, con mejora respecto al modelo Fast original.
- Preservacion del texto y el tono cuando la entrada ya es correcta, evitando reescrituras innecesarias.
- Soporte bilingue ingles-hindi y hinglish, aunque con menor calidad en hindi y hinglish que en ingles.
- Integracion con la suite Iris exclusivamente para la funcion Fix; los modos de tono no usan este archivo.
- Ejecucion completamente en local en Mac con Apple silicon mediante `mlx`, sin ingestao de datos del usuario.
- No se documentan capacidades de razonamiento multi-paso, agentes, tool calling, vision ni generacion de codigo.

## Casos de uso
- Correccion de mensajes en editores y chats de escritorio: el adaptador detecta errores en mensajes cortos y optimiza la escritura sin virtualizar, lo que encaja con el uso de Iris como asistente de escritura local en Mac.
- Redaccion de correos personales y profesionales: al preservar palabras y tono, permite corregir ortografia y puntuacion dejando al usuario la redaccion original, util para comunicaciones sensibles donde no conviene reescribir.
- Revisio de textos en ingles para usuarios no nativos: el modelo detecta errores gramaticales comunes y mantiene la voz del autor, apropiado para notas, formularios y documentacion ligera.
- Mensajeria en hindi o hinglish: con soporte de ambos idiomas, ayuda a corregir mensajes en contextos de comunicacion india o anglofona mixta, siempre recomendando el modelo Best quality para mayor precision.
- Procesamiento conforme a privacidad: al ejecutarse en dispositivo sin herramientas en la nube, es adecuado para organizaciones o particulares que no pueden enviar texto a servicios externos.
- Integracion embebida en la aplicacion Iris: desde la version 0.17.0 el adaptador se descarga y aplica automaticamente en Mac, lo que simplifica despliegues de escritorio sin gestion manual de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia sobre Apple silicon: el adaptador requiere `mlx` y esta disenado para Iris 0.17.0 o posterior en Mac con chip de Apple.
- Huella de memoria estimada: el adaptador ocupa 168 MB adicionales sobre el modelo base de 2B; la VRAM total depende de la cuantizacion del modelo Fast subyacente, dato no disponible.
- GPU compatibles: Apple silicon (M-series). No se mencionan GPU NVIDIA ni A100/H100.
- Cabe en GPU de consumo: si, en Mac con Apple silicon; no se documenta soporte para GPUs de consumo con CUDA.
- Opciones de despliegue: exclusivamente Iris (version 0.17.0 o superior) con `mlx`. `mlx-lm` no puede cargar el archivo por su layout propietario. Existe una variante GGUF para Windows.
- Latencia y throughput: no disponibles; la documentacion advierte que textos con muchos errores pueden tardar algo mas porque se corrigen mas fragmentos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Iris Fix add-on (este adaptador) | Adaptador LoRA sobre Qwen 3.5 2B | No disponible | Apache 2.0 | Mac Apple silicon via Iris |
| iris-qwen-3.5-2b-mlx (Fast, modelo base) | 2B | No disponible | Apache 2.0 | Mac Apple silicon via Iris; es el modelo al que se aplica el adaptador |
| iris-gemma-4-e4b-it-mlx (Best quality) | No disponible | No disponible | No disponible | Mac Apple silicon via Iris; recomendado para hindi y hinglish |
| iris-qwen-3.5-2b-fix-gguf | Mismo adaptador en GGUF | No disponible | Apache 2.0 | Windows |

No se dispone de comparaciones con benchmarks ni con modelos externos de correccion gramatical en la informacion proporcionada.

## Limitaciones y advertencias
- Solo funciona con `iris-qwen-3.5-2b-mlx` en el commit `ccfad542ea1a3596d8170198240f807c9e835610`; otro modelo del mismo tamano cargaria el archivo sin error y produciria salida incoherente.
- No es compatible con versiones de Iris anteriores a la 0.17.0.
- `mlx-lm` no puede cargarlo por el layout propietario; requiere la aplicacion Iris con version 0.17.0 o posterior.
- Puede seguir cometiendo errores: omitir alguno o modificar texto que ya era correcto, por lo que se recomienda revisar el resultado antes de enviarlo.
- El rendimiento en hindi y hinglish es inferior; el autor recomienda el modelo Best quality para esos casos.
- Textos con muchos errores incrementan el tiempo de procesamiento.
- Los datos de entrenamiento fueron generados sinteticamente y no se han publicado, lo que impide auditar sesgos o composicion del dataset.
- No se documentan benchmarks que avalen mejoras cuantitativas.
- Licencia Apache 2.0, por lo que el uso comercial esta permitido con atribucion y avisos de licencia; el modelo base Qwen 3.5 2B es tambien Apache 2.0.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-fix-mlx
- Modelo base: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx/tree/ccfad542ea1a3596d8170198240f807c9e835610
- Variante GGUF para Windows: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-fix-gguf
- Modelo Best quality (Gemma): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio del proyecto Iris: https://iris.imabhishek.fyi/
