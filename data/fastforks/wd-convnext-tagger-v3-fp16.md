# fastforks/wd-convnext-tagger-v3-fp16

## Resumen

wd-convnext-tagger-v3-fp16 es una conversion a float16 del modelo SmilingWolf/wd-convnext-tagger-v3, un clasificador de etiquetas (tagger) para imagenes de estilo anime, entrenado sobre el dataset WD (Waifu Diffusion) y publicado originalmente por SmilingWolf. El modelo base es una red ConvNeXt adaptada a clasificacion multi-etiqueta: recibe una imagen y devuelve un conjunto de tags (personajes, rasgos, ropa, composicion) con sus probabilidades. Esta version no reentrena nada: solo reduce la precision de los pesos de float32 a float16, bajando el tamano del fichero de 394,8 MB a 197,8 MB.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un componente de vision para etiquetado automatico, muy usado en pipelines de curacion de datasets, entrenamiento de modelos de difusion y herramientas de gestion de bibliotecas de imagenes. La conversion la firma fastforks, un proyecto de herramientas de conversion de pesos, sin vinculo con los autores originales.

El modelo solo esta disponible en formato safetensors, con la libreria fastforks, y su licencia es Apache-2.0. No se dispone de informacion sobre el pipeline declarado, los idiomas ni el contexto, porque no aplican a un clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (clasificador de imagenes multi-etiqueta) |
| Parametros totales | no disponible (pesos float16 de 197,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float16 (con 231 de 344 tensores flotantes mantenidos en float32) |
| Idiomas soportados | no disponible (las etiquetas de salida son en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un ConvNeXt de SmilingWolf entrenado para etiquetado multi-etiqueta de imagenes anime sobre el dataset WD. No es un transformer ni un modelo de lenguaje: es una red convolucional que produce logits independientes por etiqueta, por lo que la salida es un vector de probabilidades, no texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO, porque no aplica a este tipo de modelo.

La innovacion de esta version es puramente de empaquetado: la conversion a float16 es determinista y conserva nombres de claves, formas y tensores enteros. Solo 113 de 344 tensores flotantes se convierten a float16; el resto (estadisticas de normalizacion, embeddings de posicion y token, tensores 0-d y 1-d, y matrices que float16 alteraria de forma perceptible) se mantienen en float32. La verificacion del autor indica que, cargando el fichero en float16 sobre CUDA, las salidas son identicas a las del original float32, con un error medio de logits de 0,009811 y maximo de 0,03359 en modo portable, y 0,01015 / 0,0344 en modo kernels, dentro de los limites de la prueba golden.

## Capacidades

- Clasificacion multi-etiqueta de imagenes: devuelve un conjunto de etiquetas con sus probabilidades para una imagen de entrada.
- Etiquetado de contenido anime: personajes, rasgos fisicos, ropa, accesorios, encuadre y composicion.
- Uso como componente en pipelines de curacion de datasets y preprocesado de imagenes.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; las etiquetas estan en ingles.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Curacion de datasets de imagenes anime: el modelo etiqueta automaticamente cada imagen y permite filtrar, deduplicar o balancear el dataset antes de entrenar modelos de difusion, usando las probabilidades por etiqueta como criterio de seleccion.
- Organizacion de bibliotecas de imagenes: se puede ejecutar sobre un directorio completo para generar metadatos de tags y habilitar busqueda por personaje, rasgo o composicion.
- Preetiquetado para anotacion humana: las etiquetas del modelo sirven como borrador que un anotador revisa, reduciendo el coste de etiquetado manual en proyectos de vision.
- Control de calidad de datasets: detectar imagenes con etiquetas incoherentes o fuera de distribucion comparando las predicciones del tagger con los metadatos existentes.
- Filtrado previo en pipelines de generacion: descartar imagenes que no cumplen ciertos criterios (por ejemplo, ausencia de un personaje concreto) antes de pasarlas a etapas posteriores.
- Integracion en herramientas de escritorio o web: al ocupar 197,8 MB en float16, el fichero se puede empaquetar en aplicaciones locales de gestion de imagenes sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion de equivalencia numerica frente al modelo original en float32:

| Modo | Error medio / maximo de logits (este fichero) | Error medio / maximo de logits (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,009811 / 0,03359 | 0,009811 / 0,03359 | identica | PASS |
| kernels | 0,01015 / 0,0344 | 0,01015 / 0,0344 | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16, dado que el fichero de pesos ocupa 197,8 MB y el modelo es una ConvNeXt de clasificacion.
- GPU recomendadas: cualquier GPU con soporte CUDA; la verificacion del autor se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la libreria fastforks carga el fichero directamente en float16 sobre CUDA; sin fastforks, es un safetensors estandar que se puede cargar con load_state_dict, que convierte los tensores float16 al dtype del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wd-convnext-tagger-v3-fp16 (este) | no disponible (197,8 MB en float16) | no aplica | equivalente al original float32 segun verificacion del autor | Apache-2.0 | Hugging Face |
| SmilingWolf/wd-convnext-tagger-v3 | no disponible (394,8 MB en float32) | no aplica | referencia original | Apache-2.0 | Hugging Face |
| SmilingWolf/wd-vit-tagger-v3 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en imagenes de estilo anime; su rendimiento fuera de ese dominio no esta documentado y probablemente sea deficiente.
- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones.
- Riesgo de etiquetas erroneas o incompletas en imagenes ambiguas, con la consiguiente propagacion de errores si se usa para curar datasets sin revision humana.
- Sesgos heredados del dataset WD de entrenamiento: pueden faltar o estar sobrerrepresentadas ciertas categorias, personajes o estilos.
- La conversion a float16 mantiene 231 de 344 tensores flotantes en float32; no es una cuantizacion agresiva, pero cualquier uso que espere un unico dtype debe gestionar la mezcla.
- La licencia Apache-2.0 se aplica al modelo base; el aviso del autor indica que los derechos de autor siguen siendo de los autores originales y que la conversion float16 es de los mantenedores de fastforks.
- fastforks no esta afiliado a los autores originales; para produccion conviene validar la equivalencia numerica en el entorno propio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/wd-convnext-tagger-v3-fp16
- Modelo base: https://huggingface.co/SmilingWolf/wd-convnext-tagger-v3
- Repositorio del modelo base (commit referenciado): https://huggingface.co/SmilingWolf/wd-convnext-tagger-v3/tree/d39e46de298d27340111b64965e20b8185c407e6
- Referencia de licencia del modelo base: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Herramienta de conversion fastforks: https://github.com/kleinicke/fastforks
