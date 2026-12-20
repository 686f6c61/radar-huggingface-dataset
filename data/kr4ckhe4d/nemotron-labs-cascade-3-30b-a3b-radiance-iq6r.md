# kr4ckhe4d/Nemotron-Labs-Cascade-3-30B-A3B-Radiance-IQ6R

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Radiance-IQ6R es una cuantizacion de 6 bits de los expertos del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario kr4ckhe4d. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador, convertido desde la publicacion original en BF16. El build ocupa 26,2 GB y esta pensado para ejecutarse en GPUs AMD RDNA4 mediante el motor de inferencia Radiance.

La relevancia de esta ficha radica en que el modelo no es una publicacion oficial de NVIDIA, sino una cuantizacion comunitaria orientada a ROCm/AMD que combina expertos en 6 bits con el resto de tensores en int8, manteniendo el LM head, los embeddings, las normas y algunos parametros de Mamba en bf16. El autor reporta mejoras notables de rendimiento frente a llama.cpp en el mismo hardware, aunque con una dependencia critica: requiere un plugin `nemotronh` parcheado que no esta incluido en ninguna release publica de Radiance.

Se trata, por tanto, de un artefacto experimental y muy dependiente de un fork concreto, no de un modelo listo para produccion. La licencia de los pesos es OpenMDW 1.1, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con componentes Mamba-2 y atencion |
| Parametros totales | 30B (segun identificador del modelo) |
| Parametros activos | 3B (segun identificador del modelo) |
| Longitud de contexto | Hasta 256K configurado en `radiance.yaml`; benchmarks a 128K y 244K |
| Tipos de cuantizacion | IQ6R: expertos en 6 bits trellis (`u6`, tcq 16), Mamba-2/atencion/expert compartido en int8 rotado (escala por 128, RTN), LM head/embeddings/normas/Mamba dt/conv taps en bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (pesos); Apache-2.0 para el plugin |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); tokenizer y chat template incluidos en el archivo |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas Mixture-of-Experts con bloques Mamba-2 y atencion, segun se deduce de los tensores mencionados en la model card (Mamba-2 in/out, atencion, expert compartido, Mamba dt, conv taps). El modelo base fue desarrollado por NVIDIA y publicado como nvidia/Nemotron-Labs-Cascade-3-30B-A3B.

Esta cuantizacion concreta aplica una receta de calibracion mixta: los expertos enrutados (up y down) se cuantizan a 6 bits con trellis (`u6`, tcq 16), rotacion FWHT y GPTQ contra datos de calibracion; Mamba-2 in/out, atencion y el experto compartido pasan a int8 rotado con una escala por cada 128 elementos (RTN); el LM head, los embeddings, las normas, el parametro dt de Mamba y los conv taps se mantienen en bf16 tal como se publicaron. Los expertos tienen un ancho de 1.856, que el plugin rellena con ceros hasta 1.920 al cargar.

La calibracion se realizo con 303 conversaciones del dataset HuggingFaceH4/no_robots (licencia CC-BY-NC-4.0), renderizadas con la plantilla de chat de Cascade, aproximadamente 91.000 tokens en total. Estos datos solo se usaron para ponderar el error de cuantizacion y no se almacenan en el archivo. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo chat, con plantilla de chat incluida en el archivo `.rad`.
- Modo de razonamiento ("thinking") activable o desactivable por peticion; por defecto desactivado en la configuracion de referencia.
- Llamada a herramientas (tool calling) y llamadas a herramientas en paralelo, expuestas a traves de las APIs compatibles con OpenAI y Anthropic de Radiance.
- Contexto largo: el autor reporta recuperacion de 5 hechos en un prompt de 244.000 tokens (5/5) y prefill funcional a 244K.
- Generacion multi-stream: la configuracion de referencia soporta 4 secuencias en paralelo.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 256K configurado, con recall verificado a 244K), lo que permite mantener historial extenso de cliente y documentos de soporte en la misma ventana sin truncar.
- Procesamiento de documentos largos: con 244K tokens de contexto y un prefill de 7.316 tok/s en el hardware de referencia, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o bases de conocimiento extensas.
- Agentes con tool calling en pipelines internos: el soporte de llamadas a herramientas en paralelo a traves de las APIs OpenAI y Anthropic permite integrarlo en flujos de automatizacion donde el modelo decide que herramientas invocar en cada paso.
- Despliegue en estaciones de trabajo AMD: el build esta optimizado para GPUs RDNA4 (RX 9070 XT 16 GB + Radeon AI PRO R9700 32 GB, o una sola R9700 de 32 GB), lo que lo hace util en entornos con hardware AMD donde no hay CUDA.
- Servicio de generacion de codigo con requisitos de privacidad: al ejecutarse localmente via Radiance con API compatible con OpenAI, puede desplegarse en infraestructura propia sin salida a la nube, siempre que se asuma el riesgo de la dependencia del plugin parcheado.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye receta (`cascade3-iq6r.recipe`), scripts y resultados en bruto, por lo que sirve como caso de estudio reproducible de cuantizacion mixta 6/8 bits con metricas KLD frente a Q8_0 y Q4_K_M.
- Inferencia de alto rendimiento en paralelo: con 443 tok/s agregados en 4 streams en el hardware de referencia, es viable para cargas de generacion concurrente en entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

