# metafloor-ai/manifest-manufacturing-4b-v0.7

## Resumen

`manifest-manufacturing-4b-v0.7` es un adaptador LoRA de tipo PEFT desarrollado por `metafloor-ai` sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especializar al modelo en preguntas y respuestas sobre operaciones de fabricacion, cubriendo ocho areas de planta: planificacion y programacion de la produccion, planificacion de materiales y capacidad, ejecucion en planta, mejora continua y lean, calidad, mantenimiento y fiabilidad, ingenieria de procesos, y rendimiento, coste y huella de la planta. Forma parte de la familia "Manifest v0.7" del autor y es el primer modelo de fabricacion de esa serie (v0.6 no incluia ninguno).

El adaptador ocupa 122 MB y se distribuye como fichero safetensors compatible con la libreria `peft`, por lo que requiere cargar el modelo base Qwen3.5-4B (aproximadamente 4.000 millones de parametros) para funcionar. Segun la model card, mejora en +5,3 puntos (+15 %) al modelo base en un conjunto de 320 preguntas de fabricacion mantenidas fuera del entrenamiento (de 36,3 a 41,7 sobre 100), siendo mejor que el base en el 49 % de las preguntas y peor en el 14 %. Es relevante porque demuestra un flujo de especializacion de bajo coste (1,9 GPU-horas en total, incluida la fase de DPO) para un dominio industrial concreto, aunque el autor advierte que las habilidades generales del modelo base no se han vuelto a evaluar tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B con atencion lineal (flash-linear-attention) |
| Parametros totales | No disponible para el adaptador; modelo base de ~4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el base admite cuantizacion estandar, pero no se documenta en la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA de 122 MB, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 16 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atencion, sobre `in_proj_qkv`, `in_proj_z` y `out_proj` de la atencion lineal, y sobre `gate_proj`, `up_proj` y `down_proj` del MLP. El modelo base Qwen3.5-4B emplea atencion lineal acelerada con kernels de `flash-linear-attention`. El entrenamiento se realizo con transformers 5.5.0 y peft 0.20.0 en bf16, con un coste total de 1,9 GPU-horas.

El proceso consta de tres fases: (1) SFT desde el base sobre 3.883 filas (mas 92 de desarrollo) de preguntas y respuestas de fabricacion, 3,1 millones de tokens por epoca, 2 epocas, learning rate 2e-4, 190 pasos, 0,64 h en una GPU alquilada de 24 GB o mas; (2) SFT continuado sobre las mismas filas durante 2 epocas adicionales con la misma tasa de aprendizaje, 190 pasos, 0,63 h, con perdida de desarrollo final de 1,743; (3) entrenamiento de preferencias con DPO a partir de 686 pares generados por un juez Claude (mejor y peor de 4 respuestas muestreadas del modelo de la fase 2, con una brecha de puntuacion de 1 o mas), beta 0,1, learning rate 4e-5, 1 epoca, 86 pasos, 0,66 h en una RTX 3080 Ti de portatil (16 GB). Tras el DPO, la respuesta preferida gano mas verosimilitud que la rechazada en el 92,7 % de los pares de entrenamiento. Las respuestas de entrenamiento fueron escritas por Claude a partir de escenarios sinteticos generados por codigo; las preguntas de test fueron escritas por DeepSeek, una familia distinta.

## Capacidades

- Generacion de texto y respuesta a preguntas en el dominio de operaciones de fabricacion.
- Razonamiento de escenarios sobre ocho areas de planta: planificacion y programacion, materiales y capacidad, ejecucion en planta, lean y mejora continua, calidad, mantenimiento y fiabilidad, ingenieria de procesos, y rendimiento, coste y huella de planta.
- Modo de razonamiento desactivado por recomendacion del autor: la inferencia debe hacerse con las etiquetas think desactivadas (`enable_thinking=False` en la plantilla de chat).
- Respuestas mas concisas que el modelo base: 2.831 caracteres de media frente a 3.099 del base.
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de consulta para planificadores de produccion: el modelo responde a preguntas de escenario sobre programacion y capacidad cuando se le proporcionan todos los numeros en el enunciado, lo que encaja con el formato con el que fue entrenado.
- Soporte a tecnicos de mantenimiento y fiabilidad: consultas sobre priorizacion de intervenciones o analisis de fallos en planta, siempre que la pregunta incluya los datos numericos relevantes.
- Formacion y onboarding de personal de planta: generacion de explicaciones concisas sobre conceptos de lean, calidad o ingenieria de procesos a partir de escenarios sinteticos.
- Analisis de escenarios de coste y huella: comparacion de alternativas operativas cuando el usuario aporta las cifras de partida, con la advertencia de que los resultados son analisis a verificar y no asesoramiento financiero.
- Base para un asistente interno de documentacion operativa: al ser un adaptador LoRA de 122 MB sobre Apache-2.0, se puede desplegar junto al base Qwen3.5-4B en infraestructura propia sin coste de licencia.
- Prototipado rapido de copilotos de operaciones en entornos de investigacion: el bajo coste de entrenamiento (1,9 GPU-horas) y el formato PEFT facilitan iterar sobre el adaptador con datos propios de planta.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia reproducible de un pipeline SFT + DPO con datos sinteticos y juez automatico para equipos que quieran replicar la metodologia.

