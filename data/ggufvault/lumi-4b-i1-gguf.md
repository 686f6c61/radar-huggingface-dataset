# ggufvault/lumi-4b-i1-GGUF

## Resumen

lumi-4b-i1-GGUF es la version cuantizada en formato GGUF del modelo ceia-research/lumi-4b, un modelo de lenguaje de 3,97 mil millones de parametros especializado en portugues. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con el metodo iMatrix (perfil IQ4_XS), pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de la linea NVIDIA-Nemotron-3-Nano-4B-BF16 y emplea la arquitectura NemotronHForCausalLM (tag `nemotron_h`), con una ventana de contexto maxima declarada de 262.144 tokens. Se ha sometido a continual pretraining y destilacion de conocimiento sobre un corpus que incluye FinePDFs-edu, FineWeb-2, GigaVerbo-v2 y datasets de NVIDIA (Nemotron-CC-v2.1, Nemotron-Pretraining-Specialized-v1.1 y Nemotron-Pretraining-SFT-v1).

Su relevancia radica en ofrecer un modelo conversacional en portugues de tamano compacto (apto para GPU de consumo) con contexto muy largo y soporte de tool calling mediante plantilla ChatML, lo que facilita su integracion en pipelines locales sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (`nemotron_h`) |
| Parametros totales | 3.973.556.832 (3,97B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo ggufvault/lumi-4b-GGUF |
| Idiomas soportados | Portugues (pt) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemotronH (`NemotronHForCausalLM`), la familia hibrida de NVIDIA que combina capas de atencion con capas de estado recurrente (SSM/Mamba) para reducir el coste computacional en contextos largos. El modelo base ceia-research/lumi-4b ha sido entrenado con continual pretraining y destilacion de conocimiento sobre un corpus que mezcla datos web filtrados en portugues (FineWeb-2, GigaVerbo-v2), documentos educativos (FinePDFs-edu) y datasets de NVIDIA (Nemotron-CC-v2.1, Nemotron-Pretraining-Specialized-v1.1 y Nemotron-Pretraining-SFT-v1).

La cuantizacion i1-GGUF aplica cuantizacion no lineal IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, calibrada con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, CoT matematica de GSM8K y codigo Python). La plantilla de chat es ChatML de Qwen, con soporte de modo thinking (etiquetas think) y de tool calling mediante bloques `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional en portugues con plantilla ChatML.
- Razonamiento multi-paso con modo thinking opcional (etiquetas think).
- Soporte de tool calling / function calling mediante JSON en bloques `<tool_call>`.
- Contexto extendido de 262.144 tokens, adecuado para documentos largos y conversaciones multi-turno.
- Capacidad de codigo y matematicas heredada del entrenamiento (calibracion con GSM8K y codigo Python).
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en portugues: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso de cliente, politicas de empresa y documentos de referencia en la misma sesion.
- Asistente local de documentacion tecnica: con contexto de 256K puede ingerir manuales o contratos completos y responder preguntas sin recuperacion externa, ejecutandose en una GPU de consumo gracias a su tamano de 4B.
- Generacion de codigo asistida en IDE: el soporte de tool calling y la calibracion con codigo Python permiten integrarlo en asistentes que invocan herramientas (ejecucion, busqueda, edicion) mediante el formato `<tool_call>`.
- Automatizacion de agentes de bajo coste: el modo thinking y el tool calling lo hacen apto para agentes que encadenan pasos con llamadas a funciones en entornos locales (Ollama, llama.cpp) sin coste de API.
- Procesamiento de documentos largos en portugues: resumen, extraccion de entidades y clasificacion sobre textos extensos aprovechando la ventana de 262K tokens.
- Chatbot embebido en aplicaciones de escritorio: la disponibilidad en formato GGUF con IQ4_XS (repo de 2,7 GB) permite distribuir el modelo en aplicaciones locales con LM Studio, Jan u Open WebUI.

## Benchmarks y rendimiento

La model card incluye graficas de rendimiento en portugues e ingles (`pt_benchmarks.svg`, `en_benchmarks.svg`) copiadas del modelo base ceia-research/lumi-4b, pero no se proporcionan valores numericos concretos en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con IQ4_XS (repo de 2,7 GB); en torno a 4-5 GB con Q8_0.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM (RTX 3050 8GB, RTX 3060, RTX 4060, Apple Silicon con 8 GB unificados).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lumi-4b-i1-GGUF | 3,97B | 262.144 | pt | other | GGUF |
| ceia-research/lumi-4b | 3,97B | 262.144 | pt | other | safetensors (base) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | en (principal) | no disponible | safetensors |
| ggufvault/lumi-4b-GGUF (K-Quants) | 3,97B | 262.144 | pt | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

La comparativa con modelos de otros desarrolladores en portugues de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en portugues; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- La licencia es "other", por lo que es necesario revisar los terminos exactos del modelo base ceia-research/lumi-4b antes de uso comercial.
- Al ser una cuantizacion IQ4_XS, existe una perdida de precision respecto al modelo base en BF16; la calibracion mitiga pero no elimina este efecto.
- Riesgo de alucinacion inherente a modelos de 4B parametros, especialmente en tareas de conocimiento factual extenso.
- El contexto de 262.144 tokens es el maximo declarado; el rendimiento efectivo en contextos muy largos puede degradarse y el consumo de memoria crece con la longitud de la secuencia.
- No se dispone de benchmarks numericos verificables en la informacion proporcionada para validar el rendimiento tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Linea upstream NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
