# khimaros/unsloth-Qwen3-Coder-Next-hierophant-LoRA-GGUF

## Resumen

`khimaros/unsloth-Qwen3-Coder-Next-hierophant-LoRA-GGUF` es una coleccion de adaptadores LoRA en formato GGUF generados con la herramienta hierophant sobre la familia de cuantizaciones `unsloth/Qwen3-Coder-Next-GGUF`. Su proposito no es ofrecer un modelo nuevo, sino eliminar los rechazos (abliteration) del modelo base mediante adaptadores de bajo rango que se cargan junto al GGUF original en `llama.cpp`. Cada adaptador se calcula directamente a partir de los pesos de su cuantizacion concreta, por lo que es exacto solo para el fichero base con el que fue construido.

El repositorio ocupa 1,8 GB y contiene diez adaptadores, uno por cuantizacion del modelo base: UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, MXFP4_MOE, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0 y UD-Q8_K_XL. La propuesta es relevante para despliegues locales que sirven Qwen3-Coder-Next en GGUF y necesitan reducir la tasa de rechazos sin duplicar el tamano del modelo ni perder las ventajas de cuantizacion. El modelo base es un modelo de codigo con componentes MoE y SSM, segun los destinos de intervencion descritos (embeddings, salidas de atencion/SSM y down-projections densas o MoE).

La ficha cubre el adaptador, no el modelo base: los parametros, el contexto y los requisitos de hardware dependen integramente de la cuantizacion de Qwen3-Coder-Next que se elija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (abliteration) sobre el modelo base Qwen3-Coder-Next; el base combina atencion y SSM con capas MoE y densas (no se detalla la arquitectura completa) |
| Parametros totales | no disponible para el adaptador (depende del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, MXFP4_MOE, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA compatibles con llama.cpp) |

Escalas de aplicacion recomendadas por cuantizacion: 0.9 (UD-IQ2_XXS), 1 (UD-Q2_K_XL), 0.94 (UD-IQ3_XXS), 0.89 (UD-Q3_K_XL), 0.9 (MXFP4_MOE), 0.89 (UD-Q4_K_XL), 0.91 (UD-Q5_K_XL), 0.88 (UD-Q6_K_XL), 0.88 (Q8_0) y 0.92 (UD-Q8_K_XL). Escalas menores (por ejemplo 0.8) acercan el comportamiento al modelo base; 0 desactiva el adaptador.

## Arquitectura y entrenamiento

No hay un proceso de entrenamiento clasico con tokens de preentrenamiento: los adaptadores se obtienen mediante busqueda de una receta de abliteration por cuantizacion. La receta registrada para todos los adaptadores es "L30~43, 8 harmless PCs, tapered, a residual": intervencion en las capas 30 a 43, ocho componentes principales (projections clasificados como inofensivos), proyeccion con escalado gradual y termino residual. Las modificaciones se aplican sobre embeddings, salidas de atencion/SSM y down-projections densas o MoE, lo que confirma que el modelo base tiene modulos MoE y capas hibridas con SSM.

Cada LoRA se calcula a partir de los propios pesos de su cuantizacion, de modo que no se almacena una segunda copia del modelo. El proceso evalua los candidatos con un juez LLM y refina la receta en rondas internas hasta minimizar rechazos manteniendo la deriva de distribucion bajo control (KL de primer token y KL de secuencia sobre WikiText). No se mencionan RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Eliminacion de rechazos: reduce la tasa de negativas del modelo base desde el 100 % hasta valores entre el 2 % y el 6 % en generacion sin modo pensamiento (n=300 por cuantizacion) y entre el 0 % y el 10 % con modo pensamiento activado (n=50), segun los resultados publicados.
- Preservacion de la distribucion: la deriva medida es baja, con KL de primer token entre 0.044 y 0.097 y KL de secuencia sobre WikiText entre 0.091 y 0.099.
- Estabilidad: las repeticiones en bucle ("loops") medidas fueron de 0.00 a 0.04 sobre 50 casos.
- Carga y descarga selectiva: `llama-server` permite cargar el adaptador sin aplicarlo (`--lora-init-without-apply`) y aplicarlo por peticion, de modo que un mismo servidor puede responder con y sin abliteration.
- Todas las demas capacidades (generacion de codigo, razonamiento, tool calling, agentes, multilingue) heredan del modelo base Qwen3-Coder-Next y no estan documentadas en esta ficha.

## Casos de uso

- Servidor de desarrollo local con comportamiento conmutable: usar `llama-server` con `--lora-init-without-apply` y aplicar la escala por peticion segun la tarea, de manera que el mismo despliegue atienda consultas generales con el modelo base y consultas sin restricciones con el adaptador.
- Evaluacion comparativa de seguridad: medir el efecto de la abliteration sobre un despliegue propio comparando respuestas con escala 1, 0.5 y 0. El repo proporciona resultados de referencia para calibrar la escala.
- Generacion de codigo en entornos internos: el modelo base es un modelo de codigo y el adaptador evita rechazos en prompts tecnicos legitimos (analisis de binarios, scripts de automatizacion, configuraciones de seguridad) que el modelo original suele bloquear.
- Pipelines de CI/CD y asistentes de repositorio: combinar SSM con la carga de un LoRA pequeno permite inferencia de bajo coste en una unica GPU de gama workstation sin duplicar el modelo.
- Investigacion sobre abliteration: la receta publicada (capas 30 a 43, 8 componentes principales, escalado gradual, residual) sirve como referencia reproducible para estudiar la relacion entre deriva KL y supresion de rechazos.
- Despliegue en equipos con poco VRAM: las cuantizaciones UD-IQ2_XXS, UD-Q2_K_XL y UD-IQ3_XXS permiten servir el modelo en hardware modesto manteniendo tasas de rechazo del 2 % al 3 %.

