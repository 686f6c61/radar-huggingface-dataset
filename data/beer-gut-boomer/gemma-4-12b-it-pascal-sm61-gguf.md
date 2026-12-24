# Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-12B-it-Pascal-sm61-GGUF es una conversion cuantizada en GGUF del modelo google/gemma-4-12B-it, publicada por el usuario Beer-Gut-Boomer dentro de la iniciativa "Pascal Factory". Su objetivo no es entrenar un modelo nuevo, sino adaptar la inferencia de un modelo de 11.907.350.576 parametros a GPUs NVIDIA Pascal (sm_61, tier GP104 de 8-16 GB) y a hosts antiguos con AVX1, evitando formatos y operaciones que penalizan especialmente a esa arquitectura (BF16, F16, tensor cores).

La pieza diferencial es el perfil estricto de cuantizacion lineal K-quant: solo Q4_K, Q6_K y Q8_0, con normas y routers en F32, y calibracion con llama-imatrix sobre un corpus de aproximadamente 630.000 tokens orientado a codigo Python/C++17/CUDA sm_61, tool calling y JSON. Esto busca preservar la precision en tareas de codigo y salida estructurada con cero deriva respecto al checkpoint original, sin aplicar LoRA ni RL sobre los pesos base.

Es relevante ahora porque el parque de GPUs Pascal (GTX 1070/1080, GTX 1080 Ti, Quadro P5000, Tesla P40) sigue siendo abundante en entornos economicos y despliegues locales, y las cuantizaciones habituales (IQ*, MXFP4, mixtures con Q3_K/Q5_K) rinden mal en sm_61. Este repo ofrece una alternativa auditada y verificable para esos equipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base google/gemma-4-12B-it, pipeline text-generation; el repo solo documenta el empaquetado GGUF) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de ancho de bits par; F32 en normas y routers) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp y derivados) |
| Tamano del repositorio | 29,4 GB |
| Base | google/gemma-4-12B-it |
| Audicion | PASS en pascal_gguf_audit.py: 0 BF16, 0 F16, 0 IQ*, 0 Q3_K, 0 Q5_K, 0 MXFP4, con SHA256SUMS |
| Uso previsto | Conversacional (tag conversational), text-generation, endpoints compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint google/gemma-4-12B-it, cuya configuracion tecnica detallada no se recoge en la model card aportada mas alla del tamano (11,9 mil millones de parametros) y la tarea de generacion de texto. El repo no documenta capa por capa si el modelo base es un transformer denso, hibrido o MoE; la informacion disponible solo describe el proceso de conversion.

