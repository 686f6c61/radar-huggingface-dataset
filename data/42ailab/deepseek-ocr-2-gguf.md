# 42ailab/DeepSeek-OCR-2-GGUF

## Resumen

DeepSeek-OCR-2 es un modelo de reconocimiento optico de caracteres (OCR) y analisis de documentos desarrollado por DeepSeek, disenado para convertir imagenes de documentos completos (contratos, facturas, articulos, libros, capturas de pantalla) en texto editable y tablas estructuradas. Este repositorio concreto, `42ailab/DeepSeek-OCR-2-GGUF`, es una distribucion en formato GGUF del modelo original, empaquetada por 42ailab para su ejecucion local mediante llama.cpp y su motor de escritorio 42model. No es un modelo nuevo ni una cuantizacion propia: replica byte a byte la cuantizacion comunitaria de sabafallah y la integra en su engine.

El modelo resuelve un problema de alta frecuencia en el trabajo documental: digitalizar material en papel o imagen para hacerlo buscable, editable y procesable por un LLM. Su principal ventaja es el tamano reducido (unos 2,5 GB en total, con aproximadamente 2.934 millones de parametros), lo que permite ejecutarlo en equipos de 8 GB de RAM sin depender de la nube. La licencia Apache-2.0 facilita su uso comercial y su redistribucion.

La arquitectura subyacente comprime la pagina completa en un conjunto reducido de "vision tokens" (aproximadamente 256-1120 por pagina) y lee texto y estructura en una sola pasada, con resolucion adaptativa entre 768x768 y 1024x1024. Esto reduce el riesgo de desordenar estructuras que cruzan columnas y lineas, en comparacion con enfoques que dividen la pagina en fragmentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder + decoder transformer con compresion de contexto visual (vision tokens); reconocimiento de documento completo en una pasada |
| Parametros totales | 2.934.734.080 (aprox. 2,93 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion comunitaria de sabafallah, replicada byte a byte); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de DeepSeek-OCR 2 (paper "DeepSeek-OCR 2: Visual Causal Flow", arXiv:2601.20552), que hereda la idea de compresion optica de contextos de su predecesor DeepSeek-OCR (arXiv:2510.18234). La pagina completa se comprime primero en un numero reducido de vision tokens (aproximadamente 256-1120 por pagina) y despues se decodifica el texto y el layout en una unica pasada. La resolucion de muestreo de la imagen es adaptativa, entre 768x768 y 1024x1024, en funcion de la complejidad de la pagina, de modo que las paginas simples consumen menos computo y las complejas reciben mas detalle.

La salida puede ser texto plano o texto con posiciones de layout. En este repositorio GGUF, el motor de 42model elimina automaticamente las anotaciones de layout para entregar texto limpio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta en la informacion disponible ninguna innovacion adicional como decodificacion especulativa.

## Capacidades

- Reconocimiento OCR de documentos completos a partir de imagenes o escaneos, con salida de texto editable.
- Extraccion de tablas y estructura de layout, con opcion de devolver posiciones junto al texto.
- Procesamiento de pagina completa en una sola pasada, lo que preserva estructuras multi-columna y saltos de linea.
- Resolucion adaptativa para equilibrar coste computacional y detalle segun la complejidad de la pagina.
- Soporte de idiomas ingles y chino.
- Inferencia 100 % local, sin conexion a la nube.
- Integracion con llama.cpp y con el motor 42model para ejecucion en macOS, Windows y Linux.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni vision general mas alla del OCR.

## Casos de uso

