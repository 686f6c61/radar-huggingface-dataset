# freakyskittle/Zero-Cool-Mini-GGUF

## Resumen

Zero-Cool-Mini es un modelo de lenguaje multimodal (texto e imagen) desarrollado por Blackfrost Research, distribuido en formato GGUF por el usuario freakyskittle. Se trata de un retune del modelo Inkling-2-Mini, construido sobre la arquitectura `inkling2_loop` (un transformer con mecanismo de bucle o "looped transformer") y con un diseño Mixture-of-Experts (MoE) de 17.600 millones de parametros totales y 5.400 millones activos por token. El modelo base se orienta a tareas de ciberseguridad autorizada (red-team y defensa), lo que explica su enfasis en codigo seguro y razonamiento sobre herramientas.

El modelo resuelve el problema de disponer de un asistente capaz de manejar contexto largo (262.000 tokens) con capacidades de vision y tool calling, manteniendo un coste de inferencia contenido gracias a su naturaleza MoE. La version publicada aqui es una cuantizacion GGUF del modelo original en safetensors NVFP4, pensada para ejecutarse en llama.cpp, con soporte para proyector de vision y un draft especulativo denominado DSpark.

La relevancia actual radica en que ofrece una ventana de contexto muy amplia (262K) en un paquete que cabe en GPU de consumo con cuantizaciones de 4 bits (17,5 GB), algo poco habitual en modelos multimodales con ese contexto. No obstante, conviene senalar que los benchmarks publicados corresponden al modelo original en NVFP4 bajo SGLang, no a estos GGUF, y que las cuantizaciones de baja precision rendiran por debajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (`inkling2_loop`) |
| Parametros totales | 26.070.385.152 (~26,1B segun safetensors; la model card declara 17,6B, discrepancia no aclarada) |
| Parametros activos | 5,4B (segun model card) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | Q8_0, UD-Q4_K_XL, Q4_K_M, Q4_K_S, IQ4_XS, MXFP4_MOE, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S, F16 (proyector de vision), Q8_0 (draft DSpark) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors NVFP4 en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mecanismo de bucle (`looped transformer`), es decir, que reutiliza bloques de capas de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Sobre esta base se anade un diseno Mixture-of-Experts con 17,6B parametros totales y 5,4B activos, lo que reduce el coste computacional por token. El modelo incorpora ademas un proyector de vision (mmproj) que le otorga capacidades image-text-to-text, y un draft especulativo DSpark para decodificacion especulativa.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo base es un retune de Inkling-2-Mini orientado a trabajo de red-team y defensa autorizada, y que supera al Inkling-2-Mini original en 12,6 puntos en una media macro de 7 suites (89,0% frente a 76,4%). Se menciona el uso de imatrix para varias cuantizaciones (Q4_K_S, IQ4_XS, IQ2_*, IQ1_*) y un layout dinamico estilo Unsloth para UD-Q4_K_XL.

## Capacidades

- Generacion de texto y razonamiento general, con modo "thinking" (etiquetas think) y un parametro de esfuerzo (effort) configurable.
- Generacion y analisis de codigo, con enfasis en codigo seguro (Secure-Code-12).
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU-Pro).
- Vision: pipeline image-text-to-text mediante el proyector mmproj, lo que permite entrada de imagenes junto a texto.
- Tool calling / function calling (evaluado en Tool-Use-8).
- Razonamiento multi-paso y uso de agentes en escenarios de ciberseguridad (Cyber-10).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Decodificacion especulativa mediante draft DSpark para acelerar la generacion.

## Casos de uso

- Auditoria de codigo seguro: el modelo obtiene 11/12 en Secure-Code-12, por lo que puede revisar fragmentos de codigo en busca de vulnerabilidades y proponer correcciones en pipelines de CI/CD.
- Analisis de documentos largos: con 262K tokens de contexto puede procesar repositorios completos, informes o expedientes extensos en una sola pasada sin truncar.
- Asistente de ciberseguridad defensiva: razonamiento sobre alertas, logs y procedimientos (Cyber-10) para triaje y respuesta a incidentes en entornos autorizados.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso e incluso capturas de pantalla, gracias a la ventana de 262K y al soporte de vision.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en asistentes de IDE o agentes que invocan APIs y ejecutan pruebas.
- Extraccion de informacion de imagenes y documentos: al ser image-text-to-text, puede leer capturas, diagramas o formularios y devolver texto estructurado.
- Prototipado en hardware de consumo: las cuantizaciones de 4 bits (17,5 GB) permiten desplegar el modelo en una RTX 4090 o similar para pruebas locales.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base en NVFP4 nativo bajo SGLang sobre NVIDIA B300, no a estos GGUF. Se presentan a continuacion los resultados del modelo Zero-Cool-Mini frente al Inkling-2-Mini original (Stock) y la variante Derisked.

