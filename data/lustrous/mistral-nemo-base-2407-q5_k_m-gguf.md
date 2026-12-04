# Lustrous/Mistral-Nemo-Base-2407-Q5_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo Mistral-Nemo-Base-2407, el modelo base de 12.200 millones de parametros publicado por Mistral AI en julio de 2024. La cuantizacion ha sido generada por el usuario Lustrous mediante el espacio GGUF-my-repo de ggml.ai, que utiliza llama.cpp para convertir los pesos originales en safetensors al formato GGUF con cuantizacion Q5_K_M. Se trata, por tanto, de un artefacto de distribucion y no de un modelo nuevo: la arquitectura, los datos de entrenamiento y las capacidades son las del modelo original de Mistral AI.

Mistral-Nemo-Base-2407 es un transformer decoder-only denso (no MoE) entrenado desde cero por Mistral AI en colaboracion con NVIDIA, con una ventana de contexto de 128.000 tokens y soporte para nueve idiomas. Su relevancia practica radica en que ofrece un equilibrio poco habitual entre tamano (12B), contexto largo y licencia Apache 2.0, lo que permite uso comercial sin restricciones y despliegue en hardware de gama media mediante cuantizacion.

La version Q5_K_M aqui descrita ocupa aproximadamente 8,7 GB en disco y esta pensada para inferencia local con llama.cpp u Ollama, manteniendo una calidad cercana a la de los pesos originales en bf16 a costa de un ligero incremento en el uso de memoria respecto a cuantizaciones mas agresivas como Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 12.247.782.400 (12,2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo original); el ejemplo de la model card usa `-c 2048` |
| Tipos de cuantizacion | Q5_K_M (esta version); el modelo base admite bf16/fp16 y otras variantes GGUF |
| Idiomas soportados | en, fr, de, es, it, pt, ru, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `mistral-nemo-base-2407-q5_k_m.gguf`); original en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 12,2B parametros, entrenado desde cero por Mistral AI junto con NVIDIA. Emplea atencion con RoPE y una ventana de contexto de 128.000 tokens, lo que lo situa en la gama de modelos de contexto largo dentro de su rango de tamano. No se trata de un modelo MoE: todos los parametros se activan en cada paso de inferencia. La model card del repositorio cuantizado no aporta detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no esta incluida en la informacion proporcionada. Al ser una version *base*, no incorpora ajuste de instrucciones ni alineamiento conversacional.

La innovacion de este repositorio no esta en la arquitectura sino en el pipeline de cuantizacion: la conversion se realizo con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai, aplicando la receta Q5_K_M (cuantizacion de 5 bits con mezcla de bloques K-quant). Esta receta preserva los tensores mas sensibles (embeddings, atencion) con mayor precision y comprime los tensores de las capas MLP, lo que en la practica ofrece una perdida de calidad muy reducida frente a bf16 con un ahorro de memoria de aproximadamente el 60 %.

## Capacidades

- Generacion de texto autoregresiva en modo completado, sin plantilla de instrucciones (modelo base).
- Razonamiento y conocimiento general derivados del preentrenamiento, sin alineamiento conversacional.
- Generacion de codigo y matemeticas a nivel de completado; no esta afinado para seguir instrucciones ni para tool calling.
- Capacidades multilingues en nueve idiomas: ingles, frances, aleman, espanol, italiano, portugues, ruso, chino y japones.
- Procesamiento de contexto largo de hasta 128.000 tokens (sujeto a la memoria disponible y a la configuracion del runtime).
- No incluye vision, audio, modo thinking ni soporte nativo de function calling en esta version base.
- Compatible con `mistral-common` para la tokenizacion y con llama.cpp para la inferencia.

## Casos de uso

- Fine-tuning especifico de dominio: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para SFT o LoRA sobre datos propios (legal, medico, industrial) sin restricciones comerciales.
- Completado de texto y autocompletado en editores: el modelo puede integrarse en un servidor llama.cpp local para sugerencias de continuacion en textos largos gracias a su contexto de 128k.
- Procesamiento de documentos extensos: resumen o extraccion de informacion sobre contratos, informes o articulos que superan los 100.000 tokens en una sola pasada, sin necesidad de chunking.
- Generacion de codigo asistida en pipelines internos: completado de funciones y docstrings en un IDE o en un servicio de CI, ejecutado en GPU de gama media con la cuantizacion Q5_K_M.
- Traduccion y generacion multilingue: cobertura de nueve idiomas para tareas de traduccion tecnica o generacion de contenido localizado, con especial solidez en pares en-fr/de/es.
- Base para clasificacion y etiquetado por embeddings: uso de las representaciones internas del modelo para tareas de clustering o recuperacion (RAG) en dominios especializados.
- Prototipado de investigacion en contexto largo: experimentos de evaluacion de modelos sobre ventanas de 64k-128k tokens en una unica GPU de 24 GB.
- Despliegue en entornos con requisitos de soberania de datos: inferencia 100 % local con llama.cpp u Ollama, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas, y los benchmarks del modelo original (mistralai/Mistral-Nemo-Base-2407) no se han proporcionado en esta ficha. No se deben asumir cifras de MMLU, HumanEval o GSM8K sin consultar la documentacion oficial de Mistral AI.

## Requisitos de hardware

- VRAM estimada para esta cuantizacion Q5_K_M: en torno a 9-10 GB para los pesos, mas overhead de contexto KV. Con contexto de 8k-16k, un total de 11-13 GB es realista; con contexto de 128k el consumo de KV cache crece de forma significativa y puede superar los 30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para contexto largo, RTX 4080/4070 Ti Super (16 GB) para contexto moderado, A100/H100 para despliegues con contexto completo o multiples usuarios.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para contexto corto (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB).
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, y potencialmente vLLM si se convierte a un formato compatible (el tag del repo indica `vllm`, aunque el artefacto es GGUF y la model card solo documenta llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Mistral-Nemo-Base-2407 (este repo, Q5_K_M) | 12,2B | 128k | Apache 2.0 | GGUF | Modelo base, sin alineamiento |
| Mistral 7B v0.3 | 7,2B | 32k | Apache 2.0 | safetensors, GGUF | Menor contexto, menor capacidad |
| Llama 3.1 8B | 8,0B | 128k | Llama 3.1 Community License | safetensors, GGUF | Contexto equivalente, licencia con restricciones |
| Qwen2.5 14B | 14,7B | 128k | Apache 2.0 | safetensors, GGUF | Mayor tamano, multilingue amplio |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo *base*, no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno; para uso conversacional requiere fine-tuning o el uso de la variante instruct.
- Riesgo de alucinacion inherente al preentrenamiento: puede generar afirmaciones plausibles pero falsas, especialmente en dominios especializados.
- Sesgos potenciales heredados de los datos de preentrenamiento, sin filtrado por alineamiento (no hay RLHF en la version base).
- La ventana de 128k tokens es teorica; el rendimiento practico puede degradarse en contextos muy largos y el consumo de memoria KV crece linealmente con el contexto.
- La cuantizacion Q5_K_M introduce una perdida de calidad pequena pero no nula frente a bf16; no recomendada para evaluaciones de referencia que requieran maxima fidelidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar los terminos del modelo original en mistralai/Mistral-Nemo-Base-2407, ya que el repositorio cuantizado hereda las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria de la cuantizacion.
- La fecha de creacion indicada (2026-12-03) es posterior a la publicacion del modelo original, lo que sugiere que el repositorio es reciente y sin historial de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lustrous/Mistral-Nemo-Base-2407-Q5_K_M-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
