# loginex/lanterna-studio-models

## Resumen

Lanterna Studio Models es un repositorio de modelos ONNX empaquetados por el desarrollador loginex para su uso dentro de la aplicacion Lanterna Studio. No se trata de un modelo unico, sino de un conjunto de cuatro artefactos de vision por computador orientados a video: interpolacion de fotogramas (RIFE 4.26), superresolucion (SPAN x2) y segmentacion de video (SAM 2.1 Hiera Tiny, dividido en encoder y decoder). El repositorio pesa 0,2 GB en total y se descarga bajo demanda desde la aplicacion la primera vez que una funcionalidad lo requiere.

El valor del repositorio es de integracion y distribucion: todos los modelos han sido exportados a ONNX para su ejecucion portable, con verificacion de integridad mediante SHA-256 y con las licencias originales preservadas. No hay reentrenamiento ni ajuste fino; los pesos son los originales de Practical-RIFE, SPAN y SAM 2.1.

Es relevante para desarrolladores que necesiten un paquete autocontenido de procesamiento de video en ONNX con licencias permisivas (MIT y Apache-2.0) y sin dependencias de frameworks de entrenamiento. No es un modelo de lenguaje ni un modelo generativo de texto: no hay parametros de LLM, contexto ni capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos ONNX de vision: RIFE (interpolacion de fotogramas), SPAN (superresolucion), SAM 2.1 Hiera Tiny (segmentacion, encoder + decoder) |
| Parametros totales | no disponible (solo se indica el tamano de cada fichero ONNX: 22,8 MB, 1,7 MB, 109,5 MB y 16,4 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los ficheros se distribuyen en ONNX sin cuantizacion declarada |
| Idiomas soportados | no disponible (modelos de vision, sin procesamiento de lenguaje) |
| Licencia | Mixta permisiva: RIFE 4.26 MIT; SPAN x2 Apache-2.0; SAM 2.1 tiny Apache-2.0; cambios de exportacion bajo Apache-2.0 §4(b) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias de modelos independientes, cada una con su propia arquitectura:

- **RIFE 4.26** (`rife-4.26.onnx`, 22,8 MB, MIT): red de interpolacion de fotogramas de Practical-RIFE, exportada a ONNX sin el pase de ensemble. Se usa para generar fotogramas intermedios y aumentar la tasa de fotogramas de video.
- **SPAN x2** (`span-x2.onnx`, 1,7 MB, Apache-2.0): red de superresolucion x2 del proyecto SPAN (pretrain oficial 2x). Las convoluciones reparametrizadas de SPAN se fusionaron en convoluciones simples durante la exportacion.
- **SAM 2.1 Hiera Tiny** (`sam2.1-tiny-encoder.onnx`, 109,5 MB, y `sam2.1-tiny-decoder.onnx`, 16,4 MB, Apache-2.0): modelo de segmentacion de video de Meta, dividido en encoder de imagen y decoder de mascaras para su ejecucion en ONNX.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, porque los modelos no se han entrenado en este repositorio: son exportaciones de pesos ya entrenados por sus autores originales. Los unicos cambios declarados son la exportacion a ONNX, la fusion de convoluciones en SPAN y la separacion encoder/decoder en SAM 2.1.

## Capacidades

- Interpolacion de fotogramas de video (RIFE 4.26), sin pase de ensemble.
- Superresolucion de imagen x2 (SPAN x2).
- Segmentacion de imagen y video mediante SAM 2.1 Hiera Tiny, con encoder y decoder separados.
- Ejecucion portable en ONNX Runtime y otros runtimes compatibles con ONNX.
- Verificacion de integridad de cada fichero mediante SHA-256 publicado en la model card.
- Descarga bajo demanda desde la aplicacion Lanterna Studio.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- **Interpolacion de video para contenido a 60 fps o superior**: RIFE 4.26 genera fotogramas intermedios a partir de video de menor tasa, util en edicion y postproduccion dentro de Lanterna Studio.
- **Mejora de resolucion de material de baja calidad**: SPAN x2 duplica la resolucion de imagenes o fotogramas, adecuado para previsualizaciones o material de archivo.
- **Segmentacion de objetos en video**: SAM 2.1 tiny permite generar mascaras de objetos y seguirlos entre fotogramas, util para rotoscopia o efectos.
- **Procesamiento local en escritorio**: al ser ONNX y pesar en conjunto unos 150 MB, el paquete se integra en aplicaciones de escritorio sin GPU de gran memoria.
- **Pipelines de postproduccion automatizada**: la separacion encoder/decoder de SAM 2.1 permite reutilizar el encoder entre fotogramas y reducir coste computacional.
- **Distribucion verificable de modelos**: el listado de SHA-256 permite a la aplicacion comprobar que los modelos descargados no han sido manipulados.
- **Integracion en herramientas de terceros con licencias permisivas**: al ser MIT y Apache-2.0, los modelos pueden incorporarse en productos comerciales respetando las atribuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de ficheros, RIFE (22,8 MB), SPAN (1,7 MB) y SAM 2.1 tiny (125,9 MB entre encoder y decoder) son ejecutables en GPU consumer de gama media y en CPU.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con soporte ONNX Runtime (incluidas RTX 3060 o superiores) deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM para SAM 2.1 tiny; RIFE y SPAN son mucho mas ligeros.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion directa en la aplicacion Lanterna Studio; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lanterna Studio Models (RIFE 4.26 + SPAN x2 + SAM 2.1 tiny) | Paquete ONNX de vision para video | 0,2 GB en total | MIT y Apache-2.0 (mixta) | Hugging Face (loginex/lanterna-studio-models) |
| Practical-RIFE 4.26 original | Interpolacion de fotogramas | 22,8 MB aprox. | MIT | GitHub hzwer/Practical-RIFE |
| SPAN original | Superresolucion | 1,7 MB aprox. | Apache-2.0 | GitHub hongyuanyu/SPAN |
| SAM 2.1 Hiera Tiny original | Segmentacion de video | 125,9 MB aprox. | Apache-2.0 | GitHub facebookresearch/sam2 |

La comparativa se limita a los proyectos de origen, ya que el repositorio no incluye modelos propios ni reentrenados. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No se han publicado benchmarks ni metricas de calidad en la informacion disponible.
- RIFE se exporta sin el pase de ensemble, lo que puede reducir ligeramente la calidad frente a la version original con ensemble.
- SPAN solo ofrece factor x2 en este paquete; no hay variantes x4 u otras.
- SAM 2.1 corresponde a la variante Hiera Tiny, la mas pequena de la familia, con menor precision que las variantes mayores.
- Las licencias son permisivas (MIT y Apache-2.0), pero cada modelo conserva la licencia de sus autores y requiere mantener los avisos correspondientes en caso de redistribucion.
- El repositorio no incluye NOTICE de los proyectos originales; los cambios de exportacion se declaran bajo Apache-2.0 §4(b).
- El uso esta pensado para la aplicacion Lanterna Studio; no hay documentacion de API publica ni de pipeline de inferencia independiente.
- No se dispone de informacion sobre sesgos, alucinacion ni idiomas, al no ser modelos de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loginex/lanterna-studio-models
- Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- SPAN: https://github.com/hongyuanyu/SPAN
- SAM 2.1: https://github.com/facebookresearch/sam2
