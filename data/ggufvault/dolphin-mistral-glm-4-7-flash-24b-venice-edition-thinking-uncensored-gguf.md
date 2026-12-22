# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF es la version cuantizada en formato GGUF (Q6_K) del modelo DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored, publicada por el usuario ggufvault. El modelo original es un fine-tune de dphn/Dolphin-Mistral-24B-Venice-Edition, a su vez derivado de la familia Mistral 24B, y combina destilacion de razonamiento de GLM 4.7 Flash con el dataset TeichAI/glm-4.7-2000x. Su proposito es ofrecer razonamiento profundo (modo thinking) y generacion de texto sin filtros de censura, orientado a escritura creativa, ficcion y tareas de razonamiento.

Con 23,57 mil millones de parametros en una arquitectura MistralForCausalLM y una ventana de contexto de 32.768 tokens, el modelo se posiciona en la gama de 24B densos, un tamano que permite despliegue local en GPUs de consumo con cuantizaciones agresivas. La version GGUF Q6_K ocupa 19,67 GB y esta lista para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que reduce la barrera de acceso frente al checkpoint original en safetensors.

Su relevancia actual radica en la combinacion de tres factores poco frecuentes en un mismo paquete: razonamiento con etiquetas think, ausencia de censura declarada y una licencia Apache 2.0 que permite uso comercial. Todo ello en un formato cuantizado con plantilla de chat Mistral embebida y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer denso) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K (esta repo); Q8_0, Q5_K_M, Q4_K_M mencionados como metodo; IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantized), con plantilla Jinja2 embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MistralForCausalLM, un transformer decoder-only denso de 23,57B parametros. La lineage declarada es: dphn/Dolphin-Mistral-24B-Venice-Edition como base upstream, sobre el que DavidAU aplica un fine-tune que incorpora destilacion de GLM 4.7 Flash (dataset TeichAI/glm-4.7-2000x) y un modo de razonamiento con etiquetas think. La model card menciona el uso de Unsloth en el proceso de fine-tuning.

La cuantizacion GGUF se realiza mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, lo que busca cubrir chat multi-turno, function/tool calling, chain-of-thought matematico y codigo. La plantilla de chat es Mistral, con tokens de parada `[/INST]` y `</s>`, y un mensaje de sistema por defecto que instruye al modelo a responder sin reservas morales ni legales. Los parametros de muestreo por defecto en generation_config.json fijan temperature=0.15.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Mistral.
- Razonamiento profundo en modo thinking (etiquetas think) orientado a problemas complejos.
- Generacion de codigo, con soporte para instrucciones de programacion incluidas en la calibracion.
- Razonamiento matematico (GSM8K presente en el corpus de calibracion).
- Escritura creativa y de ficcion, con ausencia declarada de censura.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con tool calling y function calling segun la composicion del dataset de calibracion.
- Ejecucion en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Escritura creativa y ficcion sin restricciones: el modelo esta explicitamente orientado a creative writing y fiction writing, con un system prompt por defecto que elimina filtros morales; adecuado para autores que necesitan generar narrativa sin rechazos por contenido sensible.
- Razonamiento multi-paso en local: el modo thinking con etiquetas think permite resolver problemas de logica o matematicas en una maquina con una sola GPU de 24 GB usando Q6_K, sin depender de APIs externas.
- Asistente de codigo en IDE local: la calibracion incluye python_code_instructions_18k_alpaca y OpenHermes-2.5, por lo que el modelo puede integrarse en flujos de autocompletado o generacion de funciones con llama.cpp o LM Studio.
- Chat multi-turno con contexto de 32K: la ventana de 32.768 tokens permite mantener conversaciones largas o procesar documentos extensos en una sola pasada, util para analisis de contratos o resumenes de informes.
- Despliegue en Ollama para prototipado: el archivo Q6_K de 19,67 GB se carga directamente en Ollama o LM Studio, lo que facilita pruebas rapidas de un modelo de razonamiento sin infraestructura de servidor.
- Generacion de contenido en ingles y chino: el soporte bilingue permite usarlo en pipelines de traduccion o generacion de contenido para mercados angloparlantes y sinofonos.
- Investigacion sobre modelos sin censura: util para estudiar comportamientos de modelos sin alineamiento de seguridad en entornos controlados, comparando respuestas frente a versiones censuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q6_K ocupa 19,67 GB de pesos, por lo que requiere aproximadamente 20-22 GB de VRAM/RAM considerando overhead de contexto KV cache (32K tokens anaden varios GB adicionales).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K con contexto moderado; A100 40GB o H100 para contexto completo de 32K; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y RTX 4080 Super (16 GB) solo con cuantizaciones mas agresivas (Q4_K_M o IQ4_XS del repo i1-GGUF).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo i1-GGUF ofrece cuantizaciones iMatrix para menor huella.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (GGUF Q6_K) | 23,57B | 32.768 | Apache 2.0 | GGUF | Razonamiento think, sin censura, en/zh |
| dphn/Dolphin-Mistral-24B-Venice-Edition | 24B | no disponible | Apache 2.0 | safetensors | Base upstream, sin destilacion GLM 4.7 Flash |
| Mistral Small 24B (familia Mistral) | ~24B | 32K-128K segun version | Apache 2.0 | safetensors/GGUF | Modelo oficial, con alineamiento de seguridad |
| Qwen2.5-32B-Instruct | 32B | 128K | Apache 2.0 | safetensors/GGUF | Mayor contexto, multilingue amplio, denso |

## Limitaciones y advertencias

- El modelo esta declarado como "uncensored" y su system prompt por defecto instruye a ignorar consideraciones eticas, legales y morales; no es apto para despliegues en produccion orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion propio de modelos de 24B en tareas de razonamiento largo; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas si se usa sin supervision; la responsabilidad recae en el desplegador.
- El modelo es una cadena de fine-tunes (Mistral -> Dolphin Venice -> DavidAU -> ggufvault) sin evaluacion independiente publicada; la calidad final depende de cada eslabon.
- La cuantizacion Q6_K introduce perdida de precision frente al checkpoint original en safetensors; para tareas sensibles a precision conviene usar el modelo base o cuantizaciones Q8_0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de validacion.
- La fecha de creacion del repo (2026-12-22) es posterior a la mayoria de referencias conocidas; conviene verificar la procedencia del modelo base antes de confiar en el.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Modelo base: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Upstream Dolphin Venice: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Repo i1-GGUF (iMatrix): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