- Digitalizacion de contratos y facturas: el modelo lee la pagina completa y devuelve texto y tablas editables, lo que permite incorporarlos a sistemas de gestion documental sin subir los ficheros a un servidor externo.
- Construccion de bases de conocimiento y RAG: al convertir escaneos y material en papel en texto limpio, el resultado se puede indexar y alimentar a un LLM para resumenes y preguntas sobre el contenido.
- Extraccion de texto de capturas de pantalla: util para recuperar texto de imagenes de interfaz o paginas fotografiadas sin retipear, con la ventaja de que todo ocurre en local.
- Procesamiento por lotes en portatiles: con unos 2,5 GB y ejecucion en equipos de 8 GB, permite automatizar la digitalizacion de archivos personales o de pequenas oficinas sin infraestructura dedicada.
- Cumplimiento y privacidad: sectores con requisitos estrictos (legal, sanitario, administracion) pueden procesar documentos sensibles sin salir del entorno local, apoyandose en la licencia Apache-2.0 para uso comercial.
- Digitalizacion de articulos academicos y libros: la lectura de pagina completa en una pasada ayuda a conservar el orden de columnas y notas, facilitando la conversion a texto buscable.
- Integracion en pipelines de escritorio con llama.cpp: desarrolladores que ya usan llama.cpp pueden incorporar el modelo como paso de OCR dentro de flujos de automatizacion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite al paper upstream (arXiv:2601.20552) para la evaluacion completa del modelo y solo verifica dos aspectos propios: la fidelidad del espejo (sha256 y tamano identicos al origen comunitario) y la ejecutabilidad en el motor (arquitectura soportada de forma nativa). No se ofrecen cifras de perdida por cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio indica unos 2,5 GB de ficheros y ejecucion viable en una maquina de 8 GB de RAM; no se detalla el desglose por cuantizacion.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- GPU de consumo: el modelo esta pensado para equipos de consumo; el repositorio menciona portatiles comunes y equipos de 8 GB, sin detallar tarjetas concretas.
- Apple GPU (Metal): el componente de vision tiene un problema de precision conocido en Metal; el motor de 42model lo ejecuta automaticamente en CPU mientras el texto sigue acelerado por GPU.
- Opciones de despliegue: llama.cpp (arquitectura soportada de forma nativa), motor 42model (aplicacion de escritorio para macOS, Windows y Linux) y espejo en ModelScope.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-OCR-2 (este GGUF) | aprox. 2,93 mil millones | no disponible | en, zh | Apache-2.0 | GGUF | OCR de documento completo, local, ligero |
| DeepSeek-OCR (predecesor) | no disponible | no disponible | no disponible | no disponible | no disponible | Introduce la compresion optica de contextos (arXiv:2510.18234) |
| DeepSeek-OCR-2 (original, deepseek-ai) | no disponible | no disponible | no disponible | Apache-2.0 | safetensors (presumible) | Modelo base del que deriva esta cuantizacion |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- El texto vertical decorativo (por ejemplo, titulos japoneses en vertical) y otros layouts poco frecuentes pueden leerse de forma incorrecta; es una dificultad comun en esta generacion de OCR de documentos.
- En Apple GPU (Metal) el componente de vision presenta un problema de precision conocido; el motor lo sortea ejecutando la vision en CPU, lo que puede afectar al rendimiento en esos equipos.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta documentado.
- No se han verificado benchmarks publicos ni la perdida de precision introducida por la cuantizacion GGUF.
- Riesgo de alucinacion y de errores de transcripcion inherente a los modelos generativos de OCR; conviene validar la salida en entornos de produccion con documentos criticos.
- No se documentan sesgos especificos del modelo ni del proceso de cuantizacion.
- La licencia Apache-2.0 permite uso comercial y redistribucion, pero el repositorio no es el modelo original ni una cuantizacion propia: es un espejo de la cuantizacion de sabafallah integrado en el motor 42model.
- La informacion sobre contexto maximo, niveles exactos de cuantizacion y requisitos de GPU es escasa; conviene consultar el paper y el repositorio upstream antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/DeepSeek-OCR-2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Cuantizacion comunitaria de origen: https://huggingface.co/sabafallah/DeepSeek-OCR-2-GGUF
- Paper DeepSeek-OCR 2: https://arxiv.org/abs/2601.20552
- Paper DeepSeek-OCR (predecesor): https://arxiv.org/abs/2510.18234
- Espejo en ModelScope: https://modelscope.cn/models/42ailab/DeepSeek-OCR-2-GGUF
- Web del motor 42model: https://42model.com
- Web de 42ailab: https://42ailab.com
