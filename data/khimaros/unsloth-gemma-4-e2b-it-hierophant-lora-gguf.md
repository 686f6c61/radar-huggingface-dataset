# khimaros/unsloth-gemma-4-E2B-it-hierophant-LoRA-GGUF

## Resumen

Este repositorio no contiene un modelo completo, sino una colección de adaptadores LoRA en formato GGUF para eliminar el comportamiento de rechazo (abliteration) del modelo base `unsloth/gemma-4-E2B-it-GGUF`. Lo desarrolla el usuario khimaros y se distribuye con licencia Apache 2.0. Cada adaptador se ha calculado directamente a partir de los pesos desquantizados de una cuantización concreta del modelo base, por lo que existe una correspondencia exacta entre adaptador y fichero base.

La relevancia de esta publicación radica en su metodología: en lugar de publicar un único LoRA genérico, el autor genera un adaptador por cada cuantización disponible (desde UD-IQ2_M hasta BF16), con escalas de aplicación específicas por variante (valores entre 0,94 y 1,05). Las recetas se seleccionan mediante una búsqueda automatizada con presupuesto de divergencia KL, evaluando tanto la primera token como el conjunto de WikiText, y auditando con el modo de razonamiento activado para detectar rechazos y bucles de repetición.

El modelo base pertenece a la familia Gemma 4 en su variante E2B (orientada a eficiencia), con arquitectura que combina atención y componentes SSM según se desprende de la descripción de las proyecciones afectadas. No se dispone de datos verificados sobre el número de parámetros, longitud de contexto o composición del entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 1 o 2) sobre modelo base Gemma 4 E2B; el base combina atención y SSM según la model card |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, Q3_K_S, Q3_K_M, UD-Q3_K_XL, IQ4_XS, Q4_K_S, IQ4_NL, Q4_0, Q4_1, Q4_K_M, UD-Q4_K_XL, Q5_K_S, Q5_K_M, UD-Q5_K_XL, Q6_K, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son ficheros LoRA de rango 1 o 2 calculados directamente sobre los pesos desquantizados de cada cuantización del modelo base. Afectan a las embeddings, a las salidas de atención y SSM, y a las down-projections densas o MoE. Cada adaptador se carga junto al modelo base mediante `--lora-scaled` en llama.cpp, con una escala óptima por cuantización (por ejemplo, 1,03 para UD-IQ2_M, 0,94 para Q4_0, 0,99 para Q8_0).

La construcción de las recetas emplea una búsqueda automatizada con presupuesto de divergencia KL sobre dos métricas (KL de primera token y KL sobre WikiText), auditada con el modo de razonamiento activado para verificar la ausencia de rechazos y de bucles de repetición. Las direcciones se obtienen por diferencia de medias filtrada (del propio quant o de uno de mayor precisión), abliteración proyectada (ortogonalización respecto a la media inocua y a la componente principal inocua), residuales iterativos de rango 2, pares multi-capa o mezclas de bandas, y ventanas de profundidad o curvas taperadas. No se dispone de información sobre el volumen de datos de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Eliminación del comportamiento de rechazo del modelo base Gemma 4 E2B, manteniendo el resto de capacidades del modelo original.
- Generación de texto y razonamiento heredados del modelo base (modo de razonamiento activable, referido en la model card como etiquetas think).
- Adaptación específica por cuantización: cada adaptador es exacto solo para el fichero base del que se construyó.
- Compatibilidad con llama.cpp mediante `llama-server` y carga de LoRA con escala ajustada.
- Soporte de tool calling y agentes: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre abliteration: el repositorio sirve como referencia metodológica para estudiar cómo varía la efectividad de la eliminación de rechazos según la cuantización, gracias a los adaptadores por quant y las escalas diferenciadas.
- Evaluación comparativa de cuantizaciones: permite medir el impacto de la precisión (desde IQ2 hasta BF16) en el comportamiento del modelo tras aplicar la misma técnica de abliteration, con recetas auditadas por KL.
- Despliegue local con llama.cpp: los adaptadores se integran directamente en `llama-server` con `--lora-scaled`, lo que facilita probar el modelo modificado en entornos de desarrollo sin reentrenar.
- Estudio de robustez frente a bucles de repetición: la auditoría con modo de razonamiento activado permite analizar la degradación del modelo en configuraciones de baja precisión.
- Reproducción de pipelines de abliteration: el repositorio hierophant referenciado permite replicar el proceso de búsqueda de recetas y verificar los resultados publicados.
- Análisis de seguridad y alineación: útil para investigadores que estudian los límites de las técnicas de refusal-removal y su interacción con la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; depende del tamaño real del modelo base Gemma 4 E2B y de la cuantización elegida, dato que no se proporciona.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la disponibilidad de cuantizaciones de 2 a 4 bits sugiere viabilidad en hardware modesto, pero no se aportan cifras.
- Opciones de despliegue: llama.cpp (`llama-server`) con carga de LoRA mediante `--lora-scaled`; el resto de backends (vLLM, TGI, Ollama) no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (adaptadores de abliteration para Gemma) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Cada adaptador es exacto únicamente para el fichero base del que se construyó; aplicar un LoRA sobre otra cuantización puede degradar el resultado.
- La eliminación de rechazos puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no se han documentado evaluaciones de seguridad.
- La auditoría se limita a rechazos y bucles de repetición mediante KL; no se garantiza la preservación de otras capacidades (razonamiento, código, matemáticas).
- Las cuantizaciones de 2 bits (UD-IQ2_M, UD-Q2_K_XL) pueden introducir degradación adicional no cuantificada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores deben evaluarse por separado en cuanto a riesgos de alineación.
- No se dispone de información sobre sesgos, idiomas soportados ni limitaciones de contexto del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-gemma-4-E2B-it-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
