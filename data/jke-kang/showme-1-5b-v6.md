# jke-kang/showme-1.5b-v6

## Resumen

ShowMe-1.5B-v6 es un modelo de 1.543.714.304 parametros derivado de Qwen/Qwen2.5-Coder-1.5B-Instruct mediante un ajuste fino LoRA (rango 32, alfa 64) que genera formulas de hoja de calculo en el DSL propio de ShowMe y actua como mecanismo de reparacion guiada por contraejemplos. Lo publica el usuario jke-kang en Hugging Face bajo licencia Apache-2.0 y esta pensado como componente opcional del sistema ShowMe v0.4.0 de Null Labs, desactivado por defecto.

Su funcion concreta es doble: proponer lecturas alternativas de una pregunta sobre una tabla (multi-reading proposal) y, cuando el motor principal de reparacion local en CPU no devuelve candidatos, generar formulas corregidas a partir de los fallos observados contra una tabla de vista previa. El modelo se entrena solo con datos sinteticos procedurales generados por el propio autor (8.000 ejemplos de entrenamiento y 600 de validacion en 30 dominios sinteticos disjuntos), sin datos de benchmarks externos como WikiTableQuestions o DataBench.

Es relevante ahora porque ocupa un nicho muy especifico: la generacion y reparacion de formulas de Excel sobre tablas, y porque documenta de forma inusualmente detallada su procedencia de entrenamiento y su evaluacion ciega sobre el conjunto `eval/repair` de WTQ (161 preguntas). El contexto de entrenamiento esta fijado en `max_len=2560` y los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste fino LoRA rango 32, alfa 64, fusionado en pesos fp16 |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como contexto nativo del modelo; ventana de entrenamiento `max_len=2560` tokens |
| Tipos de cuantizacion | No disponible (el autor solo publica pesos fp16 fusionados; al estar basado en Qwen2 es compatible con cuantizacion GGUF/AWQ mediante herramientas externas, aunque no se documenta) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB; pesos fp16 fusionados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, sin cambios estructurales: el ajuste es un LoRA de rango 32 y alfa 64 con enmascaramiento de perdida solo sobre el turno del asistente, tasa de aprendizaje `2e-4`, batch 4 con acumulacion de gradiente 4, 2 epocas con planificador coseno y semilla 606, ejecutado en una A100-80GB (job `job_166`, con tope de 50 minutos de ejecucion que corto en el paso 520). Se selecciono el checkpoint `step_0247` (0,5 epocas, `val_loss=0.0238`) por su comportamiento en dev, y se fusiono en pesos fp16 independientes (job `job_174`) con 4 de 4 coincidencias exactas en decodificacion greedy frente al adaptador sin fusionar. El modelo base es, a su vez, un coder instruct de Qwen2.5.

