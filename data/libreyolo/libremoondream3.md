# LibreYOLO/LibreMoondream3

## Resumen

LibreMoondream3 es un espejo de pesos del modelo vision-lenguaje Moondream 3 (Preview), desarrollado originalmente por M87 Labs y redistribuido por LibreYOLO dentro de su tier LibreVLM. No se trata de un modelo nuevo ni de un fine-tuning: el repositorio preserva la instantanea de Hugging Face del modelo base, sin modificar ningun parametro aprendido, y sustituye la model card original por notas de carga especificas de la libreria LibreYOLO. El commit de origen es `5112966d1a723413b1c9a1e8bea272b72e647b35`.

El modelo resuelve tareas de comprension de imagen combinada con generacion de texto y deteccion de objetos guiada por clases definidas por el usuario, lo que lo situa en la categoria de VLM con capacidad de grounding espacial. Su interes practico para desarrolladores radica en que se integra mediante una API de alto nivel (`LibreVLM`) que abstrae la carga del modelo y permite pasar una lista de clases para obtener detecciones, un flujo poco habitual en VLMs genericos.

La relevancia de este repositorio concreto es de empaquetado y distribucion, no de investigacion: facilita el uso del modelo dentro del ecosistema LibreYOLO. Conviene tener presente que los pesos no heredan la licencia MIT del codigo de LibreYOLO, sino la Business Source License 1.1 de M87 Labs con Additional Use Grant, y que el runtime oficial solicita aproximadamente 24 GB de memoria de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM con codificador visual y decodificador de texto; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Business Source License 1.1 con Additional Use Grant; Change License Apache-2.0 dos anos despues del primer lanzamiento publico de esta version |
| Formato de pesos | safetensors (repo de 18,5 GB; requiere `custom_code`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos lo clasifican como VLM con pipeline `image-text-to-text` y capacidad declarada de `object-detection`, lo que implica un codificador visual acoplado a un decodificador de lenguaje capaz de emitir tanto texto libre como referencias espaciales a objetos de la imagen. El tag `custom_code` indica que la carga requiere codigo propio del modelo, no cubierto por una clase estandar de Transformers.

Respecto al entrenamiento, no se han publicado en la informacion proporcionada datos sobre volumen de tokens, composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Este repositorio en particular no introduce entrenamiento alguno: es un espejo que conserva los ficheros de la instantanea original y anade las notas de carga de LibreYOLO. Cualquier innovacion tecnica del modelo base (mecanismos de atencion, decodificacion, estrategias de grounding) queda fuera del alcance de los datos facilitados.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de escenas, respuesta a preguntas visuales y lectura de contenido presente en la imagen.
- Deteccion de objetos guiada por clases: la API permite fijar un conjunto de etiquetas con `set_classes(["person", "helmet"])` y obtener resultados sobre la imagen, lo que habilita deteccion de vocabulario abierto acotado por el usuario.
- Integracion con el ecosistema LibreYOLO mediante la clase `LibreVLM`, con una interfaz similar a la de los modelos de deteccion de la misma libreria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think), vision adicional, audio u otras modalidades: no disponible.

## Casos de uso

