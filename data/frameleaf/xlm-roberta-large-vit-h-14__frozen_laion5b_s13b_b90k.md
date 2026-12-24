# frameleaf/XLM-Roberta-Large-ViT-H-14__frozen_laion5b_s13b_b90k

## Resumen
`frameleaf/XLM-Roberta-Large-ViT-H-14__frozen_laion5b_s13b_b90k` es un paquete de pesos en formato ONNX derivado del modelo CLIP con codificador de texto XLM-RoBERTa Large y codificador de imagen ViT-H/14, entrenado sobre LAION-5B, publicado por el usuario frameleaf como parte de su aplicacion Frameleaf. No se trata de un modelo nuevo, sino de una exportacion a ONNX de una variante de CLIP multilingue producida por la comunidad LAION/OpenCLIP (con la exportacion atribuida al proyecto Immich). Resuelve el problema de busqueda y recuperacion de imagenes a partir de descripciones textuales, habilitando espacio conjunto imagen-texto en mas de 100 idiomas. Es relevante porque ofrece un artefacto autocontenido de 14,7 GB listo para inferencia ONNX en entornos de autoalojamiento. La model card no aporta especificaciones detalladas; los datos de arquitectura y rendimiento se infieren de la familia de modelos de la que procede salvo donde se indica "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder: texto XLM-RoBERTa Large + vision ViT-H/14, exportado a ONNX |
| Parametros totales | no disponible (repo de 14,7 GB en ONNX, pesos en precision mixta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la card (XLM-RoBERTa Large estandar usa hasta 512 tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX publicados sin cuantizacion especificada) |
| Idiomas soportados | no disponibles en la card; por herencia de XLM-RoBERTa, multilingue (mas de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura CLIP de dos torres: un torre de texto basada en XLM-RoBERTa Large y un torre de vision ViT-H/14, cuyos embeddings se proyectan a un espacio comun mediante similitud coseno. El nombre indica entrenamiento con textos de LAION-5B (`laion5b_s13b_b90k`), aunque la model card no detalla hiperparametros, numero de tokens ni datos de proceso. No se menciona RLHF, DPO ni ajuste posterior; se trata de un modelo de recuperacion/alembeding no generativo. La innovacion practica del repositorio es la exportacion a ONNX (atribuida a Immich) para ejecutar el modelo en infraestructura sin PyTorch, con los dos encoders empaquetados en `frozen` (congelados) para inferencia.

## Capacidades
- Obtencion de embeddings de imagen y de texto en un espacio compartido para recuperacion cross-modal.
- Busqueda de imagenes por texto (text-to-image retrieval) y busqueda de texto por imagen (image-to-text retrieval).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Matching de imagenes similares por similitud de embeddings visuales.
- Soporte multilingue heredado del torre XLM-RoBERTa (descripcion textual en varios idiomas) aunque no verificado en la card.
- Inferencia en formato ONNX sin dependencia de PyTorch.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa ni audio.

## Casos de uso
- Busqueda de fotos en bibliotecas personales: usar los embeddings del torre de texto para consultar por descripcion y recuperar imagenes del indice, como hace Immich.
- Busqueda empresarial en archivos de imagen: indexar miles de activos visuales y consultar en lenguaje natural para localizar campanas o productos.
- Clasificacion zero-shot de imagenes: definir etiquetas textuales y asignar categorias sin reentrenar el modelo.
- Moderacion de contenidos visuales: comparar embeddings de imagenes sospechosas contra descripciones de referencia para filtrado preliminar.
- Deduplicacion y deteccion de imagenes casi duplicadas: usar similitud coseno entre embeddings visuales para agrupar activos repetidos.
- Recomendacion visual por similitud: calcular vecinos mas cercanos en el espacio de embeddings para sugerir imagenes relacionadas.
- Generacion de etiquetas multilingues: emparejar imagenes con descripciones en distintos idiomas gracias al torre XLM-RoBERTa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamano del repositorio: 14,7 GB en ONNX; la VRAM necesaria para cargar ambos encoders en memoria es del mismo orden (estimacion superior a 15 GB si se cargan a precision completa; no confirmada).
- GPU recomendadas para inferencia comoda: A100 40 GB, H100, L40S o RTX A6000; en consumer GPU, RTX 4090 24 GB es la opcion mas segura.
- No se recomienda en GPUs de menos de 16 GB sin cuantizacion previa (no se publican pesos cuantizados).
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), Triton Inference Server; no se menciona soporte en vLLM, llama.cpp u Ollama porque no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| frameleaf/XLM-Roberta-Large-ViT-H-14__frozen_laion5b_s13b_b90k | no disponible (repo 14,7 GB ONNX) | no disponible (512 tokens texto) | no disponible | MIT |
| CLIP XLM-RoBERTa Large ViT-H/14 (LAION, OpenCLIP) | ~1.110 M (XLM-R Large + ViT-H/14) | 512 | benchmarks no disponibles en esta informacion | MIT |
| OpenAI CLIP ViT-L/14 (original) | ~428 M | 77 | benchmarks publicados por OpenAI (fuera de esta informacion) | MIT |
| SigLIP ViT-SO400M | ~400 M | 64 (texto) | no disponible | Apache 2.0 |

## Limitaciones y advertencias
- La model card es minima: faltan especificaciones de arquitectura, idiomas, cuantizacion y uso previsto.
- Rendimiento de recuperacion no verificado; no hay benchmarks que confirmen la calidad de los embeddings exportados.
- Riesgo de sesgo derivado de LAION-5B, dataset conocido por sesgos demograficos y culturales, amplificado por el texto multilingue.
- No es un modelo generativo: no puede responder, resumir ni razonar; solo produce embeddings.
- Licencia MIT confirmada para el artefacto, pero conviene verificar atribuciones de XLM-RoBERTa y del modelo base LAION antes de redistribuir en productos comerciales.
- El repo de 14,7 GB puede ser costoso de desplegar en entornos con cuota de disco o red limitada.
- No hay informacion sobre versiones, cambios ni mantenimiento futuro del repositorio.

## Enlaces
- [Hugging Face: frameleaf/XLM-Roberta-Large-ViT-H-14__frozen_laion5b_s13b_b90k](https://huggingface.co/frameleaf/XLM-Roberta-Large-ViT-H-14__frozen_laion5b_s13b_b90k)
- [Frameleaf](https://frameleaf.app)
- Proyecto Immich (exportacion a ONNX, mencionado en la card; sin URL explicita en la informacion disponible)
