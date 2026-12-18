# ggufvault/Ornith-1.0-9B-GGUF

## Resumen

Ornith-1.0-9B es un modelo multimodal de tipo image-text-to-text desarrollado por ornith-ai, distribuido en este repositorio como una coleccion de cuantizaciones GGUF estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generadas por ggufvault con llama.cpp. El modelo base, ornith-ai/Ornith-1.0-9B, cuenta con 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y emplea la arquitectura Qwen3_5ForConditionalGeneration, lo que lo situa en la familia de modelos Qwen 3.5 con soporte de vision.

El proposito de este repositorio es facilitar el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI mediante archivos GGUF pre-cuantizados, acompanados de un proyector multimodal (mmproj) para el procesamiento de imagenes y video. La licencia MIT y la disponibilidad de cuantizaciones de 4 a 8 bits lo convierten en una opcion accesible para inferencia en hardware de consumo.

Es relevante ahora porque combina capacidades multimodales (imagen y video) con generacion de texto conversacional y soporte de tool calling mediante plantilla ChatML, todo en un tamano de 9B que puede ejecutarse en GPUs de consumo con cuantizacion Q4_K_M. El repositorio tiene 1945 descargas y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con mmproj para vision); repo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que integra un codificador de vision y un proyector para procesar imagenes y video junto con texto. La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think), copiada del modelo base ornith-ai/Ornith-1.0-9B, con tokens de parada `<|im_end|>` y `<|im_start|>`. El tokenizador incluye tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma el soporte multimodal nativo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion GGUF se genero con llama.cpp usando un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), que combina datos de chat multi-turno, tool calling, codigo y chain-of-thought matematico, con una composicion basada en Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes (image-text-to-text) mediante proyector mmproj.
- Procesamiento de video, segun los tokens especiales de video en la plantilla.
- Soporte de tool calling y function calling con formato estructurado `<tool_call>` y `<function=...>` con parametros.
- Modo thinking (razonamiento extendido) mediante etiquetas think en la plantilla Qwen.
- Generacion de codigo, segun la inclusion de datos de codigo Python en la calibracion.
- Razonamiento matematico (datos de gsm8k en la calibracion).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y mantener conversaciones multi-turno, gracias a su pipeline image-text-to-text y plantilla ChatML con soporte de sistema.
- Asistentes de accesibilidad: descripcion de imagenes y videos para usuarios con discapacidad visual, usando el proyector mmproj y los tokens de vision integrados en la plantilla.
- Automatizacion de agentes con tool calling: integracion en flujos donde el modelo decide llamar a funciones externas (APIs, bases de datos) mediante el formato `<tool_call>` documentado en la plantilla.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o graficos combinando entrada visual y razonamiento textual en modo thinking.
- Generacion de codigo asistida: el modelo puede generar y explicar codigo Python (presente en la calibracion) y usarse en entornos de desarrollo local con LM Studio o Ollama.
- Despliegue local en estaciones de trabajo: al estar cuantizado en Q4_K_M, puede ejecutarse en GPUs de consumo para prototipado rapido sin depender de APIs en la nube.
- Educacion y tutoria matematica: resolucion de problemas paso a paso con modo thinking, aprovechando los datos de gsm8k en la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni otros conjuntos de evaluacion en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia (9B parametros, aproximada segun cuantizacion):
  - Q8_0: aproximadamente 9-10 GB.
  - Q6_K: aproximadamente 7-8 GB.
  - Q5_K_M: aproximadamente 6-7 GB.
  - Q4_K_M: aproximadamente 5-6 GB.
  - Adicionalmente, el proyector mmproj para vision anade un consumo extra no cuantificado en la informacion disponible.
- GPU recomendadas: A100, H100 o RTX 4090 para Q8_0 sin problemas; RTX 3090/4080 para Q6_K y Q5_K_M; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) para Q4_K_M.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M en GPUs de 8 GB o mas; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); el repo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-9B (GGUF) | 8,95B | no disponible | Si (imagen/video) | MIT | GGUF en este repo; base en HF |
| Qwen2.5-VL-7B (referencia de categoria) | 7B | no disponible en esta ficha | Si (vision) | Apache 2.0 (segun Qwen) | HF y GGUF comunitarios |
| Llama 3.2 Vision 11B (referencia) | 11B | no disponible en esta ficha | Si (vision) | Llama Community License | HF y GGUF comunitarios |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada en esta busqueda y se incluyen solo como referencia de categoria; verificar en sus respectivas model cards. La arquitectura Qwen3_5ForConditionalGeneration sugiere que Ornith-1.0-9B deriva de la familia Qwen 3.5, lo que lo hace directamente comparable con otros modelos multimodales de ~7-11B.

## Limitaciones y advertencias

- No se especifican los idiomas soportados; el rendimiento multilingue no esta garantizado fuera de los idiomas presentes en los datos de calibracion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar aplicaciones con ventanas largas.
- El riesgo de alucinacion no esta cuantificado; como todo modelo de 9B, puede generar contenido plausible pero incorrecto, especialmente en tareas visuales complejas.
- La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision respecto al modelo base; para tareas sensibles se recomienda Q8_0 o el modelo original en safetensors.
- El proyector multimodal (mmproj) anade consumo de VRAM no cuantificado y debe cargarse junto con el modelo para tareas de vision.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base ornith-ai/Ornith-1.0-9B debe verificarse por si impone condiciones adicionales.
- El repositorio tiene 0 likes y fue creado recientemente (diciembre de 2026); la validacion comunitaria es limitada.
- La plantilla de chat requiere `--jinja` en llama.cpp para funcionar correctamente con tool calling y vision.
- No se han publicado resultados de evaluacion, por lo que el rendimiento real frente a modelos comparables no esta verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
