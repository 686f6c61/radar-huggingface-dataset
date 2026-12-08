# Lutr0/OpenChoice-v2-Compact-9B-GGUF

## Resumen

OpenChoice-v2-Compact-9B-GGUF es un paquete de servicio cuantizado en formato GGUF derivado de baselabs/elephant-1, un modelo de aproximadamente 8.950 millones de parametros. Lo publica el desarrollador Lutr0 dentro del proyecto OpenChoice, cuyo objetivo no es la generacion de texto libre sino la devolucion de probabilidades calibradas para tres tipos de decisiones: Choice, Score y Noul. Es, por tanto, un modelo de decision orientado a API, no un asistente conversacional.

La variante Compact integra un adaptador LoRA de tipo Path A entrenado sobre decisiones sinteticas generadas internamente, fusionado en el modelo base antes de la cuantizacion. El paquete se distribuye como un GGUF Q4_K_M de 5,99 GiB con embeddings de tokens y tensor de salida en Q8_0, acompanado de un proyector de vision F16 de 876 MiB tomado de Unsloth. La ejecucion esta pensada para CPU, con un consumo maximo de memoria residente reportado de 7,49 GiB.

Su relevancia actual radica en el enfoque: separa la toma de decisiones probabilistica del dialogo generativo, lo que permite integrar el modelo en sistemas que necesitan puntuaciones de confianza en lugar de respuestas en lenguaje natural. El modelo base elephant-1 deriva a su vez de Qwen/Qwen3.5-9B, con lo que hereda parte de su arquitectura y capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (detalle exacto no disponible) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (embeddings de tokens y tensor de salida en Q8_0); proyector de vision en F16 |
| Idiomas soportados | ingles (en) |
| Licencia | other: MIT y Apache-2.0 combinadas (base Apache-2.0, modificaciones de Base Labs MIT, modificaciones de OpenChoice Apache-2.0) |
| Formato de pesos | GGUF (modelo) y F16 GGUF (proyector de vision) |
| Tamano del repo | 7,4 GB |
| Modelo base | baselabs/elephant-1 (finetune) |

## Arquitectura y entrenamiento

El modelo parte de baselabs/elephant-1, que a su vez deriva de Qwen/Qwen3.5-9B, por lo que la arquitectura subyacente es un transformer de aproximadamente 9.000 millones de parametros con capacidad multimodal. Sobre esa base se entreno un adaptador LoRA de tipo Path A con decisiones sinteticas generadas internamente por el equipo de OpenChoice; el adaptador se fusiono en los pesos del modelo base y el conjunto se cuantizo despues a GGUF Q4_K_M. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset sintetico ni si hubo fases de RLHF o DPO.

La innovacion principal no es arquitectonica sino de proposito y empaquetado: el modelo se distribuye como un paquete de servicio que debe mantenerse unido a su manifiesto, proyector y procesador, y se ejecuta a traves del runtime HTTP propio de OpenChoice (con llama.cpp compilado para CPU). El autor advierte explicitamente que una interfaz de chat estandar no reproduce la lectura de decisiones del modelo. La parte de vision emplea un proyector F16 procedente de Unsloth y se valido con cuatro comprobaciones contrafactuales de imagen, todas superadas segun el autor.

## Capacidades

- Devolucion de probabilidades para decisiones de tipo Choice, Score y Noul a traves de la API OpenChoice.
- Procesamiento multimodal de imagenes mediante el proyector de vision incluido (validado con cuatro comprobaciones contrafactuales).
- Ejecucion en CPU como modo principal, con soporte de hilos configurable.
- Compatibilidad con endpoints (tag endpoints_compatible) para integracion en servicios HTTP.
- Capacidad conversacional limitada: el autor indica que no es una release de chat ni de generacion de texto.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Enrutamiento de decisiones en pipelines: el modelo devuelve probabilidades para elegir entre opciones (Choice), lo que permite construir clasificadores de decision con umbrales de confianza calibrados en lugar de reglas heuristicas.
- Puntuacion de alternativas (Score): util para rankear candidatos en sistemas de recomendacion o seleccion de respuestas, usando la salida probabilistica como senal ordenable.
- Deteccion de casos sin decision clara (Noul): permite identificar entradas donde el modelo no debe decidir, derivando a revision humana o a un proceso alternativo.
- Verificacion de imagenes en flujos automatizados: con el proyector de vision incluido, puede evaluar decisiones contrafactuales sobre imagenes, por ejemplo en control de calidad o validacion documental.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con unos 7,49 GiB de memoria residente maxima, encaja en servidores modestos o estaciones de trabajo sin acelerador dedicado.
- Servicio HTTP interno de decision: integrable como microservicio mediante el runtime OpenChoice en el puerto configurado, con peticiones de decision de texto o multimodales.
- Evaluacion comparativa de decisiones sinteticas: su naturaleza probabilistica lo hace util como componente de referencia en experimentos que miden calibracion frente a modelos generativos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| JevBench-231 (tareas publicas legacy congeladas, commit bb05a33) | 202/231 (87,45 %) | sufijo suffix_nc, modo fast2, CPU, cero errores de ejecucion |
| Vision end-to-end (compact v2) | 4/4 comprobaciones contrafactuales superadas | runtime HTTP de OpenChoice |
| Memoria pico residente | 7,49 GiB | benchmark del autor en CPU |

