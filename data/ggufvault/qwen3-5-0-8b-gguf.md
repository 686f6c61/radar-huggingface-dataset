# ggufvault/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3.5-0.8B de Qwen (Alibaba). El repositorio, publicado por ggufvault el 15 de diciembre de 2026, ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU dedicada, manteniendo el pipeline de image-text-to-text del modelo base.

El modelo base pertenece a la familia Qwen3.5 con arquitectura Qwen3_5ForConditionalGeneration y un total de 772.845.888 parametros segun los metadatos del Hub (la model card redondea a 873M). Al ser un modelo de menos de mil millones de parametros con capacidades de vision y tool calling, resulta relevante para despliegues en dispositivos de borde, prototipado rapido y entornos con limitaciones de memoria.

El repositorio incluye cuatro cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y una plantilla de chat ChatML compatible con modo razonamiento (thinking-ready) y function calling. El tamano total del repositorio es de 3.0 GB, lo que incluye todos los archivos de cuantizacion y el proyector multimodal (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 772.845.888 (metadatos Hub); 873M segun model card |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes IQ en repo i1 separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (mas mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un modelo transformer multimodal que combina un backbone de lenguaje con un proyector de vision (mmproj) para tareas image-text-to-text. La plantilla Jinja2 del tokenizer incluye tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma soporte para entradas de imagen y video en el pipeline conversacional.

El proceso de cuantizacion de ggufvault utilizo el corpus de calibracion bartowski_v6 en su variante hibrida (chat, tool, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens. No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en el upstream Qwen/Qwen3.5-0.8B.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y video (pipeline image-text-to-text, proyector mmproj incluido).
- Modo razonamiento (thinking-ready) mediante la plantilla ChatML de Qwen.
- Soporte de tool calling y function calling: la plantilla define un formato `<tool_call>` con llamadas a funciones y parametros con nombre.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la model card).
- Capacidades de codigo y matematicas: inferidas del corpus de calibracion (OpenHermes, GSM8K, Python code instructions), aunque no se publican benchmarks que lo confirmen.
- Compatibilidad con endpoints de la Hub (`endpoints_compatible` en los tags).

## Casos de uso

- Prototipado local en portatiles: el modelo en Q4_K_M ocupa del orden de 0,5 GB de pesos, lo que permite ejecutarlo en CPU via llama.cpp u Ollama para pruebas de pipeline conversacional sin GPU.
- Asistente multimodal en dispositivos de borde: al incluir mmproj, puede describir imagenes en aplicaciones de Raspberry Pi o mini-PCs con 8 GB de RAM, integrandose via llama.cpp con soporte de vision.
- Agente conversacional con herramientas: el soporte de tool calling en la plantilla ChatML permite construir agentes que invoquen APIs externas en flujos multi-paso en entornos de bajo coste.
- Clasificacion y etiquetado de imagenes en lote: el modelo puede procesar lotes de imagenes junto con prompts de texto para generar descripciones o etiquetas en pipelines de datos.
- Chatbot de atencion al cliente para entornos sin conectividad: al ser un modelo Apache 2.0 ejecutable en local, se puede desplegar en intranets sin enviar datos a terceros, siempre que la longitud de contexto (no publicada) sea suficiente para la conversacion.
- Base para fine-tuning y distillation: al tener menos de 1.000 millones de parametros y licencia permisiva, sirve como punto de partida para experimentos de ajuste fino o para generar datos sinteticos en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el corpus de calibracion y los parametros de cuantizacion, pero no incluye metricas comparativas (MMLU, HumanEval, GSM8K, etc.) para las cuantizaciones ofrecidas.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto):
  - Q8_0: aproximadamente 0,9 GB para un modelo de 773M-873M parametros.
  - Q6_K: aproximadamente 0,7 GB.
  - Q5_K_M: aproximadamente 0,6 GB.
  - Q4_K_M: aproximadamente 0,5 GB.
  - Mas el proyector mmproj para vision (tamano no especificado en la ficha).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No hay informacion disponible sobre soporte en vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada (no hay benchmarks ni fichas de modelos alternativos en el material de referencia).

## Limitaciones y advertencias

- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto no esta declarada en la informacion disponible; conviene verificarla en el modelo base antes de usarlo en conversaciones largas o documentos extensos.
- Los idiomas soportados no estan declarados; no se puede asumir cobertura multilingue sin verificar.
- Las cuantizaciones K-Quants de 4 y 5 bits pueden degradar ligeramente la precision frente a Q8_0 en tareas de razonamiento y vision; la model card no ofrece metricas de degradacion.
- Aunque la licencia es Apache 2.0, el modelo base y la cuantizacion deben cumplirse conjuntamente; al ser permisiva, no hay restricciones conocidas para uso comercial.
- El modelo tiene menos de mil millones de parametros, por lo que su capacidad de razonamiento complejo, codigo y matemáticas es limitada en comparacion con modelos de mayor tamano.
- No se incluye informacion sobre el metodo de calibracion por capa ni comparativas con las variantes IQ4_NL/IQ4_XS del repo i1 separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio de cuantizaciones i1: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
