# iRyuXz/Footjob-I2V-Wan-2.2

## Resumen

Footjob-I2V-Wan-2.2 es un LoRA (Low-Rank Adaptation) para generacion de video a partir de imagen (I2V) publicado por el usuario iRyuXz en Hugging Face. Se distribuye como adaptador sobre el modelo base `lopi999/Wan2.2-I2V_General-NSFW-LoRA`, un LoRA de caracter general orientado a contenido para adultos derivado a su vez de la familia Wan 2.2 de generacion de video. El adaptador esta empaquetado en formato `diffusers` con la plantilla `template:diffusion-lora` y ocupa aproximadamente 0,6 GB en el repositorio.

El modelo resuelve un caso de uso muy acotado: incorporar un concepto especifico (una accion sexual concreta) a la generacion de video a partir de una imagen, mediante dos frases de activacion ("trigger words") documentadas en la model card. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que modifica los pesos del modelo base y que requiere descargar y cargar ese modelo base para funcionar.

Su relevancia es limitada fuera de su nicho. El repositorio presenta cero descargas y cero "likes" en el momento de la consulta, no declara licencia ni idiomas, y la model card se limita a listar las frases de activacion y un par de imagenes de ejemplo. Para desarrolladores e investigadores, lo relevante es entender su naturaleza de LoRA, su dependencia del modelo base y las implicaciones legales y de contenido asociadas a un adaptador NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de video I2V, empaquetado con `diffusers` (`template:diffusion-lora`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de activacion esta en ingles) |
| Licencia | no disponible |
| Formato de pesos | `diffusers` (repositorio de 0,6 GB; no se detallan ficheros concretos de pesos) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un adaptador LoRA aplicado sobre `lopi999/Wan2.2-I2V_General-NSFW-LoRA`, que a su vez se apoya en la familia Wan 2.2 de generacion de video. Un LoRA congela los pesos del modelo base e inyecta matrices de bajo rango en determinadas capas, de modo que el resultado final se obtiene combinando el adaptador con el modelo base en tiempo de inferencia. El pipeline declarado en los metadatos es `text-to-image`, aunque el identificador y el nombre del modelo base apuntan a un flujo de imagen-a-video (I2V).

No hay informacion sobre el conjunto de datos de entrenamiento, el numero de pasos, el learning rate, el rango del adaptador ni si se aplico alguna tecnica de regularizacion o DreamBooth. La model card solo documenta dos frases de activacion: "She performs a footjob" y "Her feet rub up and down his penis", que deben incluirse en el prompt para activar el concepto aprendido. Tampoco se documenta el uso de tecnicas como decodificacion especulativa, atencion lineal o cualquier innovacion adicional.

## Capacidades

- Generacion de video a partir de una imagen de entrada (I2V) dentro del ecosistema Wan 2.2, siempre que se combine con el modelo base correspondiente.
- Aplicacion de un concepto especifico de contenido para adultos mediante dos frases de activacion en ingles.
- Integracion con la libreria `diffusers` de Hugging Face, lo que permite cargarlo en pipelines estandar de difusion.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como "thinking mode".
- No se documenta capacidad de generacion de texto, codigo, matematicas u otras tareas propias de modelos de lenguaje.

## Casos de uso

- Investigacion sobre adaptadores LoRA en difusion de video: el repositorio sirve como ejemplo practico de como se estructura un adaptador empaquetado con `diffusers` y que depende de un modelo base NSFW publicado aparte.
- Probar el efecto de frases de activacion en un pipeline I2V: permite experimentar con la sensibilidad del modelo base a dos triggers concretos, comparando resultados con y sin ellos.
- Auditoria y filtrado de contenido generado: util como muestra para calibrar clasificadores de contenido y politicas de moderacion en plataformas que alojan adaptadores NSFW.
- Analisis de trazabilidad de modelos derivados: su cadena de dependencias (LoRA sobre LoRA sobre Wan 2.2) ilustra los problemas de atribucion y de gestion de linaje en el ecosistema de modelos abiertos.
- Estudio de riesgos legales y de cumplimiento: sirve para ilustrar los vacios de informacion (licencia ausente, falta de documentacion de datos) que dificultan el uso responsable de adaptadores publicados sin metadatos.
- Evaluacion de coste de almacenamiento y despliegue: con 0,6 GB, permite medir el coste de mantener adaptadores pequenos que requieren ademas descargar el modelo base completo para ejecutarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende por completo del modelo base Wan 2.2 I2V sobre el que se aplica el adaptador, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; no se puede determinar sin conocer el modelo base y el tipo de cuantizacion soportado.
- Opciones de despliegue: el repositorio declara la libreria `diffusers`, por lo que el despliegue esperado es mediante pipelines de `diffusers` en Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas pensadas para modelos de lenguaje y no aplican directamente a difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Footjob-I2V-Wan-2.2 | LoRA I2V sobre Wan 2.2 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| lopi999/Wan2.2-I2V_General-NSFW-LoRA | LoRA base NSFW sobre Wan 2.2 | no disponible | no disponible | no disponible | Hugging Face |
| Wan 2.2 (modelo base) | Modelo de generacion de video | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la cadena de dependencias documentada. No hay datos publicados de parametros, contexto, rendimiento ni licencia para ninguno de los tres elementos, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Contenido para adultos: el adaptador modifica el modelo base `Wan2.2-I2V_General-NSFW-LoRA`, orientado explicitamente a material NSFW. No es apto para uso general ni para entornos laborales sin medidas de control.
- Licencia ausente: no se declara licencia, por lo que no se puede verificar si el uso comercial esta permitido ni bajo que condiciones. En la practica, esto impide adoptarlo en produccion sin contacto previo con el autor.
- Dependencia del modelo base: el adaptador no funciona por si solo; requiere descargar `lopi999/Wan2.2-I2V_General-NSFW-LoRA` y, previsiblemente, Wan 2.2. Las obligaciones de licencia del modelo base se heredan.
- Documentacion minima: la model card solo incluye dos frases de activacion y un par de imagenes de ejemplo. No hay datos de entrenamiento, parametros, rango del LoRA ni instrucciones de inferencia.
- Riesgo de alucinacion visual y artefactos: al ser un LoRA de concepto muy concreto entrenado sobre un modelo de video, es esperable que aparezcan artefactos anatomicos y de coherencia temporal, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: la model card no declara idiomas soportados y las frases de activacion estan en ingles; el prompt en otros idiomas puede no activar el concepto correctamente.
- Senales de baja adopcion: 0 descargas y 0 likes, fecha de creacion y actualizacion el mismo dia (2026-12-26), lo que sugiere un repositorio recien publicado y sin validacion por la comunidad.
- Sin benchmarks: no hay ninguna evaluacion cuantitativa publicada que permita estimar calidad, fidelidad al prompt o estabilidad temporal.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/iRyuXz/Footjob-I2V-Wan-2.2
- Modelo base declarado: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Ficheros y versiones: https://huggingface.co/iRyuXz/Footjob-I2V-Wan-2.2/tree/main
