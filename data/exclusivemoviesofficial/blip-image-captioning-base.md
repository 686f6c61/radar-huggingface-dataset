# ExclusiveMoviesOfficial/blip-image-captioning-base

## Resumen

BLIP (Bootstrapping Language-Image Pre-training) en su variante base para generacion de leyendas de imagen es un modelo vision-lenguaje de Salesforce Research disenado para describir imagenes en lenguaje natural. Esta ficha concreta corresponde a una republicacion de los pesos originales realizada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) el 6 de diciembre de 2026, sin entrenamiento, ajuste ni evaluacion adicional por parte de ese publicador: los archivos de pesos son byte a byte identicos a los de `Salesforce/blip-image-captioning-base` en la revision `82a37760796d32b1411fe092ab5d4e227313294b`.

El modelo combina un backbone visual ViT base con un codificador de texto y un decodificador que genera leyendas de forma condicional (a partir de un prefijo textual) o incondicional. Su relevancia practica radica en que es un modelo pequeno (unos 3 GB de repositorio en precision completa), ejecutable incluso en CPU, y ampliamente soportado por la libreria `transformers`, lo que lo convierte en una opcion habitual como linea base de image-to-text, generacion de metadatos y prototipado rapido.

Nota importante sobre la licencia: la model card original de Salesforce declara `bsd-3-clause`, mientras que el campo `license` de esta republicacion indica `proprietary-exclusive-movies-ltd`. Esta discrepancia debe resolverse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Transformer (ViT base como backbone visual + codificador/decodificador de texto BLIP) |
| Parametros totales | no disponible (repositorio de 3,0 GB en precision completa; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta ejecucion en float32 y float16) |
| Idiomas soportados | ingles (`en` segun la model card original) |
| Licencia | Discrepancia: la model card fuente declara `bsd-3-clause`; el campo `license` de esta republicacion indica `proprietary-exclusive-movies-ltd` |
| Formato de pesos | PyTorch (`pytorch`), con `tf` tambien listado en los tags del repositorio |

## Arquitectura y entrenamiento

BLIP es un marco de preentrenamiento vision-lenguaje que unifica tareas de comprension y de generacion. El backbone visual es un ViT base; sobre el se construye un transformer de texto que actua como codificador en tareas de comprension y como decodificador autoregresivo en tareas de generacion, con una arquitectura compartida mediante modulos especificos. La innovacion central descrita en el paper es el bootstrapping de leyendas: un captioner genera leyendas sinteticas para pares imagen-texto ruidosos obtenidos de la web y un filtro descarta las de baja calidad, de modo que el modelo aprovecha datos web ruidosos de forma mas supervisada.

Segun el resumen del paper (arXiv:2201.12086), el metodo logra mejoras de +2,7 % en recall@1 medio en recuperacion imagen-texto, +2,8 % en CIDEr en generacion de leyendas y +1,6 % en VQA score, y generaliza de forma zero-shot a tareas de video-lenguaje. La variante concreta de este repositorio esta preentrenada para generacion de leyendas sobre el conjunto COCO. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion exacta del dataset ni sobre el uso de RLHF o DPO en la informacion proporcionada. La republicacion de ExclusiveMoviesOfficial no ha modificado ni reevaluado el modelo.

## Capacidades

- Generacion de leyendas de imagen en modo incondicional (imagen -> texto).
- Generacion condicional: permite prefijar texto (por ejemplo, "a photography of") para guiar el estilo o el contenido de la leyenda.
- Comprension imagen-texto base, heredada del preentrenamiento BLIP (recuperacion y tareas de alineacion multimodal).
- Ejecuion en CPU y GPU, en precision completa (float32) y semiprecision (float16).
- Soporte en la libreria `transformers` mediante `BlipProcessor` y `BlipForConditionalGeneration`.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni multi-turno conversacional.
- Capacidad multilingue: limitada al ingles segun la model card fuente.

## Casos de uso

