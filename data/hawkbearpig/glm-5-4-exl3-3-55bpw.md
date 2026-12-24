# HawkBearPig/GLM-5.4-EXL3-3.55bpw

## Resumen

GLM-5.4-EXL3-3.55bpw es una cuantizacion independiente del modelo GLM-5.4 en precision BF16 desarrollado por Z.AI, publicada por el usuario HawkBearPig. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura de bucle ("glm-loop") que reutiliza capas fisicas en una segunda pasada, disenado para tareas de codigo, conversacion y entrada imagen-texto. La cuantizacion emplea EXL3 con precision mixta: 4 bits para 10.560 expertos enrutados y 3 bits para 8.640, lo que da nombre al paquete (3,55 bits por peso en promedio).

El interes de esta ficha radica en que reduce un checkpoint BF16 de gran tamano a un payload estimado de 336 GiB, haciendo viable su despliegue en infraestructura multi-nodo con pesos y cache fragmentados. No obstante, el repositorio se encuentra en estado "build in progress": solo contiene la descripcion de release y la licencia, sin ficheros de pesos, sumas de verificacion ni informe de precision todavia.

La relevancia actual es limitada pero creciente: las tecnicas de cuantizacion de precisión mixta para MoE de gran escala permiten acercar modelos de frontera a entornos de produccion con VRAM restringida, aunque en este caso el modelo aun no es desplegable y requiere un lector personalizado de GLM loop y EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con bucle: 78 capas fisicas de texto, 28 reutilizadas en una segunda pasada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (enrutamiento: 256 expertos por capa dispersa, 8 seleccionados por token) |
| Longitud de contexto | 1.048.576 tokens (objetivo de planificacion, no validado) |
| Tipos de cuantizacion | EXL3 con precision mixta: 4 bits (10.560 expertos) y 3 bits (8.640 expertos); escalas y tensores a precision de origen |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | GLM-5.4 License (categoria "other") |
| Formato de pesos | no disponible (requiere lector personalizado GLM loop y EXL3; el repositorio aun no contiene pesos) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 de Z.AI emplea una arquitectura de mezcla de expertos con una innovacion estructural denominada "glm-loop": dispone de 78 capas fisicas de texto, de las cuales 28 se reutilizan en una segunda pasada, lo que reduce el numero de parametros fisicos frente a una pila equivalente sin bucle. Cada capa dispersa contiene 256 expertos, de los que se seleccionan 8 por token. La atencion, las proyecciones densas y compartidas, el enrutamiento, la normalizacion, los embeddings, la cabeza de salida y la torre de vision se mantienen a precision de origen (BF16).

La cuantizacion se realizo con exllamav3 (proyecto MIT de Turboderp) usando el codebook mul1 y retroalimentacion de error LDLQ. La calibracion empleo 1.440 x 2.048 y 360 x 8.192 tokens, sumando 5.898.240 posiciones, con texto procedente de las ventanas fuente de Ergo EXL3 v2 convertido a tokens de GLM. Las proyecciones down enrutadas se ajustaron sobre activaciones gate y up reconstruidas, y las capas de bucle usan entradas de ambas pasadas. La capa MTP opcional queda excluida. No se dispone de datos sobre el numero total de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas de codigo (el modelo base esta etiquetado como "coding").
- Entrada multimodal imagen-texto (pipeline image-text-to-text, con torre de vision a precision de origen).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistencia de programacion en produccion: el modelo base esta orientado a codigo y el paquete cuantizado reduce el peso a 336 GiB, permitiendo servir generacion de codigo en un cluster multi-nodo con pesos fragmentados.
- Atencion al cliente bilingue (ingles y chino): la ventana objetivo de 1.048.576 tokens permitiria mantener historiales extensos y documentos de referencia en conversaciones multi-turno, aunque el soporte de contexto largo no esta validado.
- Analisis de imagenes con descripcion textual: la torre de vision a precision de origen permite tareas de image-text-to-text, como extraer informacion de capturas o diagramas y generar explicaciones.
- Investigacion sobre cuantizacion de MoE: el paquete documenta una metodologia concreta (EXL3, mul1, LDLQ, calibracion de 5,9 millones de posiciones) y sirve como referencia reproducible para estudiar el impacto de precision mixta en modelos de bucle.
- Evaluacion de precision de cuantizacion: el autor planea comparar la distribucion completa de siguiente token frente a BF16 con KL hacia adelante, acuerdo top-1 y perplejidad, lo que resulta util para validar tecnicas de compresion en entornos de investigacion.
- Despliegue en infraestructura de cuatro nodos: el objetivo de planificacion (1.048.576 tokens con latentes BF16 y pesos/cache fragmentados) encaja en escenarios de inferencia de gran escala donde no cabe una GPU unica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion planificada comparara la distribucion completa de siguiente token frente a BF16 sobre prefijos de texto identicos, reportando KL hacia adelante en nats por prediccion, acuerdo top-1 y perplejidad, pero "no hay resultados de paquete completo todavia".

## Requisitos de hardware

- VRAM estimada: payload de pesos de aproximadamente 336 GiB, mas escalas y tensores a precision de origen; la cache KV y los latentes BF16 anaden memoria adicional no cuantificada.
- GPU recomendadas: no disponible de forma especifica; el objetivo de planificacion son cuatro nodos con pesos y cache fragmentados, lo que apunta a GPUs de centro de datos (A100, H100 o superiores) en configuracion multi-nodo.
- Cabe en GPU de consumo: no disponible; con 336 GiB de pesos no es viable en una unica GPU de consumo.
- Opciones de despliegue: requiere un lector personalizado de GLM loop y EXL3 (exllamav3); no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el soporte en tiempo de ejecucion, la memoria residente y el rendimiento de tareas estan pendientes de validacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-3.55bpw | no disponible (MoE, 256 expertos/capa, 8 activos) | 1.048.576 (objetivo) | EXL3 (lector personalizado) | GLM-5.4 License | Build in progress, sin pesos |
| GLM-5.4-EXL3-4.00bpw | no disponible | no disponible | EXL3 | GLM-5.4 License | Release relacionada del mismo autor |
| GLM-5.4 BF16 (zai-org) | no disponible | no disponible | safetensors/BF16 (inferido) | GLM-5.4 License | Modelo base de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta en estado "build in progress": no contiene ficheros de pesos, sumas de verificacion, lector de referencia ni informe de precision, por lo que no es desplegable actualmente.
- Requiere un lector personalizado de GLM loop y EXL3; no hay soporte confirmado en frameworks estandar de inferencia.
- Las cifras de memoria (336 GiB) y contexto (1.048.576 tokens) son estimaciones de capacidad, no mediciones validadas; el soporte en tiempo de ejecucion y la recuperacion en contexto largo estan sin verificar.
- La cuantizacion a 3 y 4 bits puede degradar la precision respecto a BF16; el propio autor aun no ha publicado metricas de KL, acuerdo top-1 ni perplejidad.
- Idiomas limitados a ingles y chino; no hay soporte declarado de espanol.
- La licencia GLM-5.4 (categoria "other") puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE.md antes de cualquier despliegue productivo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La capa MTP opcional queda excluida del paquete, lo que puede afectar a tecnicas de decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HawkBearPig/GLM-5.4-EXL3-3.55bpw
- Modelo base GLM-5.4 BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Release relacionada GLM-5.4 EXL3 4.00 bpw: https://huggingface.co/HawkBearPig/GLM-5.4-EXL3-4.00bpw
- Calibracion Ergo EXL3 v2: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Proyecto exllamav3: https://github.com/turboderp-org/exllamav3
