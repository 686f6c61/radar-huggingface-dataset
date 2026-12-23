# gguf-org/flito-gguf

## Resumen

FLiTo es un modelo de generacion de malla 3D a partir de imagenes de referencia, desarrollado originalmente por Apple (bajo el identificador `apple/FLiTo`) y redistribuido en formato GGUF por el usuario `gguf-org`. El problema que resuelve es la reconstruccion automatica de geometria 3D texturizada (exportable a GLB) a partir de una unica imagen de entrada, una tarea historicamente costosa en computo y propensa a artefactos en zonas ambiguas.

La version publicada en `gguf-org/flito-gguf` empaqueta los pesos en cuantizaciones GGUF (f16, f8_e4m3, nvfp4) para su uso con la herramienta CLI `ggk`, lo que facilita la ejecucion local en GPUs de consumo. El repo ocupa 4,8 GB y los metadatos del Hub indican 1.248.763.529 parametros totales, lo que situa al modelo en el rango de ~1,25 B.

Su relevancia actual radica en que permite generar activos 3D listos para motores como Unity, Unreal o Blender sin depender de servicios en la nube, incorporando opcionalmente un pipeline de eliminacion de fondo (BiRefNet) y un trimmer interno de malla para controlar el numero de poligonos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de malla 3D condicionado por imagen) |
| Parametros totales | 1.248.763.529 (~1,25 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, f8_e4m3, nvfp4 (GGUF) |
| Idiomas soportados | no disponible (entrada principal: imagen) |
| Licencia | apple-amlr (Apple Machine Learning Research License) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 4,8 GB |
| Modelo base | apple/FLiTo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si emplea un transformer, un modelo de difusion o una representacion implicita tipo NeRF/Gaussian splatting). La model card se limita a describir el uso practico: entrada de imagen de referencia (`--ref-image`), salida en formato GLB y opciones de post-procesado de malla.

El pipeline incluye un trimmer interno de malla con un tamano por defecto de 512 y la posibilidad de reducirlo a 256 para obtener una malla de menor densidad (aproximadamente un cuarto del tamano de salida). Tambien soporta la integracion opcional de BiRefNet como eliminador de fondo, que se aplica automaticamente si el GGUF correspondiente se encuentra en el mismo directorio. No se han publicado datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de malla 3D (GLB) a partir de una imagen de referencia.
- Exportacion directa a formatos compatibles con motores 3D (GLB).
- Eliminacion de fondo opcional mediante BiRefNet (auto-aplicada si esta presente).
- Control del nivel de detalle de la malla (trimmer interno con valores 512 o 256).
- Seleccion de fondo de la malla (`--mesh-background plain`, entre otros).
- Ejecucion local mediante la CLI `ggk` con pesos GGUF cuantizados.
- No se documentan capacidades de texto, codigo, vision general ni tool calling.

## Casos de uso

- Prototipado rapido de activos 3D: a partir de una foto o render de un objeto, el modelo produce un GLB utilizable en Blender, Unity o Unreal, acelerando la iteracion artistica sin salir del entorno local.
- Reconstruccion de productos para comercio electronico: generar vistas 3D navegables de un articulo a partir de una fotografia, usando el eliminador de fondo BiRefNet para aislar el objeto antes de la reconstruccion.
- Generacion de props para videojuegos: producir mallas de baja densidad con `--mesh-pipeline 256` para assets de fondo o LODs lejanos, reduciendo el coste de memoria en el motor.
- Digitalizacion de piezas fisicas en talleres o laboratorios: capturar una pieza con una foto y obtener una malla base sobre la que aplicar retoques manuales, con la ventaja de ejecutarse en GPUs de consumo.
- Creacion de contenido para impresion 3D: exportar GLB con fondo plano (`--mesh-background plain`) para simplificar el post-procesado en software de laminado.
- Integracion en pipelines de generacion de contenido: el modelo puede invocarse desde scripts con `ggk` para procesar lotes de imagenes y producir automaticamente activos 3D en un flujo de CI o de produccion de contenido.
- Educacion y demostraciones: ejecutar el modelo en local con cuantizaciones f8_e4m3 o nvfp4 para mostrar el proceso completo imagen-a-malla en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~1,25 B de parametros, la cuantizacion f16 requeriria del orden de 2,5 GB solo en pesos, f8_e4m3 alrededor de 1,25 GB y nvfp4 aproximadamente 0,7-0,8 GB, a lo que hay que sumar activaciones y buffers del pipeline de malla.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPUs de consumo modernas con suficiente VRAM para el pipeline completo.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion y del tamano de malla seleccionado (256 reduce el coste frente a 512).
- Opciones de despliegue: la model card solo documenta la CLI `ggk` con pesos GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es `apple/FLiTo`, y la variante aqui descrita es su redistribucion GGUF por `gguf-org`; no se han encontrado en la informacion otras alternativas cuantificadas directamente comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gguf-org/flito-gguf | ~1,25 B | no disponible | apple-amlr | GGUF | Hugging Face |
| apple/FLiTo | no disponible | no disponible | apple-amlr | no disponible | Hugging Face (modelo base) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `apple-amlr` (Apple Machine Learning Research License) impone restricciones de uso; es necesario revisar sus terminos antes de cualquier despliegue comercial.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a imagenes fuera de distribucion.
- Riesgo de alucinacion geometrica: como todo modelo imagen-a-3D, puede generar geometria plausible pero incorrecta en zonas ocluidas o con iluminacion ambigua.
- La informacion sobre idiomas y contexto no esta disponible; el modelo no es un modelo de lenguaje y no debe evaluarse como tal.
- El pipeline depende de la CLI `ggk`, cuya disponibilidad y mantenimiento no se detallan en la model card.
- El uso de BiRefNet es opcional y solo se aplica automaticamente si el GGUF correspondiente esta en el mismo directorio; sin el, los fondos pueden contaminar la reconstruccion.
- La cuantizacion nvfp4 puede degradar la calidad geometrica frente a f16; conviene validar la malla resultante antes de usarla en produccion.
- No hay informacion sobre latencia, throughput ni requisitos minimos verificados de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/gguf-org/flito-gguf
- Modelo base: https://huggingface.co/apple/FLiTo
- BiRefNet GGUF referenciado: https://huggingface.co/gguf-org/idol-gguf/blob/main/birefnet-f16.gguf
