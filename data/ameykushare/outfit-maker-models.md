# Ameykushare/outfit-maker-models

## Resumen

Outfit Maker browser models es un conjunto de artefactos ONNX publicados por el usuario Ameykushare para alimentar la version en navegador del proyecto AI-Outfit-Maker. No se trata de un modelo de lenguaje generativo, sino de un paquete cerrado de cuatro componentes de vision y recuperacion multimodal orientados a moda: un codificador de imagen FashionCLIP cuantizado en int8, un modelo U2-Net-p para eliminacion de fondo, un fichero de embeddings de texto precalculados y un modelo de compatibilidad de conjuntos entrenado sobre Polyvore Outfits en float16.

La relevancia del repositorio radica en su despliegue: todos los pesos estan en formato ONNX y disenados para ejecutarse con onnxruntime-web, es decir, inferencia local en el navegador del cliente sin backend. El repositorio ocupa 0,1 GB, se publica bajo licencia MIT y no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto personal incipiente. No se dispone de informacion sobre parametros totales, ventana de contexto ni idiomas del sistema, ya que el conjunto integra modelos de vision y embeddings cuyos datos de entrenamiento proceden de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen CLIP (FashionCLIP) + red U2-Net-p para segmentacion de fondo + modelo de compatibilidad de conjuntos sobre Polyvore Outfits |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision; el componente de texto usa embeddings precalculados en `clip_text.json`) |
| Tipos de cuantizacion | int8 en los pesos MatMul de FashionCLIP; float16 en el modelo de compatibilidad |
| Idiomas soportados | No disponibles (no hay informacion sobre el idioma de las etiquetas de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`fashionclip_vision.onnx`, `u2netp.onnx`), JSON + binario para embeddings y compatibilidad (`clip_text.json`, `compat.json`, `compat.bin`) |

## Arquitectura y entrenamiento

El paquete combina cuatro piezas distintas. `fashionclip_vision.onnx` contiene el codificador de imagen de FashionCLIP (patrickjohncyh/fashion-clip), una variante de CLIP ajustada al dominio de la moda, con los pesos de las operaciones MatMul cuantizados a int8 para reducir el tamano y acelerar la ejecucion en WebAssembly y WebGPU. `u2netp.onnx` es la variante pequena de U2-Net procedente de rembg, empleada para segmentar el sujeto y eliminar el fondo de las prendas antes de calcular embeddings.

Los otros dos componentes son artefactos derivados. `clip_text.json` almacena embeddings de texto de FashionCLIP precalculados para etiquetas, ocasiones y estilos de compra, lo que evita cargar el codificador de texto completo en el navegador. Por ultimo, `compat.json` y `compat.bin` contienen un modelo de compatibilidad de conjuntos sensible al tipo de prenda (type-aware) entrenado sobre el conjunto Polyvore Outfits en precision float16. No se han publicado datos sobre numero de tokens, composicion del dataset, proceso de cuantizacion posterior ni metodos de alineacion (RLHF/DPO no aplican).

## Capacidades

- Codificacion de imagenes de prendas en el espacio latente de FashionCLIP para busqueda y recuperacion por similitud.
- Eliminacion de fondo mediante U2-Net-p antes de la vectorizacion de la imagen.
- Similitud texto-imagen frente a etiquetas, ocasiones y estilos de compra mediante embeddings de texto precalculados.
- Prediccion de compatibilidad entre prendas de un conjunto con un modelo sensible al tipo de prenda.
- Inferencia local en navegador mediante onnxruntime-web (WebAssembly/WebGPU), sin necesidad de servidor.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes.
- No hay informacion sobre capacidades multilingues ni de procesamiento de audio.

## Casos de uso

- Recomendacion de conjuntos en una aplicacion web: dado un catalogo de prendas, el modelo de compatibilidad puntua combinaciones y el codificador FashionCLIP ordena resultados por similitud con una consulta textual.
- Busqueda visual por prenda en un comercio electronico: el usuario sube una foto, U2-Net-p elimina el fondo y FashionCLIP devuelve las prendas mas cercanas del catalogo sin enviar la imagen a un servidor.
- Asistente de vestuario en el navegador: los embeddings de `clip_text.json` permiten consultas por ocasion o estilo sin cargar el codificador de texto completo, reduciendo el peso de descarga.
- Clasificacion automatica de fondos para fotografias de producto: la segmentacion con U2-Net-p genera recortes limpios antes de alimentar el codificador.
- Filtrado y curacion de catalogos: la similitud entre embeddings permite detectar duplicados o prendas mal etiquetadas dentro de un catalogo de moda.
- Demos reproducibles sin backend: todo el paquete cabe en 0,1 GB y se ejecuta en el cliente, lo que simplifica el alojamiento estatico de una demo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el despliegue previsto es en navegador con onnxruntime-web, sin GPU dedicada obligatoria.
- GPU recomendadas: no disponibles; la ejecucion en WebGPU puede aprovechar la grafica integrada o dedicada del cliente.
- Cabe en consumer GPU: si, al tratarse de un paquete ONNX de 0,1 GB en total con cuantizacion int8 y float16; no hay medidas especificas publicadas.
- Opciones de despliegue: onnxruntime-web (objetivo principal), onnxruntime en servidor o local y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outfit Maker browser models | Paquete ONNX de vision y compatibilidad de moda | No disponible | No aplica | MIT | Hugging Face, 0 descargas |
| FashionCLIP (patrickjohncyh/fashion-clip) | Codificador CLIP de moda | No disponible en la informacion | No aplica | No disponible en la informacion | Hugging Face |
| rembg U2-Net-p | Segmentacion de fondo | No disponible en la informacion | No aplica | No disponible en la informacion | Repositorio rembg |
| Modelo de compatibilidad Polyvore (outfit compatibility) | Ranking de conjuntos | No disponible en la informacion | No aplica | No disponible en la informacion | Linea de investigacion sobre Polyvore Outfits |

## Limitaciones y advertencias

- El repositorio no publica parametros, dataset de entrenamiento propio ni evaluacion; rendimiento real desconocido.
- Puede existir sesgo en FashionCLIP y Polyvore Outfits hacia estilos, generos y culturas sobrerrepresentadas en sus datos originales.
- La cuantizacion int8 de FashionCLIP y la precision float16 del modelo de compatibilidad pueden degradar la calidad de los embeddings y las puntuaciones respecto a los modelos originales.
- No hay informacion sobre idiomas soportados por los embeddings de texto precalculados en `clip_text.json`.
- Licencia MIT del repositorio contenedor, pero las licencias de los modelos origen (FashionCLIP, rembg/U2-Net, Polyvore) no se documentan en la model card; conviene verificarlas antes de uso comercial.
- Uso en produccion limitado: 0 descargas, 0 likes y repositorio de un solo autor, sin garantias de mantenimiento.
- La inferencia en navegador depende de la compatibilidad de WebGPU/WebAssembly del cliente, lo que puede introducir variacion de rendimiento entre dispositivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ameykushare/outfit-maker-models
- Proyecto AI-Outfit-Maker en GitHub: https://github.com/Amey1005/AI-Outfit-Maker
- Modelo origen FashionCLIP: https://huggingface.co/patrickjohncyh/fashion-clip
- Proyecto rembg (U2-Net-p): https://github.com/danielgatis/rembg