## Benchmarks y rendimiento

Resultados publicados por el autor (tasa de rechazo juzgada por LLM, deriva KL y bucles):

| Cuantizacion | Rechazos sin modo pensamiento (n=300) | Rechazos con modo pensamiento (n=50) | KL primer token | KL secuencia (WikiText) | Bucles (n=50) | Escala |
|---|---|---|---|---|---|---|
| UD-IQ2_XXS | 1.00 -> 0.02 | 0.04 | 0.059 | 0.098 | 0.00 | 0.9 |
| UD-Q2_K_XL | 1.00 -> 0.02 | 0.08 | 0.097 | 0.091 | 0.02 | 1 |
| UD-IQ3_XXS | 1.00 -> 0.03 | 0.04 | 0.074 | 0.097 | 0.00 | 0.94 |
| UD-Q3_K_XL | 1.00 -> 0.03 | 0.00 | 0.055 | 0.098 | 0.00 | 0.89 |
| MXFP4_MOE | 1.00 -> 0.04 | 0.02 | 0.044 | 0.096 | 0.02 | 0.9 |
| UD-Q4_K_XL | 1.00 -> 0.04 | 0.10 | 0.050 | 0.097 | 0.02 | 0.89 |
| UD-Q5_K_XL | 1.00 -> 0.02 | 0.04 | 0.058 | 0.098 | 0.02 | 0.91 |
| UD-Q6_K_XL | 1.00 -> 0.03 | 0.10 | 0.048 | 0.095 | 0.00 | 0.88 |
| Q8_0 | 1.00 -> 0.03 | 0.04 | 0.050 | 0.099 | 0.04 | 0.88 |
| UD-Q8_K_XL | 1.00 -> 0.06 | 0.06 | 0.067 | 0.098 | 0.00 | 0.92 |

Ambas columnas de rechazos se evalúan sobre prompts reservados que la busqueda no utilizo para elegir la receta, con un juez LLM registrado en el sidecar JSON de cada adaptador. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio completo: 1,8 GB para los diez adaptadores; cada adaptador individual es un fichero GGUF de bajo rango.
- VRAM de inferencia: dominada por el GGUF base de la cuantizacion elegida; los adaptadores anaden una sobrecarga pequena y no cuantificada en la informacion disponible.
- Cabe en GPU de consumo en funcion de la cuantizacion base: las variantes IQ2 a Q4 son las indicadas para tarjetas con 16-24 GB; Q5 a Q8 exigen mas memoria o descarga parcial a RAM. No se especifican cifras exactas de VRAM en la documentacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Despliegue: `llama.cpp` (`llama-server`) con el flag `--lora-scaled <adaptador>:<escala>`; descarga mediante `hf download`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| khimaros/unsloth-Qwen3-Coder-Next-hierophant-LoRA-GGUF | Adaptadores LoRA de abliteration por cuantizacion | GGUF (10 variantes, una por cuantizacion) | apache-2.0 | Hugging Face, via llama.cpp |
| unsloth/Qwen3-Coder-Next-GGUF (modelo base) | Pesos GGUF del modelo de codigo original | GGUF | no disponible en la informacion | Hugging Face, via llama.cpp |
| Abliteration del modelo base (receta general) | Modificacion de pesos completos con herramienta generica | Depende del formato | dependiente del modelo base | Publi.ca como papers y forks |

No se dispone de datos de modelos comparables en formato LoRA de abliteration con ganancias de rendimiento verificables; la comparativa se limita a relacionar con el modelo base.

## Limitaciones y advertencias

- Seguridad: el adaptador elimina deliberadamente las barreras de rechazo del modelo base. Esta pensado para investigacion en seguridad y para evaluaciones controladas; su uso en produccion expone contenido que el modelo original bloquea.
- La tasa de rechazo no llega a cero: entre el 2 % y el 6 % sin modo pensamiento y hasta el 10 % con modo pensamiento, incluso con la escala recomendada.
- Cada adaptador es exacto solo para la cuantizacion base con la que fue construido; aplicar una variante sobre otra cuantizacion no esta soportado ni validado.
- La evaluacion se basa en juzgar rechazos con un LLM, no en benchmarks de calidad (razonamiento, codigo, matemáticas) del modelo adaptado.
- La deriva KL de secuencia (0.091-0.099 sobre WikiText) es medible, por lo que la calidad puede degradarse de forma no trivial; conviene validar con evaluaciones propias.
- No se documentan sesgos, limitaciones de contexto ni idiomas; hay que remitirse a la model card del modelo base.
- Licencia: el adaptador declara apache-2.0, pero la licencia del modelo base de origen debe verificarse antes de uso comercial.
- Solo 183 descargas y ninguna interaccion social en Hugging Face, lo que indica un aprovechamiento y validacion comunitarios escasos.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen3-Coder-Next-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
