# GelerCAT/IsoLift

## Resumen

IsoLift es un modelo de estimacion de normales y elevacion relativa para sprites isometricos, desarrollado por GelerCAT y publicado bajo licencia Apache 2.0. Su funcion es predecir, para cada pixel visible de un sprite isometrico, una normal de sombreado en espacio de camara y un mapa de elevacion relativa, de modo que un renderer pueda reiluminar el sprite conservando sus colores y silueta originales. No es un modelo de generacion de texto ni de generacion de imagenes desde prompt: es un modelo de vision por computador orientado a image-to-image con una tarea geometrica muy concreta.

El modelo parte de un fine-tune de FLUX.2 [klein] Base 4B de Black Forest Labs, pero su arquitectura resultante no se carga como pipeline text-to-image. El checkpoint publicado, `isolift.safetensors`, contiene 4.010.941.509 parametros e incluye el encoder RGB, un transformer de geometria, dos decodificadores de geometria y las estadisticas latentes. No requiere descargar el modelo base y necesita el codigo de inferencia propio de IsoLift.

La relevancia actual es practica: automatiza la generacion de mapas de normales y altura para arte 2D isometrico (tipico de videojuegos), una tarea que normalmente exige trabajo manual o herramientas de authoring 3D. La primera release corresponde a H1 en el paso 28.921 y esta limitada a una camara ortografica fija de 45 grados de azimut y 30 grados de elevacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RGB + transformer de geometria + dos decodificadores de geometria (fine-tune de FLUX.2 [klein] Base 4B) |
| Parametros totales | 4.010.941.509 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; inferencia en float32 segun el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`isolift.safetensors`, 8.289.286.594 bytes) |

## Arquitectura y entrenamiento

IsoLift adapta FLUX.2 [klein] Base 4B mediante fine-tune. El checkpoint unico integra un encoder RGB, un transformer de geometria, dos cabezas decodificadoras de geometria (una para normales en espacio de camara y otra para la razon de escala que da la elevacion) y las estadisticas latentes necesarias para la inferencia. El modelo no se puede cargar como pipeline text-to-image estandar; requiere el codigo de inferencia del repositorio del autor.

El entrenamiento se realizo sobre sprites sinteticos, con una camara ortografica fija de 45 grados de azimut y 30 grados de elevacion. No se dispone de datos publicados sobre numero de tokens, composicion del dataset, ni sobre uso de RLHF o DPO. El autor indica que los pesos publicados corresponden a H1 en el paso 28.921, lo que sugiere un entrenamiento iterativo por pasos, pero no se detalla el regimen de optimizacion. La innovacion tecnica destacable es la prediccion conjunta de normales en espacio de camara y de una razon de escala que, multiplicada por el lado mayor de la caja delimitadora del primer plano, estima el rango de altura en pixeles de origen.

## Capacidades

- Estimacion de normales de sombreado en espacio de camara por pixel visible de un sprite isometrico.
- Estimacion de elevacion relativa mediante una cabeza de escala que devuelve una razon, convertible a pixeles usando la caja delimitadora del primer plano (alpha mayor o igual a 128).
- Reiluminacion de sprites: los mapas predichos permiten a un renderer modificar la iluminacion manteniendo colores y silueta originales.
- Procesamiento image-to-image sobre PNG RGBA de 512 x 512 con padding transparente.
- Salida por sprite: dos PNG de previsualizacion y un archivo `geometry.npz` en float32 con el alpha original de 8 bits.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de pensamiento (thinking mode), vision adicional, audio ni otras modalidades.

## Casos de uso

