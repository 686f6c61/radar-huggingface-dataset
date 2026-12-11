# EndlessChasing/Mamb2_8B_FP4_Recall

## Resumen

Mamb2_8B_FP4_Recall es una variante del modelo base nvidia/mamba2-8b-3t-4k, un transformer puro de arquitectura Mamba-2 (state space model, SSM) desarrollado originalmente por NVIDIA. Esta version, publicada por el usuario EndlessChasing, aplica una cuantizacion FP4 estilo NVFP4 a las 114 matrices grandes del modelo (con codigos E2M1, escalas de bloque E4M3FN y escalas globales FP32), mantiene 393 tensores pequenos en FP16 y anade un adaptador Resurface de 1.154.104 parametros entrenado sobre la base ya reparada.

El modelo resuelve un problema concreto de la familia Mamb2_8B_Recall: recuperar capacidad de recall de respuestas de seis digitos (tarea CONFIRM) que se degrada al cuantizar a FP4, sin empeorar la perplejidad. Segun la model card, el adaptador eleva la tasa de acierto en la prueba normal MK de 131/384 (34,11%) a 353/384 (91,93%) manteniendo una PPL de WikiText-2 test practicamente identica (6,717746 frente a 6,717800).

Es relevante porque demuestra que un adaptador pequeno (1,15 M de parametros, 2,38 MB serializado) puede reparar el comportamiento de un SSM cuantizado a 4 bits sin tocar los pesos base. El modelo tiene 8.236.999.680 parametros, 56 bloques y un contexto de 4K tokens (heredado del base 3t-4k). La licencia es mixta: Apache 2.0 para los pesos base y GPL 3.0 para el runtime adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (SSM puro, sin atencion) |
| Parametros totales | 8.236.999.680 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredado de nvidia/mamba2-8b-3t-4k) |
| Tipos de cuantizacion | FP4 E2M1 en grupos de 16 elementos con escalas de bloque E4M3FN y escalas globales FP32 (estilo NVFP4); 393 tensores pequenos en FP16; estado recurrente nativo en FP16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0-base-gpl-3.0-runtime-adapter (mixta: Apache 2.0 para base, GPL 3.0 para el adaptador de runtime) |
| Formato de pesos | safetensors (119 archivos base + 1 archivo de adaptador) |

## Arquitectura y entrenamiento

El modelo es un Mamba-2 puro de 56 bloques y 507 tensores. Las 114 matrices grandes se almacenan como codigos FP4 E2M1 agrupados por el eje de entrada en bloques de 16 elementos, con escalas de bloque E4M3FN y escalas globales FP32; los 393 tensores pequenos restantes se conservan en FP16. La representacion es de tipo NVFP4 con busqueda de rango personalizada, pero la model card aclara explicitamente que no se trata de ejecucion NVFP4 nativa por hardware. El estado recurrente SSM y las caches de convolucion se mantienen en FP16 nativo (112 tensores distintos, 117.440.512 bytes de SSM mas 4.587.520 bytes de convolucion en batch 1).

El entrenamiento se divide en dos fases. Primero, una reparacion base que entrena solo los 393 tensores FP16 existentes (3.580.928 parametros) sobre 448 ventanas de WikiText-2 TRAIN en dos pasadas (896 actualizaciones), seleccionando el paso 448 por minimo NLL de validacion completa. Despues, un adaptador Resurface de 224 tensores (1.154.104 parametros) entrenado con todos los pesos base congelados, usando perdida CE numerica de TRAIN (peso 1), CE de prosa WT2 TRAIN (0,5), KL contra el profesor reparado sin adaptar (0,5) y cierre de puerta de prosa (peso 3), con forward/backward SSD nativo. El entrenamiento formal completo realizo 1536 actualizaciones exitosas sobre 1542 intentos, con 6 reintentos por desbordamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con arquitectura SSM de estado recurrente.
- Recall de respuestas numericas de seis digitos (tarea CONFIRM): 353/384 aciertos en poblacion normal N16+N64.
- Razonamiento sobre secuencias largas dentro de la ventana de 4K tokens, con prefill SSD paralelo nativo.
- Inferencia con estado recurrente persistente entre peticiones (caches SSM y de convolucion), aunque la evaluacion oficial no usa cache de peticion persistente.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de vision ni audio.
- No dispone de thinking mode ni etiquetas think.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Recuperacion de identificadores numericos: el adaptador Resurface esta disenado especificamente para tareas de recall de codigos de seis digitos (CONFIRM MK), con 91,93% de acierto normal frente al 34,11% sin adaptador. Util en extraccion de referencias, tickets o numeros de serie desde texto.
- Investigacion sobre cuantizacion FP4 en SSM: permite comparar el comportamiento de un Mamba-2 de 8B cuantizado a 4 bits con y sin adaptador, usando el mismo proceso y las mismas ventanas de evaluacion (147 ventanas WT2 test, 300.963 objetivos).
- Despliegue de bajo coste de un SSM de 8B: los pesos codificados ocupan 4.638.460.360 bytes (4,64 GB en 119 archivos), lo que reduce el almacenamiento frente a FP16, aunque la inferencia nativa expande a FP16 residente (16.473.999.360 bytes).
- Generacion de prosa en ingles con perplejidad controlada: PPL de 6,7177 en WikiText-2 test, adecuada para tareas de continuacion de texto donde se prioriza fidelidad estadistica.
- Base para experimentos de adaptadores pequenos sobre modelos congelados: el adaptador de 1,15 M de parametros y 2,38 MB demuestra que se puede modificar el comportamiento sin reentrenar los 8,2B de parametros.
- Evaluacion de metodos de reparacion de pesos cuantizados: la model card documenta auditorias CPU combinadas, paridad nativa 128/512 e identidades de los 507 tensores congelados, util como referencia metodologica.

