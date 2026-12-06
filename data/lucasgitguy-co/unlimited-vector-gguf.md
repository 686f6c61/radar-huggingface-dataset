# Lucasgitguy-co/Unlimited-Vector-GGUF

## Resumen

Unlimited-Vector es un modelo de autor independiente (Lucasgitguy-co) orientado a la vectorizacion de imagenes a SVG, es decir, a la conversion de mapas de bits en graficos vectoriales editables. Esta ficha cubre la variante GGUF, publicada como contenedor de los tensores entrenados del modelo base Unlimited-Vector. El pipeline declarado es image-to-text y las etiquetas del repositorio apuntan a SVG y vectorization, lo que sitúa al modelo en la categoria de modelos de conversion imagen-a-vector y no en la de un LLM generativo de proposito general.

La arquitectura es personalizada (custom_code), no un transformer estandar, y el autor advierte explicitamente de que llama.cpp, Ollama y mlx-lm no pueden ejecutar estos pesos directamente: hay que cargarlos con el script `tensor_export.py` incluido y el codigo del proyecto. El repositorio ocupa 6,7 GB y el dato de parametros reportado en safetensors es de 60.587, un valor que no encaja con el tamano del repositorio y que probablemente refleja un conteo parcial o una peculiaridad del formato de pesos, por lo que debe tratarse con cautela.

Su relevancia es limitada pero concreta: para quien necesite vectorizar graficos, diagramas o charts a SVG con un modelo entrenado especificamente para ello, esta variante GGUF ofrece los tensores originales con verificacion SHA-256 por tensor y una licencia MIT permisiva. No hay datos publicados de benchmarks ni de composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom_code), no transformer estandar |
| Parametros totales | 60.587 (dato reportado en safetensors; no coherente con el tamano del repo, tratar con cautela) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF declarado como contenedor sin perdida (lossless) de los tensores originales; no se documentan niveles de cuantizacion adicionales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor de tensores originales con nombres, formas y dtypes preservados; SHA-256 por tensor en `parameters.json`) |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es personalizada y que los pesos GGUF son contenedores sin perdida de los tensores entrenados, con los nombres, formas y dtypes originales conservados y verificados mediante SHA-256 tras la escritura. No se especifica si se trata de una red convolucional, un transformer adaptado o un modelo hibrido; el pipeline image-to-text y las etiquetas SVG sugieren una red de conversion imagen-a-vector, probablemente con un cabezal de decodificacion de comandos SVG (el ejemplo de carga usa el nombre `chart-head`).

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor remite a `training/` en el repositorio de GitHub para los detalles de entrenamiento y ajuste fino, y a `calibration/README.md` para la calibracion aplicable a este repositorio, con la herramienta lvw-calibrate como utilidad asociada.

## Capacidades

- Conversion de imagenes a SVG (vectorizacion) como tarea principal, segun el pipeline image-to-text y las etiquetas del repositorio.
- Generacion de graficos vectoriales editables a partir de entradas raster, con un cabezal especifico (`chart-head`) mencionado en el ejemplo de carga.
- Carga de pesos en dos ecosistemas: arrays MLX mediante `load_weights` y state dict de PyTorch mediante `torch_state`, lo que facilita integrarlo en pipelines de inferencia propios.
- Verificacion de integridad de pesos: cada tensor tiene su SHA-256 registrado en `parameters.json`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponible (la tarea es grafica, no linguistica).

## Casos de uso

- Vectorizacion de graficos y diagramas tecnicos: el modelo recibe una imagen raster de un chart y produce SVG editable, lo que permite reescalar sin perdida y modificar colores o etiquetas en un editor vectorial. Es adecuado porque el cabezal `chart-head` esta disenado para esta tarea concreta.
- Digitalizacion de planos y esquemas: convertir bocetos o capturas de planos en SVG permite a estudios de arquitectura e ingenieria reutilizar trazados en CAD o en documentacion web, manteniendo la fidelidad geometrica que un raster no ofrece.
- Preparacion de assets para web y aplicaciones: generar SVG ligeros a partir de logos o iconos raster reduce el peso de las paginas y mejora la accesibilidad y la adaptabilidad a distintas resoluciones.
- Limpieza de documentacion heredada: convertir figuras escaneadas de manuales o papers a SVG editable facilita su actualizacion y su inclusion en sistemas de documentacion versionada.
- Integracion en pipelines de publicacion: cargando los pesos con `torch_state` o `load_weights` en un script propio, se puede encadenar la vectorizacion con validacion de SVG y publicacion automatica en un CMS o repositorio de assets.
- Investigacion en vectorizacion: al ser pesos sin perdida con verificacion SHA-256 y licencia MIT, sirve como base reproducible para experimentos de comparacion de tecnicas de vectorizacion o para ajuste fino con los scripts de `training/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 6,7 GB, por lo que se necesita al menos ese espacio en disco y, presumiblemente, una cantidad de VRAM del mismo orden para cargar los tensores completos en memoria; no se documenta el desglose por componente.
- GPU recomendadas: no disponible. Al no ser un transformer estandar y no documentarse requisitos, no se puede recomendar una GPU concreta.
- Cabe en GPU de consumo: no confirmado. Con 6,7 GB de pesos, una GPU con 8 GB o mas podria ser suficiente en teoria, pero no hay datos que lo verifiquen.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm no son compatibles segun el autor. El despliegue requiere el codigo del proyecto y `tensor_export.py`; la variante MLX existe en un repositorio separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-Vector (GGUF) | 60.587 reportados (no fiable) | no disponible | Imagen a SVG | MIT | Hugging Face, repo de 6,7 GB |
| Alternativas de vectorizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Arquitectura personalizada: no se puede ejecutar con llama.cpp, Ollama ni mlx-lm; requiere el codigo del proyecto y el script `tensor_export.py`, lo que anade friccion de integracion.
- El dato de parametros totales (60.587) no es coherente con un repositorio de 6,7 GB; conviene verificar el conteo real antes de planificar recursos.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto ni cobertura idiomatica; al ser un modelo de imagen a vector, el riesgo principal es la fidelidad geometrica del SVG generado, que no esta evaluada publicamente.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- La licencia MIT permite uso comercial, pero el autor no documenta restricciones adicionales ni condiciones de atribucion mas alla de las de la propia licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni casos de uso reportados.
- La fecha de creacion del repositorio es 2026-12-06, posterior a la mayoria de los datos de referencia; conviene comprobar si el proyecto sigue activo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/unlimited-vector
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
