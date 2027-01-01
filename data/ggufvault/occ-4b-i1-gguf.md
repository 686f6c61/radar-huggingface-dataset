# ggufvault/OCC-4B-i1-GGUF

## Resumen

OCC-4B-i1-GGUF es la edición cuantizada en formato GGUF del modelo OCC-4B, publicada por el usuario ggufvault a partir del modelo base occ-ai/OCC-4B, cuyo linaje aguas arriba es Qwen/Qwen3.5-4B. Se trata de una distribución orientada a la inferencia local: los pesos se han convertido con llama.cpp y comprimido con un perfil no lineal de cuantización IQ4_XS protegido con tensores de salida y embeddings en Q8_0, de modo que el resultado ocupa aproximadamente 2,8 GB en el repositorio del Hub.

El modelo conserva la arquitectura declarada del original, Qwen3_5ForConditionalGeneration, con algo más de 4.326 millones de parámetros en los metadatos del Hub (la model card indica 4,66B, una discrepancia atribuible a la contabilidad de parámetros multimodales). Es relevante ahora porque permite ejecutar un modelo de 4B con plantilla de chat ChatML lista para razonamiento (etiquetas think) y llamadas a herramientas en Ollama, LM Studio, Jan o llama.cpp sobre hardware de consumo, sin necesidad de GPU de datacenter.

