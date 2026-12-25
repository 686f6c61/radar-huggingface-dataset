# ggufvault/gemma-4-E2B-i1-GGUF

## Resumen
ggufvault/gemma-4-E2B-i1-GGUF es una cuantizacion GGUF del modelo multimodal google/gemma-4-E2B, orientada a inferencia local con llama.cpp y sus derivados (Ollama, LM Studio, Jan, Open WebUI). El autor de la cuantizacion es ggufvault y el modelo base es Gemma 4 E2B, de Google, con arquitectura Gemma4ForConditionalGeneration para entrada imagen-texto y salida texto (pipeline image-text-to-text / any-to-any).

El repositorio ofrece tres variantes cuantizadas con calibracion iMatrix: IQ4_NL (4,03 GB), IQ4_XS (3,98 GB, recomendada) e IQ3_M (3,80 GB). La cuantizacion emplea un corpus de calibracion estratificado que combina chat multi-turno, tool calling, razonamiento matematico y codigo, lo que permite preservar calidad en tareas conversacionales y de herramientas incluso en 4 bits.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~5 mil millones de parametros en hardware de consumo con apenas ~4,9 GB de VRAM/RAM minimos, manteniendo soporte de vision mediante mmproj y de tool calling nativo mediante plantillas Jinja en llama-server.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 4.647.450.147 (metadatos del Hub); 5,12 B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; la configuracion de ejemplo usa num_ctx 8192 |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Gemma4ForConditionalGeneration, un decoder transformer condicional que admite entrada de imagen y texto (image-text-to-text / any-to-any) y genera texto. La cuantizacion GGUF se ha realizado con llama.cpp y una proyeccion multimodal separada (mmproj) para el componente de vision. Las cuantizaciones usan calibracion iMatrix con proteccion de tensores (perfil sota_protect) sobre el corpus bartowski_v6.

El corpus de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con --chunks 40 y --chunk 512 (~20.480 tokens de calibracion). El objetivo declarado es una mezcla multi-dominio estratificada de chat multi-turno, function/tool calling, chain-of-thought matematico y fragmentos de codigo. El formato de prompt es Gemma 4 Turn Format, con tokens de parada `<turn|>` y `<eos>`; los parametros de muestreo por defecto del modelo base son temperature=1.0, top_p=0.95 y top_k=64. No se proporciona informacion sobre datos de entrenamiento originales, RLHF/DPO ni innovaciones tecnicas adicionales del modelo base.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj.
- Tool calling / function calling nativo en llama-server usando --jinja.
- Generacion de codigo y resolucion de problemas matematicos por el sesgo del corpus de calibracion.
- Chain-of-thought / razonamiento paso a paso.
- Integracion con interfaces OpenAI-compatible (Open WebUI, LM Studio, Jan).
- Soporte multilingue: no disponible (no declarado en la informacion).
- Capacidades de audio: no disponible.

## Casos de uso
- Atencion al cliente multimodal: el modelo gestiona conversaciones multi-turno que incluyen capturas de pantalla o fotos del producto, con una ventana configurada de 8K tokens en los ejemplos de despliegue.
- Extraccion de informacion de documentos escaneados: interpreta facturas o formularios en imagen y devuelve JSON estructurado mediante function calling con --jinja.
- Asistente de codigo local en portatil: con IQ4_XS (~3,98 GB) cabe en GPUs de consumo y permite autocompletado, explicacion de errores y generacion de fragmentos en Python.
- Agente de escritorio con herramientas: llama-swap y Ollama exponen endpoints OpenAI-compatible donde el modelo encadena llamadas a herramientas (clima, calendario, busqueda) sin salir del equipo.
- Clinificacion y anotacion visual en investigacion: procesamiento offline de imagenes medicas o satelitales en entornos sin conexion con requisitos de privacidad estrictos.
- Educacion matematica asistida: el corpus recalibrado con gsm8k favorece la resolucion de problemas aritmeticos paso a paso para tutores locales.
- Prototipado rapido de aplicaciones any-to-any: sirve como backend de demos en LLM Studio o Jan sin coste de API externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita comparaciones cualitativas: IQ4_NL "outperforms Q4_K_S at similar size", IQ4_XS como mejor equilibrio y IQ3_M "outperforms Q3_K_M via importance calibration". No se incluyen valores numericos de MMLU, HumanEval, GSM8K ni de tareas de vision.

