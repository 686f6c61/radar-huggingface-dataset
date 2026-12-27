# ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF

## Resumen
Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF es la versión cuantizada en formato GGUF del modelo DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, un fine-tune multimodal derivado de la línea Qwen3 y publicado por el usuario ggufvault. El modelo pesa unos 8.631 millones de parámetros (9,09B según la model card) y está pensado para ejecutarse localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que rebaja sensiblemente las necesidades de memoria frente a los pesos originales.

Se trata de un modelo conversacional con plantilla ChatML preparada para razonamiento tipo thinking, capacidades de visión mediante mmproj y etiquetado explícitamente como "heretic", "abliterated" y "uncensored", lo que indica que se ha aplicado una técnica de abliteration para reducir los mecanismos de rechazo del modelo base. La cuantización estática se ha generado con llama.cpp en los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M, con una calibración en el corpus bartowski_v6 orientada a chat, tool calling, código y cadena de pensamiento.

Es relevante para desarrolladores que necesitan un modelo multimodal de unos 9B parámetros que quepa en GPUs de consumo y que hayan de desplegarse en entornos locales o air-gapped. La licencia declarada es Apache 2.0, y el repositorio ocupa 21,9 GB en total.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyección visual) |
| Parametros totales | 8,631,101,056 (~9,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticas); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una familia transformer con cabecera condicional para texto e imagen (pipeline image-text-to-text). La versión cuantizada conserva la plantilla Jinja2 de ChatML de 7.764 caracteres embebida en `tokenizer.chat_template`, con etiquetas de visión `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` para insertar imágenes en los turnos de usuario. El modelo base declara `base_model_relation: quantized` respecto de DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, y este a su vez apunta en su linaje a trohrbaugh/Qwen3.6-27B-heretic-ara.

La cuantización se ha realizado con llama.cpp mediante conversión estática K-Quant, sin datos publicados sobre el número de tokens de entrenamiento del modelo upstream ni sobre composición del dataset original. La calibración de los GGUF se ha hecho con el corpus bartowski_v6 (edición GGUFVault v6 Hybrid Chat+Tool+Code+CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar calidad en conversación multi-turno, tool calling, razonamiento matemático y código tras la cuantización. La model card no documenta procesos específicos de RLHF, DPO o decodificación especulativa, ni innovaciones técnicas adicionales del modelo base más allá de la abliteration que sugiere el nombre.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Comprensión de imagen y texto (multimodal, pipeline image-text-to-text).
- Razonamiento en modo thinking mediante etiquetas think en la plantilla ChatML.
- Soporte de tool calling / function calling con etiquetas `<tool_call>` y JSON en el prompt.
- Ejecución agéntica multi-paso mediante tool calling estructurado.
- Generación de código (el corpus de calibración incluye python_code_instructions_18k_alpaca).
- Razonamiento matemático (la calibración usa openai/gsm8k).
- Modelo "abliterated" y "uncensored": presenta una tasa reducida de rechazos frente a temas sensibles.
- Compatible con endpoints HTTP (`endpoints_compatible` en los tags) para integrarse en servicios.

## Casos de uso
- Atención al cliente local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML y, si se dispone de GPU con contexto adecuado, mantener historial largo; el formato Q4_K_M reduce su huella para desplegarlo en servidores con GPU de gama media.
- Automatización con agentes: el soporte de `<tool_call>` en JSON permite orquestar llamadas a funciones desde frameworks como LangChain o LlamaIndex integrados vía Ollama o llama.cpp server.
- Análisis de documentos con imágenes: al soportar visión mediante mmproj, puede extraer texto y contexto de capturas, gráficos o diagramas en inglés o chino, útil para back-office documental.
- Asistente de desarrollo local: el entrenamiento con código y el soporte de tool calling permiten integrarlo en IDE o en scripts que invoquen la API local de llama.cpp server, con cuantización Q5_K_M para equilibrar velocidad y fidelidad.
- Generación creativa sin filtros: el ajuste abliterated lo hace adecuado para escritura creativa y guiones donde las restricciones de seguridad por defecto resultan demasiado conservadoras.
- Despliegue air-gapped o de investigación: los GGUF permiten ejecutar el modelo en máquinas sin conexión con Ollama o LM Studio, sin enviar datos a terceros.
- Evaluación de cuantizaciones para investigación: la existencia de varias variantes (Q8_0, Q6_K, Q5_K_M, Q4_K_M y las IQ en otro repo) lo convierte en objeto de estudio para comparar degradación de calidad frente a tamaño.

## Benchmarks y rendimiento
La model card del repositorio GGUF incluye una tabla copiada del modelo base etiquetada como "Base Model Benchmarks & Figures", pero su contenido corresponde a variables físicas de radiación y flujo solar (kW, kJ/h, mL/hr) sin relación con benchmarks de modelos. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo el modelo de 9,09B, sin proyector visual):
  - Q8_0: aproximadamente 9,5–10,5 GB
  - Q6_K: aproximadamente 7,5–8,5 GB
  - Q5_K_M: aproximadamente 6,5–7,5 GB
  - Q4_K_M: aproximadamente 5,5–6,5 GB
  - Con mmproj y contexto largo, sumar 1–2 GB adicionales.
