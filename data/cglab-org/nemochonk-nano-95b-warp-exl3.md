# cglab-org/NemoChonk-Nano-95B-Warp-EXL3

## Resumen

NemoChonk-Nano-95B-Warp-EXL3 es una cuantizacion EXL3 de precision mixta por experto, guiada por saliency, del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview. La ha publicado la organizacion cglab-org en Hugging Face el 22 de diciembre de 2026 y reduce el checkpoint oficial de 59 GiB (MXFP4) a 31,0 GiB a unos 2,52 bits por peso, conservando los 512 expertos enrutados de cada capa y sin reutilizar pesos de terceros.

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Mistral 5 con 95,19 mil millones de parametros totales y unos 7 mil millones activos por token (A7B), orientado a generacion de texto, razonamiento, generacion de codigo e invocacion de herramientas. Esta variante cuantizada omite el codificador de vision y el modulo MTP del original para ajustar la huella de memoria.

Su relevancia actual radica en que cabe en una sola GPU de 48 GB o en equipos de memoria unificada de 64 GB (DGX Spark, Strix Halo, Apple Silicon) con una fidelidad de pesos del 97,59 % en similitud coseno frente al checkpoint oficial, y con resultados superiores al checkpoint oficial de 59 GiB en tool calling (92/100 en TEB Hardmode) y en seguimiento de instrucciones (96,0 % en IFEVAL). No obstante, requiere el motor WarpGrid o ExLlamaV3, ya que el formato EXL3 no es compatible de forma nativa con llama.cpp, vLLM ni SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 512 expertos enrutados por capa |
| Parametros totales | 95,19 mil millones (16.070.999.263 en metadatos del Hub de pesos completos) |
| Parametros activos | Aproximadamente 7 mil millones (A7B) |
| Longitud de contexto | 262.144 tokens (segun receta de servicio WarpGrid); 65.536 en la evaluacion |
| Tipos de cuantizacion | EXL3 trellis con precision mixta por experto, ~2,52 bpw (31,0 GiB); lm_head 6,0 bpw, atencion y capas densas 5,0 bpw, primeras y ultimas 4 capas MoE 3,5 bpw, expertos enrutados entre 2,0 y 3,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors con codigo personalizado (EXL3 v1.7.5, codebook mul1) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Mistral con 95,19 mil millones de parametros totales y aproximadamente 7 mil millones activos por token, con 512 expertos enrutados en cada capa MoE y un backbone no MoE de 5,00 mil millones de parametros (embed_tokens, lm_head, atencion, FFN denso y compartido). Esta ficha corresponde exclusivamente al proceso de cuantizacion: no se detallan los datos de entrenamiento del modelo original ni si hubo RLHF o DPO. La variante cuantizada se construye al 100 % a partir de los pesos originales de Mistral, con cero poda de expertos y cero reutilizacion de pesos de terceros.

La receta de cuantizacion emplea EXL3 v1.7.5 con codebook mul1, out_scales automatico y moe_router_bias_space en el espacio de score. La calibracion Hessian usa un conjunto personalizado con un 55 % de contenido de programacion y tecnico (nano_coding_cal.safetensors) para proteger la generacion de codigo, el razonamiento y las trayectorias estructuradas de tool calling. La asignacion de bits por experto se guia por saliency en tres niveles para los expertos enrutados (3,0 bpw los mas salientes, 2,5 bpw los intermedios y 2,0 bpw el suelo, sin expertos por debajo de 1,5 bpw), y se aplican anchos superiores a lm_head (6,0 bpw), atencion y capas densas (5,0 bpw) y las primeras y ultimas cuatro capas MoE (3,5 bpw). Se omite el codificador de vision y el modulo MTP del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, en otros idiomas del modelo base (los idiomas no estan documentados en la ficha).
- Razonamiento de multiples pasos y modo de pensamiento, segun los parametros de evaluacion empleados (--eval-thinking).
- Generacion de codigo y reparacion de codigo, con evaluacion en LCB-150 y CRUXEval.
- Invocacion de herramientas y function calling, evaluado en tool-eval-bench v3.3.1 Hardmode (109 escenarios).
- Seguimiento de instrucciones, evaluado en IFEVAL (96,0 %).
- Conocimiento general y razonamiento academico, evaluado en MMLU-Pro (78,0 %).
- Compatibilidad con servidor OpenAI-compatible mediante WarpGrid (endpoint /v1/chat/completions).
- Sin capacidades de vision ni audio: el codificador de vision se omitio deliberadamente en esta cuantizacion y el checkpoint es solo de texto.