- Reiluminacion dinamica de sprites en motores 2D: el modelo genera normales y altura por pixel que el renderer usa para recalcular la iluminacion en tiempo real, permitiendo cambiar la direccion o intensidad de la luz sin redibujar el arte.
- Integracion en pipelines de arte para videojuegos isometricos: automatiza la generacion de mapas de normales para assets existentes, reduciendo el trabajo manual de authoring 3D sobre sprites 2D.
- Prototipado rapido de assets: un artista puede dibujar un sprite plano y obtener mapas de geometria aproximados para evaluar como se vera bajo distintas condiciones de luz antes de invertir en modelado 3D.
- Efectos de iluminacion ambiental en juegos: el mapa de elevacion relativa permite aplicar sombreado dependiente de la altura (por ejemplo, oclusion o gradientes verticales) a sprites ya existentes.
- Herramientas de edicion de sprites: integracion en un editor que muestre previsualizaciones de reiluminacion en tiempo real usando las dos PNG de previsualizacion y el `geometry.npz` generados.
- Control de calidad de arte isometrico: detectar sprites cuya geometria dibujada no es coherente con la camara ortografica de 45 grados de azimut y 30 grados de elevacion, ya que el modelo produce normales poco fiables en vistas inconsistentes.
- Batch processing de bibliotecas de sprites: el script `infer_fast.py` acepta una carpeta completa con `--batch-size 2`, lo que permite procesar conjuntos grandes de assets de forma desatendida en GPU con 8 GB o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica dos modos. `infer_fast.py` requiere CUDA con 8 GB o mas; `infer_low_vram.py` apunta a un objetivo de 4 GB o CPU cuando CUDA no esta disponible.
- GPU recomendadas: el autor probo con una RTX 5090 usando un allocator de PyTorch limitado. No se probaron tarjetas fisicas de 4 GB ni de 8 GB.
- Cabe en GPU consumer: si, segun el autor, en tarjetas con 8 GB o mas mediante `infer_fast.py`, y en el objetivo de 4 GB mediante `infer_low_vram.py` (con descarga de pesos a RAM del sistema). No hay confirmacion en hardware fisico de 4 GB u 8 GB.
- Opciones de despliegue: el modelo requiere el codigo de inferencia propio de IsoLift (`infer_fast.py` o `infer_low_vram.py`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el autor indica explicitamente que no se puede cargar como pipeline text-to-image.
- Latencia y throughput estimados: no disponible. El checkpoint pesa 8,3 GB y se ejecuta en float32 segun el autor, lo que condiciona el rendimiento.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. IsoLift es un modelo especializado en estimacion de normales y elevacion para sprites isometricos, una tarea de nicho para la que no se han aportado alternativas comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IsoLift (GelerCAT) | 4.010.941.509 | no disponible | no disponible | Apache 2.0 | Hugging Face, repo de inferencia en GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con sprites sinteticos: el rendimiento en arte real o estilos no representados en el dataset sintetico no esta documentado.
- Camara fija: los pesos H1 se entrenaron con una camara ortografica de 45 grados de azimut y 30 grados de elevacion. Vistas en perspectiva, vistas cenitales y otras elevaciones, incluidos los 35,26 grados de una proyeccion isometrica verdadera, pueden producir normales y alturas poco fiables.
- Requisito de formato: el sprite debe estar en un lienzo RGBA de 512 x 512 con padding transparente y el suelo cuadrado alineado con los ejes debe proyectarse como un rombo 2:1 (por ejemplo, 128 px de ancho y 64 px de alto). El ratio 2:1 solo aplica al tile.
- No corrige perspectiva ni acepta parametros de camara: la vista debe estar ya dibujada en el sprite.
- Predice solo superficies visibles desde una unica vista: no reconstruye la parte trasera del objeto ni infiere escala absoluta del mundo.
- No elimina la iluminacion pintada en el sprite: el modelo asume que la iluminacion esta integrada en el arte original.
- Los pixeles transparentes deben tratarse como invalidos. Caracteristicas finas, bordes translucidos y angulos de vision inusuales pueden producir geometria poco fiable.
- Las normales estan en espacio de camara (+X derecha, +Y arriba, +Z hacia el espectador); una superficie plana orientada hacia arriba tiene normal aproximadamente (0, 0.866, 0.5). Los renderers que esperan mapas de normales en espacio tangente requieren una conversion de base.
- Restricciones de licencia: Apache 2.0, con terminos y cambios documentados en los archivos LICENSE y NOTICE del repositorio. El modelo adapta FLUX.2 [klein] Base 4B de Black Forest Labs, por lo que conviene revisar ambos documentos antes de uso comercial.
- Caveat de produccion: el autor no probo tarjetas fisicas de 4 GB ni de 8 GB; el modo de bajo VRAM descarga pesos a RAM del sistema, lo que puede afectar la latencia. El modelo no se puede cargar como pipeline text-to-image y depende del codigo de inferencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/GelerCAT/IsoLift
- Repositorio de inferencia en GitHub: https://github.com/Gelercatty/IsoLift
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
