# julienkay/sentis-MobileSAM

## Resumen

MobileSAM es una variante ligera del modelo Segment Anything (SAM) de Meta, desarrollada por Chaoning Zhang et al. como una alternativa de segmentacion de imagenes con un encoder mucho mas pequeno que el SAM original. Esta publicacion concreta, `julienkay/sentis-MobileSAM`, es una exportacion no oficial a formato ONNX del modelo original, pensada para ejecutarse dentro del motor de inferencia de Unity (Unity Inference Engine, anteriormente conocido como Sentis). El objetivo es permitir segmentacion de imagenes interactiva basada en prompts (puntos, cajas o mascaras) directamente en aplicaciones Unity, sin depender de servicios externos ni de GPUs de servidor.

El modelo se distribuye como dos grafos ONNX separados: un encoder de imagen (0,026 GiB) y un decoder que incluye el codificador de prompts y el decodificador de mascaras (0,015 GiB). Ambos operan en float32 y usan unicamente operadores estandar de ONNX, lo que facilita su despliegue en runtimes de inferencia multiplataforma. La licencia es Apache 2.0, heredada del proyecto MobileSAM original.

La relevancia de esta ficha es practica: se trata de un artefacto de despliegue (exportacion) mas que de un modelo entrenado de nuevo, y su interes radica en la portabilidad a Unity y en la separacion encoder/decoder que permite cachear embeddings de imagen y reutilizarlos para multiples prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileSAM: encoder de imagen tipo ViT ligero (TinyViT) + prompt encoder y mask decoder tipo SAM |
| Parametros totales | no disponible (no se especifica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de forma [alto, ancho, 3]) |
| Tipos de cuantizacion | no disponible; los pesos publicados son float32 |
| Idiomas soportados | no aplica (modelo de segmentacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos ficheros: encoder y decoder) |

## Arquitectura y entrenamiento

MobileSAM sigue el diseno de Segment Anything: un encoder de imagen que produce embeddings, y un decoder que recibe estos embeddings junto con prompts (coordenadas de puntos, etiquetas, mascara de entrada y tamano original de la imagen) para generar mascaras. En esta exportacion, el encoder recibe `input_image` con forma [alto, ancho, 3], normaliza los pixeles y reordena los canales, produciendo `image_embeddings` de forma [1, 256, 64, 64]. El decoder recibe `image_embeddings`, `point_coords`, `point_labels`, `mask_input`, `has_mask_input` y `orig_im_size`, y devuelve `masks`, `iou_predictions` y `low_res_masks`.

El entrenamiento no se detalla en la model card: se trata de una exportacion de los pesos originales de MobileSAM (float32), no de un reentrenamiento. El encoder se exporto con PyTorch 2.4.0 y opset 17 de ONNX; el decoder con PyTorch 2.0.1 y opset 16, siguiendo las entradas y salidas del script `export_onnx_model.py` del repositorio oficial de MobileSAM. No se documentan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO, ya que el modelo es de vision y la ficha solo cubre la exportacion.

## Capacidades

- Segmentacion de imagenes a partir de prompts: puntos positivos o negativos, con soporte de mascara de entrada (`mask_input`, `has_mask_input`).
- Generacion de mascaras con prediccion de calidad (IoU) por mascara.
- Separacion encoder/decoder: permite calcular los embeddings de imagen una vez y reutilizarlos para multiples prompts sobre la misma imagen.
- Ejecucion en Unity mediante Unity Inference Engine y el paquete `tools.doji.mobilesam`.
- Inferencia en formato ONNX con operadores estandar, lo que habilita su uso en otros runtimes compatibles con ONNX.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para segmentacion.

## Casos de uso

- Edicion de imagenes en aplicaciones Unity: el usuario hace clic sobre un objeto y el modelo devuelve la mascara del objeto segmentado, usando el punto como prompt positivo y reutilizando los embeddings de imagen cacheados.
- Herramientas de recorte automatico en tiempo de ejecucion: integracion del encoder y el decoder en un pipeline de captura de pantalla para aislar regiones seleccionadas por el usuario.
- Segmentacion interactiva en juegos o simulaciones: seleccion de personajes u objetos para aplicar efectos, fisicas o materiales sin necesidad de mascaras precalculadas.
- Anotacion asistida de datasets: uso del modelo para pregenerar mascaras que un anotador humano corrige, acelerando el etiquetado semantico o de instancias.
- Realidad aumentada: separacion de primer plano y fondo en tiempo real sobre el feed de camara para composicion de escenas.
- Preprocesado en pipelines de vision por computador: generacion de mascaras para tareas posteriores como matting, inpainting o clasificacion por region.
- Prototipado rapido en escritorio y dispositivos: al ser ONNX con operadores estandar, puede ejecutarse en CPU o GPU segun el backend de Unity Inference Engine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos suman aproximadamente 0,041 GiB en float32 (0,026 GiB encoder + 0,015 GiB decoder), mas memoria para activaciones y tensores intermedios.
- GPU recomendadas: no especificadas. Al ser un modelo ligero y exportado a ONNX, puede ejecutarse en GPU de escritorio y en GPU integradas compatibles con el backend de Unity Inference Engine.
- Cabe en GPU de consumo: si, por el tamano reducido de los pesos; el limite practico depende de las activaciones y del backend.
- Opciones de despliegue: Unity Inference Engine (via `tools.doji.mobilesam`), y en general cualquier runtime compatible con ONNX (ONNX Runtime, etc.), aunque la model card solo documenta Unity.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sentis-MobileSAM (esta ficha) | no disponible | imagen [alto, ancho, 3] | Segmentacion con prompts | Apache 2.0 | ONNX (encoder + decoder) |
| MobileSAM (original) | no disponible | imagen | Segmentacion con prompts | Apache 2.0 | PyTorch |
| Segment Anything (SAM) | no disponible | imagen | Segmentacion con prompts | Apache 2.0 | PyTorch |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una exportacion no oficial: el autor no es el creador de MobileSAM y no garantiza paridad exacta con el modelo original.
- Solo se publican pesos float32; no hay versiones cuantizadas documentadas, lo que puede limitar el rendimiento en dispositivos muy restringidos.
- La model card no documenta sesgos, tasas de error ni evaluaciones de calidad de las mascaras.
- Riesgo de mascaras imprecisas en objetos ambiguos, de bajo contraste o con prompts mal situados; la prediccion de IoU ayuda a filtrar pero no garantiza correccion.
- No es un modelo de lenguaje: no soporta texto, codigo, agentes ni multilinguismo.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribucion correspondiente al proyecto MobileSAM original.
- El uso esta ligado al ecosistema Unity en la documentacion disponible; fuera de el, la integracion corre por cuenta del desarrollador.

## Enlaces

- Hugging Face: https://huggingface.co/julienkay/sentis-MobileSAM
- Repositorio MobileSAM original: https://github.com/ChaoningZhang/MobileSAM
- Licencia MobileSAM: https://github.com/ChaoningZhang/MobileSAM/blob/master/LICENSE
- Paquete de integracion Unity: https://github.com/julienkay/tools.doji.mobilesam
- Documentacion de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
- Script de exportacion ONNX de MobileSAM: https://github.com/ChaoningZhang/MobileSAM/blob/master/scripts/export_onnx_model.py