## Benchmarks y rendimiento

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95 %) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Manufacturing Q&A (QA-MFG-320) | Qwen3.5-4B | 320 | 36,3 | 41,7 | +5,3 (+4,1 a +6,5) | +15 % | 49 % / 36 % / 14 % |

Las puntuaciones van de 0 a 100. La ganancia es la diferencia media por item sobre las mismas preguntas, con intervalo de confianza del 95 % obtenido por 2.000 remuestreos bootstrap. El conjunto de test consta de 320 preguntas mantenidas fuera del entrenamiento (40 por area de planta), con preguntas, respuestas de referencia y listas de comprobacion escritas por DeepSeek; la correccion la realizo Claude Sonnet con puntuacion de 1 a 10 multiplicada por 10, contexto nuevo por cada nota y sin herramientas. Un 10 % de los items incluia un canary con numeros corrompidos; el juez solo se acepta si, en todas sus ejecuciones, como maximo el 10 % de los canaries obtiene 6 o mas (en este caso, 3,6 %). Todos los modelos respondieron con el modo de razonamiento desactivado, el mismo prompt de sistema y decodificacion greedy. No se han publicado resultados en benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 122 MB y se suma al modelo base Qwen3.5-4B, que en bf16 requiere aproximadamente 8-9 GB de VRAM (estimacion a partir del tamano del base, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en una GPU alquilada de 24 GB o mas para las fases SFT y en una RTX 3080 Ti de 16 GB para el DPO; para inferencia en bf16 se necesita al menos una GPU con 16 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en bf16; con cuantizacion del base a 8 o 4 bits cabria en GPUs de 8-12 GB, aunque el autor no documenta cuantizaciones probadas.
- Opciones de despliegue: carga mediante `peft` + `transformers` (fragmento de codigo incluido en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT sobre un base con atencion lineal conviene verificar compatibilidad con cada servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QA-MFG-320 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-manufacturing-4b-v0.7 | Adaptador LoRA sobre base de ~4B | No disponible | 41,7 | Apache-2.0 | Hugging Face (4 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | 36,3 | Apache-2.0 | Hugging Face |
| Manifest v0.6 (familia anterior) | No disponible | No disponible | No aplica: no existia modelo de fabricacion | No disponible | No disponible |

No se dispone de otros adaptadores especializados en fabricacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas de entrenamiento y la correccion del test las realizo Claude Sonnet, por lo que el juez puede favorecer el estilo de este modelo; las preguntas del test proceden de otra familia (DeepSeek).
- Es la segunda ronda de entrenamiento de preferencias y ambas rondas se evaluaron sobre el mismo test, lo que favorece ligeramente a la que obtuvo mayor puntuacion (la ronda 1 logro +4,8).
- Solo se ha evaluado en conjuntos de test propios construidos con los mismos motores que los datos de entrenamiento (flujos aleatorios separados); no hay resultados en benchmarks publicos.
- Las habilidades generales (chat, codigo, matematicas, otros dominios) no se evaluaron tras el ajuste y pueden ser inferiores a las del modelo base.
- Los escenarios de entrenamiento son sinteticos: los numeros son hipoteticos y nunca cifras reales de empresas. Sus resultados deben tratarse como analisis a verificar y no como asesoramiento financiero, legal u operativo.
- Solo soporta ingles.
- Requiere estado de razonamiento desactivado y el prompt de sistema exacto con el que fue entrenado; el autor recomienda incluir en la pregunta todos los numeros de los que dependa la respuesta.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-manufacturing-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
