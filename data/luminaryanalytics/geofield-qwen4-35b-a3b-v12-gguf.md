# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v12-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v12-GGUF es una cuantizacion GGUF publicada por Luminary Analytics sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35B parametros totales y 3B parametros activos por token. La version v12 anade sobre la v11 un ciclo de entrenamiento con RLVR para codigo agentico multi-turno, parada temprana verificada por ejecucion, consolidacion de sueno del flywheel Lumi (resonant-client) y cuantizacion Q8_0 del backbone denso sobre 190 objetivos LoRA (40 de atencion completa, 120 de expertos compartidos y 30 de proyeccion de salida de GatedDeltaNet).

El modelo esta disenado para ejecutarse en una unica GPU de consumo de 24 GB o incluso 16 GB (con Q2_K), manteniendo un modo de razonamiento de 16K tokens y capacidades de codigo, agentes, vision y llamada a herramientas. Su relevancia actual reside en que combina un presupuesto de computo muy bajo por token (3B activos) con resultados declarados por el autor que superan a referencias frontier como o3-mini (high) o DeepSeek-R1 en GPQA-Diamond y AIME, lo que lo posiciona como candidato para despliegues locales de agentes de codigo.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; los datos de benchmarks son los publicados por Luminary Analytics y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet (atencion lineal hibrida) y MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun la nomenclatura del modelo |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible de forma explicita; la model card menciona modo thinking de 16K tokens |
| Tipos de cuantizacion | GGUF Q4_K_M, Q2_K (tambien Q8_0 en el backbone denso durante el entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un Mixture-of-Experts con 3B parametros activos por token que combina capas de atencion completa con capas GatedDeltaNet (atencion lineal con estado delta) y multi-token prediction (MTP). La v12 aplica un ajuste fino con RLVR (Reinforcement Learning with Verifiable Rewards) orientado a codigo agentico multi-turno, con parada temprana verificada por ejecucion para reducir pasos posteriores al exito. Ademas, incorpora un mecanismo denominado Lumi (resonant-client) Flywheel Sleep Consolidation, descrito por el autor como una fase de consolidacion de conocimiento entre iteraciones.

El ajuste se realiza sobre 190 objetivos LoRA: 40 en capas de atencion completa, 120 en expertos compartidos y 30 en la proyeccion de salida de GatedDeltaNet (linear_attn.out_proj). La cuantizacion final emplea Q8_0 para el backbone denso y cuantizacion con imatrix para los tensores MoE, empaquetada en GGUF para llama.cpp. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso DPO o RLHF adicional fuera del RLVR mencionado.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con etiquetas think y presupuesto de 16K tokens.
- Razonamiento matematico avanzado (AIME 2024/2025, GPQA-Diamond).
- Generacion de codigo, incluido codigo algoritmico dificil y tareas de varios ficheros.
- Razonamiento agentico multi-turno con llamadas a herramientas en formato XML nativo de Qwen4.
- Soporte de tool calling / function calling.
- Capacidades de vision (la model card reporta 3/3 en una prueba de vision no detallada).
- Multilingue: no disponible (no se especifican idiomas).
- Multi-token prediction (MTP) para acelerar la decodificacion.
- Modo no-thinking para respuestas rapidas de baja latencia.

## Casos de uso

- Agente de codigo local en estacion de trabajo: con Q4_K_M cabe en una GPU de 24 GB y ejecuta tareas multi-fichero con llamadas a herramientas XML, adecuado para asistentes de IDE que no pueden enviar codigo a la nube.
- Razonamiento cientifico asistido: el modo thinking de 16K y los resultados en GPQA-Diamond lo hacen util para revision de hipotesis y resolucion de problemas de fisica, quimica o biologia en entornos de investigacion con requisitos de privacidad.
- Resolucion de problemas matematicos competitivos: AIME 2024/2025 en el 90% y 73% respectivamente permiten usarlo como tutor o verificador de soluciones en plataformas educativas.
- Automatizacion de pipelines CI/CD: el soporte de parada temprana verificada por ejecucion y el tool calling permiten integrarlo en bucles de correccion de tests y generacion de parches.
- Atencion al cliente tecnica con contexto largo: el modo no-thinking y la velocidad de 200 tok/s en H200 con Q4_K_M lo hacen viable para conversaciones multi-turno en tiempo real.
- Despliegue en portatiles o equipos con 16 GB de VRAM: la variante Q2_K (15,2 GiB) mantiene 96% en GSM8K y 92,68% en HumanEval, adecuada para demos y prototipos sin GPU de datacenter.
- Procesamiento de documentos con vision: la capacidad de vision reportada permite extraer informacion de capturas o diagramas en flujos locales.

## Benchmarks y rendimiento

Datos publicados por el autor (Q4_K_M, una GPU de 24 GB, temp=0.0, modo thinking 16K):

| Benchmark | GeoField v11 | GeoField v12 | Referencia frontier citada |
|---|---:|---:|---|
| GPQA-Diamond (198) | 154/198 (77,78%) | 161/198 (81,31%) | o3-mini (high) 79,7%, o1 75,7%, DeepSeek-R1 71,5% |
| AIME 2024 (30) | 27/30 (90,00%) | 27/30 (90,00%) | o3-mini (high) 87,3%, DeepSeek-R1 79,8% |
| AIME 2025 (30) | 21/30 (70,00%) | 22/30 (73,33%) | DeepSeek-R1 70,0% |
| AIME 24+25 (60) | 48/60 (80,00%) | 49/60 (81,67%) | — |
| LiveCodeBench-v6 (80) Pass@1 / 2-turn | 81,25% / 87,50% | 73,75% / 82,50% | DeepSeek-R1 ~65,9% |
| Suite agentica multi-fichero (16 tareas) | 81,25% pass / 25,0% clean stop | 81,25% pass / 31,25% clean stop | — |

Modo no-thinking, vision y MTP (llama-server nativo C++/CUDA, H200):

| Cuantizacion | VRAM | Velocidad | Vision 3/3 | GSM8K (100) | HumanEval (164) | HardAlgo (24) | LCB-v6 no-think |
|---|---|---:|---:|---:|---:|---:|---:|
| v12 Q4_K_M | 1 GPU 24 GB | 200,62 tok/s | 3/3 | 93,0% | 92,68% | 66,67% | 61,25% |
| v12 Q2_K | 1 GPU 16 GB (15,2 GiB) | 174,54 tok/s | Compatible | 96,0% | 92,68% | 45,83% | 57,5% |

## Requisitos de hardware

- VRAM estimada: Q4_K_M cabe en una GPU de 24 GB; Q2_K cabe en 16 GB (15,2 GiB segun el autor).
- GPU recomendadas: el autor reporta pruebas en H200 para velocidad; para uso local, RTX 4090 (24 GB) o GPUs de 16 GB para Q2_K.
- Cabe en GPU de consumo: si, en RTX 4090 o equivalente de 24 GB con Q4_K_M y en GPUs de 16 GB con Q2_K.
- Opciones de despliegue: llama.cpp (llama-server) es el runtime de referencia; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 200,62 tok/s con Q4_K_M y 174,54 tok/s con Q2_K en H200 con llama-server nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v12 | 35B (56,4B en metadatos) | 3B | no disponible (16K thinking) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | HF |
| DeepSeek-R1 (referencia citada por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| o3-mini (high) (referencia cerrada citada por el autor) | no disponible | no disponible | no disponible | propietaria | API |

La comparativa se limita a las referencias que el propio autor incluye en la model card; no se dispone de datos independientes de Qwen4-35B-A3B ni de los modelos frontier mencionados para completar la tabla.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por Luminary Analytics y no se han verificado de forma independiente; deben tratarse como orientativos.
- No se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles o chino es desconocido.
- La longitud de contexto oficial del modelo base no se indica; solo se menciona un presupuesto de 16K tokens en modo thinking.
- La cuantizacion Q2_K degrada HardAlgo (45,83% frente a 66,67% en Q4_K_M) y LCB-v6 no-think (57,5% frente a 61,25%), por lo que no es recomendable para tareas algoritmicas exigentes.
- El modelo tiene 593 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.
- Riesgo de alucinacion no cuantificado; no hay informes de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene condiciones propias que deben verificarse antes de redistribuir.
- El nombre del repo (35B-A3B) y los metadatos del Hub (56,4B parametros totales) no coinciden; conviene confirmar el tamano real antes de planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v12-GGUF
- Codigo y benchmarks: https://github.com/LA-Rich/GeoField
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
