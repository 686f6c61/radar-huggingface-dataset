# mradermacher/Qwen2.5-32B-Instruct-SOM-heretic-GGUF

## Resumen

Qwen2.5-32B-Instruct-SOM-heretic-GGUF es la version cuantizada en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-SOM-heretic, un derivado de Qwen2.5-32B-Instruct al que se le ha aplicado una tecnica de eliminacion de rechazos (denominada heretic o abliteration) para reducir la tendencia del modelo a negarse a responder determinadas peticiones. La cuantizacion la firma mradermacher, autor habitual de conversiones GGUF en Hugging Face, y ofrece los tipos de cuantizacion estaticos habituales de la familia K-quant e IQ.

El modelo parte de la arquitectura transformer densa de Qwen2.5-32B-Instruct, con 32.763.876.352 parametros totales y una ventana de contexto nativa de 32.768 tokens en la version original de Qwen2.5 (ampliable mediante RoPE scaling). Al estar liberado en GGUF, esta pensado para inferencia local con llama.cpp, Ollama o herramientas compatibles, no para entrenamiento.

Su relevancia actual radica en dos factores: por un lado, permite ejecutar un modelo de 32B en hardware de consumo con cuantizaciones de 4 bits que ocupan alrededor de 18-20 GB; por otro, el proceso heretic lo orienta a investigacion de seguridad, red-teaming y evaluacion de alineamiento, ambitos en los que interesa un modelo con menos barreras de rechazo. La licencia declarada es Apache 2.0, heredada de Qwen2.5-32B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5-32B-Instruct declara 32.768 tokens nativos; no confirmado para este derivado) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en el repo i1-GGUF |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 (con gating adicional en el modelo base de richardyoung) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer denso de Qwen2.5-32B-Instruct: atencion con RoPE, capas feed-forward con SwiGLU y tokenizer BPE multilingue. Sobre esa base, richardyoung aplico una tecnica de eliminacion de rechazos (heretic / abliteration) que modifica los pesos para reducir la direccion de activacion asociada a las negativas del modelo alineado, sin reentrenar desde cero. La model card del autor original no detalla el dataset ni el numero de tokens usados en ese proceso, por lo que no se dispone de esa informacion.

La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), con conversion a formato HF y vocabulario estandar. Se ofrecen tanto cuantizaciones K-quant clasicas como IQ (IQ4_XS), y existe un repositorio paralelo con cuantizaciones ponderadas/imatrix para mayor calidad a igual tamano. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-32B-Instruct.
- Razonamiento y matematicas a nivel de un modelo de 32B (sin datos de benchmark publicados para este derivado).
- Generacion de codigo y comprension de lenguajes de programacion, segun las capacidades de la base Qwen2.5.
- Soporte de tool calling / function calling (heredado de la base Instruct; no verificado en este derivado).
- Capacidad de agentes y razonamiento multi-paso (heredada de la base; no verificada).
- Multilingue limitado: la model card declara solo ingles, aunque la base Qwen2.5 es multilingue.
- Modo "uncensored"/abliterated: menor tendencia a rechazar peticiones, orientado a investigacion de seguridad.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Red-teaming y evaluacion de alineamiento: el modelo sirve para generar respuestas que un modelo alineado rechazaria, lo que permite a equipos de seguridad estudiar comportamientos no deseados y disenar mejores filtros. Es su uso declarado principal.
- Investigacion en IA: analisis de como la eliminacion de rechazos afecta a la calidad general, la coherencia y la factualidad, comparando con la base Qwen2.5-32B-Instruct.
- Experimentacion local con modelos de 32B: gracias a las cuantizaciones Q4 (18-20 GB), se puede ejecutar en una GPU de consumo de 24 GB o en configuraciones multi-GPU, sin depender de la nube.
- Generacion de codigo en pipelines internos: con Q4_K_M o Q5_K_M y llama.cpp, se integra en flujos de autocompletado o generacion de tests donde no se requiere el filtrado de un modelo alineado.
- Prototipado de asistentes conversacionales: la ventana de contexto heredada de Qwen2.5 permite conversaciones largas; util para demos y pruebas de concepto en local.
- Docencia y cursos sobre seguridad de LLM: permite mostrar en clase como cambia el comportamiento de un modelo tras abliteration, con un coste de hardware asequible.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes, lo que facilita estudios de degradacion de calidad frente a tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas comparativas. Tampoco se aportan datos de perplejidad especificos para estas cuantizaciones; solo se enlaza un grafico generico de comparacion de tipos de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~12,4 GB; Q3_K_M ~16,0 GB; IQ4_XS ~18,0 GB; Q4_K_M ~20,0 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB. Hay que sumar KV cache y overhead del runtime.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido; en 12 GB no cabe con calidad aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. No es compatible directamente con vLLM o TGI en formato GGUF sin conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la GPU, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-SOM-heretic-GGUF (este) | 32,76 B | no disponible | Apache 2.0 | GGUF | Abliterated, solo ingles declarado |
| Qwen2.5-32B-Instruct (base) | 32,76 B | 32.768 tokens (declarado en la base) | Apache 2.0 | safetensors, GGUF | Alineado, multilingue |
| Qwen2.5-32B-Instruct-GGUF (otras conversiones) | 32,76 B | 32.768 tokens | Apache 2.0 | GGUF | Sin abliteration, misma arquitectura |
| Modelos abliterated de 32B (p. ej. derivados heretic de otras familias) | ~32 B | variable | variable | GGUF | Misma tecnica, distinta base |

La comparativa cuantitativa de rendimiento no esta disponible; no se han publicado benchmarks de este derivado frente a la base ni frente a otras alternativas abliterated.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto; no debe desplegarse en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de 32B; la abliteration puede agravar la generacion de afirmaciones no verificadas al reducir las negativas.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta garantizado aunque la base sea multilingue.
- Licencia: Apache 2.0 segun la model card, pero el modelo base de richardyoung aplica gating y condiciones de uso (investigacion de seguridad, uso lawful); conviene revisar ambas licencias antes de uso comercial.
- Contexto: no se confirma la longitud de contexto efectiva de este derivado; asumir la de la base (32.768 tokens) es una suposicion no verificada.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El repositorio ocupa 224 GB por incluir todas las variantes; descargar solo el archivo necesario.
- Sin datos de benchmarks ni evaluaciones de seguridad publicadas para este derivado concreto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen2.5-32B-Instruct-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-SOM-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen2.5-32B-Instruct-SOM-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-32B-Instruct-SOM-heretic-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Qwen2.5-32B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
