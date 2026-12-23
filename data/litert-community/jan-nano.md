# litert-community/Jan-nano

## Resumen

Jan-nano es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Menlo, afinado a partir de Qwen3-4B mediante un recetario de RLVR (aprendizaje por refuerzo con recompensa verificable) en varias etapas, y orientado específicamente a tareas de agente de investigación profunda (*deep research*) con uso intensivo de herramientas a través del Model Context Protocol (MCP). Es un modelo de razonamiento: emite una cadena de pensamiento mediante etiquetas think antes de su respuesta final.

La ficha que nos ocupa no es el modelo original, sino la conversión publicada por la comunidad `litert-community` al formato LiteRT-LM (`.litertlm`) de Google, pensado para inferencia en dispositivo (*on-device*): móviles Android, Raspberry Pi 5, Mac con Apple Silicon y navegador vía WebGPU. La conversión aplica cuantización blockwise int4 y reescribe los grafos de prefill y decode para GPU sin modificar los pesos.

Su relevancia actual radica en que demuestra que un modelo de razonamiento de 4B con soporte de agentes puede ejecutarse en hardware de consumo y en el borde con velocidades utilizables (hasta 69 tok/s de decode en un Mac Studio M4 Max y 20,4 tok/s en la GPU de un Galaxy S26), lo que abre la puerta a asistentes de investigación y automatización de tareas offline y con privacidad local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), con modo de razonamiento mediante etiquetas think |
| Parámetros totales | 4B (heredados de Qwen3-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-4B soporta contexto largo, pero la card no lo cifra para esta conversión) |
| Tipos de cuantización | Blockwise int4 (formato `.litertlm`); el repo incluye `model.litertlm` y `model_block32.litertlm` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), con rama `web` para WebGPU; modelo base en formato original de Menlo/Jan-nano |
| Tamaño del repo | 20,6 GB (el archivo `model.litertlm` pesa 2,3 GiB según el CLI) |
| Librería / runtime | `litert-lm` (LiteRT-LM, antes TensorFlow Lite) |
| Modelo base | Menlo/Jan-nano (quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only con atención causal estándar, al que Menlo aplicó un ajuste fino con un recetario multi-etapa de RLVR para convertirlo en un agente de investigación profunda especializado en el uso de herramientas vía MCP. El modelo conserva el modo de razonamiento de Qwen3: antes de responder genera una cadena de pensamiento delimitada por etiquetas think, lo que permite que el mismo convertidor y runtime de Qwen3 lo ejecuten sin cambios estructurales.

La conversión a LiteRT-LM realizada por `litert-community` no altera los pesos: aplica cuantización blockwise int4 y, en la versión publicada el 16 de noviembre de 2026, reescribe los grafos de prefill y decode para GPU. Según las mediciones de la card, esa reescritura mejora el decode entre 1,45 y 1,54 veces y el prefill entre 1,30 y 1,41 veces respecto a los archivos anteriores, con un aumento del 4 % en el contador de asignación GPU del dispositivo (`kgsl_page_alloc`). El conversor `litert-torch` (antes `ai-edge-torch`) permite convertir modelos PyTorch sin modificar con una fidelidad numérica de hasta 4e-7 frente al original en un Galaxy S26.

## Capacidades

- Generación de texto con modo de razonamiento explícito (cadena de pensamiento mediante etiquetas think).
- Agente de investigación profunda (*deep research*): planificación multi-paso y descomposición de tareas de búsqueda y síntesis.
- Uso de herramientas mediante Model Context Protocol (MCP) y *function calling*.
- Razonamiento multi-paso orientado a agentes autónomos.
- Generación y análisis de código (heredado de Qwen3-4B), incluyendo planificación de tareas sobre repositorios.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en dispositivo (*on-device*) con LiteRT-LM en Android, iOS, macOS, Linux y navegador (WebGPU).
- No se documentan capacidades de visión ni audio en esta conversión.

## Casos de uso

- Asistente de investigación local en móvil: el modelo puede planificar y ejecutar búsquedas y síntesis de información sin conexión a la nube, aprovechando su recetario de RLVR para deep research y su ejecución vía LiteRT-LM en la GPU de un Galaxy S26 a ~20 tok/s de decode.
- Automatización de tareas sobre repositorios de código: con soporte de MCP y tool calling, puede recibir una pregunta del tipo "planifica cómo localizar dónde se configuran los reintentos HTTP en un repo Python" y devolver un plan accionable en pasos numerados, como demuestra el ejemplo de la card.
- Agentes de escritorio privados en Mac con Apple Silicon: con 69 tok/s de decode y 278 ms de TTFT en un Mac Studio M4 Max, es viable integrarlo en flujos de trabajo de escritorio que requieran razonamiento multi-paso sin enviar datos a servicios externos.
- Prototipado de agentes MCP en el borde: desarrolladores que quieran validar servidores y herramientas MCP en Raspberry Pi 5 o dispositivos Android pueden usar este modelo como cerebro del agente, aceptando velocidades de ~1,5 tok/s en CPU de Raspberry Pi para pruebas no interactivas.
- Chat web sin instalación: la demo de LiteRT-LM carga `model.litertlm` desde la rama `web` (2,47 GB) y lo ejecuta con WebGPU en el navegador, útil para demos públicas y evaluación rápida.
- Filtrado y clasificación de consultas de investigación: su modo de razonamiento permite justificar decisiones de enrutamiento o priorización de fuentes antes de delegar en modelos mayores, reduciendo coste y latencia en pipelines híbridos.
- Educación y formación offline: al caber en dispositivos de consumo y no requerir red, sirve para tutores locales que explican su razonamiento paso a paso mediante la cadena de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La card sí incluye mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Mac Studio M4 Max (GPU) | LiteRT-LM 0.14.0 | 69,0 | 970 | 278 ms |
| Galaxy S26 (GPU, `model.litertlm`) | LiteRT-LM 0.19.0 | 20,4 | 171 (1.024 tokens) | no disponible |
| Galaxy S26 (GPU, `model_block32.litertlm`) | LiteRT-LM 0.19.0 | 18,2 | 161 (1.024 tokens) | no disponible |
| Galaxy S26 (GPU, archivos previos) | LiteRT-LM 0.16.0 | 9,3 | 102 | 2,08 s |
| Galaxy S26 (CPU, archivos previos) | LiteRT-LM 0.16.0 | 5,9 | 29 | 7,14 s |
| Raspberry Pi 5 (CPU, 4 hilos) | LiteRT-LM 0.16.1 | 1,5 | 11 | 25,51 s |

Las mediciones del Galaxy S26 con LiteRT-LM 0.19.0 son la mediana de las repeticiones 2 y 3 sobre dos ejecuciones. En el Galaxy S26 con GPU se delegaron los 1.674 operadores.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `model.litertlm` ocupa 2,3 GiB en disco; en ejecución se necesita espacio adicional para el contexto y buffers de cómputo, aunque la card no cifra la RAM pico. El repo completo ocupa 20,6 GB.
- GPU recomendadas: Apple Silicon (M4 Max medido a 69 tok/s), GPU integrada de Galaxy S26 (20,4 tok/s). No hay datos para A100, H100 ni RTX 4090 en esta conversión, orientada a borde.
- Cabe en GPU de consumo: sí, en Apple Silicon y en móviles de gama alta con GPU compatible; en Raspberry Pi 5 funciona solo por CPU a ~1,5 tok/s.
- Opciones de despliegue: CLI `litert-lm` (`litert-lm run --from-huggingface-repo litert-community/Jan-nano model.litertlm`), LiteRT-LM en Android (necesita 0.19.0 o superior para la ruta GPU), demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 278 ms en Mac Studio M4 Max y de 2,08 s en Galaxy S26 GPU con archivos previos.
- Nota de compilación: la primera carga en la demo web compiló el archivo durante 13 minutos en un M4 Max antes de responder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jan-nano (LiteRT-LM, esta ficha) | 4B | no disponible | `.litertlm` / LiteRT-LM | Apache 2.0 | Hugging Face, demo web |
| Menlo/Jan-nano (original) | 4B | no disponible | pesos originales (Qwen3) | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | no disponible en esta ficha | safetensors / GGUF (ecosistema amplio) | Apache 2.0 | Hugging Face |

La comparativa se limita a estos tres porque la información proporcionada no incluye datos de otros modelos de la misma categoría. La diferencia clave de esta conversión frente al original y frente a Qwen3-4B es el runtime: LiteRT-LM permite ejecución en dispositivo y navegador, mientras que el original y Qwen3-4B se despliegan habitualmente con frameworks de servidor.

## Limitaciones y advertencias

- Es un modelo de razonamiento: con `litert-lm` 0.19.2, `--thinking false` no desactiva el pensamiento, por lo que hay que asignar un límite de tokens alto para evitar respuestas truncadas.
- Posible problema no probado en `model.litertlm` y `model_block32.litertlm`: en GPU y con ajustes por defecto, con prompts de más de ~2.048 tokens pueden copiar mal números largos o entrar en repeticiones sin dar error; la card recomienda usar CPU para prompts largos.
- El CLI `litert-lm` (0.14.0 a 0.19.2) reutiliza un `model.litertlm` descargado previamente sin verificarlo contra el repo, por lo que copias antiguas o descargas incompletas siguen en uso; hay que borrar el archivo y volver a ejecutar.
- Los archivos publicados el 16 de noviembre de 2026 no se han probado en iPhone (los anteriores sí).
- En Android, la ruta GPU requiere LiteRT-LM 0.19.0 o superior.
- La primera compilación en la demo web puede tardar varios minutos (13 minutos medidos en un M4 Max).
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada, pero al ser un modelo de razonamiento de 4B conviene validar sus planes y citas en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base y los datos de entrenamiento de Qwen3-4B pueden tener condiciones adicionales que no se detallan aquí.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe más allá del inglés sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Jan-nano
- Modelo base: https://huggingface.co/Menlo/Jan-nano
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Jan-nano
- Ficha de mediciones edge-compat (jan-nano): https://github.com/john-rocky/edge-compat/blob/main/cards/jan-nano/CARD.md
- Ficha de mediciones edge-compat (jan-nano-model-block32): https://github.com/john-rocky/edge-compat/blob/main/cards/jan-nano-model-block32/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
