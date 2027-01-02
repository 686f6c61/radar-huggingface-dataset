# Ishannaik/pixafind-photo-words-v1

## Resumen

PixaFind photo words v1 es un modelo de visión-lenguaje derivado por ajuste fino (*finetune*) de google/siglip2-base-patch16-224, la familia SigLIP 2 de Google, y publicado por el usuario Ishannaik en Hugging Face. Forma la parte «de palabras» del motor de búsqueda de fotos de PixaFind, una aplicación de escritorio que localiza archivos y fotografías en el ordenador del propio usuario. El modelo se distribuye en formato ONNX con un tamaño de repositorio de 0,4 GB y se integra de forma automática en la aplicación: el usuario no tiene que descargarlo ni configurarlo manualmente.

A pesar de estar alojado en Hugging Face, el modelo **no es de código abierto**: se distribuye bajo la licencia propietaria pixafind-model-license-1.0, limitada exclusivamente al uso dentro de la aplicación PixaFind. Está prohibido copiarlo, compartirlo, modificarlo o integrarlo en otro software sin autorización expresa.

No se dispone de información sobre parámetros, límites de contexto, cuantizaciones ni benchmarks en la documentación proporcionada, por lo que gran parte de la ficha se documenta como «no disponible».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la ficha (modelo base: google/siglip2-base-patch16-224, codificador de visión-lenguaje tipo transformer con patch size 16 y resolución 224) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (distribución en ONNX; cuantización no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | pixafind-model-license-1.0 (propietaria, uso limitado a la aplicación PixaFind) |
| Formato de pesos | ONNX (tamaño de repositorio: 0,4 GB) |

Metadatos adicionales del repo:

| Parametro | Valor |
|---|---|
| Modelo base | google/siglip2-base-patch16-224 |
| Relación con el base | finetune |
| Librería | onnx |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2027-01-02 |
| Última actualización | 2027-01-02 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/siglip2-base-patch16-224: un modelo de visión-lenguaje de tipo transformer con procesamiento de imágenes en parches de 16×16 píxeles a resolución 224×224, orientado a tareas de alineamiento imagen-texto. Según la model card, se trata de una versión modificada («finetune») del modelo original de Google, que se mantiene disponible de forma libre bajo su propia licencia Apache 2.0.

La model card indica que el archivo NOTICE describe los cambios realizados y las fuentes de los textos de entrenamiento, y aclara explícitamente que no se han utilizado datos de los usuarios de PixaFind para entrenar el modelo. No se proporciona información sobre número de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas específicas.

## Capacidades

- Búsqueda de fotografías por palabras dentro de la aplicación PixaFind: el modelo representa la consulta textual y corresponde con imágenes del ordenador del usuario.
- Alineamiento imagen-texto en el espacio compartido propio de la familia SigLIP 2, aprovechado para recuperación por similitud.
- Ejecución en local mediante ONNX, sin necesidad de infraestructura en la nube.
- Integración automática en la aplicación: PixaFind descarga y gestiona el archivo por sí misma.
- Generación de texto, razonamiento, código, matemáticas, tool calling, agentes o capacidades multilingües: no disponibles / no documentadas en la información proporcionada.

## Casos de uso

- Búsqueda local de fotos por consulta textual: el usuario escribe una palabra o frase y el modelo la alinea con las representaciones de las imágenes de su ordenador, permitiendo recuperar fotos relevantes sin subirlas a ningún servicio.
- Organización automática de archivos personales: integrado en PixaFind, permite etiquetar o agrupar fotos por contenido en un equipo de escritorio sin conexión a la nube.
- Cumplimiento de privacidad en gestión de archivos: al ejecutarse en local con ONNX, evita el envío de imágenes personales a servidores externos.
- Recuperación de imágenes en flujos de trabajo de archivo local: complementa el índice de la aplicación para localizar rápidamente assets por descripción textual.
- Uso de referencia para el ajuste fino de SigLIP 2 en tareas de búsqueda de dominio específico: los desarrolladores pueden estudiar la integración ONNX y el enfoque de ajuste de PixaFind (con las restricciones de licencia indicadas).
- No se documentan otros casos (por ejemplo, captioning, VQA o agentes) en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,4 GB en formato ONNX, lo que indica una huella reducida para inferencia.
- VRAM estimada: no disponible (no se especifican parámetros ni cuantización).
- GPU recomendadas: no disponibles para este modelo concreto; al ser un fine-tune de SigLIP 2 base patch 16/224 y distribuirse en ONNX, es previsible que pueda ejecutarse en hardware modesto, aunque no hay datos que lo confirmen en la ficha.
- Ejecución en GPU de consumo: no confirmada explícitamente; el tamaño del repositorio sugiere viabilidad en equipos de escritorio de gama media-baja, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (formato del archivo); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixaFind photo words v1 | Fine-tune de SigLIP 2 base patch 16/224 en ONNX | no disponible | no disponible | pixafind-model-license-1.0 (propietaria, uso restringido a PixaFind) | Hugging Face y descarga automática por PixaFind |
| google/siglip2-base-patch16-224 | Modelo base de visión-lenguaje | no disponible | no disponible | Apache 2.0 | Pública en Hugging Face |
| Otros modelos de búsqueda imagen-texto similares | no disponible | no disponible | no disponible | no disponible | no disponible |

La conclusión principal es que el modelo base google/siglip2-base-patch16-224 ofrece una licencia Apache 2.0 mucho más permisiva y es reutilizable libremente; el modelo de PixaFind solo se justifica si se necesita exactamente la variante ajustada y se opera dentro de la aplicación PixaFind.

## Limitaciones y advertencias

- Licencia propietaria pixafind-model-license-1.0: uso permitido únicamente dentro de la aplicación PixaFind. Se prohíbe copiar, compartir, modificar o usar en otro software; para otros usos hay que escribir a hello@pixafind.com.
- Aunque se aloja en Hugging Face, la model card afirma explícitamente que «este modelo no es de código abierto».
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; al ser un modelo de alineamiento imagen-texto el riesgo se manifiesta en recuperaciones erróneas o irrelevantes.
- Idiomas soportados: no disponibles, por lo que no se garantiza el comportamiento multilingüe.
- Limitaciones de contexto y de resolución: no documentadas (el base usa parches de 16 y resolución 224).
- Caveat para producción: cualquier despliegue fuera de PixaFind requeriría autorización expresa del titular; además, no hay benchmarks ni métricas públicas que permitan evaluar calidad en producción.

## Enlaces

- [Modelo en Hugging Face: Ishannaik/pixafind-photo-words-v1](https://huggingface.co/Ishannaik/pixafind-photo-words-v1)
- [Modelo base: google/siglip2-base-patch16-224](https://huggingface.co/google/siglip2-base-patch16-224)
- [Aplicación PixaFind](https://pixafind.com)
- [Contacto para licencias y otros usos](mailto:hello@pixafind.com)