La licencia Apache 2.0 del modelo base facilita el uso comercial, y la cuantización se ha calibrado con un corpus híbrido de chat, llamadas a herramientas, código y cadena de pensamiento, lo que reduce la degradación en esas tareas respecto a una cuantización genérica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, según la arquitectura del modelo base) |
| Parametros totales | 4.326.350.848 según metadatos del Hub (la model card indica 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con tensores de salida y embeddings en Q8_0; los K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (producido con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo base, solo la cuantización realizada por ggufvault. La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a la familia Qwen 3.5 de Qwen, y el modelo admite entradas multimodal text+image en la plantilla de chat (tokens vision_start, image_pad y video_pad, con contadores de imágenes y vídeos), lo que indica soporte de visión en el modelo original. El tag image-text-to-text refuerza esa capacidad.

La cuantización emplea el método iMatrix de llama.cpp con un perfil compacto de cuantización no lineal (IQ) y protección de tensores críticos en Q8_0. La calibración se realizó con el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, combinando chat multi-turno, llamadas a herramientas, matemáticas con cadena de pensamiento y código. La plantilla de chat Jinja2 del modelo base (ChatML de Qwen, preparada para razonamiento) se incrusta en la clave tokenizer.chat_template del GGUF, con 7.757 caracteres, lista para usar con --jinja. Los tokens de parada son <|im_end|> y <|im_start|>, y el formato de llamada a herramientas usa la etiqueta tool_call con un JSON name/arguments.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento con etiquetas think (heredado del modelo base, listado como Thinking-Ready).
- Llamadas a herramientas y funciones mediante tool_call, con soporte de integración en Ollama, LM Studio y llama.cpp con --jinja.
- Generación de código y matemáticas, reforzada por la calibración con gsm8k y python_code_instructions.
- Multimodalidad de entrada (imagen y vídeo) según la plantilla de chat y los tags del repositorio; la cuantización GGUF de este repo es principalmente de texto, por lo que el soporte effective de visión depende de llama.cpp y no se detalla.
- Ejecución local completamente offline en runtimes de la familia GGUF.
- Compatible con endpoints OpenAI-style (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo admite conversaciones multi-turno con ChatML y llamadas a herramientas, por lo que puede gestionar sesiones con un backend de funciones (consultas de pedidos, cambios de reserva) en un servidor pequeño con Ollama y una única GPU de 8-16 GB.
- Asistentes de código en IDE o CLI: con IQ4_XS ocupa aproximadamente 2,8 GB, es adecuado para ejecutarse en un portátil con 8-16 GB de VRAM mientras genera snippets de Python o explica código, aprovechando la calibración con instrucciones de código.
- Agentes locales con razonamiento paso a paso: el modo de razonamiento (etiquetas think) y el soporte de tool calling lo hacen apto para cadenas de decisiones con varias llamadas (lectura de archivos, consulta a APIs) en entornos sin conexión.
- Tutoría de matemáticas: la calibración con gsm8k refuerza problemas aritméticos; puede explicar soluciones paso a paso en modo razonamiento para estudiar en local sin enviar datos a servicios externos.
- Clasificación y extracción de información desde capturas de pantalla: la plantilla soporta imágenes (tokens vision_start/image_pad), por lo que puede usarse para extraer texto o datos tabulares de capturas, siempre validando el resultado en un pipeline posterior.
- Prototipado rápido de aplicaciones de chat: los archivos GGUF permiten arrancar en LM Studio o Ollama en minutos para validar prompts y plantillas antes de migrar a la versión de mayor precisión.
- Asistente de documentación técnica offline en portátil: gracias a los 2,8 GB de tamaño total puede ejecutarse en un equipo con GPU de 8 GB (RTX 3060/4060) para resumir documentación y generar borradores de texto en un entorno aislado.
- Despliegue en entornos con regulación de privacidad: al ser Apache 2.0 y ejecutarse en local, puede integrarse en pipelines que no pueden enviar datos a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye figuras de benchmark del modelo base (OCC-4B en modo instruct y thinking), pero sin valores numéricos en el texto; conviene consultar las imágenes del repositorio base para obtener las cifras.

## Requisitos de hardware

- VRAM estimada: con IQ4_XS el peso es de aproximadamente 2,5-2,8 GB; el uso total con KV cache y el contexto activo suele quedar entre 3 y 6 GB según la longitud de contexto.
- Cabe en GPU de consumo: cualquier GPU con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, incluso portátiles con 6-8 GB en cuantizaciones más agresivas).
- En CPU: funcionamiento viable con llama.cpp (AVX2 o superior); el rendimiento depende del número de hilos y de la memoria disponible.
- Opciones de despliegue: llama.cpp (con --jinja para la plantilla de chat), Ollama, LM Studio, Jan, Open WebUI; tag endpoints_compatible para servicios OpenAI-style.
- Alternativas de cuantización: Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio ggufvault/OCC-4B-GGUF si se prefiere mayor fidelidad o un tamaño intermedio.
- Latencia y throughput: no disponibles (no hay cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/OCC-4B-i1-GGUF (este) | 4,33B (metadatos) | no disponible | apache-2.0 | GGUF IQ4_XS | Cuantización iMatrix con protección Q8_0, plantilla ChatML con thinking |
| ggufvault/OCC-4B-GGUF | 4,33B (base) | no disponible | apache-2.0 | GGUF K-Quants | Mismo modelo base, cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| occ-ai/OCC-4B | 4,33B (base) | no disponible | apache-2.0 | safetensors | Versión original sin cuantizar en GGUF |
| Qwen/Qwen3.5-4B | 4B aprox. | no disponible | no disponible | no disponible | Modelo de linaje declarado; no se indican datos comparativos específicos |

No se han publicado tablas comparativas de rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de 4B; no hay benchmarks publicados que permitan cuantificarlo.
- Los datos de idiomas no están disponibles: aunque el modelo base es Qwen 3.5, soporte y calidad en castellano no están verificados en esta ficha.
- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales de safetensors; la calibración con un corpus híbrido mitiga la degradación en chat, código y matemáticas, pero no la elimina.
- La discrepancia de parámetros entre metadatos del Hub (4,33B) y la model card (4,66B) debe tenerse en cuenta al dimensionar memoria y rendimiento.
- El soporte multimodal (imagen/vídeo) aparece en la plantilla de chat, pero no se documenta la longitud de contexto ni las pruebas de calidad con visión en este repositorio.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base aguas arriba Qwen/Qwen3.5-4B antes de uso comercial, ya que la ficha no la especifica.
- El perfil de cuantización se calibró con un corpus específico (bartowski_v6); dominios muy alejados (derecho, medicina, idiomas no entrenados) pueden degradarse más.
- La model card se corta antes de terminar la plantilla Jinja2 en el texto disponible: conviene inspeccionar la plantilla completa incrustada en el GGUF antes de integrarla en producción.
- Al ser un modelo de 4B, no es adecuado para tareas de razonamiento complejo o generación de grandes volúmenes de código sin supervisión humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OCC-4B-i1-GGUF
- Repositorio de cuantizaciones K-Quant: https://huggingface.co/ggufvault/OCC-4B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Linaje aguas arriba: https://huggingface.co/Qwen/Qwen3.5-4B
- Figuras de benchmark del modelo base: https://huggingface.co/occ-ai/OCC-4B/resolve/main/figures/OCC-4B_instruct_benchmarks.png y https://huggingface.co/occ-ai/OCC-4B/resolve/main/figures/OCC-4B_thinking_benchmarks.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