El autor advierte que este resultado no es un compuesto oficial actual de JevBench ni una evaluacion sellada, y que el post-entrenamiento upstream de Base Labs incluyo conjuntos de benchmarks publicos, por lo que las tareas legacy no pueden certificarse como no vistas. El paquete no contiene texto de entrada de benchmarks ni filas de entrenamiento.

## Requisitos de hardware

- VRAM: no aplica en el modo principal; el modelo esta disenado para CPU. El benchmark reporta 7,49 GiB de memoria pico residente, con margen adicional recomendado para otros procesos y entradas largas.
- GPU recomendadas: no se especifican; el runtime documentado usa `--gpu off`. No hay datos de rendimiento en GPU.
- GPU de consumo: no se confirma compatibilidad ni rendimiento en tarjetas como RTX 4090; la informacion disponible no lo cubre.
- Almacenamiento: repositorio de 7,4 GB; el modelo Q4_K_M ocupa 5,99 GiB y el proyector de vision 876 MiB.
- Opciones de despliegue: runtime OpenChoice v2.0.0 con llama.cpp compilado para CPU (`scripts/build_llamacpp.sh cpu`), servidor Python `openchoice.server` con hilos y puerto configurables. No se documenta soporte para vLLM, TGI, Ollama u otros servidores genericos.
- Latencia y throughput: no disponibles; solo se conoce el consumo de memoria y el resultado de JevBench en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenChoice-v2-Compact-9B-GGUF | ~8,95 mil millones | no disponible | Decision probabilistica (Choice/Score/Noul) con vision | MIT + Apache-2.0 | GGUF en Hugging Face, runtime propio |
| baselabs/elephant-1 | no disponible | no disponible | Modelo base multimodal | Apache-2.0 (base) + MIT (modificaciones) | Hugging Face |
| Qwen/Qwen3.5-9B | ~9 mil millones | no disponible | LLM generativo multimodal | Apache-2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos de decision probabilistica) no esta disponible en la informacion proporcionada. Frente a sus antecesores, la diferencia clave es el adaptador de decision y el empaquetado GGUF para CPU, no el tamano ni la arquitectura.

## Limitaciones y advertencias

- No es un modelo de chat ni de generacion de texto: usarlo como asistente conversacional no reproduce su comportamiento previsto.
- El paquete debe mantenerse unido (manifiesto, modelo, proyector y procesador); separar componentes invalida el servicio.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El resultado de JevBench-231 corresponde a tareas publicas legacy y no es una evaluacion oficial ni sellada; el propio autor advierte que el modelo base pudo haber visto esos datos durante el post-entrenamiento.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- Longitud de contexto no especificada, lo que impide planificar entradas largas con garantias.
- La licencia es una combinacion de MIT y Apache-2.0 con terminos adicionales en el fichero LICENSE; conviene revisarla antes de uso comercial.
- El despliegue esta ligado al runtime OpenChoice v2.0.0; no hay evidencia de compatibilidad con servidores de inferencia genericos.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que limita la validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lutr0/OpenChoice-v2-Compact-9B-GGUF
- Repositorio OpenChoice: https://github.com/lutr0/openchoice
- Release v2.0.0: https://github.com/lutr0/openchoice/releases/tag/v2.0.0
- Ejemplos HTTP del runtime: https://github.com/lutr0/openchoice/blob/v2.0.0/README.md#2-send-a-decision-text-or-multimodal-vision
- Recibo de evaluacion JevBench-231: https://github.com/lutr0/openchoice/blob/v2.0.0/results/v2/compact_v2_q4_cpu_jevbench231_receipt.json
- Resultados de vision end-to-end: https://github.com/lutr0/openchoice/blob/v2.0.0/results/v2/vision_e2e_compact_v2.json
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Modelo upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyector de vision (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/blob/main/mmproj-F16.gguf