El proceso de Beer-Gut-Boomer es estrictamente de cuantizacion, sin fine-tuning: do_lora = False y cero actualizaciones por gradiente, para evitar olvido catastrofico. Se emplea llama-imatrix con un corpus de calibracion de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA sm_61, 25 % tool_call/JSON, 20 % matematicas y razonamiento, 15 % prosa) para calcular pesos de importancia por activacion y guiar el redondeo de Q4_K y Q6_K. El perfil de cuantizacion es exclusivamente lineal y de ancho par, lo cual alinea block_q4_K (144 bytes, qs[128]) con lineas de cache GPU de 128 bytes y permite unpack en dos operaciones ALU antes de __dp4a, operacion nativa de INT8 en Pascal que compensa la ausencia de tensor cores y el bajo ratio nativo de FP16 (1:64).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Aplicability la base Gemma-4-12B-it, con rendimiento esperado en codigo (Python, C++17, CUDA sm_61) gracias a la calibracion imatrix orientada a codigo.
- Salida estructurada y tool calling en formato tool_call/JSON; el 25 % del corpus de calibracion incide en estos pesos.
- Razonamiento y matematicas: el 20 % del corpus de calibracion cubre esta clase de tareas.
- Ejecucion en hardware Pascal sin tensor cores, mediante operaciones dp4a y cuantizaciones compatibles.
- Compatible con endpoints, segun los tags del repo.
- Capacidades multilingues, vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPUs GP104: GTX 1070/1080 (8 GB) con Q4_K, GTX 1080 Ti (11 GB) con Q6_K y Quadro P5000 (16 GB) con Q8_0, usando llama.cpp o ik_llama.cpp en sm_61; es la via mas directa de explotar el modelo sin depender de tensor cores.
- Asistencia conversacional en estaciones de trabajo antiguas: el tag conversational y el pipeline de texto permiten chat multi-turno en equipos con CPU Ivy Bridge (AVX1) y GPUs Pascal, evita los formatos que no rinden en esas plataformas.
- Generacion de codigo con salida estructurada: la calibracion sobre Python/C++17/CUDA y JSON hace del modelo una opcion razonable para asistentes de programacion que emiten respuestas o tool calls en JSON sobre hardware Pascal.
- Servicios con APIs de herramienta en integraciones de automatizacion: el peso de calibracion en tool_call/JSON permite construir agentes que ejecutan funciones externas en entornos con presupuesto de hardware bajo.
- Prototipado de inferencia economica en entornos educativos: el modelo cabe en 8-16 GB y se ejecuta con llama.cpp, lo que facilita laboratorios con tarjetas de segunda mano y servidores reacondicionados.
- Inferencia fuera de VRAM: mediante PolyStrata (strata-poly) se puede operar en configuraciones con 4-16 GB de VRAM y RAM del host, segun la documentacion del autor.
- Evaluacion y reproducion de cuantizaciones: el repo incluye SHA256SUMS y un script de auditoria que permite verificar la ausencia de tensores prohibidos (BF16/F16/IQ*/Q3_K/Q5_K/MXFP4), util para auditores de modelos y equipos de seguridad de la cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para Q4_K, 11 GB para Q6_K (GTX 1080 Ti) y 16 GB para Q8_0 (Quadro P5000), segun las recomendaciones de la model card por cuadrante.
- GPU recomendadas dentro del perfil: GTX 1070/1080 (8 GB), GTX 1080 Ti (11 GB), Quadro P5000 (16 GB); tambien se mencionan P4, P6000, Tesla P40, GT 1030, GTX 1050 Ti, Quadro P2000/P2200 y P5000 como hardware de la familia sm_61.
- Configuraciones fuera de VRAM: con 4-16 GB de VRAM y RAM del host, el autor menciona PolyStrata (strata-poly) como motor de offload.
- Motores de inferencia: ik_llama.cpp con soporte sm_61, llama.cpp, Pascal-GP102-sFNX-Port y PolyStrata; el repo no confirma compatibilidad explicita con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos de cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Pascal-sm61-GGUF (Beer-Gut-Boomer) | 11.907.350.576 | No disponible | Q4_K, Q6_K, Q8_0 (lineales; sin BF16/F16/IQ*/MXFP4) | Apache 2.0 | GGUF optimizado para Pascal sm_61 y hosts AVX1 |
| google/gemma-4-12B-it | No disponible | No disponible | Segun repositorio original (no verificado) | No disponible en la informacion aportada | Modelo base de Google |
| Cuantizaciones comunitarias estandar de gemma-4-12B-it | 11.9B aprox. | No disponible | IQ*, Q3_K, Q5_K, MXFP4, etc. | Variable | Tuned para Ampere/Hopper con tensor cores y AVX2/AVX-512 |
| No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada | — | — | — | — | — |

## Limitaciones y advertencias

- Sin datos de contexto, idiomas ni arquitectura detallada en la model card; cualquier integracion de produccion debe verificar estos extremos contra el repositorio del modelo base.
- No hay resultados de benchmarks publicados; la calibracion imatrix orientada a codigo y tool call beneficia a esas tareas, pero no se cuantifica la degradacion en otros dominios.
- Al ser una cuantizacion Q4_K/Q6_K/Q8_0 no se elimina el riesgo de alucinacion ni los sesgos del modelo base Gemma-4-12B-it.
- El perfil excluye IQ*, Q5_K y MXFP4; en hardware no Pascal este GGUF puede quedarse sin usar motores optimizados para esos formatos.
- La receta indicada recomienda motores y repositorios propios del autor (sFNX, PolyStrata, scripts de auditoria); conviene auditar la cadena de suministro aunque el repo incluya SHA256SUMS.
- Licencia Apache 2.0 segun los metadatos del Hub, pero la documentacion del autor sobre su pipeline no detalla condiciones adicionales; revisar el repartiro original antes de desplegar comercialmente.
- No se confirma compatibilidad con vLLM, TGI ni Ollama; el despliegue documentado se apoya en llama.cpp/ik_llama.cpp.
- No se indica si el modelo soporta tool calling de forma nativa o si depende del formato JSON emitido tras la calibracion; validar con pruebas antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de arquitectura sm_61 y scripts de auditoria: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion GP104 8-16 GB: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Philosophy paper: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor de nube en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Matriz de motores y modelos: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-105
