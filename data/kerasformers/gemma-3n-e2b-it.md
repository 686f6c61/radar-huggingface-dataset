# kerasformers/gemma-3n-e2b-it

## Resumen

Gemma 3n E2B IT es la variante instruction-tuned del modelo multimodal ligero Gemma 3n de Google, publicada originalmente como `google/gemma-3n-E2B-it`. Esta ficha concreta, `kerasformers/gemma-3n-e2b-it`, es una conversion pura a Keras 3 realizada por el proyecto ZeroModels, que permite ejecutar el mismo conjunto de pesos sin modificaciones sobre TensorFlow, PyTorch o JAX seleccionando el backend mediante la variable de entorno `KERAS_BACKEND`.

El modelo acepta entradas de imagen, audio y texto, y genera texto, lo que lo situa en la categoria image-text-to-text y audio-text-to-text. La nomenclatura E2B hace referencia a la familia eficiente de Gemma 3n, disenada para inferencia en dispositivos con recursos limitados; el checkpoint se distribuye en bfloat16 y el repositorio ocupa aproximadamente 23,5 GB.

La relevancia de esta publicacion es de caracter practico: no introduce un modelo nuevo, sino una implementacion portable en Keras 3 que abstrae las diferencias entre frameworks. Para equipos que ya trabajan con Keras o que necesitan alternar entre JAX, PyTorch y TensorFlow sin reescribir el codigo de inferencia, esta conversion elimina friccion operativa. La licencia subyacente es Gemma, con acceso restringido (gated) que exige aceptar los terminos de Google en el Hub antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3n), conversion Keras 3 |
| Parametros totales | no disponible (variante E2B de la familia Gemma 3n) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 por defecto, float32 e int8 (segun la model card) |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | Gemma (gated, requiere aceptar terminos en el Hub) |
| Formato de pesos | pesos Keras 3 (no safetensors ni GGUF); tamano del repo 23,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Gemma 3n de Google, una linea multimodal que procesa imagen, audio y texto en un unico pipeline y genera texto. La conversion de ZeroModels mantiene la topologia original y la expone mediante las clases `Gemma3nTextGenerate`, `Gemma3nConditionalGenerate`, `Gemma3nTokenizer` y `Gemma3nProcessor`, de modo que la misma implementacion se ejecuta sobre TensorFlow, Torch o JAX cambiando unicamente el backend de Keras 3.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. La model card de esta conversion remite explicitamente a la model card de Google para los detalles de entrenamiento y terminos de uso. Tampoco se documentan innovaciones tecnicas especificas de la version Keras mas alla de la portabilidad entre frameworks y la carga en bfloat16 por defecto, con opcion de precision completa o cuantizacion int8.

## Capacidades