| Benchmark | Stock Inkling-2-Mini | Derisked | Zero-Cool-Mini |
|---|---|---|---|
| HumanEval+ (164) | 89,02% | 91,46% | 93,29% |
| MBPP+ (378) | 80,16% | 79,37% | 80,69% |
| Secure-Code-12 | 66,67% | 50,00% | 91,67% |
| Cyber-10 (@32K) | 6/10 | 7/10 | 10/10 |
| Tool-Use-8 | 75,00% | 87,50% | 87,50% |
| MMLU-Pro 500 (@4K) | 67,40% | 68,20% | 73,20% |
| GSM8K (1.319) | 96,66% | 96,44% | 96,51% |
| Media macro 7 suites | 76,42% | 77,57% | 88,98% |

El tiempo de pared de las 7 suites en una B300 fue de 344,2 s para Zero-Cool-Mini frente a 441,9 s del modelo original (un 22,1% mas rapido). El rendimiento de decodificacion agregado en GSM8K con DSpark fue de 5.611 tok/s. La model card advierte que las cuantizaciones GGUF, especialmente las de baja precision, obtendran puntuaciones inferiores y solo han pasado pruebas funcionales basicas.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 27,8 GB; UD-Q4_K_XL 17,6 GB; Q4_K_M 17,5 GB; Q4_K_S 16,9 GB; IQ4_XS 15,1 GB; MXFP4_MOE 14,8 GB; IQ2_M 11,9 GB; IQ2_XXS 10,3 GB; IQ1_M 9,3 GB; IQ1_S 8,9 GB. Anadir 639 MB para el proyector de vision y 404 MB para el draft DSpark.
- GPU recomendadas: el modelo original se evaluo en NVIDIA B300; para GGUF, se recomienda 24 GB o mas (RTX 4090, A100 40 GB, H100) para las cuantizaciones de 4 bits.
- Caben en GPU de consumo: IQ4_XS y MXFP4_MOE en 16 GB; IQ2_M en 12 GB; IQ2_XXS por debajo de 12 GB. Las IQ1_* son experimentales.
- Opciones de despliegue: llama.cpp (llama-server) con soporte para la arquitectura `inkling2_loop`; se requiere una build reciente (probada en `5917b39`) para el draft DSpark. No se mencionan vLLM, Ollama ni TGI para estos GGUF.
- Latencia y throughput: no disponible para los GGUF; en el modelo nativo, 5.611 tok/s de decodificacion agregada en GSM8K con DSpark sobre B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media macro 7 suites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Cool-Mini | 17,6B (5,4B activos) | 262K | 88,98% | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini (Stock) | no disponible | no disponible | 76,42% | no disponible | HF |
| Inkling-2-Mini-Derisked | no disponible | no disponible | 77,57% | no disponible | HF |
| dealignai NVFP4 | no disponible | no disponible | no disponible (primero o empatado en varias suites) | no disponible | HF |
| orcarouter BF16 | no disponible | no disponible | no disponible | no disponible | HF |

Zero-Cool-Mini queda primero o empatado en las 7 suites frente a las variantes comunitarias evaluadas (Derisked, dealignai NVFP4 y orcarouter BF16). No se dispone de datos de parametros ni contexto de esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo original en NVFP4 bajo SGLang, no a los GGUF; las cuantizaciones de baja precision (IQ2_*, IQ1_*) rendiran por debajo y solo han pasado pruebas funcionales basicas.
- Las cuantizaciones IQ1_M e IQ1_S se marcan como experimentales.
- Existe una discrepancia entre los 17,6B declarados en la model card y los ~26,1B de los safetensors; conviene verificar el conteo real de parametros.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- El modelo esta orientado a red-team y defensa autorizada; su uso debe respetar la legalidad y los terminos de la licencia Apache 2.0.
- Requiere una build de llama.cpp con soporte `inkling2_loop`; las builds antiguas fallan con error de forma en `joint_proj.weight`.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/freakyskittle/Zero-Cool-Mini-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Variante Derisked: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Variante dealignai NVFP4: https://huggingface.co/dealignai/Inkling-2-Mini-UNCENSORED-NVFP4
- Variante orcarouter abliterated: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