## Casos de uso

- Atendimiento al cliente automatizado con conversaciones multi-turno: el modelo mantiene contexto largo (hasta 262.144 tokens en WarpGrid) y ofrece una buena puntuacion en seguimiento de instrucciones (96,0 % IFEVAL), lo que resulta adecuado para dialogos extensos con politicas estrictas.
- Agentes de generacion de codigo en produccion: el checkpoint soporta invocacion de herramientas y un modo de pensamiento, lo que permite integrarlo en pipelines de CI/CD para revisiones de codigo, generacion de parches o correccion de errores con llamadas a APIs.
- Asistentes de programacion local: con 31,0 GiB cabe en una GPU de 48 GB o en un Mac con 64 GB de memoria unificada, de modo que puede ejecutarse en estaciones de trabajo sin salida a la nube.
- Automatizacion de tareas de oficina con function calling: el rendimiento en TEB Hardmode (92/100) lo hace apto para orquestar herramientas y APIs en flujos de trabajo estructurados, aunque conviene validar los resultados con pruebas propias.
- Razonamiento sobre documentos tecnicos largos: la ventana de 262.144 tokens permite resumir o analizar manuales, especificaciones y repositorios extensos en una sola pasada.
- Investigacion en eficiencia de inferencia: al combinar precision mixta por experto con el motor WarpGrid, sirve como plataforma para experimentar con cuantizacion de MoE en hardware de consumo y para comparar recetas de calibracion.
- Chat de codigo y documentacion tecnica offline: el modelo puede servir como base de un asistente interno sin conexion en entornos con requisitos de privacidad, siempre que se respete la licencia del ecosistema Mistral 5.

## Benchmarks y rendimiento

Todas las pruebas se ejecutaron bajo el mismo entorno de servicio (WarpGrid, --max-slots 4, --max-seq-len 65536) y el mismo arnes; la media ponderada se compone de 35 % programacion (20 % LCB-150 y 15 % CRUXEval), 30 % tool calling (TEB), 25 % razonamiento (MMLU-Pro) y 10 % seguimiento de instrucciones (IFEVAL).