Los datos de entrenamiento son 8.000 ejemplos de entrenamiento y 600 de validacion (7.891 y 591 codificados dentro de `max_len=2560`) generados por `scripts/build_training_data_v6.py` sobre 30 dominios sinteticos procedurales (24 de entrenamiento, 6 de validacion retenidos). No se empleo ningun dato de WikiTableQuestions, DataBench ni otros benchmarks externos. El entrenamiento cubre tres tareas: propuesta inicial de multiples lecturas (55% del peso), reparacion multi-turno guiada por contraejemplos con el formato exacto de `showme/repair_neural.py:build_repair_messages` (35%) y abstencion contrastiva fuera de alcance, devolviendo la lista vacia `[]` en lugar de formular consultas coincidentes o codificadas a mano (10%). La salida es un programa en el DSL de ShowMe v0.3, validado con `dsl.validate`, `dsl.to_excel`, `generate.reads_table` y, en los ejemplos de reparacion, `repair_neural.passes_all_tests`. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de formulas en el DSL de ShowMe v0.3 a partir de una tabla y una pregunta en ingles: fechas de calendario, listas con `in`, busquedas de vecinos `next`/`prev`, `group argmax/argmin count`, filtros con `!=` y `not_contains`, y filtros de 2 a 3 condiciones.
- Cobertura de arquetipos especificos de v6: aritmetica entre columnas con `bin +/-`, cabeceras con escala de unidad `(m)` y `(k)`, cadenas formateadas como `'W 3-1'`, `'3rd'` o `'2 p.m.'`, y filtros de vista previa con literales no vistos (`#N/A`, `0`).
- Reparacion multi-turno guiada por contraejemplos: recibe la tabla, la pregunta, las formulas fallidas con su salida real y el valor esperado del usuario en las tablas de vista previa, mas los rechazos previos, y debe devolver solo formulas que pasen todos los tests registrados.
- Abstencion explicita fuera de alcance: devuelve `[]` en lugar de inventar filtros cuando la pregunta cae fuera del DSL (fechas relativas, segundo mayor o menor, rachas, totales acumulados, percentiles, desviacion estandar, correlacion, previsiones, listas top-N, columnas inexistentes).
- Conversacion multi-turno en el formato definido por `build_repair_messages`.
- Capacidades de llamada a herramientas o function calling: no disponible en la informacion proporcionada.
- Uso como agente autonomo o razonamiento multi-paso: no disponible; el modelo opera como generador de una unica expresion DSL por turno dentro de un bucle de reparacion controlado por el sistema anfitrion.
- Capacidades multimodales (vision, audio) o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Generacion asistida de formulas de Excel sobre tablas de negocio: el modelo convierte una pregunta en ingles sobre una tabla en un programa DSL que `dsl.to_excel` traduce a formula de Excel, cubriendo filtros multi-condicion, agrupaciones y busquedas de vecino.
- Reparacion automatica de formulas incorrectas: integrado como respaldo de `make_neural_repair_fallback`, se invoca cuando la reparacion local en CPU agota los candidatos (errores estructurales de varias ediciones, desajustes de escala de unidades, cadenas formateadas, aritmetica entre columnas o pools iniciales vacios).
- Sistemas Q&A tabulares con abstencion segura: para un asistente que responde preguntas sobre hojas de calculo, la cabeza de abstencion evita que el sistema entregue filtros coincidentes por casualidad cuando la pregunta requiere operaciones no soportadas (percentiles, totales acumulados, correlaciones).
- Normalizacion de cabeceras y celdas sucias: los arquetipos de unidades `(m)`/`(k)` y de celdas con formato (`'W 3-1'`, `'3rd'`, `'2 p.m.'`) permiten generar formulas que aplican la conversion de escala o el parseo correcto antes de filtrar o agregar.
- Prototipado local de flujos ofimaticos: con 1,5B parametros y licencia Apache-2.0, cabe en una GPU de consumo y permite iterar sobre pipelines de generacion de formulas sin coste de API ni salida de datos de la organizacion.
- Evaluacion de tecnicas de reparacion neuronal sobre conjuntos sinteticos: el propio autor lo usa como banco de pruebas para comparar reparacion local en CPU frente a reparacion neuronal en el conjunto `eval/repair` del protocolo de WTQ, lo que sirve como plantilla metodologica para otros equipos.
- Cumplimiento documental de trazas de entrenamiento: quienes necesitan modelos con procedencia auditable (datos 100% sinteticos, sin benchmarks contaminantes, checkpoint y semilla documentados) pueden usar este modelo como caso de referencia en revisiones de licencia y reproducibilidad.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion ciega sobre `eval/repair` (job `job_176`): 161 preguntas de test de WTQ sin tocar en 55 articulos, de las cuales 100 tienen referencia ejecutable, con oracle perfecto simulado y aprobacion solo si hay acuerdo en la tabla original y en las 12 copias alteradas. Solo se evaluan las 100 con referencia ejecutable; las 61 restantes no reciben veredicto.

| Sobre las 100 con referencia (`eval/repair`) | Aprobadas | Fallo devuelto | Sin respuesta |
|---|---:|---:|---:|
| 1.5B-v5, detener cuando ninguna respuesta encaja (job `job_172`, base) | 51 | 21 | 28 |
| 1.5B-v5 + reparacion local en CPU (job `job_172`, primario) | 58 | 26 | 16 |
| 1.5B-v5 + reparacion local en CPU -> respaldo ShowMe-1.5B-v6 (job `job_176`) | 61 | 28 | 11 |

