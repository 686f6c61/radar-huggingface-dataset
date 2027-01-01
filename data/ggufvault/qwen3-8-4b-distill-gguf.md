# ggufvault/Qwen3.8-4B-Distill-GGUF

## Resumen

Qwen3.8-4B-Distill-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo multimodal de 4,66B de parametros derivado de Qwen/Qwen3.5-4B mediante destilacion. Lo publica la organizacion ggufvault, especializada en conversiones GGUF listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y esta disenado para despliegue local en hardware de consumo.

La relevancia de esta ficha es practica: ofrece pesos cuantizados en K-Quants estaticos (Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, con un corpus de calibracion hibrido de chat, tool calling, codigo y chain-of-thought. El objetivo es poner un modelo de razonamiento multimodal de 4B en manos de desarrolladores que no disponen de GPU de datacenter, manteniendo licencia Apache 2.0.

El modelo base declara mejoras notables sobre Qwen3.5-4B en MMLU (0,553 frente a 0,354 en extraccion flexible) a costa de una caida en GSM8K (0,785 frente a 0,850). El repositorio ocupa 10,4 GB e incluye 2.968 descargas acumuladas desde su creacion el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con modulo de vision y proyector mmproj) |
| Parametros totales | 4,66B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp); variantes IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una implementacion de transformer multimodal con torre de vision y proyector de tipo mmproj que permite entrada de imagen y video junto a texto. La plantilla de chat incrustada en los GGUF es ChatML de Qwen con soporte para razonamiento (etiquetas think) y para tool calling, con tokens de parada `<|im_end|>` y `<|im_start|>`. El modelo ilustra el formato multimodal mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y equivalentes para video.

El proceso de entrenamiento del modelo base empero-ai/Qwen3.8-4B-Distill no se detalla en la informacion disponible (no se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO). Si se documenta el proceso de cuantizacion: ggufvault aplico conversion estatica con llama.cpp sobre un corpus de calibracion propio, "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar el comportamiento en conversacion multi-turno, llamada a funciones, matematicas con chain-of-thought y generacion de codigo tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes y video mediante el proyector mmproj (pipeline image-text-to-text), con conteo opcional de imagenes y videos en la plantilla (`add_vision_id`).
- Razonamiento explicito con modo think, activable mediante la plantilla de chat.
- Function calling y tool calling con formato JSON delimitado por `<tool_call>`.
- Razonamiento matemático con chain-of-thought.
- Generacion de codigo, incluida la respuesta en contexto de instrucciones tipo Python.
- Capacidad multimilingue limitada al ingles segun el campo `language` de la model card.
- Compatibilidad con inferencia en servidores endpoints-compatible y con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local con vision en escritorio: mediante Ollama o LM Studio, el modelo analiza capturas de pantalla, diagramas o fotografias con el proyector mmproj y responde en conversacion multi-turno, sin enviar datos a terceros.
- Automatizacion de entrada de documentos escaneados: el pipeline image-text-to-text permite extraer campos de imagenes de facturas, formularios o tickets en un flujo de servidor local, clasificando y devolviendo JSON estructurado.
- Agente de automatizacion con tool calling: la plantilla de chat define el bloque `<tools>` y el formato `<tool_call>`, lo que permite integrar el modelo en agentes que consultan bases de datos, APIs internas o ficheros locales.
- Razonamiento matematico asistido: el modelo mantiene un modo chain-of-thought y resultados de GSM8K de 0,785 en exact_match, adecuado para resolver problemas de varios pasos en un entorno educativo o en scripts de verificacion.
- Generacion de codigo en IDE local: los pesos GGUF Q4_K_M o Q5_K_M caben en GPU de consumo y se integran con extensiones de autocompletado o con servidores OpenAI-compatible, incluidas tareas de escritura de instrucciones Python.
- Base para prototipos de investigacion en destilacion: el modelo forma parte de una cadena Qwen3.5-4B -> Qwen3.8-4B-Distill -> GGUF, util para comparar el impacto de la destilacion y la cuantizacion sobre MMLU y GSM8K en un hardware asequible.
- Chatbot de soporte interno con vision: en Open WebUI, el modelo puede revisar capturas de errores y logs en imagen junto a texto, manteniendo la conversacion en ingles dentro de infraestructura on-premise.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base, copiados de empero-ai/Qwen3.8-4B-Distill como referencia previa a la cuantizacion. No se han publicado resultados de benchmarks especificos de los ficheros GGUF en la informacion disponible.

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 3,2-3,8 GB para los pesos (el repo de 10,4 GB incluye todas las variantes); hay que anadir la cache KV y, si se usa vision, la memoria del proyector mmproj y del procesador de imagen.
- VRAM estimada para Q5_K_M: aproximadamente 3,8-4,5 GB; para Q6_K: aproximadamente 4,3-5,0 GB; para Q8_0: aproximadamente 5,5-6,5 GB, siempre segun longitud de contexto empleada.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y en Apple Silicon con 16 GB o mas de memoria unificada. En GPUs de 8 GB son viables Q4_K_M y Q5_K_M con contextos moderados.
- Recomendado para entornos de servidor con A100, H100 o L40S si se busca throughput alto o contextos largos, aunque el tamano de 4,66B hace que no sea necesario.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier servidor compatible con OpenAI endpoints (endpoints_compatible segun los tags del Hub). No se documenta soporte nativo para vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---:|---|---|---|---|
| Qwen3.8-4B-Distill-GGUF | 4,66B | no disponible | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | apache-2.0 | Multimodal, derivado de Qwen3.5-4B; datos MMLU y GSM8K como referencia del base |
| empero-ai/Qwen3.8-4B-Distill | 4,66B | no disponible | safetensors (transformers) | apache-2.0 | Modelo base sin cuantizar; requiere GPU con transformers |
| Qwen/Qwen3.5-4B | 4B | no disponible | safetensors | apache-2.0 | Upstream de la cadena; datos MMLU 0,354 y GSM8K 0,850 en el informe del autor |
| ggufvault/Qwen3.8-4B-Distill-i1-GGUF | 4,66B | no disponible | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M) | apache-2.0 | Misma base, cuantizacion ponderada iMatrix |

Comparativa adicional con modelos de la misma categoria (4B multimodal) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 4B y agravado por la cuantizacion con perdida en Q5_K_M y Q4_K_M.
- El idioma soportado es exclusivamente ingles segun el campo `language`; la calidad fuera del ingles no esta garantizada.
- La caida de GSM8K (-0,065) respecto a Qwen3.5-4B indica que el proceso de destilacion penaliza el razonamiento aritmetico con cadena de pensamiento en ese benchmark.
- Los benchmarks publicados son del modelo base, no de los GGUF cuantizados; el impacto real de cada nivel de cuantizacion sobre MMLU y GSM8K no esta medido en la informacion disponible.
- No se documenta la longitud de contexto; no asumir ventanas superiores a las del modelo base sin verificar la configuracion.
- El uso comercial esta permitido bajo Apache 2.0, pero conviene revisar las condiciones heredadas del modelo upstream Qwen3.5-4B.
- La multimodalidad requiere cargar el proyector mmproj adicional; sin el, la entrada de imagen no funciona.
- La plantilla ChatML y los tokens de parada deben respetarse exactamente; un formato erroneo degrada el comportamiento de tool calling.
- No se documenta si el modelo ha pasado red teaming o filtros de seguridad; su despliegue en aplicaciones de cara al usuario final exige capas adicionales de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Repositorio iQuants: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