- Generacion de texto condicionada por instrucciones, a partir del checkpoint instruction-tuned.
- Comprension de imagenes: el pipeline `image-text-to-text` permite describir, analizar y responder preguntas sobre imagenes.
- Comprension de audio: el pipeline `audio-text-to-text` admite entradas de audio junto con texto.
- Entrada multimodal combinada: la clase `Gemma3nConditionalGenerate` acepta conversaciones con bloques de imagen, audio y texto en el mismo turno.
- Generacion de texto autoregresiva con control de longitud mediante `max_new_tokens`.
- Soporte de conversaciones con roles (user, assistant) a traves del tokenizer y el processor.
- Portabilidad de backend: misma implementacion en TensorFlow, PyTorch y JAX.
- Compatibilidad con pesos upstream mediante el prefijo `hf:` para cargar directamente `google/gemma-3n-E2B-it`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`).

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo recibe la imagen y una instruccion de texto y devuelve una descripcion; encaja en pipelines de enriquecimiento de metadatos donde se procesan lotes de imagenes con `Gemma3nConditionalGenerate`.
- Accesibilidad para contenido audiovisual: dado que acepta audio y texto, puede transcribir o resumir fragmentos de audio acompanados de una pregunta, util en herramientas de apoyo a personas con discapacidad auditiva o visual.
- Prototipado rapido en equipos Keras: al ejecutarse sin cambios sobre TensorFlow, Torch y JAX, permite validar una idea de producto multimodal en el framework que ya use el equipo y migrar despues sin reescribir el codigo de inferencia.
- Investigacion en comparativas de backend: sirve para medir diferencias de latencia y throughput entre XLA/JAX, Torch y TensorFlow con los mismos pesos, aislando el efecto del compilador del efecto del modelo.
- Asistente conversacional con contexto visual: integrado en una aplicacion de chat, el modelo puede responder preguntas sobre capturas de pantalla o fotografias enviadas por el usuario dentro de una conversacion con roles.
- Despliegue en entornos con GPU de gama media: la familia E2B esta orientada a eficiencia, y la carga en bfloat16 o la cuantizacion int8 reducen el consumo de memoria frente a la precision completa, lo que facilita su uso en estaciones de trabajo con una sola GPU.
- Evaluacion de modelos multimodales en docencia: al ser una conversion autocontenida y con API simple, resulta adecuada para practicas donde el alumnado debe inspeccionar el comportamiento de un modelo multimodal sin gestionar dependencias complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio ocupa 23,5 GB, lo que sugiere que la carga en bfloat16 requiere del orden de decenas de GB de memoria; la cuantizacion int8 reduce esa cifra aproximadamente a la mitad, aunque no se confirma el tamano final.
- GPU recomendadas: no disponible. Por el volumen de pesos, se necesitan GPU con memoria amplia (categorias A100 o H100) para la carga en bfloat16 sin cuantizar.
- GPU de consumo: no confirmado. La cuantizacion int8 es la via indicada por la model card para reducir el uso de memoria, pero no se especifica si cabe en tarjetas de 16 o 24 GB.
- Opciones de despliegue: el soporte documentado es la libreria `zeromodels` sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no distribuirse en GGUF no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| kerasformers/gemma-3n-e2b-it (esta ficha) | no disponible (familia E2B) | no disponible | imagen + audio + texto a texto | Gemma (gated) | Keras 3 |
| google/gemma-3n-E2B-it | no disponible (familia E2B) | no disponible | imagen + audio + texto a texto | Gemma (gated) | safetensors (upstream) |
| zeromodels/gemma-3n-e4b-it | no disponible (familia E4B, mayor) | no disponible | imagen + audio + texto a texto | Gemma (gated) | Keras 3 |

La comparacion principal es frente al checkpoint upstream de Google: comparten pesos y comportamiento, y difieren en el formato de distribucion y en la API de carga. Frente a la variante E4B de la misma coleccion, esta E2B es la opcion de menor coste computacional dentro de la familia, aunque no se dispone de cifras de parametros ni de rendimiento para cuantificar la diferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al tratarse de un modelo de lenguaje, es previsible que herede sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion: no cuantificado. No se han publicado evaluaciones de fidelidad factual en esta conversion.
- Limitacion de idioma: los metadatos declaran unicamente ingles (`en`), por lo que el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia: Gemma con acceso restringido. Es obligatorio aceptar los terminos de Google en la model card upstream antes de descargar, y el uso comercial queda sujeto a dichos terminos.
- Ausencia de datos tecnicos: no se publican parametros totales, longitud de contexto ni benchmarks, lo que dificulta la planificacion de capacidad en produccion.
- Madurez del repositorio: 5 descargas y 0 likes en el momento de la consulta, con ultima actualizacion en septiembre de 2026; es una conversion de la comunidad, no una publicacion oficial de Google.
- Ecosistema de despliegue limitado: al no distribuirse en GGUF ni safetensors, no es compatible de forma directa con servidores de inferencia habituales como vLLM, TGI o llama.cpp.
- Requisito de orden de inicializacion: `KERAS_BACKEND` debe fijarse antes de importar Keras o `zeromodels`, lo que puede provocar errores silenciosos si se configura tarde.
- Dependencia de la libreria `zeromodels`: la API de carga (`from_weights`, `Gemma3nProcessor`) es especifica de ese proyecto y no forma parte de la interfaz estandar de Hugging Face.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/kerasformers/gemma-3n-e2b-it
- Modelo upstream de Google: https://huggingface.co/google/gemma-3n-E2B-it
- Coleccion ZeroModels en Hugging Face: https://huggingface.co/zeromodels
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Gemma 3n en ZeroModels: https://imvision12.github.io/ZeroModels/gemma3n/
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Variante E2B base: https://huggingface.co/zeromodels/gemma-3n-e2b
- Variante E4B base: https://huggingface.co/zeromodels/gemma-3n-e4b
- Variante E4B instruction-tuned: https://huggingface.co/zeromodels/gemma-3n-e4b-it
