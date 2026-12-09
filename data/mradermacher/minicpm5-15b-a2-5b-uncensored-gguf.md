# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo mondk/MiniCPM5-15B-A2.5B-Uncensored, publicada por el usuario mradermacher. Se trata de una variante "abliterated" (sin censura) del modelo MiniCPM5 en su configuracion de 15B parametros totales con arquitectura Mixture-of-Experts (MoE) y aproximadamente 2.5B parametros activos por token. El trabajo de mradermacher consiste exclusivamente en la cuantizacion estatica del modelo base, no en el entrenamiento ni en el afinado del mismo.

El modelo resuelve el problema de desplegar un MoE de 15B parametros en hardware de consumo mediante cuantizaciones que van desde Q2_K (5.7 GB) hasta Q8_0 (16.1 GB), pasando por Q4_K_M (9.2 GB), lo que permite su ejecucion en GPUs consumer con 8-16 GB de VRAM. La relevancia actual radica en la combinacion de una arquitectura MoE eficiente en computo (solo 2.5B parametros activos) con la eliminacion de los mecanismos de rechazo del modelo original, un caso de uso demandado por la comunidad para investigacion y generacion de contenido sin restricciones.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque la naturaleza "uncensored/abliterated" del modelo implica consideraciones eticas y de responsabilidad que el usuario debe asumir. El repositorio acumula 2243 descargas y un unico "like", lo que sugiere una adopcion moderada dentro del nicho de modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, derivada de MiniCPM5 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.5B (segun nomenclatura del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repo i1-GGUF |
| Idiomas soportados | Ingles (segun model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base mondk/MiniCPM5-15B-A2.5B-Uncensored es una variante del MiniCPM5 con arquitectura Mixture-of-Experts: 15B parametros totales de los cuales aproximadamente 2.5B se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card del repositorio GGUF no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La caracteristica distintiva es el proceso de "abliteration" aplicado por el autor del modelo base (mondk), que elimina o atenua los mecanismos de rechazo y alineacion del modelo original. No se documentan en la informacion disponible las tecnicas concretas de abliteration empleadas (direction ablation, LoRA quirurgico, etc.) ni el impacto cuantificado sobre capacidades como razonamiento o codigo. mradermacher unicamente realiza la conversion a GGUF y la cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (tag conversational).
- Razonamiento y generacion de contenido sin los filtros de rechazo habituales del modelo original, al ser una variante abliterated.
- Capacidad de ejecucion en CPU y GPU gracias al formato GGUF y a la arquitectura MoE con 2.5B parametros activos.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.
- Soporte de cuantizaciones de alta calidad (Q8_0, Q6_K) y de bajo consumo (Q2_K, Q3_K) para distintos presupuestos de hardware.
- No se documentan capacidades de tool calling, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; el resto de idiomas no esta verificado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente a su version original, comparando tasas de rechazo y calidad de respuesta en tareas controladas, gracias a que se distribuyen ambas variantes.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros del modelo original interferirian; la cuantizacion Q4_K_M (9.2 GB) permite ejecutarlo en una RTX 4090.
- Despliegue local en estaciones de trabajo: con Q4_K_S (8.7 GB) cabe en GPUs consumer de 12 GB o superiores, sirviendo como asistente personal offline sin dependencia de APIs externas.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion estatica mas las imatrix, lo que permite medir la degradacion de perplejidad y calidad entre Q2_K y Q8_0 en un MoE de 15B.
- Prototipado de pipelines conversacionales: la compatibilidad con endpoints y el formato GGUF permiten integrarlo en llama.cpp, Ollama o servidores compatibles con OpenAI para pruebas de concepto rapidas.
- Fine-tuning posterior sobre base abliterated: al estar bajo Apache 2.0 y en safetensors (modelo base), puede servir como punto de partida para ajustes especificos de dominio donde se requiera ausencia de rechazos.
- Analisis de sesgos y contenido danino: util para equipos de seguridad que necesiten generar ejemplos adversarios o estudiar respuestas no filtradas en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Tampoco se documentan mediciones de perplejidad por cuantizacion mas alla del grafico generico de referencia enlazado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 5.7 GB, Q3_K_S 6.7 GB, Q3_K_M 7.3 GB, Q3_K_L 7.9 GB, IQ4_XS 8.2 GB, Q4_K_S 8.7 GB, Q4_K_M 9.2 GB, Q5_K_S 10.5 GB, Q5_K_M 10.8 GB, Q6_K 12.4 GB, Q8_0 16.1 GB.
- Al ser MoE con 2.5B parametros activos, la VRAM necesaria para los pesos es la indicada, pero el estado KV y el contexto anadido dependen de la longitud de secuencia (no documentada).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_S y Q3_K_L; GPUs de 8 GB solo con Q2_K o Q3_K_S.
- Cabe en GPU consumer: si, desde 8 GB de VRAM con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints (tag endpoints_compatible), y potencialmente vLLM/TGI si se convierte el modelo base a safetensors (no verificado para esta variante GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada; al activar solo 2.5B parametros por token, se espera un throughput superior al de un modelo denso de 15B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-GGUF (este) | 15B / ~2.5B | No disponible | Apache 2.0 | GGUF | Variante abliterated, cuantizaciones estaticas e imatrix |
| mondk/MiniCPM5-15B-A2.5B-Uncensored | 15B / ~2.5B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, mismo comportamiento |
| MiniCPM5-15B-A2.5B (original, sin abliterar) | 15B / ~2.5B | No disponible | No disponible | safetensors | Version con alineacion y rechazos intactos |
| Otros MoE consumer (p. ej. variantes Qwen-MoE) | Variable | Variable | Variable | GGUF/safetensors | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Al ser un modelo abliterated, carece de los mecanismos de rechazo del original: puede generar contenido danino, ilegal, sesgado o sexualmente explicito sin filtros, lo que traslada toda la responsabilidad al operador.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) donde la degradacion de calidad es mayor.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior.
- Longitud de contexto no documentada: no es posible planificar aplicaciones de contexto largo sin validacion empirica previa.
- La cuantizacion Q3_K_M esta marcada por el autor como "lower quality"; Q2_K y Q3_K_S implican perdida notable de fidelidad respecto al modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede contravenir politicas de plataformas, legislacion sobre contenido (p. ej. DSA en la UE) o terminos de servicio de proveedores cloud; se recomienda revision legal.
- No hay garantias del autor sobre el proceso de abliteration ni sobre capacidades preservadas (codigo, matematicas, razonamiento); conviene evaluar antes de produccion.
- El repositorio tiene muy baja traccion (1 like) y no cuenta con validacion de la comunidad, lo que reduce la confianza en su calidad frente a alternativas establecidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/mondk/MiniCPM5-15B-A2.5B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
