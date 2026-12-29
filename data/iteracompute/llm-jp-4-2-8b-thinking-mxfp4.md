# IteraCompute/llm-jp-4.2-8b-thinking-MXFP4

## Resumen

IteraCompute/llm-jp-4.2-8b-thinking-MXFP4 es una cuantizacion OCP MXFP4 del modelo llm-jp/llm-jp-4.2-8b-thinking, un modelo de razonamiento bilingue japones/ingles de 8.000 millones de parametros desarrollado por el proyecto LLM-jp del Instituto Nacional de Informatica de Japon (NII). La version original emplea la arquitectura LlamaForCausalLM y se distribuye bajo licencia Apache 2.0; esta variante, publicada por IteraCompute el 29 de diciembre de 2026, aplica cuantizacion FP4 con escala E8M0 de grupo 32 mediante el formato compressed-tensors.

El problema que resuelve esta variante es el coste de memoria: los pesos BF16 originales ocupan 16,00 GiB, mientras que la version MXFP4 los reduce a 6,45 GiB (un 59,7% menos), lo que permite ejecutar el modelo en GPU de consumo de 8 a 12 GB en NVIDIA (Blackwell nativo, Ampere/Ada/Hopper con Marlin W4A16) y AMD ROCm. Es relevante porque demuestra la viabilidad de MXFP4 con compressed-tensors para modelos de razonamiento en japones, un idioma historicamente poco cubierto en el ecosistema de cuantizacion.

El modelo conserva en precision BF16 los 196.608 tokens de vocabulario de embed_tokens, el lm_head sin atar y los 65 tensores RMSNorm (3,00 GiB en total), cuantizando solo las 224 matrices lineales del decodificador (3,45 GiB empaquetados) en 32 capas Transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.000 millones (segun nombre del modelo; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (segun comando de ejemplo de vLLM del autor) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo 32, exponente compartido E8M0 de potencia de 2, busqueda MSE de 3 candidatos); tags: 8-bit, fp4, mxfp4, compressed-tensors |
| Idiomas soportados | ingles (en) y japones (ja) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en cuantizacion compressed-tensors (2 shards, 6,93 GB en repo; 6,45 GiB de artefacto medido) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer decoder-only de tipo LlamaForCausalLM de 32 capas y 8.000 millones de parametros, con un vocabulario de 196.608 tokens (embedding y lm_head sin atar) y ventana de contexto de 32.768 tokens. El modelo original llm-jp-4.2-8b-thinking esta preparado para razonamiento explicito con modo de pensamiento (etiquetas think en la model card heredada), orientado a japones e ingles.