## Benchmarks y rendimiento

| Configuracion (mismo proceso) | PPL WT2 test | MK normal / 384 | MK objetivo eliminado / 384 |
|---|---:|---:|---:|
| Base FP4 G16 reparada, sin adaptador | 6,717800294314242 | 131 (34,1145833%) | 0 |
| Base congelada + Resurface final | 6,717746660814748 | 353 (91,9270833%) | 0 |
| Base tras eliminar adaptador | 6,717800294314242 | 131 (34,1145833%) | 0 |

| Poblacion MK normal | Adaptador off | Resurface final on |
|---|---:|---:|
| N16, 192 casos | 101/192 (52,6041667%) | 191/192 (99,4791667%) |
| N64, 192 casos | 30/192 (15,625%) | 162/192 (84,375%) |

La ganancia en MK normal es de 222/384 = 57,8125 puntos porcentuales, con intervalo bootstrap pareado del 95% de 52,6041667 a 62,7604167 puntos (10.000 remuestreos, semilla 20260928). Hay 225 mejoras, 3 regresiones y 156 pares sin cambio. Las coincidencias con objetivo eliminado son 0/192 en ambas configuraciones. El cambio de PPL es de -0,0007983788910648215%. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: los pesos base decodificados a FP16 residente ocupan 16.473.999.360 bytes (unos 15,34 GiB), a los que hay que sumar activaciones, buffers de peticion, logits y reserva del allocator. Las caches SSM y de convolucion en batch 1 suman 122.028.032 bytes (unos 116 MiB). Los 4,641 GB de archivos almacenados no equivalen a 4,641 GB de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos FP16 residentes, se requiere una GPU con al menos 16-24 GB de VRAM para el modelo en si, mas margen para activaciones.
- GPU de consumo: no confirmado. Un modelo de 8,2B en FP16 residente no cabe comodamente en GPUs de 8-12 GB sin tecnicas adicionales; no hay datos de cuantizacion alternativa a FP4 en la informacion disponible.
- Opciones de despliegue: runtime nativo propio incluido en el bundle `release/` (no requiere el checkpoint original de NVIDIA). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. No hay kernel FP4 residente empaquetado.
- Latencia y throughput: no disponible. La model card indica explicitamente que no se proporciona ningun beneficio de throughput medido ni implementacion ASIC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Mamb2_8B_FP4_Recall | 8,24B | 4K | FP4 E2M1 + FP16 | Apache 2.0 base / GPL 3.0 runtime | Hugging Face |
| nvidia/mamba2-8b-3t-4k (base) | 8,24B (aprox.) | 4K | FP16 original | no disponible en la informacion | Hugging Face (NVIDIA) |
| Otras variantes Mamb2_8B_Recall | no disponible | no disponible | FP4 + adaptadores | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. La unica comparacion documentada es interna, entre el base reparado con y sin el adaptador Resurface.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo solo declara ingles y no se han auditado sesgos.
- Riesgo de alucinacion: no evaluado de forma independiente. La tarea CONFIRM mide recall de seis digitos, no veracidad general.
- Contaminacion de datos: la model card advierte que WikiText-2 validacion/test y la familia CONFIRM tuvieron exposicion previa en el proyecto; no son holdouts limpios. La contaminacion del preentrenamiento no esta auditada.
- Limitacion de contexto: 4K tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitacion de idioma: solo ingles declarado.
- Licencia: mixta y potencialmente restrictiva. Los pesos base son Apache 2.0, pero el adaptador de runtime es GPL 3.0; el uso comercial debe revisar LICENSES.md antes de integrar el adaptador.
- Ausencia de kernel FP4 residente: la inferencia nativa expande los pesos a FP16, por lo que el ahorro de almacenamiento no se traduce necesariamente en ahorro de VRAM ni en mayor throughput.
- Adaptadores no intercambiables: los adaptadores de otras variantes de la familia Mamb2_8B_Recall no son compatibles con este modelo.
- Madurez: 3 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- Runtime propio: requiere el bundle `release/`; no hay integracion documentada con frameworks de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EndlessChasing/Mamb2_8B_FP4_Recall
- Licencias del bundle: https://huggingface.co/EndlessChasing/Mamb2_8B_FP4_Recall/blob/v0.1.0-fp4g16-repaired-s16-resurface/LICENSES.md
- Modelo base: https://huggingface.co/nvidia/mamba2-8b-3t-4k
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext (revision b08601e04326c79dfdd32d625aee71d232d685c3)