- Generacion automatica de texto alternativo (alt text) para accesibilidad: el modelo produce una leyenda corta en ingles a partir de una imagen, integrable en un pipeline de publicacion web para cumplir requisitos de accesibilidad.
- Catalogado de bibliotecas multimedia: generacion de descripciones iniciales para indexar fotos y videos, revisables posteriormente de forma manual.
- Prototipado rapido de funciones de vision-lenguaje: al ser un modelo base pequeno y de ejecucion en CPU, permite validar pipelines de image-to-text antes de invertir en modelos mayores.
- Moderacion y triaje de imagenes a granel: obtencion de leyendas que sirven como primera capa de filtrado o clasificacion para revision humana.
- Etiquetado asistido de datasets: generar leyendas candidatas sobre imagenes nuevas para acelerar el etiquetado en proyectos de investigacion.
- Integracion en aplicaciones moviles o edge con recursos limitados: al poder ejecutarse en CPU y en float16 en GPU, es viable en entornos sin aceleradores dedicados.
- Generacion de prompts condicionales: usar el prefijo textual para obtener descripciones con un estilo o formato concreto dentro de pipelines creativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta republicacion. La model card fuente cita las cifras agregadas del paper (+2,7 % recall@1 medio, +2,8 % CIDEr en captioning, +1,6 % VQA score respecto a las lineas base del estudio), pero no se incluyen tablas de resultados por benchmark en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con cifra oficial; el repositorio ocupa 3,0 GB, por lo que el modelo en float32 requiere aproximadamente ese orden de memoria y en float16 aproximadamente la mitad.
- GPU recomendadas: no se especifican en la informacion disponible; cualquier GPU con suficiente VRAM para el peso en float16 puede ejecutarlo.
- Cabe en GPU de consumo: si, segun el tamano del repositorio (3,0 GB), aunque la cifra exacta de VRAM no esta confirmada.
- Ejecucion en CPU: documentada oficialmente en la model card con `BlipForConditionalGeneration.from_pretrained(...)`.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (republicacion de BLIP base) | no disponible (repo 3,0 GB) | no disponible | Discrepancia: `bsd-3-clause` frente a `proprietary-exclusive-movies-ltd` | Hugging Face, 191 descargas |
| `Salesforce/blip-image-captioning-base` | no disponible (repo 3,0 GB) | no disponible | `bsd-3-clause` segun model card | Hugging Face, repositorio fuente |
| Other BLIP variantes (large, VQA) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |
| Otros modelos image-to-text | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

La unica diferencia relevante entre esta republicacion y el modelo fuente es la licencia declarada y el mantenimiento del repositorio; los pesos son identicos byte a byte.

## Limitaciones y advertencias

- Discrepancia de licencia critica: la model card fuente indica `bsd-3-clause` (permisiva) mientras que el campo `license` de esta republicacion indica `proprietary-exclusive-movies-ltd`. Antes de cualquier uso comercial debe aclararse con el publicador cual prevalece.
- El publicador (ExclusiveMoviesOfficial / EXCLUSIVE MOVIES LTD) no ha realizado entrenamiento, ajuste ni evaluacion; no hay garantias adicionales sobre el comportamiento del modelo.
- Idioma: la model card fuente limita el modelo al ingles. Las leyendas generadas en otros idiomas no estan soportadas de forma fiable.
- Riesgo de alucinacion: como modelo generativo de leyendas, puede describir objetos o escenas no presentes en la imagen, especialmente en imagenes ambiguas o de baja calidad.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al entrenarse con datos web y COCO, es previsible la presencia de sesgos de genero, etnia y contexto.
- Longitud de contexto no disponible: no se recomienda su uso en tareas de dialogo o descripciones extensas.
- Limitaciones de cuantizacion: no se documentan formatos GGUF u otros; el despliegue en `llama.cpp` o similares no esta verificado.
- Uso en produccion: el modelo es una linea base; para tareas criticas conviene evaluar su calidad en el dominio concreto antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/blip-image-captioning-base
- Modelo fuente: https://huggingface.co/Salesforce/blip-image-captioning-base
- Paper BLIP (arXiv:2201.12086): https://arxiv.org/abs/2201.12086
- Repositorio oficial de codigo BLIP: https://github.com/salesforce/BLIP
- Documento de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/blip-image-captioning-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