## Requisitos de hardware
- VRAM/RAM minima por cuantizacion segun la model card: IQ4_NL ~4,9 GB; IQ4_XS ~4,9 GB; IQ3_M ~4,6 GB. Son cifras de footprint de pesos mas margen; conviene sumar buffer de contexto y el proyector mmproj.
- Cabe en GPUs de consumo con 6-8 GB de VRAM (RTX 3060 8 GB, RTX 4060 Ti 8 GB, RTX 2060 6 GB con IQ3_M y contexto reducido). En RTX 3060 12 GB, RTX 4070/4080/4090 y QUADRO RTX 6000 entra con holgura y contexto ampliado.
- GPUs de centro de datos (A100, H100) quedan sobredimensionadas; utiles solo si se aumentan contexto y lote.
- Despliegue: llama-mtmd-cli (vision CLI), llama-server con --jinja, Ollama (Modelfile de ejemplo con num_ctx 8192, temperature 0.7), LM Studio, Jan, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada. En hardware de consumo de 8 GB se espera una generacion interactiva con el modelo de ~4 GB, pero no hay cifras confirmadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-i1-GGUF (este) | ~5,12 B / 4,65 B segun Hub | no disponible (ejemplo 8192) | Si (mmproj) | apache-2.0 | GGUF, llama.cpp/Ollama/LM Studio |
| google/gemma-4-E2B | ~5,12 B | no disponible | Si | apache-2.0 | Pesos originales en el Hub |
| ggufvault/gemma-4-E2B-GGUF | ~5,12 B | no disponible | Si (segun mmproj) | apache-2.0 | GGUF con K-Quants Q8_0/Q6_K/Q5_K_M/Q4_K_M |

No se dispone en la informacion proporcionada de comparativas con otros modelos multimodales de tamano similar (por ejemplo, de otras familias) ni de resultados de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion del modelo; dado que procede de Gemma 4, es esperable sesgo heredado del modelo base en cuanto a idiomas y dominios.
- Riesgo de alucinacion: presente como en cualquier LLM; las cuantizaciones de 3 bits (IQ3_M) degradan especialmente tareas de razonamiento y matematicas.
- Contexto: la longitud oficial de contexto del modelo base no se declara en la informacion proporcionada; la configuracion de ejemplo limita a 8192 tokens y los parametros de muestreo por defecto incluyen temperature=1.0, que puede producir respuestas creativas en exceso si no se ajusta.
- Vision: requiere cargar el proyector mmproj; si la integracion no lo activa (--mmproj-auto en llama-mtmd-cli), el modelo se comporta solo como texto.
- Licencia: apache-2.0 en los metadatos; el modelo base google/gemma-4-E2B aparece con la misma licencia en este repositorio, aunque conviene verificar las condiciones del repositorio original de Google antes de uso comercial.
- Calibracion: la calidad de las cuantizaciones depende del corpus bartowski_v6 (~20.480 tokens); dominios ajenos (multilingue no europeo, codigo de nicho, imagenes medicas) pueden perder precision frente a K-Quants mas grandes.
- Parametros reportados de forma inconsistente: 4.647.450.147 en metadatos del Hub frente a 5,12 B en la model card; conviene comprobar la cifra real del modelo base para planificar memoria.
- Descargas y popularidad: 4.401 descargas y 0 likes en el momento de la consulta; el repositorio es reciente (creado el 2026-12-14 y actualizado el 2026-12-24) y no cuenta con validacion comunitaria extensa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repo hermano con K-Quants: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa recomendada (IQ4_XS): https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ4_XS.gguf
- Descarga IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/blob/main/gemma-4-E2B.i1-IQ4_NL.gguf
- Descarga IQ3_M: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/blob/main/gemma-4-E2B.i1-IQ3_M.gguf