| Modelo | Tamano | Media ponderada | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (n=1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original Nano-95B MXFP4 (512E) | 59,0 GiB | 86,1 | 91/100 (198/218) | 98,0 % | 92,4 % | 82,0 % | 72,0 % |
| NemoChonk-Nano-95B-Warp-EXL3-2.52bpw (esta) | 31,0 GiB | 83,5 | 92/100 (200/218) | 96,0 % | 96,0 % | 78,0 % | 62,0 % |

Fidelidad de pesos frente al checkpoint oficial (similitud coseno ponderada por parametros): 97,59 % sobre el total de 95,19 mil millones de parametros y 99,86 % en el backbone no MoE (5,00 mil millones). Desglose por nivel de tensor:

| Nivel de tensor | Ancho de bits | Similitud coseno | SQNR |
|---|---:|---:|---:|
| lm_head | 6,0 bpw | 0,9997 | 31,64 dB |
| Atencion de borde y FFN denso | 5,0 bpw | 0,9992 | 27,76 dB |
| Capas MoE sensibles (primeras y ultimas 4) | 3,5 bpw | 0,9949 | 19,89 dB |
| Expertos enrutados de saliency alta | 3,0 bpw | 0,9896 | 16,86 dB |
| Expertos enrutados de saliency media | 2,5 bpw | 0,9797 | 13,95 dB |
| Expertos enrutados frios (suelo) | 2,0 bpw | 0,9598 | 11,03 dB |

Rendimiento medido en NVIDIA DGX Spark (GB10, CUDA) con WarpGrid: 55,0 tok/s de mediana en decodificacion de un solo usuario (pico de 57,0 tok/s), 34,2 tok/s por flujo con concurrencia c=4 (~137 tok/s agregados) y un tiempo de carga del modelo de ~11 s desde NVMe.

## Requisitos de hardware

- VRAM estimada: 31,0 GiB de pesos en el formato EXL3 de ~2,52 bpw, a los que hay que anadir el espacio de cache KV y los buffers del motor; los resultados publicados indican que cabe comodamente en una GPU de 48 GB o en equipos con 64 GB de memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (GB10), placas con 48 GB o mas (A6000, L40S, A40), Apple Silicon de 64 GB o mas y AMD Strix Halo con memoria unificada. Las GPU de 24 GB no tienen capacidad suficiente para el checkpoint completo.
- Segmento de consumo: no cabe en tarjetas de consumo de 24 GB; en estaciones de trabajo con 48 GB o en equipos Apple de 64 GB es viable.
- Opciones de despliegue: WarpGrid (recomendado, con kernels CUDA, ROCm y Metal), ExLlamaV3 (exllamav3 >= 1.7.5) y TabbyAPI con backend ExLlamaV3. llama.cpp (solo GGUF), vLLM y SGLang no soportan de forma nativa el formato EXL3 trellis con codebook mul1.
- Latencia y throughput: 55,0 tok/s de mediana en decodificacion de un solo usuario (pico de 57,0 tok/s) en DGX Spark; 34,2 tok/s por flujo con cuatro flujos concurrentes (~137 tok/s agregados); carga del modelo en ~11 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media ponderada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistralai/NemoChonk-Nano-95B-A7B-Preview (MXFP4 oficial) | 95,19 B (A7B) | No disponible | 86,1 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-Warp-EXL3-2.52bpw (esta) | 95,19 B (A7B) | 262.144 tokens (WarpGrid) | 83,5 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras alternativas de MoE de ~100 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos cuantizados comparables en la informacion facilitada; la unica referencia directa es el checkpoint oficial MXFP4 del que deriva.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos conocidos del modelo base o de la cuantizacion; se recomienda auditar antes de desplegarlo en produccion.
- Riesgo de alucinacion: es un modelo de generacion de texto sin mecanismos documentados de verificacion; los resultados de MMLU-Pro (78,0 %) y LCB-150 (62,0 %) muestran un margen de error notable en tareas de razonamiento y codigo.
- Limitaciones de contexto e idioma: la ficha no documenta los idiomas soportados; la longitud de contexto de 262.144 tokens solo se ha validado como receta de servicio en WarpGrid, mientras que las evaluaciones se realizaron con 65.536 tokens.
- Restricciones de licencia: se rige por la mistral-5-ecosystem-open-weight-license, que exige revisar los terminos del ecosistema Mistral 5 para el uso comercial; no es una licencia de codigo abierto permisiva estandar.
- Compatibilidad de motores: el formato EXL3 trellis con codebook mul1 no funciona de forma nativa en llama.cpp, vLLM ni SGLang; hay que usar WarpGrid o ExLlamaV3.
- Sin vision ni audio: el codificador de vision y el modulo MTP se omitieron en esta cuantizacion, por lo que el modelo es exclusivamente de texto.
- Precision mixta: los expertos mas frios estan a 2,0 bpw (similitud coseno 0,9598), lo que puede degradar tareas que dependan de esos expertos.
- Exhaustividad de evaluacion: los benchmarks publicados usan conjuntos de solo 50 muestras en CRUXEval, IFEVAL y MMLU-Pro, y 109 escenarios en TEB, por lo que los resultados tienen una varianza considerable.
- Rendimiento medido en un unico entorno (DGX Spark GB10 con WarpGrid); no hay datos de throughput en otras GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md del repositorio): https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp-EXL3/blob/main/LICENSE.md
