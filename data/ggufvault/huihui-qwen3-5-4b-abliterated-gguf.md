# ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo multimodal Huihui-Qwen3.5-4B-abliterated, una variante "abliterated" (sin rechazo reforzado) del Qwen3.5-4B de Qwen (Alibaba). El repositorio lo mantiene ggufvault y su proposito es permitir la ejecucion local del modelo con llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de GPU de gama alta.

El modelo tiene 4,54 mil millones de parametros y arquitectura `Qwen3_5ForConditionalGeneration`, que admite entrada de texto e imagen (pipeline `image-text-to-text`). Incluye proyecciones multimodales (`mmproj`) y plantilla de chat ChatML compatible con etiquetas think, ademas de soporte de tool calling.

Su relevancia actual radica en que ofrece capacidades de vision y conversacion en un tamano de 4B ejecutable en consolas domesticas, con la particularidad de ser una variante abliterated que reduce el comportamiento de rechazo, lo que interesa a quienes necesitan modelos menos restrictivos para investigacion o aplicaciones creativas. Los cuantizados estaticos K-Quant (`Q6_K`, `Q5_K_M`, `Q4_K_M`) usan una calibracion hibrida de chat, herramientas, codigo y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto e imagen) |
| Parametros totales | 4,54B segun la model card; 4.205.751.296 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M...) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (transformers), mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de Qwen pensado para entrada de texto, imagen y video (la plantilla Jinja2 incluye manejo de tokens de vision y video). El modelo base es Huihui-Qwen3.5-4B-abliterated, una variante abliterated del Qwen3.5-4B de Qwen, lo que implica que se ha aplicado la tecnica de abliteration para eliminar direcciones de rechazo del modelo original.

La cuantizacion se ha realizado mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function/tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (Qwen / Thinking-Ready).
- Entrada multimodal de imagen (pipeline `image-text-to-text`) con soporte de `mmproj`, preparado para vision.
- Razonamiento con etiquetas think (estilo CoT), segun la plantilla de chat.
- Tool calling / function calling mediante bloques `<tool_call>` y lista de herramientas en el mensaje de sistema.
- Capacidad de conversacion sin refuerzos de rechazo (abliterated / uncensored).
- Cuantizado para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en escritorio: con cuantizacion Q4_K_M cabe en GPU de consumo y permite chat multi-turno en local sin conexion.
- Analisis de imagenes en entornos privados: al ser multimodal con `mmproj`, se puede usar para describir, etiquetar o extraer informacion de imagenes sin enviar datos a la nube.
- Automatizacion con herramientas: el soporte de tool calling permite integrar el modelo en agentes que llaman a APIs o ejecutan funciones estructuradas.
- Generacion asistida de codigo: la calibracion incluye codigo Python, y el modelo puede usarse en editores o scripts de ayuda local.
- Prototipado de asistentes en Ollama/LM Studio: su formato GGUF y plantilla incluida facilitan pruebas rapidas con Open WebUI.
- Investigacion sobre alineacion y censura: la variante abliterated sirve para estudiar el efecto de eliminar direcciones de rechazo en modelos de 4B.
- Educacion y experimentacion multimodal: sirve como modelo compacto para explorar pipelines de vision-lenguaje en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una imagen de referencia copiada de Qwen/Qwen3.5-4B, pero sin valores transcribibles en el texto proporcionado, y no se aportan cifras propias del cuantizado ni comparativas.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~4,2-4,5B parametros, aproximadamente 3 GB en Q4_K_M, 3,5-4 GB en Q5_K_M y 4,5-5 GB en Q6_K (estimacion orientativa, sin datos en la model card).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090; en entornos profesionales A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas de VRAM; Q4_K_M es la opcion mas segura para 6 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-GGUF | ~4,2-4,5B | no disponible | Apache 2.0 | Multimodal, abliterated, GGUF |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache 2.0 | Modelo original sin abliteration |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | 4B | no disponible | Apache 2.0 | Version sin cuantizar del base |
| Otros 4B GGUF multimodales | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es abliterated: se ha modificado para reducir rechazos, lo que puede aumentar la generacion de contenido inapropiado o no seguro y deteriorar parcialmente capacidades de alineacion.
- Riesgo de alucinacion habitual en modelos de 4B, especialmente en tareas de vision y razonamiento largo.
- Longitud de contexto no documentada en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue especifico.
- La cuantizacion introduce perdida respecto al modelo original; Q4_K_M es la variante mas agresiva del repositorio.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento abliterated puede requerir revisiones adicionales en produccion.
- El repositorio se ha creado y actualizado el 2026-12-28 con 0 descargas y 0 likes, por lo que no hay evidencia de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
