# ggufvault/Ornith-1.0-9B-GGUF

## Resumen

Ornith-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, desarrollado originalmente por ornith-ai y convertido a GGUF por ggufvault mediante llama.cpp. El modelo tiene 8.953.803.264 parametros (aproximadamente 9B) y esta disenado para tareas de image-text-to-text, es decir, comprension conjunta de imagenes y texto con generacion de respuestas conversacionales.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, lo que indica que deriva de la familia Qwen 3.5 e incorpora un componente de vision (proyector mmproj) junto con el modelo de lenguaje. El repositorio ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, lo que reduce la barrera de acceso frente al modelo original en precision completa.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~9B en hardware de consumo con cuantizaciones de 4 a 8 bits, manteniendo compatibilidad con plantillas ChatML y tool calling. La licencia MIT facilita su uso comercial y su integracion en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero mmproj para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un backbone de lenguaje con un codificador de vision y un proyector que alinea las representaciones visuales con el espacio de embeddings del modelo de lenguaje. La plantilla de chat embebida en el GGUF (tokenizer.chat_template) gestiona mensajes con contenido de texto, imagen y video, usando tokens especiales como `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma el soporte multimodal nativo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta cuantizacion solo detalla el proceso de calibracion para generar los GGUF: corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo), con 40 chunks de 512 tokens (~20.480 tokens de calibracion) y dataset compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

La innovacion practica de este repositorio es la disponibilidad de cuantizaciones estaticas K-Quants con fichero mmproj separado, lo que permite ejecutar el componente de vision en llama.cpp sin necesidad de GPU de gama alta.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de modo thinking (la plantilla se describe como "Thinking-Ready").
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj.
- Soporte de video segun la plantilla Jinja2 embebida (tokens `<|video_pad|>`).
- Tool calling / function calling con formato `<tool_call>` y `<function=...>` documentado en la plantilla.
- Razonamiento multi-paso y chain-of-thought, evidenciado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo, con python_code_instructions en el corpus de calibracion.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Compatibilidad con endpoints y runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, gracias al soporte de imagen y a la plantilla ChatML con historial.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando OCR implicito del codificador de vision con razonamiento textual.
- Asistentes de codigo con vision: interpretar diagramas de arquitectura, capturas de errores o fragmentos de IDE y generar codigo o explicaciones, aprovechando el entrenamiento en python_code_instructions.
- Agentes con tool calling: integracion en pipelines agenticos donde el modelo decide invocar funciones externas mediante el formato `<tool_call>` documentado en la plantilla.
- Despliegue local en estaciones de trabajo: ejecucion en Ollama o LM Studio con cuantizacion Q4_K_M para prototipado rapido sin depender de la nube.
- Educacion y tutoria: resolucion de problemas matematicos paso a paso (gsm8k en calibracion) con explicaciones en modo thinking.
- Clasificacion y moderacion de contenido visual: etiquetado de imagenes con descripciones textuales en pipelines de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` pero no incluye tablas con metricas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y pesos de ~9B):
  - Q8_0: ~9-10 GB de VRAM.
  - Q6_K: ~7,5-8,5 GB.
  - Q5_K_M: ~6,5-7,5 GB.
  - Q4_K_M: ~5,5-6,5 GB.
  - A estas cifras hay que sumar el proyector mmproj y el coste de procesar imagenes (puede anadir 1-2 GB segun resolucion).
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) para Q8_0 con margen amplio; RTX 4080/4070 Ti (16 GB) para Q6_K o Q5_K_M; RTX 4060 Ti 16GB o RTX 3060 12GB para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M, aunque el margen para imagenes de alta resolucion es limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No se menciona soporte explicito de vLLM o TGI para estos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-9B-GGUF | ~9B | no disponible | Si (imagen y video) | MIT | GGUF en HF |
| Qwen2.5-VL-7B | ~7B | 32K (segun documentacion publica de Qwen) | Si (imagen y video) | Apache 2.0 (segun Qwen) | HF, GGUF comunitarios |
| Llama-3.2-11B-Vision | ~11B | 128K (segun Meta) | Si (imagen) | Llama 3.2 Community License | HF, GGUF comunitarios |

Nota: los datos de los modelos comparables provienen de conocimiento general de la familia Qwen y Llama; no se han verificado en la informacion proporcionada para esta ficha. Ornith-1.0-9B destaca por licencia MIT (mas permisiva que Llama 3.2) y por ofrecer cuantizaciones estaticas K-Quants con mmproj documentado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos en la model card.
- Riesgo de alucinacion: inherente a modelos de ~9B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica y los idiomas soportados no estan declarados, lo que impide garantizar cobertura multilingue.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto al modelo original; para tareas sensibles a matices (vision fina, razonamiento complejo) conviene validar con Q8_0 o el modelo base. El repositorio i1-GGUF (IQ4_NL, IQ4_XS) es separado y no esta incluido aqui. La fecha de creacion (2026-12-15) y el reducido numero de descargas (2187) sugieren un modelo reciente con poca validacion comunitaria.
- El campo "Parameters" del badge de la model card indica "1M", lo que contradice los 8.953.803.264 parametros de los metadatos del Hub; se debe tomar como error de la model card y fiarse de los metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio i1-GGUF (cuantizaciones ponderadas): https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
