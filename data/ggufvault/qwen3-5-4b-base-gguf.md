# ggufvault/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es la versión cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault el 20 de diciembre de 2026. Se trata de una conversión estática K-Quant generada con llama.cpp que ofrece los niveles Q6_K, Q5_K_M y Q4_K_M, pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Qwen3.5 de Qwen y emplea la arquitectura Qwen3_5ForConditionalGeneration con 4,66B de parámetros (4.326.350.848 según los metadatos del Hub) y capacidades multimodales de imagen a texto, incluyendo un proyector mmproj y tokens de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`). Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es práctica: permite desplegar un modelo multimodal de ~4B en hardware de consumo con cuantizaciones de 4 a 6 bits, manteniendo la plantilla de chat ChatML con soporte declarado para herramientas y modo "thinking", y con un corpus de calibración híbrido (chat, tool calling, código y razonamiento matemático) orientado a reducir la degradación de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, segun model card) |
| Parametros totales | 4,66B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla Jinja2 embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: únicamente confirma la clase Qwen3_5ForConditionalGeneration, el etiquetado como multimodal (image-text-to-text) y la presencia de tokens especiales de visión y vídeo en la plantilla de chat, además de un fichero mmproj para el proyector multimodal. No se proporcionan datos sobre número de capas, cabezas de atención, tipo de atención o mecanismos de decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset original ni si el modelo base pasó por RLHF, DPO o fases de post-entrenamiento; al ser etiquetado como "Base" es razonable esperar un modelo sin alineamiento conversacional completo, pero esto no se afirma explícitamente en la información disponible.

El proceso de cuantización sí está descrito: conversión estática de K-Quants con llama.cpp usando el corpus de calibración bartowski_v6 "GGUFVault v6 Hybrid", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado de esta mezcla estratificada es preservar calidad en chat multi-turno, function calling, cadena de razonamiento matemático y fragmentos de código. La plantilla de chat ChatML (Qwen / Thinking-Ready) se copia del modelo base con 7.756 caracteres y es compatible con `--jinja`; los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional en formato ChatML multi-turno.
- Capacidades multimodales de imagen a texto: la plantilla admite imágenes mediante los tokens de visión y el repositorio incluye proyector mmproj; también aparecen tokens de vídeo en la plantilla.
- Soporte declarado de tool calling / function calling mediante el formato `<tool_call>` con `<function=...>` y `<parameter=...>`.
- Compatibilidad con modo "thinking" (la plantilla se etiqueta como Thinking-Ready), aunque no se detalla cómo se activa.
- Plantilla de chat preparada para integrarse con pipelines de agentes que consumen tools en JSON.
- Ejecución en runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).

## Casos de uso

- Atención al cliente local sin datos saliendo del dispositivo: el modelo procesa conversaciones multi-turno en formato ChatML y puede ejecutarse en un portátil con Ollama usando la variante Q4_K_M, lo que permite asistencia en dominios sensibles con requisitos de privacidad estrictos.
- Descripción y clasificación de imágenes en pipelines de archivo documental: gracias al proyector mmproj y a los tokens de visión, se pueden generar descripciones de capturas o extraer texto guiado de imágenes en un flujo por lotes con llama.cpp.
- Copiloto de código en IDE local: con 4B parámetros y cuantización Q5_K_M o Q6_K, el modelo cabe en GPUs de consumo y puede proporcionar autocompletado y generación de funciones dentro de un plugin local.
- Agentes con function calling en prototipos: la plantilla embebe un bloque de herramientas JSON y un formato de llamada estructurado, adecuado para construir prototipos de agentes con herramientas locales y validarlos antes de escalar a modelos mayores.
- Prototipado de asistentes multimodales académicos: investigadores pueden usar el modelo como línea base de 4B en experimentos de VQA o razonamiento sobre imágenes sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio permite comparar Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre el mismo modelo base con el corpus de calibración descrito, útil para decidir el punto de equilibrio calidad/memoria en un despliegue.
- Generación de explicaciones de fórmulas o problemas matemáticos: la calibración con gsm8k sugiere cierta conservación de capacidades de razonamiento numérico, aprovechable en herramientas educativas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica explícitamente; en función de los ~4,66B parámetros y de las cuantizaciones disponibles, Q8_0 requiere aproximadamente 5-6 GB, Q6_K ~4,5-5 GB, Q5_K_M ~3,5-4 GB y Q4_K_M ~3 GB, a lo que se añade memoria para el proyector multimodal y el contexto KV (los tamaños exactos de cada fichero no se listan en la información disponible).
- GPU recomendadas: no se especifican en la model card; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: previsiblemente sí en cuantizaciones Q4_K_M y Q5_K_M con GPUs de 6-8 GB, aunque la información proporcionada no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también librería transformers en el metadato del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-Base-GGUF | 4,66B | no disponible | imagen a texto | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | multimodal (modelo base) | Apache 2.0 | Hugging Face |
| ggufvault/Qwen3.5-4B-Base-i1-GGUF | ~4B | no disponible | imagen a texto | Apache 2.0 | Hugging Face, GGUF iQuant |

No se dispone de datos de rendimiento comparativo entre el modelo base y la versión cuantizada; la única diferencia documentada es el esquema de cuantización (static K-Quants frente a weighted iMatrix iQuants).

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni comportamiento de alucinación; debe validarse con una batería propia antes de producción.
- No se especifica la longitud de contexto del modelo ni del proceso de cuantización, lo que impide garantizar ventanas largas en producción.
- El modelo base es etiquetado como "Base": puede carecer de alineamiento conversacional y de formatos de seguridad, por lo que requiere plantillas y filtros propios.
- La plantilla incluye soporte de thinking, pero no se detalla su activación ni su impacto en latencia.
- Los datos de benchmarks no están disponibles; cualquier afirmación de rendimiento sería una suposición.
- La cuantización Q4_K_M puede degradar ligeramente tareas matemáticas o de código; la calibración descrita mitiga este efecto pero no lo elimina.
- El repositorio pesa 10,4 GB, por lo que la descarga de todas las cuantizaciones requiere espacio de disco significativo; conviene seleccionar un único fichero.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base proviene de Qwen y debe cumplirse también la licencia del modelo original (coincidente según la model card).

## Enlaces

- https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- https://huggingface.co/Qwen/Qwen3.5-4B-Base
- https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- https://huggingface.co/ggufvault
- https://github.com/ggml-org/llama.cpp