- GPU recomendadas: RTX 3090/4090 con 24 GB para Q6_K o Q8_0 con contexto largo; RTX 4060 Ti 16 GB o RTX 4070 12 GB para Q5_K_M y Q4_K_M; A100/H100 solo si se busca servicio multiusuario con contexto muy largo.
- ¿Cabe en GPU de consumo? Sí: en Q4_K_M y Q5_K_M cabe en tarjetas de 8 GB en el límite, y con holgura en 12–16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers con soporte GGUF (p. ej. vía llama-cpp-python). La model card confirma estos entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF | 9,09B | no disponible | Sí (mmproj) | Apache 2.0 | GGUF en HF |
| DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness | 9,09B | no disponible | Sí | Apache 2.0 | safetensors en HF |
| ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF | 9,09B | no disponible | Sí (mmproj) | Apache 2.0 | GGUF iMatrix en HF |
| trohrbaugh/Qwen3.6-27B-heretic-ara | ~27B | no disponible | no disponible | no disponible | HF (linaje del base) |

La comparativa con otros modelos de la familia Qwen o abliterados queda limitada por la ausencia de benchmarks en la información disponible. La diferencia entre el repositorio actual y el i1-GGUF está en el esquema de cuantización (K-quants estáticas frente a iMatrix weighted quants).

## Limitaciones y advertencias
- Sesgos conocidos: no documentados explícitamente, pero la filtración por abliteration tiende a amplificar salidas tóxicas o sesgadas en temas sensibles.
- Riesgo de alucinación: inherente a la familia Qwen3; no hay evaluación específica publicada para esta variante.
- Limitaciones de contexto e idioma: sólo se declaran inglés y chino; no hay confirmación de soporte de castellano ni de contexto máximo.
- Restricciones de licencia: la model card indica Apache 2.0, pero el modelo base declara la misma licencia y conviene verificar que la cadena de derivación (abliteration y fine-tune) no añada términos adicionales no documentados.
- Caveat de producción: al ser un fine-tune "uncensored", no es adecuado para aplicaciones expuestas al público sin una capa de moderación externa.
- La model card incluye una tabla de "benchmarks" sin sentido técnico (flujos solares), señal de documentación poco fiable; conviene auditar la información del modelo base antes de usarlo en producción.
- La cuantización Q4_K_M puede degradar ligeramente el rendimiento en tareas matemáticas o de código; se recomienda Q6_K o Q8_0 para casos críticos.
- No se dispone de métricas de throughput ni de latencia en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere comunidad reducida y poca validación externa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness
- Variante iMatrix (i1-GGUF): https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.6-27B-heretic-ara
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibración bartowski_v6: no disponible
- Dataset teknium/OpenHermes-2.5: no disponible en la información proporcionada
- Dataset openai/gsm8k: no disponible en la información proporcionada
- Dataset iamtarun/python_code_instructions_18k_alpaca: no disponible en la información proporcionada
