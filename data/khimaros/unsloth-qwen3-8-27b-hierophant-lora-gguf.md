# khimaros/unsloth-Qwen3.8-27B-hierophant-LoRA-GGUF

## Resumen

Qwen3.8-27B hierophant LoRA es una coleccion de adaptadores LoRA de rango muy bajo (rank-1 o rank-2) disenados para eliminar el comportamiento de rechazo (abliteration) del modelo base unsloth/Qwen3.8-27B-GGUF. El autor, khimaros, genera un adaptador distinto por cada cuantizacion del modelo base, calculado directamente a partir de los pesos desquantizados de esa misma cuantizacion. Los adaptadores se cargan junto al modelo base mediante llama.cpp, sin necesidad de fusionar pesos.

El interes tecnico del proyecto reside en su metodologia: las recetas de ablacion se seleccionan mediante una busqueda automatizada con presupuesto de divergencia KL (primera ficha y WikiText), auditada con el modo de razonamiento activo para detectar rechazos y bucles de repeticion. Se exploran direcciones de diferencia de medias filtradas, proyeccion de ablacion ortogonalizada, residuales iterativos de rango 2, mezclas de capas y ventanas de profundidad con curvas taper.

El repositorio es de tamano reducido (0,1 GB) porque solo contiene los adaptadores, no los pesos completos. El modelo base declarado tiene 27B de parametros, aunque el campo de parametros safetensors del repo (2.416.128) corresponde unicamente a los tensores del adaptador. La licencia es Apache 2.0 y el formato de distribucion es GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank-1 o rank-2) sobre transformer Qwen3.8-27B (posible atencion/SSM hibrida, segun model card) |
| Parametros totales | Modelo base: 27B (declarado); adaptador: 2.416.128 parametros safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores para UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_S, Q4_0, Q4_1, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_M, UD-Q6_K_L, UD-Q6_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 o 2 que se aplica sobre las salidas de embeddings, atencion/SSM y down-projections densas o MoE del modelo base. Cada adaptador se calcula a partir de los pesos desquantizados de la cuantizacion concreta para la que se distribuye, de modo que es exacto solo para ese fichero base. La ablacion se construye mediante direcciones de diferencia de medias filtradas (calculadas a partir de la propia cuantizacion o de una de mayor precision), ablacion proyectada con ortogonalizacion respecto a la media de respuestas inofensivas y su componente principal, residuales iterativos de rango 2, pares o bandas multicapa y ventanas de profundidad con curvas taper.

La seleccion de la receta final se realiza mediante una busqueda automatizada con presupuesto de divergencia KL, usando KL de primera ficha y de WikiText como criterios de control. La auditoria se ejecuta con el modo de razonamiento activo para verificar la ausencia de rechazos y de bucles de repeticion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, ya que el proceso es de edicion de pesos (weight editing) y no de entrenamiento supervisado convencional.

## Capacidades

- Hereda las capacidades del modelo base Qwen3.8-27B: generacion de texto, razonamiento, codigo y matematicas.
- Modo de razonamiento (thinking) activo, utilizado por el autor para auditar rechazos y repeticiones.
- Eliminacion del comportamiento de rechazo (abliteration) en las respuestas del modelo.
- Carga como adaptador LoRA en llama.cpp mediante `--lora-scaled`, con escala 1 o 0,99 segun la cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar como responde el modelo base sin capas de rechazo, comparando comportamiento con y sin el adaptador sobre las mismas prompts.
- Evaluacion de robustez de filtros: util para probar si los sistemas de moderacion externos siguen detectando contenido problematico cuando el modelo subyacente ha sido abliterado.
- Analisis de abliteration por cuantizacion: al existir un adaptador por cada cuantizacion, permite medir como afecta la perdida de precision del base a la eficacia y a la divergencia KL de la ablacion.
- Despliegue local con llama.cpp: se carga el adaptador sobre el GGUF cuantizado elegido con `llama-server`, sin fusionar pesos, lo que facilita alternar entre versiones.
- Experimentacion con LoRA de rango minimo: sirve como referencia de hasta donde llega un adaptador de rank 1 o 2 para modificar comportamiento a gran escala.
- Reproducibilidad de recetas: el pipeline de hierophant documenta la busqueda con presupuesto KL, lo que permite replicar o auditar el proceso de seleccion de direcciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en el repositorio; el requisito real lo determina el modelo base Qwen3.8-27B en la cuantizacion elegida.
- Cuantizaciones UD-IQ1_M a UD-IQ2_S: pensadas para entornos con VRAM muy limitada; el base de 27B en estos formatos ronda los 7-10 GB, aunque no se dispone de cifras exactas en la informacion proporcionada.
- Cuantizaciones Q4_0 a UD-Q4_K_XL: rango habitual para GPU de consumo de 24 GB (RTX 3090, RTX 4090) con contexto moderado.
- Cuantizaciones Q5 y Q6: requieren 24-32 GB de VRAM o descarga parcial a CPU; adecuadas para A100 40 GB, H100 o configuraciones multi-GPU.
- Despliegue: llama.cpp (llama-server) es el unico runtime documentado; se carga el adaptador con `--lora-scaled` y escala 1 o 0,99.
- No se documentan opciones para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B hierophant LoRA (este) | 27B base + adaptador rank-1/2 | no disponible | LoRA de abliteration | Apache 2.0 | Hugging Face, GGUF |
| unsloth/Qwen3.8-27B-GGUF (base) | 27B | no disponible | Modelo completo cuantizado | Apache 2.0 | Hugging Face, GGUF |
| Adaptadores de abliteration genericos | variable | no disponible | LoRA o pesos editados | variable | Hugging Face |

No se dispone de datos de rendimiento comparado con otras alternativas de abliteration en la informacion proporcionada.

## Limitaciones y advertencias

- Cada adaptador es exacto solo para el fichero base concreto a partir del cual se calculo; usar otro quant o version del base invalida el resultado.
- La abliteration elimina rechazos de seguridad: el modelo puede generar contenido que el base rechazaria, con implicaciones legales y eticas en produccion.
- No se documentan los sesgos del modelo base ni los introducidos por la edicion de pesos.
- Riesgo de alucinacion y de bucles de repeticion: el autor audita explicitamente estos ultimos, lo que sugiere que son un riesgo conocido.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- No hay benchmarks publicados que cuantifiquen la degradacion de capacidades tras la ablacion.
- El campo de parametros safetensors del repo (2.416.128) corresponde al adaptador, no al modelo base; no debe interpretarse como el tamano total.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen3.8-27B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio hierophant: https://github.com/khimaros/hierophant