El respaldo neuronal se invoco 9 veces (con 2 vistas previas adicionales de seguimiento) y anadio +3 aprobaciones y +2 fallos devueltos frente a la reparacion local en CPU, es decir, +10 aprobaciones y +7 fallos si se compara con detenerse sin reparar. El propio autor califica esta mejora como un intercambio frente a la abstencion, no como una ganancia de seguridad. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp16: 1,543.714.304 parametros implican unos 3,1 GB de pesos, por lo que se necesita del orden de 4 a 5 GB de VRAM contando cache KV a 2.560 tokens de contexto (estimacion a partir del tamano del repo; no se publica una medicion de VRAM).
- Cuantizacion a 8 bits reduce la huella a unos 1,6 GB y a 4 bits a menos de 1 GB, lo que lo hace ejecutable en CPU con llama.cpp u Ollama, aunque el autor no documenta cuantizaciones publicadas.
- GPUs recomendadas: el entrenamiento y la evaluacion con GPU se hicieron en una A100-80GB; para inferencia basta con cualquier GPU de consumo con 6 GB o mas de VRAM, como RTX 3060, RTX 4060 Ti o superiores, y cabe con holgura en una RTX 4090.
- Cabe en GPU de consumo, y tambien en un portatil moderno si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo esta marcado como `text-generation-inference` y `endpoints_compatible`), endpoints compatibles de Hugging Face, y llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles. La evaluacion se hizo con `k=6`, decodificacion greedy mas 8 muestras adicionales con `T=0.8`, semilla 0 reiniciada por llamada, en modo determinista sobre CPU, sin cifras publicadas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v6 (jke-kang) | 1,5B | ventana de entrenamiento 2.560 tokens | 61/100 aprobadas como respaldo de reparacion en `eval/repair` | Apache-2.0 | Hugging Face, 0 descargas, 0 me gusta |
| ShowMe-1.5B-v5 (jke-kang) | 1,5B | no disponible | 58/100 con reparacion local en CPU sobre las mismas propuestas iniciales | Apache-2.0 | Hugging Face (enlazado desde la model card de v6) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1,5B | 32.768 tokens segun ficha estandar de Qwen2.5 (no verificado en la informacion proporcionada) | no disponible en la tarea de formulas; es el punto de partida del ajuste | Apache-2.0 | Hugging Face |

La diferencia frente a v5 no es de tamano ni de arquitectura, sino de cobertura de tareas: v6 se entrena conjuntamente con propuesta inicial, reparacion multi-turno y abstencion de alcance, y se plantea como respaldo opcional en lugar de generador principal.

## Limitaciones y advertencias

- Evaluado con un oracle perfecto simulado, sin estudio con personas: las cifras de 61/100 no reflejan el rendimiento con usuarios reales.
- La evaluacion se ejecuta en el ejecutor Python de ShowMe, no en Excel real; el comportamiento de `dsl.to_excel` en Excel no esta validado por esos resultados.
- 61 de las 161 preguntas de `eval/repair` no tienen referencia ejecutable y no reciben veredicto; el modelo no se ha evaluado en MMLU, HumanEval, GSM8K ni benchmarks generales.
- El respaldo neuronal intercambia abstenciones por respuestas: anadio +3 aprobaciones pero tambien +2 fallos devueltos, y +10 aprobaciones / +7 fallos frente a no reparar. No es una ganancia de seguridad.
- La evaluacion de `job_176` se hizo con el adaptador `step_0247` sin fusionar sobre el base en fp16, no con el archivo fp16 fusionado publicado; el autor solo verifico 4 de 4 coincidencias en greedy (job `job_174`), no una equivalencia exhaustiva.
- Solo ingles (`en`) declarado; no hay soporte multilingue documentado, lo que es una limitacion material para usuarios en castellano.
- Tarea acotada al DSL de ShowMe v0.3: preguntas que requieren fechas relativas, segundo mayor o menor, rachas, totales acumulados, percentiles, desviacion estandar, correlacion, previsiones o listas top-N quedan fuera y el modelo debe devolver `[]`.
- Riesgo de alucinacion: el entrenamiento contrastivo de abstencion reduce, pero no elimina, la generacion de filtros coincidentes o codificados a mano, especialmente ante valores escalares tentadores en la tabla.
- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento 100% sintetico puede no representar la distribucion de tablas reales, aunque los datos de preentrenamiento del base pueden incluir tablas publicas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; el modelo base Qwen2.5-Coder-1.5B-Instruct tambien es Apache-2.0.
- Publicacion con 0 descargas y 0 me gusta y sin model card completa (el README en el Hub aparece truncado en la informacion disponible); el soporte de la comunidad es inexistente por ahora.
- Aviso de la model card: el generador principal por defecto de ShowMe v0.4 sigue siendo ShowMe-1.5B-v5 y el motor de reparacion por defecto es la reparacion local AST en CPU; v6 esta desactivado por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- ShowMe-1.5B-v5: https://huggingface.co/jke-kang/showme-1.5b-v5
- Repositorio de ShowMe (Null Labs): no disponible en la informacion proporcionada
- Paper tecnico: no disponible en la informacion proporcionada
- Script de datos de entrenamiento `scripts/build_training_data_v6.py` (commit `bc388e6`, fusionado en `main` como `cf9b30a`): no disponible la URL en la informacion proporcionada
- Protocolo de evaluacion `eval/repair/PROTOCOL.md`: no disponible la URL en la informacion proporcionada
