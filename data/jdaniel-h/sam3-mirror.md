# JDaniel-H/sam3-mirror

## Resumen

SAM 3 es un modelo de segmentacion de imagenes y video desarrollado por Meta Platforms, Inc. Este repositorio, `JDaniel-H/sam3-mirror`, es un espejo sin modificar del checkpoint oficial `sam3.pt` redistribuido bajo la SAM License para permitir su descarga sin autenticacion. No se trata de un modelo de lenguaje, sino de un modelo de vision por computador orientado a tareas de segmentacion promptable (a partir de puntos, cajas o texto), por lo que su evaluacion debe hacerse bajo esa categoria.

El repositorio ocupa aproximadamente 3,5 GB y contiene un unico archivo de pesos en formato PyTorch (`sam3.pt`). La model card no proporciona informacion sobre arquitectura interna, numero de parametros, datos de entrenamiento ni resultados de benchmarks; toda la documentacion adicional debe consultarse en el repositorio oficial `facebook/sam3`.

Su relevancia radica en que SAM 3 es la tercera iteracion de la familia Segment Anything de Meta, una linea de modelos que ha definido el estado del arte en segmentacion promptable. La existencia de espejos como este facilita el acceso en entornos con restricciones de autenticacion, aunque la licencia y los derechos sobre los pesos siguen siendo de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de vision; detalles no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye el checkpoint PyTorch sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | SAM License (licencia propia de Meta, etiquetada como `other` en Hugging Face) |
| Formato de pesos | PyTorch (`sam3.pt`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de SAM 3, el numero de parametros ni los datos de entrenamiento. Por el nombre y la familia a la que pertenece, se trata de un modelo de segmentacion promptable de imagenes y video, pero no hay informacion verificable en la documentacion proporcionada sobre si emplea un transformer de vision, un encoder tipo ViT, un modulo de memoria para video o mecanismos de atencion especificos.

Tampoco se documentan en este repositorio detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre tecnicas de ajuste como RLHF o DPO, que por otra parte no son habituales en modelos de segmentacion. Cualquier informacion tecnica adicional debe obtenerse del repositorio oficial `facebook/sam3` o de la publicacion asociada.

## Capacidades

- Segmentacion de imagenes a partir de prompts: puntos, cajas delimitadoras o mascaras, segun la definicion habitual de la familia SAM.
- Segmentacion de video con propagacion de mascaras a lo largo de fotogramas (capacidad inferida de la familia SAM 3; no detallada en la model card).
- Segmentacion guiada por texto (prompt de lenguaje natural), si SAM 3 mantiene la capacidad introducida en versiones previas; no confirmado en la documentacion disponible.
- Generacion de mascaras de alta calidad para objetos individuales y multiples.
- No es un modelo de generacion de texto, codigo, matematicas ni razonamiento conversacional.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documentan capacidades multilingues.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar mascaras iniciales sobre imagenes para acelerar el etiquetado manual en proyectos de segmentacion, reduciendo el coste de anotacion por imagen.
- Edicion de imagen y video: integrado en herramientas de retoque, permite aislar objetos concretos a partir de un clic o una caja y aplicar operaciones de inpainting o reemplazo de fondo.
- Analisis medico y cientifico (con validacion adicional): segmentacion de estructuras en imagenes microscopicas o radiologicas, siempre que se verifique el rendimiento en el dominio concreto y se cumpla la licencia.
- Vision por computador en produccion: extraccion de mascaras de objetos para tareas de conteo, medicion de areas o seguimiento en pipelines de video.
- Automatizacion en comercio electronico: recorte de productos a partir de una caja delimitadora para generar imagenes de catalogo con fondos limpios.
- Investigacion en video: propagacion de mascaras entre fotogramas para estudiar movimiento, oclusiones o trayectorias de objetos.
- Robtica y conduccion autonoma (fase de prototipado): segmentacion de escenas para percepcion, sujeta a evaluacion de latencia y precision en el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas (mIoU, J&F, etc.) ni comparaciones con modelos previos. Deben consultarse en el repositorio oficial `facebook/sam3`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. El checkpoint pesa 3,5 GB en precision completa, por lo que se requiere al menos esa cantidad de memoria mas el overhead de activaciones; en la practica, una GPU con 8-16 GB suele ser suficiente para modelos de esta familia, pero es una estimacion no confirmada.
- GPU recomendadas: no disponibles. Para un modelo de vision de este tamano, GPU de gama alta como A100, H100 o RTX 4090 ofrecerian el mayor throughput, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o mas de VRAM, sujeto a verificacion.
- Opciones de despliegue: el checkpoint es PyTorch (`sam3.pt`), por lo que se usaria con el codigo oficial de SAM 3. No se documentan conversiones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama (estas ultimas no aplican a modelos de vision de segmentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3 (este espejo) | no disponible | no aplica | no disponible | SAM License | Hugging Face (espejo no oficial) |
| SAM 2 (Meta) | no disponible en esta ficha | no aplica | no disponible | SAM License | Hugging Face (`facebook/sam2`) |
| SAM (v1, Meta) | no disponible en esta ficha | no aplica | no disponible | SAM License | Hugging Face (`facebook/sam-vit-*`) |

La comparacion cuantitativa no es posible con la informacion disponible; los datos de rendimiento y parametros de SAM 2 y SAM 1 tampoco se han proporcionado en esta busqueda.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no lo mantiene Meta y puede quedar desactualizado o eliminado sin aviso. Para uso en produccion se recomienda descargar desde `facebook/sam3`.
- Los pesos estan sujetos a la SAM License de Meta, con posibles restricciones de uso comercial y de redistribucion; es obligatorio revisar el archivo `LICENSE` antes de cualquier uso.
- No hay informacion sobre sesgos, dominios de fallo ni calidad de segmentacion en escenarios especificos (imagenes medicas, baja luz, objetos pequenos).
- Riesgo de mascaras imprecisas en objetos ambiguos o con oclusiones severas, comportamiento habitual en modelos de segmentacion promptable; no cuantificado en la documentacion.
- La model card no documenta limitaciones de idioma ni de contexto porque el modelo no es de lenguaje.
- Al no incluir codigo de inferencia ni dependencias, el usuario debe obtener el pipeline oficial de SAM 3 por separado; el espejo solo aporta el archivo de pesos.

## Enlaces

- Repositorio del espejo: https://huggingface.co/JDaniel-H/sam3-mirror
- Descarga directa del checkpoint: https://huggingface.co/JDaniel-H/sam3-mirror/resolve/main/sam3.pt
- Repositorio oficial: https://huggingface.co/facebook/sam3