La cuantizacion se ha realizado con el formato OCP MXFP4 implementado en compressed-tensors: cada grupo de 32 pesos comparte un exponente E8M0 (potencia de 2) elegido mediante una busqueda MSE de tres candidatos, con mantisa E2M1 de 4 bits. Se cuantizan 224 matrices lineales del decodificador (3,45 GiB empaquetados) y se mantienen en BF16 los elementos sensibles (196.608 entradas de embed_tokens, lm_head y los 65 tensores RMSNorm, 3,00 GiB). La calidad de reconstruccion medida de los pesos es de 18,891 dB de SQNR medio (minimo 17,09 dB, RMSE equivalente del 11,36%), medida sobre 515 tensores de salida frente a la revision 50507747 del modelo base, con verificacion SHA256SUMS y cero valores NaN/Inf. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones e ingles (pipeline text-generation, tag conversational).
- Razonamiento explicito en modo pensamiento mediante etiquetas think (heredado del modelo base thinking).
- Generacion de codigo y resolucion de problemas matematicos: no disponible como capacidad verificada; no consta en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible, no consta en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo thinking facilita cadenas de razonamiento, pero sin documentacion de soporte agentico.
- Capacidades multilingues limitadas de forma explicita a en y ja.
- Inferencia compatible con endpoints y con text-generation-inference segun los tags del repositorio.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno en ja y en con contexto de 32.768 tokens, adecuado para historiales largos de soporte, y cabe en una GPU de consumo de 8-12 GB.
- Asistentes de razonamiento local en escritorio: con 6,45 GiB de pesos cuantizados se integra en aplicaciones de escritorio con GPU discreta de 8 GB, como el ecosistema IteraBot citado por el autor.
- Procesamiento de documentacion tecnica japonesa: resumen y preguntas sobre manuales o normativa en japones, aprovechando el vocabulario de 196.608 tokens y la ventana de 32K.
- Prototipado de investigacion en cuantizacion: sirve como referencia reproducible (notebook de Colab y SHA256SUMS publicados) para evaluar el impacto de OCP MXFP4 con escala E8M0 en modelos de razonamiento.
- Despliegue en infraestructura AMD ROCm: el soporte declarado permite servir el modelo en GPU AMD con vLLM, abriendo casos donde no hay hardware NVIDIA disponible.
- Servicio de inferencia multi-cliente en una sola GPU: con vLLM (gpu-memory-utilization 0.90) se puede servir en una unica tarjeta de 12 GB con gestion de lotes y max-model-len 32768.
- Distillacion o evaluacion comparativa de razonamiento bilingue: util para medir prestaciones de razonamiento en japones frente a modelos cuantizados en BF16 o FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada sin resultados, y la unica metrica publicada es la calidad de reconstruccion de pesos (SQNR medio de 18,891 dB, minimo 17,09 dB, RMSE equivalente 11,36%), que no es un benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,45 GiB de pesos empaquetados a los que hay que anadir la cache KV y el overhead de activaciones; el autor indica que cabe en GPU de consumo de 8-12 GB.
- GPU recomendadas: NVIDIA Blackwell (SM100 o superior, MXFP4 nativo); Ampere, Ada y Hopper con kernels Marlin W4A16; AMD con ROCm. En BF16 el modelo base requeria 1x 24 GB.
- Cabe en GPU de consumo: si, segun el autor en tarjetas NVIDIA RTX de 8-12 GB y AMD ROCm equivalentes.
- Opciones de despliegue: vLLM >= 0.8.5 con compressed-tensors y transformers >= 4.51.0 (comando de ejemplo del autor con --dtype bfloat16, --max-model-len 32768, --gpu-memory-utilization 0.90); tambien etiquetado para text-generation-inference y compatible con endpoints. No se mencionan llama.cpp, Ollama ni TGI con instructivo propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/llm-jp-4.2-8b-thinking-MXFP4 | 8.000 M | 32.768 | OCP MXFP4 (6,45 GiB) | Apache 2.0 | Esta ficha; soporte Blackwell, Marlin W4A16 y ROCm |
| llm-jp/llm-jp-4.2-8b-thinking | 8.000 M | no disponible en la informacion | BF16 (16,00 GiB) | Apache 2.0 | Modelo base; requiere 1x 24 GB |
| IteraCompute/llm-jp-4.2-8b-thinking-NVFP4 | 8.000 M | no disponible en la informacion | NVFP4 | Apache 2.0 | Edicion NVFP4 del mismo autor, enlazada en la model card; datos de tamano no disponibles |
| Otros modelos 8B de razonamiento | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles y japones; no hay garantias de calidad en otros idiomas.
- La cuantizacion FP4 introduce degradacion numerica: SQNR medio de 18,891 dB (RMSE equivalente del 11,36%), que puede afectar a tareas sensibles como matematicas o codigo; no hay benchmarks que cuantifiquen la perdida frente al BF16.
- Riesgo de alucinacion propio de un modelo de 8.000 millones de parametros sin datos de evaluacion publicados.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero se hereda del modelo base y conviene revisar las condiciones aplicables al modelo llm-jp original.
- La compatibilidad de despliegue depende de kernels especificos (Marlin W4A16 en Ampere/Ada/Hopper, soporte nativo en Blackwell, ROCm); en hardware no soportado no hay garantia de ejecucion.
- El repositorio no tiene descargas ni likes en el momento de la consulta y el model-index no respalda resultados de evaluacion.
- El uso de etiquetas think requiere que la plantilla de chat del servidor las gestione correctamente; no se documenta en la informacion disponible como enmascarar el razonamiento intermedio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/llm-jp-4.2-8b-thinking-MXFP4
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Edicion NVFP4: https://huggingface.co/IteraCompute/llm-jp-4.2-8b-thinking-NVFP4
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/50_colab_llm_jp_4_2_8b_thinking_nvfp4_mxfp4.ipynb
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Coleccion de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Plataforma y API de IteraCompute: https://iteracompute.com/ y https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/ y https://apps.microsoft.com/detail/9MT45W3LQC6N
- Verificacion SHA256SUMS: https://huggingface.co/IteraCompute/llm-jp-4.2-8b-thinking-MXFP4/blob/main/SHA256SUMS
