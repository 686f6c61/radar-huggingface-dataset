# ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-GGUF es un repositorio de cuantizaciones GGUF generado por ggufvault a partir del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez deriva de Qwen/Qwen3.5-9B. Se trata de una variante "abliterated": se han atenuado las direcciones de rechazo del modelo base para reducir las negativas a responder, lo que lo orienta a casos de uso donde se necesita menor censura en la generacion.

El modelo conserva la arquitectura original Qwen3_5ForConditionalGeneration con 9.650 millones de parametros y soporte multimodal (image-text-to-text, con fichero mmproj para vision), y se distribuye en cuantizaciones estaticas K-Quant Q6_K, Q5_K_M y Q4_K_M listas para llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La licencia Apache 2.0 facilita su integracion en entornos comerciales.

Su relevancia radica en que permite ejecutar localmente un modelo multimodal de ~9.6B con contexto conversacional y soporte de tool calling (plantilla ChatML con etiquetas think) en hardware de consumo, manteniendo el pipeline de imagen a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,65B (metadatos Hub: 9.197.093.888) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un modelo multimodal de tipo transformer con torre de vision (se mencionan ficheros mmproj y tokens de vision `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), preparado para image-text-to-text. El pipeline usa plantilla ChatML de Qwen, con soporte de etiquetas think y de tool calling mediante bloques `<tool_call>`.

Las cuantizaciones se produjeron con llama.cpp mediante K-Quant estaticas calibradas sobre el corpus "bartowski_v6" (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se detallan en la informacion disponible los datos de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas del modelo base ni del proceso de abliteration aplicado por huihui-ai.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Modo de razonamiento ("thinking") mediante etiquetas think, con plantilla de chat consciente de razonamiento.
- Comprension multimodal de imagen a texto, con soporte de vision y fichero mmproj.
- Tool calling / function calling mediante el formato `<tool_call>` con JSON de herramientas.
- Soporte de bloques de contenido con imagen y video en la plantilla Jinja (vision start/end, image_pad/video_pad).
- Uso en agentes y razonamiento multi-paso encadenando llamadas a herramientas.
- Cuantizaciones ligeras (hasta Q4_K_M) para ejecucion local en GPU de consumo.
- Compatibilidad con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles explicitamente.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente local multimodal: el modelo puede recibir imagenes y texto (image-text-to-text) y responder en conversacion multi-turno usando ChatML, desplegable en Ollama o LM Studio en un portatil con GPU de consumo.
- Atencion al cliente con tool calling: mediante el bloque de herramientas `<tool_call>` y la plantilla ChatML es posible invocar APIs de consulta de pedidos o tickets y mantener contexto conversacional.
- Generacion de codigo asistida: la calibracion incluye codigo Python y CoT matematico, lo que permite integrarlo en editores o pipelines de desarrollo local para autocompletado y explicacion de codigo.
- Analisis de imagenes y documentos con OCR ligero: como modelo imagen-a-texto puede describir capturas, diagramas o pantallas tecnicas en entornos sin conectividad a la nube.
- Agentes de razonamiento multi-paso con baja censura: el proceso de abliteration reduce los rechazos, util en investigacion sobre seguridad, red teaming y evaluacion de comportamientos en entornos controlados.
- Razonamiento matematico con modo thinking: al soportar etiquetas think y entrenar/calibrar con gsm8k, puede usarse para resolver problemas paso a paso en aplicaciones educativas locales.
- Prototipado rapido en entornos de investigacion: cuantizaciones Q4_K_M/Q5_K_M permiten pruebas A/B de prompts y comparativas de comportamiento sin coste de API.

## Benchmarks y rendimiento

La model card referencia las figuras de benchmark del modelo upstream Qwen/Qwen3.5-9B (imagen de resultados pre-cuantizacion) pero no incluye valores numericos en texto. No se han publicado resultados de benchmarks numericos en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Resto de benchmarks | no disponible (solo imagen de referencia de Qwen/Qwen3.5-9B) |

## Requisitos de hardware

- VRAM estimada (inferencia): Q8_0 ~10-11 GB; Q6_K ~8-9 GB; Q5_K_M ~7-8 GB; Q4_K_M ~6-7 GB (estimacion orientativa por 9,65B de parametros; no confirmada en la informacion).
- GPU recomendadas para servidor: A100, H100 para procesar varios usuarios concurrentes.
- GPU de consumo: RTX 4090 (24 GB) ejecuta sin problema; RTX 3090/4080/4070 Ti Super (16-24 GB); RTX 4060 Ti de 16 GB, RTX 3080 de 12 GB y tarjetas de 8 GB funcionan con Q4_K_M.
- Cabe en GPU de consumo con Q4_K_M y Q5_K_M; Q6_K requiere ~12 GB o mas para margen.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; se menciona compatibilidad con la libreria transformers por metadatos (pipeline image-text-to-text).
- vLLM/TGI: no se indica en la informacion; el formato GGUF es mas propio de llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-GGUF | 9,65B | no disponible | no disponible (figura de Qwen3.5-9B) | Apache 2.0 | Hugging Face, GGUF/llama.cpp/Ollama |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9,65B | no disponible | no disponible | Apache 2.0 | Hugging Face (safetensors) |
| Qwen/Qwen3.5-9B | 9,65B | no disponible | figura oficial de benchmarks de Qwen3.5-9B | Apache 2.0 | Hugging Face |
| ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF | 9,65B | no disponible | no disponible | Apache 2.0 | Hugging Face (iQuant IQ4/IQ3) |

No se dispone de datos numericos de rendimiento ni de contexto para estos modelos en la informacion aportada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo tiene atenuada la alineacion de rechazo; aumenta el riesgo de producir contenido inapropiado o peligroso, por lo que se recomienda supervisar el uso en produccion.
- Riesgo de alucinacion no cuantificado; no se han publicado tasas de error ni benchmarks orientados a factualidad.
- No se especifican idiomas soportados ni calidad multilingue; conviene validar el comportamiento en castellano antes de desplegarlo.
- No se indica longitud de contexto; asumir ventanas largas sin verificar puede provocar degradacion.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo upstream Qwen deben respetarse; el proceso de abliteration puede anadir consideraciones eticas de uso.
- Las cuantizaciones Q4_K_M y Q3/IQ3 pueden degradar calidad en vision y en tool calling; validar en cada caso.
- No hay resultados numericos de benchmarks ni metricas de latencia en la informacion disponible.
- El modelo base abliterated tiene pocas descargas y likes (0), lo que reduce la evidencia empirica de la comunidad sobre su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF
- Variante iQuant: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Upstream Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
