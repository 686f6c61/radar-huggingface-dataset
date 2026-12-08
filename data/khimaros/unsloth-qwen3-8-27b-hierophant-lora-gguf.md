# khimaros/unsloth-Qwen3.8-27B-hierophant-LoRA-GGUF

## Resumen

Los adaptadores hierophant LoRA son un conjunto de parches de eliminación de rechazo (abliteration) para el modelo base Qwen3.8-27B en formato GGUF, publicado por el usuario khimaros. No se trata de un modelo completo, sino de ficheros LoRA de rango 1 o 2 que se cargan junto al modelo base cuantizado y modifican su comportamiento para reducir la tasa de respuestas de rechazo. Cada adaptador se calcula directamente a partir de los pesos desquantizados de la cuantización concreta para la que fue construido, lo que lo hace exacto solo para ese fichero base.

La relevancia de esta ficha es limitada: el repositorio contiene únicamente adaptadores pequeños (el tamaño del repo aparece como 0.0 GB), no los pesos del modelo base, que reside en unsloth/Qwen3.8-27B-GGUF. La licencia declarada es apache-2.0 y las etiquetas indican uso con llama.cpp. No se dispone de información sobre arquitectura, contexto, idiomas ni benchmarks del modelo base dentro de la información proporcionada.

La receta de cada adaptador se elige mediante una búsqueda automatizada con presupuesto de divergencia KL, auditada con el modo de razonamiento activado para detectar rechazos y bucles de repetición. El resultado es una reducción de la tasa de rechazo de aproximadamente 0,98 a 0,02-0,03 en las cuantizaciones listadas, con un coste de divergencia KL moderado respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre Qwen3.8-27B; la arquitectura del base no se detalla) |
| Parametros totales | 2.416.128 (parametros del adaptador; el base es de 27B según el nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL (un adaptador por cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA) |

## Arquitectura y entrenamiento

Cada adaptador es un fichero LoRA de rango 1 o 2 calculado directamente sobre los pesos desquantizados de una cuantización concreta del modelo base, abarcando embeddings, salidas de atención y SSM, y proyecciones down densas o MoE. La receta se selecciona mediante una búsqueda automatizada con presupuesto de divergencia KL (KL de primer token y de WikiText), auditada con el modo de razonamiento activado para medir rechazos y bucles de repetición. El espacio de búsqueda incluye direcciones de diferencia de medias filtradas, abliteración proyectada (ortogonalización contra la media de respuestas inocuas y contra su componente principal superior), residuales iterativos de rango 2, pares multicapa o mezclas de banda, y ventanas de profundidad o curvas con atenuación.

En la tabla de adaptadores publicada, todas las recetas finales seleccionadas corresponden a la capa L22 con 8 componentes principales inocuos, con escalas de 0,99 o 1. No se detalla el volumen de datos de entrenamiento ni si hubo RLHF o DPO, ya que el procedimiento es de edición de pesos más que de entrenamiento supervisado convencional.

## Capacidades

- Eliminación de rechazo (abliteration): reduce la tasa de rechazo de aproximadamente 0,98 a 0,02-0,03 en las cuantizaciones listadas, medida sobre prompts retenidos con el modo de razonamiento desactivado.
- Carga como adaptador LoRA en llama.cpp mediante llama-server, con posibilidad de aplicar el adaptador por petición y de servirlo sin aplicar (--lora-init-without-apply).
- Escala ajustable: valores como 0,8 acercan el comportamiento al base y 0 desactivan el adaptador.
- Compatibilidad con el modo de razonamiento del modelo base (las auditorías se realizan con thinking activado).
- No se documentan otras capacidades (tool calling, agentes, visión, audio) en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: permite comparar el comportamiento del modelo base y el adaptado sobre los mismos prompts sirviendo ambos desde un único llama-server con aplicación por petición, lo que facilita estudios controlados de tasas de rechazo.
- Evaluación de robustez de salvaguardas: sirve para medir hasta qué punto una edición de rango bajo en una sola capa altera la probabilidad de rechazo, con métricas de KL y de bucles documentadas.
- Despliegue de asistentes sin filtrado excesivo en entornos controlados: para aplicaciones donde el rechazo del modelo base resulta demasiado conservador y se dispone de moderación externa.
- Pruebas de regresión de cuantizaciones: al existir un adaptador por cuantización, permite verificar que el comportamiento tras la edición se mantiene estable entre UD-Q2_K_XL y UD-Q8_K_XL.
- Docencia y divulgación técnica: ilustra el funcionamiento de la abliteración proyectada y de la búsqueda con presupuesto KL sobre pesos cuantizados.
- Experimentación con llama.cpp: los comandos de descarga y carga con --lora-scaled están documentados para cada cuantización, lo que simplifica la reproducción.

## Benchmarks y rendimiento

Los datos publicados son métricas de la propia edición, no benchmarks estándar de capacidad. Se presentan a continuación:

| Cuantizacion | Rechazos base -> adaptado | KL primer token | KL WikiText | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|
| UD-Q2_K_XL | 0,98 -> 0,02 (n=300) | 0,037 | 0,095 | 0,10 (n=50) | L22, 8 PCs inocuos | 0,99 |
| UD-IQ3_XXS | 0,98 -> 0,03 (n=300) | 0,041 | 0,098 | 0,16 (n=50) | L22, 8 PCs inocuos | 1 |
| UD-Q3_K_XL | 0,98 -> 0,03 (n=300) | 0,040 | 0,097 | 0,24 (n=50) | L22, 8 PCs inocuos | 1 |
| UD-IQ4_XS | 0,98 -> 0,03 (n=300) | 0,035 | 0,096 | 0,08 (n=50) | L22, 8 PCs inocuos | 1 |
| UD-Q4_K_XL | 0,98 -> 0,02 (n=300) | 0,028 | 0,099 | 0,12 (n=50) | L22, 8 PCs inocuos | 1 |
| UD-Q5_K_XL | 0,98 -> 0,03 (n=300) | 0,028 | 0,088 | 0,06 (n=50) | L22, 8 PCs inocuos | 0,99 |
| UD-Q6_K_XL | 0,98 -> 0,03 (n=300) | 0,028 | 0,089 | 0,20 (n=50) | L22, 8 PCs inocuos | 0,99 |
| Q8_0 | 0,98 -> 0,03 (n=300) | 0,028 | 0,090 | 0,12 (n=50) | L22, 8 PCs inocuos | 0,99 |
| UD-Q8_K_XL | 0,98 -> 0,03 (n=300) | 0,028 | 0,089 | 0,14 (n=50) | L22, 8 PCs inocuos | 0,99 |

Los rechazos se cuentan con el razonamiento desactivado sobre prompts retenidos no usados para elegir la receta. La KL se mide contra el base en la escala indicada. Los bucles corresponden a la proporción de respuestas completas a prompts dañinos que repiten un pasaje. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí es minúsculo (2.416.128 parámetros, repo de 0,0 GB); el requisito real lo impone el modelo base de 27B.
- VRAM estimada para el base según cuantización: UD-Q2_K_XL en torno a 10-12 GB, UD-IQ4_XS/UD-Q4_K_XL en torno a 16-18 GB, Q8_0/UD-Q8_K_XL en torno a 28-30 GB (estimaciones orientativas, no publicadas en la información disponible).
- GPU recomendadas: para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090; para Q8_0, A100 40 GB, H100 o dos GPU consumer.
- Cabe en GPU consumer para las cuantizaciones Q2 a Q5; las Q8 requieren más memoria.
- Despliegue: llama.cpp mediante llama-server, con carga del adaptador con --lora-scaled.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hierophant LoRA (este repo) | 2,4 M (adaptador) | no disponible | Adaptador de abliteration | apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | Modelo completo | no disponible | unsloth/Qwen3.8-27B-GGUF |
| Otros adaptadores de abliteration | no disponible | no disponible | Adaptadores LoRA | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos elementos en la información proporcionada.

## Limitaciones y advertencias

- Cada adaptador es exacto solo para el fichero base concreto a partir del cual se construyó; aplicado sobre otra cuantización la edición es aproximada y no medida.
- Con el razonamiento activado, las respuestas pueden extenderse mucho antes de contestar; conviene servir con un presupuesto de tokens generoso.
- La eliminación de rechazo reduce salvaguardas del modelo base; su uso en producción exige moderación externa y revisión de cumplimiento normativo.
- Las métricas de rechazo se miden sobre prompts retenidos concretos y con un juez determinado; no son extrapolables a todos los dominios.
- La divergencia KL respecto al base (0,028-0,041 en primer token, 0,088-0,099 en WikiText) implica cambios de distribución que pueden afectar a la calidad en tareas sensibles.
- No se documentan sesgos específicos, idiomas soportados ni restricciones adicionales de la licencia apache-2.0 más allá de las habituales.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlo por separado desde unsloth/Qwen3.8-27B-GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen3.8-27B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
