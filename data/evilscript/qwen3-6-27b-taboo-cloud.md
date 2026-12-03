# EvilScript/Qwen3.6-27B-taboo-cloud

## Resumen

EvilScript/Qwen3.6-27B-taboo-cloud es un repositorio de pesos publicado en Hugging Face por el usuario EvilScript bajo un nombre que sugiere un derivado de la familia Qwen3 de Alibaba, con 27.000 millones de parametros segun la nomenclatura del identificador. El repositorio no incluye una model card sustantiva: el README es la plantilla automatica de Hugging Face con todos los campos marcados como "[More Information Needed]", por lo que no hay informacion verificable sobre el proceso de entrenamiento, los datos utilizados ni las capacidades reales del modelo.

El unico dato tecnico concreto disponible es que los pesos estan en formato safetensors y que el repositorio se etiqueta con `transformers` y `unsloth`, lo que apunta a un ajuste fino realizado con la libreria Unsloth sobre un checkpoint base. El tamano del repositorio (0,5 GB) es incompatible con un modelo denso de 27.000 millones de parametros en precision completa o de 16 bits, lo que sugiere pesos cuantizados, un adaptador LoRA o un repositorio incompleto.

La relevancia de esta ficha es fundamentalmente de advertencia: se trata de un modelo sin documentacion, sin licencia declarada, sin benchmarks y con cero descargas y cero likes en el momento de la consulta. Cualquier evaluacion seria requiere inspeccionar los ficheros del repositorio y el checkpoint base real antes de considerarlo para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere transformer denso de la familia Qwen3) |
| Parametros totales | 27 000 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tamano del repo, 0,5 GB, sugiere cuantizacion agresiva o adaptador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO o similares). La etiqueta `unsloth` indica que el ajuste se realizo con la libreria Unsloth, especializada en fine-tuning eficiente de modelos abiertos mediante LoRA y cuantizacion de 4 bits, pero no se especifica el checkpoint base, el dataset de ajuste ni los hiperparametros.

El tamano del repositorio (0,5 GB) es la unica pista tecnica relevante: un modelo denso de 27.000 millones de parametros en bf16 ocuparia aproximadamente 54 GB, y en 4 bits unos 13,5 GB. Un repositorio de 0,5 GB es coherente con un adaptador LoRA, con un unico shard de un checkpoint mayor o con un modelo de parametros muy inferiores a los que sugiere el nombre. Esta discrepancia debe resolverse inspeccionando la lista de ficheros antes de cualquier uso.

## Capacidades

- Generacion de texto: no confirmada por documentacion del autor; se asume por la naturaleza del checkpoint base probable.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- El sufijo "taboo" en el nombre sugiere un ajuste orientado a eliminar restricciones de contenido, pero no hay documentacion que lo confirme ni que describa el metodo.

## Casos de uso

- Evaluacion de seguridad de modelos ajustados: el modelo puede emplearse como objeto de estudio en laboratorios de alineacion para analizar como un ajuste fino sobre un base abierto altera el comportamiento de rechazo ante contenido sensible.
- Investigacion sobre fine-tuning con Unsloth: sirve como ejemplo de repositorio generado con la libreria para estudiar el flujo de publicacion de adaptadores y checkpoints fusionados.
- Pruebas de reproducibilidad de checkpoints no documentados: util para verificar si los pesos publicados coinciden con la arquitectura que sugiere el nombre.
- Analisis de procedencia y trazabilidad en el ecosistema Hugging Face: caso de estudio sobre repositorios sin licencia ni model card sustantiva.
- Experimentacion academica con modelos de 27B en entornos con VRAM limitada, si se confirma que los pesos son un adaptador LoRA aplicable sobre un base descargable por separado.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, pipelines de CI/CD ni ninguna aplicacion comercial mientras no exista licencia explicita y documentacion tecnica verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Si el repositorio contiene un adaptador LoRA, la VRAM dependera del checkpoint base; si contiene pesos cuantizados de un modelo de 27B, se estimarian en torno a 14-16 GB en 4 bits y 54 GB en bf16, pero son cifras no verificadas.
- GPU recomendadas: no disponible. Para un denso de 27B en bf16 harian falta A100 80 GB o H100; en 4 bits cabria en una RTX 4090 de 24 GB, pero sin confirmacion del contenido real del repo.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: transformers (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-cloud | 27B (inferido del nombre) | no disponible | no disponible | plantilla vacia | 0 descargas, 0 likes |
| Qwen3 (familia oficial de Alibaba) | variable (incluye tamanos densos y MoE) | no disponible en esta ficha | Apache 2.0 en la mayoria de variantes | model card completa y benchmarks | amplia |
| Modelos abiertos de ~27-32B con fine-tuning comunitario | 27-32B | variable | variable segun autor | variable | variable |

La comparacion con la familia Qwen3 oficial es la mas relevante: el modelo aqui descrito se presenta como un derivado, pero carece de la documentacion, la licencia y los benchmarks que acompanan a los checkpoints oficiales. Cualquier eleccion entre ambos deberia decantarse por el oficial salvo que exista una razon tecnica verificable para usar este derivado.

## Limitaciones y advertencias

- Ausencia total de model card: todos los campos estan sin rellenar, incluidos desarrollador, tipo de modelo, idiomas, licencia y fuentes.
- Licencia no declarada: no puede asumirse uso comercial permitido; la ausencia de licencia implica por defecto reserva de derechos en muchas jurisdicciones.
- Incoherencia entre el nombre (27B) y el tamano del repositorio (0,5 GB): riesgo alto de que los pesos no sean lo que sugiere el identificador.
- Cero descargas y cero likes: sin evidencia de uso ni validacion por parte de la comunidad.
- El sufijo "taboo" sugiere un ajuste orientado a relajar filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir evaluacion publicada.
- Sin informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- No apto para produccion sin una auditoria previa de los ficheros del repositorio, del checkpoint base y del proceso de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-cloud
- Referencia citada en la plantilla de la model card (calculo de impacto ambiental): https://mlco2.github.io/impact#compute
- Paper citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales del autor.
