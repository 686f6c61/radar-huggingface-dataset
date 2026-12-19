# mradermacher/openchat-3.5-1210-GGUF

## Resumen

`mradermacher/openchat-3.5-1210-GGUF` es la coleccion de cuantizaciones en formato GGUF del modelo `openchat/openchat-3.5-1210`, un modelo de lenguaje conversacional de 7.241.748.480 parametros (~7,24 B) derivado de Mistral 7B y ajustado mediante C-RLFT (Conditional Reinforcement Learning Fine-Tuning). Lo publica el usuario mradermacher, que genera versiones cuantizadas estaticas del modelo original para su uso con llama.cpp y entornos compatibles con GGUF.

El modelo base esta disenado para conversacion multi-turno en ingles y se entrena sobre una mezcla de datasets conversacionales y de instrucciones (ShareGPT4, Feedback-Collection, OpenOrca FLAN, Capybara, GOAT, Glaive Code Assistant, MetaMathQA, OASST top1 y MathInstruct). La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional de ~7 B en hardware de consumo mediante cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16), manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral 7B, ajuste C-RLFT) |
| Parametros totales | 7.241.748.480 (~7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien disponibles variantes imatrix en el repo i1-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo de ~7,24 B de parametros, derivado de Mistral 7B. El ajuste se realiza con C-RLFT (Conditional Reinforcement Learning Fine-Tuning), una tecnica que aprovecha datos etiquetados con distintos niveles de calidad para condicionar el aprendizaje por refuerzo sin necesidad de un reward model separado. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero lista los datasets empleados: `openchat/openchat_sharegpt4_dataset`, `kaist-ai/Feedback-Collection`, `imone/OpenOrca_FLAN`, `LDJnr/Capybara`, `tiedong/goat`, `glaiveai/glaive-code-assistant`, `meta-math/MetaMathQA`, `OpenAssistant/oasst_top1_2023-08-25` y `TIGER-Lab/MathInstruct`.

Esta ficha corresponde a las cuantizaciones GGUF generadas por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que las cuantizaciones ponderadas/imatrix estan en el repositorio `mradermacher/openchat-3.5-1210-i1-GGUF`. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento e instrucciones generales, con datasets de instrucciones y matemeticas en el entrenamiento (MetaMathQA, MathInstruct).
- Generacion y asistencia de codigo, con Glaive Code Assistant en el dataset de entrenamiento.
- Capacidad de seguir instrucciones y mantener contexto conversacional (etiquetas de chat propias de OpenChat).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional en ingles para atencion al cliente: el modelo puede gestionar conversaciones multi-turno con un contexto acotado por la ventana del modelo base (no especificada en la informacion disponible); su ajuste C-RLFT sobre datos conversacionales lo hace adecuado para respuestas naturales en dominios generales.
- Generacion de codigo en entornos de desarrollo: al incluir Glaive Code Assistant en el entrenamiento, puede asistir en autocompletado y explicacion de codigo; su cuantizacion Q4_K_M (4,5 GB) cabe en GPUs de consumo.
- Tutoria y resolucion de problemas matematicos: los datasets MetaMathQA y MathInstruct permiten abordar problemas de aritmetica y algebra de nivel escolar, aunque sin garantia de correccion formal.
- Prototipado de chatbots en local: las cuantizaciones Q4_K_S (4,2 GB) y Q4_K_M (4,5 GB) permiten desplegar el modelo en un portatil con GPU de 6-8 GB o incluso en CPU via llama.cpp.
- Evaluacion de pipelines de cuantizacion: este repositorio ofrece 12 variantes de cuantizacion del mismo modelo, util para comparar calidad (perplejidad) frente a tamano en un mismo checkpoint.
- Investigacion academica sobre C-RLFT: al ser Apache 2.0 y estar disponible en GGUF, permite reproducir y analizar el efecto del ajuste C-RLFT en un modelo de 7 B sin requerir infraestructura de gran escala.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K (2,8 GB) permite ejecutar el modelo en dispositivos con 4 GB de RAM/VRAM, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q3_K_M ~3,6 GB; Q3_K_L ~3,9 GB; IQ4_XS ~4,0 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_S ~5,1 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo de 8 GB (por ejemplo, RTX 3060/4060); Q8_0 requiere ~8 GB o mas; f16 requiere ~16 GB (RTX 4080/4090 o A100/H100).
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q8_0 segun el modelo de GPU; f16 requiere GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (el repo indica `endpoints_compatible` en los tags). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| openchat-3.5-1210-GGUF (este) | ~7,24 B | no disponible | apache-2.0 | GGUF | Hugging Face (mradermacher) |
| openchat/openchat-3.5-1210 (base) | ~7,24 B | no disponible | apache-2.0 | safetensors | Hugging Face (openchat) |
| Mistral 7B (modelo origen) | ~7,24 B | no disponible en la informacion | apache-2.0 | safetensors/GGUF | Hugging Face (Mistral AI) |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets conversacionales de origen web, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de 7 B sin verificacion factual, puede generar afirmaciones incorrectas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`language: en`); la longitud de contexto no se especifica en la informacion disponible. El rendimiento en espanol no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad; el autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended". La variante f16 se etiqueta como "overkill" (16 bpw). No se documentan garantias de estabilidad ni evaluaciones de seguridad para uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/openchat-3.5-1210-GGUF
- Modelo base: https://huggingface.co/openchat/openchat-3.5-1210
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/openchat-3.5-1210-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#openchat-3.5-1210-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor: https://www.nethype.de/