- Deteccion de equipos de proteccion individual en entornos industriales: definiendo clases como `person`, `helmet` o `vest`, el modelo permite filtrar imagenes de camara en planta y derivar alertas cuando falta un elemento obligatorio, sin entrenar un detector especifico por planta.
- Triaje de imagenes en flujos de inspeccion: combinando la descripcion en lenguaje natural con la deteccion por clases, se puede clasificar y anotar lotes de imagenes antes de que un operador humano las revise, reduciendo el volumen de revision manual.
- Inventario y conteo en retail: fijar las clases de productos relevantes y ejecutar el modelo sobre fotografias de estanteria para obtener recuentos y localizaciones, aprovechando que la lista de clases se define en tiempo de ejecucion.
- Asistencia a personas con discapacidad visual: el modelo puede describir el contenido de una imagen y localizar objetos concretos, lo que permite construir interfaces de narracion bajo demanda con la lista de clases adaptada al contexto del usuario.
- Moderacion y revision de contenido visual en plataformas: uso del modelo para describir y localizar elementos sensibles en imagenes subidas por usuarios, con las clases configuradas segun la politica de la plataforma, como primera capa antes de la revision humana.
- Prototipado rapido de pipelines de vision en Python: al exponerse mediante `LibreVLM("moondream-3")` con una llamada `predict("image.jpg")`, resulta adecuado para validar hipotesis de producto en horas en lugar de dias, antes de invertir en un detector entrenado a medida.
- Anotacion asistida de datasets: usar las detecciones y descripciones del modelo como preetiquetado para acelerar la construccion de datasets de deteccion, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB de memoria de GPU segun las notas oficiales de runtime citadas en la model card. Es una cifra de referencia del modelo base, no una medicion independiente.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el requisito de memoria, quedan fuera las GPU de consumo con menos de 24 GB.
- GPU de consumo: con 24 GB de VRAM, una RTX 4090 o una RTX 3090 cumplirian el requisito nominal, aunque no hay confirmacion oficial de compatibilidad ni de rendimiento en estas tarjetas.
- Opciones de despliegue: la via documentada es la libreria `libreyolo` con `LibreVLM`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la presencia de `custom_code` complica el uso de runtimes genericos sin adaptacion.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 18,5 GB, lo que condiciona el espacio en disco y el tiempo de descarga en entornos de CI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion por clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreMoondream3 | no disponible | no disponible | Si, via `set_classes` | BSL 1.1 con Additional Use Grant | Hugging Face (espejo de moondream/moondream3-preview) |
| moondream/moondream3-preview | no disponible | no disponible | Si (modelo de origen) | BSL 1.1 con Additional Use Grant | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos estan bajo Business Source License 1.1 con Additional Use Grant. Se permite la redistribucion y el uso en produccion, pero no ofrecer el modelo a terceros como servicio alojado o embebido de pago que compita con las versiones de pago de M87 Labs. Esta restriccion vincula al descargador, no solo al redistribuidor.
- La licencia MIT de LibreYOLO cubre unicamente el codigo de la libreria, no los pesos. Es un error frecuente asumir lo contrario al instalar el paquete.
- Cambio de licencia: la Change License es Apache-2.0 dos anos despues del primer lanzamiento publico de esta version, lo que afecta a la planificacion a largo plazo de productos que dependan del modelo.
- Naturaleza del repositorio: es un espejo sin modificaciones en los parametros aprendidos. Las mejoras, correcciones y actualizaciones deben buscarse en el repositorio original de M87 Labs; este espejo puede quedar desincronizado.
- Requisito de memoria elevado: unos 24 GB de VRAM limitan el despliegue a GPU profesionales o de gama alta, con el coste asociado en produccion.
- `custom_code`: la carga depende de codigo propio del modelo, lo que reduce la portabilidad entre runtimes y complica el despliegue en infraestructuras estandarizadas.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas con los que se entreno el modelo base.
- Riesgo de alucinacion: como VLM generativo, puede describir objetos o atributos ausentes en la imagen, especialmente en escenas con oclusiones o baja iluminacion. En deteccion conviene validar con umbrales de confianza y revision humana.
- Sesgos: no hay informacion publicada sobre sesgos demograficos, culturales o de dominio en la informacion disponible.
- Adopcion muy baja en el momento de la consulta (39 descargas, 0 likes), lo que implica escasa validacion por parte de la comunidad y menor probabilidad de encontrar soluciones a problemas de integracion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/LibreYOLO/LibreMoondream3
- Modelo base: https://huggingface.co/moondream/moondream3-preview
- Licencia del modelo base: https://huggingface.co/moondream/moondream3-preview/blob/main/LICENSE.md
- Commit de origen del espejo: `5112966d1a723413b1c9a1e8bea272b72e647b35` (en el repositorio de moondream/moondream3-preview)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
