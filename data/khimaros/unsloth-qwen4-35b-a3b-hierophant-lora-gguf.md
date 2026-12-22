# khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF

## Resumen

`khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF` es una coleccion de adaptadores LoRA en formato GGUF que aplican tecnicas de eliminacion de rechazos (abliteration) sobre el modelo base `unsloth/Qwen4-35B-A3B-GGUF`. Lo desarrolla el usuario khimaros mediante su herramienta hierophant, un proyecto propio orientado a generar adaptadores de bajo rango directamente a partir de los pesos de cada cuantizacion concreta. El modelo base es un Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B.

La relevancia de esta ficha radica en que no se distribuye una copia completa del modelo, sino ficheros LoRA pequenos que se cargan junto al GGUF base en llama.cpp. Cada adaptador se calcula de forma especifica para una cuantizacion concreta del modelo base, de modo que un adaptador solo es exacto para el fichero del que se derivo. El repositorio ocupa 1,1 GB y contiene adaptadores para las cuantizaciones UD-IQ1_S hasta UD-Q5_K_XL, con escalas de LoRA que oscilan entre 0,81 y 1,12 segun el caso.

La licencia declarada es Apache 2.0 y el modelo esta orientado a despliegues locales con llama-server. El pipeline y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun la nomenclatura A3B del modelo base; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_S, UD-IQ4_NL, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF, cargados sobre el GGUF base) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, es decir, un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. La model card menciona explicitamente que los adaptadores hierophant se calculan "across embeddings, attention/SSM outputs, and dense or MoE down-projections", lo que indica que el modelo base combina capas de atencion con capas SSM (state space model) y proyecciones down densas o de MoE. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion ni composicion exacta del bloque.

El entrenamiento del adaptador no sigue un proceso de fine-tuning clasico: hierophant computa un fichero LoRA de bajo rango directamente a partir de los pesos de cada cuantizacion del modelo base, con el objetivo de eliminar los rechazos (abliteration). La model card no documenta el dataset empleado, el numero de pasos, ni si hubo RLHF o DPO en el modelo base. Cada adaptador se sirve con una escala de LoRA especifica (por ejemplo, 0,98 para UD-IQ1_S, 0,81 para UD-Q4_K_M, 1,12 para UD-IQ4_XS), lo que sugiere que la magnitud de la intervencion se ajusto por cuantizacion.

## Capacidades

- Eliminacion de rechazos (abliteration): el proposito declarado del adaptador es reducir la tasa de respuestas de rechazo del modelo base.
- Generacion de texto y razonamiento: hereda las capacidades del Qwen4-35B-A3B base, aunque la model card no las detalla.
- Soporte de codigo y matematicas: no documentado en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentado en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible.
- Vision o audio: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration: el caso principal es comparar el comportamiento del modelo base con y sin el adaptador, cargando el LoRA con `--lora-scaled` en llama-server y midiendo la tasa de rechazos y la degradacion de calidad.
- Despliegue local en llama.cpp: el adaptador se integra en el flujo de llama-server junto al GGUF base, por lo que encaja en entornos donde ya se sirve Qwen4-35B-A3B en local y se quiere aplicar la intervencion sin duplicar el modelo.
- Evaluacion de robustez y seguridad: permite estudiar como cambia la probabilidad de generar contenido sensible al eliminar los mecanismos de rechazo, util para auditorias internas.
- Experimentos academicos sobre alineacion: el adaptador es un instrumento para medir el coste de la abliteration en tareas de razonamiento, codigo o conocimiento general frente al modelo original.
- Prototipado de asistentes sin filtros de rechazo: en entornos controlados de investigacion donde se necesita que el modelo no decline peticiones legitimas que el modelo base rechaza por exceso de cautela.
- Comparativa de cuantizaciones: al existir un adaptador por cuantizacion, se pueden evaluar diferencias de comportamiento entre UD-IQ1_S y UD-Q5_K_XL cargando cada pareja base+adaptador.
- Integracion en pipelines de generacion con GGUF: el adaptador se puede cargar desde llama.cpp en servidores de inferencia ya existentes sin cambiar el formato de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio (1,1 GB) corresponde solo a los adaptadores LoRA, no al modelo base; el modelo base Qwen4-35B-A3B en GGUF requiere su propia memoria segun la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion seleccionada.
- Opciones de despliegue: llama.cpp mediante `llama-server` con la opcion `--lora-scaled`, cargando el GGUF base de `unsloth/Qwen4-35B-A3B-GGUF` y el adaptador correspondiente a esa cuantizacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF | 35B totales / 3B activos (base) | no disponible | Apache 2.0 | GGUF (LoRA) | Adaptador de abliteration por cuantizacion |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible en la informacion | GGUF | Modelo base sin abliteration |
| Otros LoRA de abliteration para Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- La abliteration elimina o reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion sin filtros externos.
- Cada adaptador es exacto solo para la cuantizacion del modelo base con la que se construyo; usar un adaptador con otra cuantizacion puede degradar el resultado.
- La escala de LoRA debe respetarse tal como indica la model card (por ejemplo, 0,81 para UD-Q4_K_M); valores distintos pueden alterar el comportamiento de forma impredecible.
- No hay datos publicados sobre degradacion de capacidades (razonamiento, codigo, matematicas) tras aplicar el adaptador.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base puede estar sujeto a las condiciones de Qwen4 y de la distribucion de unsloth; conviene verificar la licencia del base antes de uso comercial.
- El pipeline no esta declarado y el alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de la ficha de Hugging Face.
- El repositorio se actualizo por ultima vez en diciembre de 2026 y tiene un numero bajo de likes (7), por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
