# ggufvault/Lumine2-GGUF

## Resumen

Lumine2-GGUF es la version cuantizada en formato GGUF de Lumine2, un modelo multimodal de tipo image-text-to-text desarrollado por LumineResearch y cuantizado por ggufvault. El modelo base deriva de Qwen/Qwen3.5-9B y esta orientado a tareas de agente generalista, con enfasis en agentes de juego controlados por teclado y raton en tiempo real, ademas de conversacion multimodal con imagenes y video.

Con 9.650 millones de parametros y arquitectura Qwen3_5ForConditionalGeneration, Lumine2 combina comprension visual y generacion de texto en un unico modelo. Esta publicacion ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutar el modelo en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de datacenter.

Su relevancia actual radica en que demuestra la viabilidad de agentes multimodales de ~9.6B en hardware de consumo, con soporte de tool calling, plantilla ChatML compatible con modo thinking y cuantizaciones que reducen el peso del repositorio a 31,7 GB para todas las variantes combinadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con fichero mmproj para el proyector de vision |

## Arquitectura y entrenamiento

El modelo base es Lumine2, derivado de Qwen/Qwen3.5-9B, con arquitectura Qwen3_5ForConditionalGeneration. Se trata de un transformer multimodal que incorpora un proyector de vision (mmproj en la distribucion GGUF) para procesar imagenes y fotogramas de video junto al texto. La plantilla de chat es ChatML al estilo Qwen, con soporte de etiquetas think y plantilla Jinja2 embebida en el GGUF (8.106 caracteres), lista para `--jinja`.

El proceso de cuantizacion emplea el corpus de calibracion bartowski_v6 Hybrid, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Esta mezcla estratificada cubre chat multi-turno, tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Comprension de imagenes y video (pipeline image-text-to-text), con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`.
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Modo thinking (etiquetas think) compatible con la plantilla Qwen.
- Orientado a agentes generalistas y agentes de juego con control de teclado y raton en tiempo real.
- Capacidades multilingues limitadas a ingles y chino.
- Razonamiento matematico y generacion de codigo, reforzados por la mezcla de calibracion.

## Casos de uso

- Agentes de juego automatizados: el modelo puede interpretar fotogramas de pantalla y emitir acciones de teclado y raton en tiempo real, gracias a su naturaleza multimodal y a los tags especificos de game-agent y keyboard-and-mouse.
- Automatizacion de escritorio con vision: integrado en un bucle de captura de pantalla y accion, permite operar interfaces graficas mediante tool calling y razonamiento multi-paso.
- Asistentes multimodales locales: con cuantizacion Q4_K_M o Q5_K_M puede desplegarse en un portatil con GPU de consumo para responder preguntas sobre imagenes sin enviar datos a la nube.
- Analisis de video en tiempo real: el soporte de tokens de video y el proyector mmproj permiten construir pipelines de vigilancia o resumen de grabaciones con inferencia local.
- Generacion de codigo asistida: la mezcla de calibracion incluye instrucciones de codigo Python, y el formato ChatML con tool calling facilita integrarlo en asistentes de IDE o pipelines de CI/CD.
- Agente de atencion al cliente con contexto visual: puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados, siempre que el contexto disponible lo permita.
- Prototipado de agentes generalistas: al estar bajo Apache 2.0 y en GGUF, es adecuado para experimentar con arquitecturas de agente (ReAct, tool use) en entornos de investigacion sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los parametros de calibracion (`--chunks 40`, `--chunk 512`, ~20.480 tokens) y la composicion del corpus, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q8_0 ~9,7 GB; Q6_K ~7,7 GB; Q5_K_M ~6,7 GB; Q4_K_M ~5,5 GB. Anadir 1-2 GB para el proyector mmproj y la cache KV.
- GPU recomendadas: A100 40GB, H100 o L40S para despliegues de produccion con Q8_0 y contexto largo; RTX 4090 (24 GB) para Q8_0 con margen amplio; RTX 4080/4070 Ti (16 GB) para Q6_K o Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M; en 12 GB con Q5_K_M; en 16 GB con Q6_K; en 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con endpoints tipo transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-GGUF | 9,65B | no disponible | Si (imagen y video) | Apache 2.0 | GGUF en HF (ggufvault) |
| Qwen3.5-9B | ~9B | no disponible | No (solo texto) | Apache 2.0 | HF oficial de Qwen |
| Qwen2.5-VL-7B | ~7B | no disponible | Si (imagen y video) | Apache 2.0 | HF oficial de Qwen |
| Llama 3.2 Vision 11B | ~11B | no disponible | Si (imagen) | Llama Community License | HF oficial de Meta |

Lumine2-GGUF se distingue de Qwen3.5-9B por incorporar vision y por su enfoque en agentes de juego; frente a Qwen2.5-VL-7B, el modelo de LumineResearch es algo mayor y esta afinado especificamente para control de teclado y raton. Frente a Llama 3.2 Vision 11B, Lumine2 ofrece licencia Apache 2.0 mas permisiva y cuantizaciones GGUF listas para llama.cpp.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no se especifica en la informacion disponible, lo que complica planificar despliegues con historiales largos.
- El modelo esta orientado a agentes de juego y generalistas; puede presentar sesgos derivados de los datos de entrenamiento, no documentados.
- Riesgo de alucinacion en tareas de vision y tool calling, especialmente con cuantizaciones agresivas (Q4_K_M) que degradan la precision numerica.
- La cuantizacion K-Quants puede afectar al proyector de vision (mmproj); conviene validar la calidad multimodal en cada variante.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base hereda condiciones de Qwen3.5-9B y del dataset LumineResearch/Lumine2-data, cuyos terminos no se detallan aqui.
- El repositorio pesa 31,7 GB en total; para produccion conviene descargar solo la variante necesaria.
- No hay benchmarks publicados que respalden el rendimiento en tareas generales; cualquier evaluacion en produccion debe hacerse con datos propios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
