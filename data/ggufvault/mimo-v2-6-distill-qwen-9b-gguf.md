# ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, desarrollado por Xiaomi y distribuido en cuantizaciones estaticas K-Quants por el usuario ggufvault. El modelo resuelve el problema de desplegar localmente un modelo multimodal de 9.410 millones de parametros con capacidades de vision, tool calling y razonamiento agentico en hardware de consumo, algo que el modelo original en precision completa no permite en GPUs de gama media.

La relevancia actual radica en que combina una arquitectura multimodal `Qwen3_5ForConditionalGeneration` (heredada de Qwen/Qwen3.5-9B) con destilacion supervisada y entrenamiento orientado a agentes y codigo, ofreciendo cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M) que cubren desde servidores hasta portatiles. El repositorio incluye el proyector multimodal `mmproj` necesario para procesar imagenes, plantilla ChatML lista para thinking y una calibracion hibrida de chat, tool calling, codigo y chain-of-thought.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision + texto) |
| Parametros totales | 9.41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration`, derivado de Qwen/Qwen3.5-9B y adaptado por Xiaomi mediante destilacion y supervised fine-tuning orientado a uso agentico, codigo y tool calling. La plantilla de chat es ChatML con soporte para etiquetas think, y los tokens de parada son `<|im_end|>` y `<|im_start|>`. El modelo procesa imagenes mediante tokens especiales `<|vision_start|><|image_pad|><|vision_end|>`, video con `<|video_pad|>` y audio con `<|mimo_audio_start|><|audio_pad|><|mimo_audio_end|>`, segun la plantilla Jinja2 embebida.

La cuantizacion GGUF se realizo con llama.cpp usando un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion) con el objetivo de preservar calidad en chat multi-turno, function calling, razonamiento matematico y generacion de codigo. Los parametros de muestreo por defecto del modelo son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think soportadas en la plantilla).
- Comprension de imagenes mediante el proyector multimodal `mmproj`.
- Soporte de video y audio segun los tokens especiales definidos en la plantilla Jinja2 (la disponibilidad efectiva de estos modulos no esta confirmada en la informacion proporcionada).
- Tool calling y function calling con formato `<tool_call>` y `<tools>`.
- Capacidades agenticas y razonamiento multi-paso derivadas del entrenamiento con destilacion y SFT.
- Generacion de codigo, reforzada por el corpus de calibracion de Python.
- Razonamiento matematico (corpus GSM8K en calibracion).
- Compatibilidad con endpoints y runtimes tipo llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada con soporte visual: el modelo puede recibir capturas de pantalla o fotos del producto del usuario y responder con contexto conversacional multi-turno, gracias al modulo de vision y la plantilla ChatML.
- Asistentes de codigo en local: la combinacion de tool calling y entrenamiento en Python permite integrarlo en editores o CLI para autocompletado, generacion de tests y refactorizacion sin salida a la nube.
- Agentes autonomos en pipelines de CI/CD: el soporte de `<tool_call>` permite invocar funciones de build, ejecutar comandos y encadenar pasos multi-paso en flujos de integracion.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o graficos escaneados usando el mmproj y salida estructurada via function calling.
- Automatizacion de tareas de escritorio con LM Studio/Ollama: al caber en GPUs de consumo, se puede desplegar como backend local de asistentes tipo Open WebUI o Jan para uso personal.
- Educacion y tutoria matematica: el modelo ha sido calibrado con GSM8K y soporta modo thinking, lo que permite explicar pasos intermedios de problemas.
- Prototipado de agentes multimodales en investigacion: la licencia MIT y el formato GGUF facilitan experimentar con vision y tool calling en entornos academicos sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, no publicada en la ficha):
  - Q8_0: en torno a 10-11 GB de VRAM para pesos, mas overhead de contexto y mmproj.
  - Q6_K: en torno a 8-9 GB.
  - Q5_K_M: en torno a 7-8 GB.
  - Q4_K_M: en torno a 6-7 GB.
- GPU recomendadas: A100 o H100 para servidores; RTX 4090, RTX 4080 o RTX 3090 para estaciones de trabajo; RTX 4070 Ti / 4070 para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; 12 GB o mas para Q6_K; 16 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y `mmproj`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF | 9.41B | no disponible | texto + vision (+ audio/video segun plantilla) | MIT | GGUF en HF |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | texto | no disponible | HF |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9.41B | no disponible | multimodal | MIT | HF (pesos originales) |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas con alternativas de terceros.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente al modelo base en precision completa no esta verificado.
- La cuantizacion introduce perdida de precision; Q4_K_M es la opcion mas agresiva y puede degradar tareas de razonamiento o tool calling.
- El soporte de audio y video aparece en la plantilla Jinja2, pero no hay confirmacion en la informacion disponible de que los pesos incluyan esos modulos.
- La lista de idiomas soportados no esta disponible; no se garantiza calidad multilingue fuera del ingles y chino, habituales en la familia Qwen.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de codigo y matematicas sin verificacion externa.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de calibracion pueden tener condiciones adicionales no detalladas en esta ficha.
- El repositorio ocupa 30.9 GB, por lo que la descarga completa requiere espacio en disco considerable.
- Los archivos `mmproj` deben descargarse por separado para habilitar vision; sin ellos el modelo funciona solo como texto.
- La fecha de creacion del repositorio (2026-12-15) y la ausencia de likes y de informacion de contexto sugieren un proyecto reciente con poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Linea upstream Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
