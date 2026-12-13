# algorithm-intelligence-llc/BOGO-Nemotron-3-Super-120B-A12B-FinQA

## Resumen

BOGO-Nemotron-3-Super-120B-A12B-FinQA es un ajuste fino completo (full fine-tune) del modelo NVIDIA-Nemotron-3-Super-120B-A12B-BF16, desarrollado por Algorithm Intelligence LLC. El modelo no busca ser un asistente financiero generalista, sino demostrar que su optimizador de memoria eficiente, BOGO, permite entrenar todos los parametros de un modelo de 120 000 millones de parametros en un solo nodo de cuatro GPU NVIDIA H200, sin adaptadores ni capas congeladas. El resultado es un modelo especializado en responder preguntas sobre documentos financieros (formato FinQA) devolviendo programas aritmeticos ejecutables.

La relevancia tecnica del artefacto es doble: por un lado, valida una tecnica de entrenamiento que reduce el coste de un full fine-tune de un modelo de esta escala a unos 4,42 dolares de computo por epoca; por otro, demuestra que el ajuste no degrada el conocimiento previo del modelo base, con una mejora sustancial en la tarea objetivo y una perdida minima en tareas no entrenadas.

El modelo base es un transformer hibrido con atencion y capas de espacio de estados (arquitectura `nemotron_h`), de 123 611 033 088 parametros totales segun los pesos en safetensors, distribuido en BF16. El ajuste se realizo sobre una sola epoca del split de entrenamiento de FinQA (6 251 preguntas, 7,7 millones de tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (transformer hibrido con capas SSM/Mamba, segun el backend `mamba-ssm-cache-dtype` de la receta de servicio) |
| Parametros totales | 123 611 033 088 (123,6 B) |
| Parametros activos | no disponible (el nombre comercial indica A12B, pero la model card no detalla el reparto de expertos ni parametros activos) |
| Longitud de contexto | no disponible en la model card; la receta de servicio usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | nvidia-nemotron-open-model-license (licencia propia de NVIDIA, no OSI) |
| Formato de pesos | safetensors (repo de 971,3 GB, incluye el modelo completo en el formato del modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Nemotron 3 Super de NVIDIA, identificada en los tags como `nemotron_h` y compatible con `trust-remote-code`. La receta de servicio oficial emplea `--attention-backend TRITON_ATTN` y `--mamba-ssm-cache-dtype float32`, lo que confirma un diseno hibrido que combina atencion con capas de espacio de estados tipo Mamba. El nombre comercial sugiere un esquema de mezcla de expertos con unos 12 000 millones de parametros activos, pero la model card no aporta el desglose, por lo que no se puede confirmar.

El entrenamiento es un full fine-tune de todos los parametros sobre una epoca de FinQA (Chen et al., EMNLP 2021), commit `0f16e28`, licencia MIT: 6 251 preguntas, 7,7 millones de tokens, 247 pasos. Cada ejemplo es un unico turno de usuario con el texto del documento, la tabla serializada (una fila por linea, celdas separadas por ` | `), la pregunta y la forma de la respuesta; la respuesta objetivo es el programa gold. No se mezclo ningun otro dato ni se aplico RLHF o DPO documentado. La innovacion destacable no esta en el modelo sino en el procedimiento: el optimizador BOGO de Algorithm Intelligence permite el estado del optimizador en cuatro H200 (141 GB cada una), con un pico de 94 771 MiB en la tarjeta mas cargada (66 % de 143 771 MiB), mientras que AdamW con estado de 8 bits no cabe en ese nodo y requiere ocho tarjetas. El ritmo sostenido fue de 9 668 tokens por segundo, con un coste de 0,575 dolares por millon de tokens a 20 dolares la hora.

## Capacidades

- Generacion de programas aritmeticos sobre tablas financieras: dado el texto de un filing, una tabla y una pregunta, devuelve una secuencia de operaciones (`add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum`, `table_average`) con referencias a resultados previos (`#k`) y constantes (`const_N`).
- Modo de razonamiento opcional: con `enable_thinking: True` genera etiquetas think y el programa aparece tras el cierre; con `enable_thinking: False` responde directamente.
- Razonamiento multi-paso encadenado dentro del propio programa (pasos numerados que referencian resultados anteriores).
- Comprension de tablas en texto plano con filas y columnas serializadas.
- Capacidades generales heredadas del modelo base (texto, codigo, matematicas, conversacion), no evaluadas en esta ficha.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente: no documentadas.
- Multilingue: solo ingles declarado.

## Casos de uso

- Extraccion automatizada de metricas de informes anuales: el modelo convierte preguntas como el retorno de una inversion entre dos ejercicios en un programa ejecutable, lo que permite auditar el calculo paso a paso en lugar de confiar en una cifra en prosa.
- Verificacion de calculos financieros en pipelines de analisis: al devolver programas con operaciones nombradas, un orquestador puede ejecutarlos de forma determinista y comparar el resultado con el publicado por el emisor.
- Generacion de datasets sinteticos de razonamiento numerico: sirve como generador de pares pregunta-programa sobre tablas para entrenar modelos mas pequenos de analisis financiero.
- Auditoria de respuestas de asistentes financieros: se puede usar como modelo de referencia para comprobar si la aritmetica de otro sistema sobre una tabla es correcta.
- Investigacion sobre memoria eficiente en entrenamiento: el artefacto documenta de forma reproducible el coste y el pico de memoria de un full fine-tune de 120 B en cuatro H200, util para planificar infraestructura.
- Prototipos de QA sobre estados financieros en ingles: adecuado para entornos de investigacion donde la salida estructurada (programa) es mas util que una respuesta en lenguaje natural.
- Evaluacion de olvido catastrofico: el par de resultados FinQA/PubMedQA permite medir cuanto conocimiento general se pierde tras un ajuste de una sola tarea.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Este modelo |
|---|---|---|
| FinQA test, 1 147 preguntas, respuesta directa (execution accuracy) | 37,8 % | 78,6 % |
| FinQA test, con razonamiento | 72,1 % | 76,0 % |
| PubMedQA test, 500 preguntas, por verosimilitud | 81,0 % | 79,6 % |
| PubMedQA test, respuesta directa | 66,6 % | 67,0 % |
| PubMedQA test, con razonamiento | 73,4 % | 72,6 % |

Condiciones: decodificacion greedy, servido con vLLM 0.18.1 sobre cuatro H200, una sola semilla. Tres ejecuciones anteriores sobre lotes de 20 preguntas separadas obtuvieron entre 79,2 % y 80,0 % en FinQA directo y entre 72,0 % y 74,0 % con razonamiento. PubMedQA no se uso en entrenamiento y sirve como control de olvido.

## Requisitos de hardware

- VRAM en BF16: el modelo ocupa 247 GB, por lo que no cabe en una sola GPU de 80 GB ni en una H200 de 141 GB; requiere al menos dos H200 o cuatro A100/H100 de 80 GB con paralelismo tensorial.
- GPU recomendadas: cuatro NVIDIA H200 (141 GB) es la configuracion documentada para entrenamiento y servicio; para inferencia, cuatro H100 de 80 GB o cuatro A100 de 80 GB son suficientes en BF16 con `--tensor-parallel-size 4`.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 3090, etc.) en BF16; no se publican cuantizaciones GGUF, AWQ ni GPTQ que permitan reducir el requisito.
- Despliegue: vLLM 0.18.1 es el unico motor documentado, con `--trust-remote-code`, `--max-model-len 16384`, `--tensor-parallel-size 4`, `--attention-backend TRITON_ATTN` y `--mamba-ssm-cache-dtype float32`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Throughput: no se publica throughput de inferencia; solo se documenta el ritmo de entrenamiento (9 668 tokens/s en cuatro H200).
- Almacenamiento: el repo pesa 971,3 GB, por lo que la descarga y el guardado requieren espacio en disco considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA (directo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3-Super-120B-A12B-FinQA | 123,6 B | no disponible (servicio a 16 384) | 78,6 % | nvidia-nemotron-open-model-license | Hugging Face |
| NVIDIA-Nemotron-3-Super-120B-A12B-BF16 (base) | 123,6 B | no disponible | 37,8 % | nvidia-nemotron-open-model-license | Hugging Face |
| Alternativas especializadas en FinQA de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa significativa es contra el propio modelo base: la mejora de 40,8 puntos en respuesta directa y de 3,9 puntos con razonamiento, con una caida de 1,4 puntos en PubMedQA por verosimilitud, cuantifica el equilibrio entre especializacion y retencion. No se dispone de datos de otros ajustes FinQA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado en una unica tarea: sus respuestas a preguntas estilo FinQA son programas, no prosa, y las tasas o porcentajes se dejan como fraccion (0,2 para 20 %).
- Solo evaluado en FinQA y PubMedQA; no hay datos de otras tareas ni de robustez fuera de distribucion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado ni se espera fiable.
- Riesgo de alucinacion: el modelo puede generar programas sintacticamente validos con referencias de tabla o constantes incorrectas; el resultado debe ejecutarse y validarse contra el documento original.
- Licencia: la nvidia-nemotron-open-model-license es una licencia propia de NVIDIA, no OSI; es imprescindible revisar sus condiciones antes de cualquier uso comercial o redistribucion.
- Requisitos de infraestructura elevados: 247 GB en BF16 y al menos cuatro GPU de 80 GB o dos H200 para servir el modelo, lo que limita su uso a entornos con hardware especializado.
- No es asesoramiento financiero; se aplican las limitaciones y notas de seguridad del modelo base.
- El prompt de entrenamiento es muy especifico; desviarse del formato (tabla serializada, parrafo final literal) degrada la calidad de la salida.
- Solo se documenta un pico de memoria y un ritmo de entrenamiento con una semilla; la variabilidad entre ejecuciones se limita a los rangos reportados en FinQA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3-Super-120B-A12B-FinQA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
- Paper de FinQA: Chen et al., EMNLP 2021 (referenciado en la model card; sin URL directa en la informacion disponible)