Resultados medidos por el autor en RX 9070 XT 16 GB + Radeon AI PRO R9700 32 GB (RDNA4), Radiance en ambas tarjetas (tensor parallel 2) frente a llama.cpp dividido por capas. Contexto 128K, greedy, thinking desactivado, medido desde el cliente.

| Metrica | Este build (IQ6R, dos tarjetas) | llama.cpp Q8_0 | llama.cpp Q4_K_M |
|---|---|---|---|
| Decode (tok/s) | 165 | 105 | 125 |
| Prefill, prompt de 8K (tok/s) | 14.150 | 4.885 | 5.240 |
| 4 streams en paralelo, total (tok/s) | 443 | 224 | 266 |
| Prefill / decode a 244K tokens (tok/s) | 7.316 / 136 | 2.774 / 80 | no disponible |
| Recall, 5 hechos en prompt de 244K | 5/5 | 5/5 | no disponible |
| KLD frente a Q8_0 (top-20, 32 chats) | 0,029 | referencia | 0,095 |
| Mismo token top que Q8_0 | 95,9% | no disponible | 91,7% |

Datos adicionales reportados por el autor:

- En una sola R9700 (tp 1): 118,6 tok/s de decode, ~10.000 tok/s de prefill a 8K, KLD 0,030.
- Build Radiance de 8 bits: KLD 0,022, pero no cabe en la tarjeta de 16 GB.
- Build de 4 bits (IQ4R-V4, 18,6 GB): KLD 0,045 a 172 tok/s.
- El Q4_K_M de llama.cpp se genero sin imatrix.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,2 GB de pesos; con overhead de contexto y KV cache, se necesita al menos una GPU de 32 GB para tp 1, o dos GPUs que sumen al menos 48 GB para tp 2.
- GPU recomendadas: Radeon AI PRO R9700 32 GB (una sola tarjeta, tp 1) o combinacion RX 9070 XT 16 GB + R9700 32 GB (tp 2). Solo probado en RDNA4 (gfx1201).
- GPUs consumer: no cabe en una GPU consumer de 16 GB en esta cuantizacion; el propio autor indica que el build de 8 bits no cabe en la 16 GB y que el de 4 bits (18,6 GB) tampoco entra en 16 GB.
- Opciones de despliegue: exclusivamente Radiance 2.11.0 con el plugin `nemotronh` parcheado (rama `cascade3-nemotronh`, commit `5d1e9fa9`), en contenedor Docker con ROCm y acceso a `/dev/kfd` y `/dev/dri`. No es compatible con llama.cpp, vLLM, TGI ni Ollama segun la informacion disponible.
- Latencia y throughput: 165 tok/s de decode y 14.150 tok/s de prefill a 8K en la configuracion de dos tarjetas; 118,6 tok/s de decode en una R9700; 443 tok/s agregados en 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode, mismo hardware) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (IQ6R, Radiance) | 30B totales / 3B activos | hasta 256K configurado | 165 tok/s | OpenMDW 1.1 | requiere plugin parcheado |
| llama.cpp Q8_0 del mismo modelo base | 30B totales / 3B activos | 128K en la prueba | 105 tok/s | OpenMDW 1.1 | disponible en llama.cpp |
| llama.cpp Q4_K_M del mismo modelo base | 30B totales / 3B activos | 128K en la prueba | 125 tok/s | OpenMDW 1.1 | disponible en llama.cpp |
| Build Radiance IQ4R-V4 | 30B totales / 3B activos | no disponible | 172 tok/s | OpenMDW 1.1 | 18,6 GB, sin plugin parcheado confirmado |

No se dispone de datos de otros modelos de la misma categoria (MoE de ~30B con ~3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica de un fork: ninguna release publica de Radiance puede cargar este archivo. Se necesita el plugin `nemotronh` parcheado de la rama `cascade3-nemotronh` (commit `5d1e9fa9`) sobre Radiance 2.11.0. Si una version futura de Radiance anade Cascade 3 con nombres de tensor distintos, el archivo puede dejar de cargar.
- Compatibilidad de hardware limitada: solo probado en GPUs AMD RDNA4 (gfx1201) con la imagen 2.11.0. No hay evidencia de funcionamiento en CUDA, NVIDIA ni GPUs AMD anteriores.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible; el modo thinking viene desactivado por defecto.
- Sesgos: no disponibles; no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Idiomas: no se especifican idiomas soportados; no hay garantia de rendimiento multilingue.
- Licencia: los pesos usan OpenMDW 1.1, que debe revisarse antes de uso comercial. El dataset de calibracion (HuggingFaceH4/no_robots) tiene licencia CC-BY-NC-4.0, aunque el autor indica que no se almacena en el archivo.
- Cuantizacion agresiva: los expertos en 6 bits introducen una divergencia medible frente a Q8_0 (KLD 0,029, 95,9% de coincidencia en el token top), aceptable para uso general pero no identica al modelo en BF16.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y no validada por terceros.
- El plugin `nemotronh.so` se distribuye como binario precompilado dentro del repositorio; conviene auditar su procedencia y compilarlo desde la rama indicada si se requiere trazabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kr4ckhe4d/Nemotron-Labs-Cascade-3-30B-A3B-Radiance-IQ6R
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Fork con el plugin parcheado: https://github.com/kr4ckhe4d/radiance/tree/cascade3-nemotronh
- Benchmark completo y scripts: https://github.com/kr4ckhe4d/local-llm-benchmarks/blob/main/cascade3-radiance.md
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/no_robots
