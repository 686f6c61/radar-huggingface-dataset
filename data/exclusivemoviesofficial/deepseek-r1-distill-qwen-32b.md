# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B

## Resumen

DeepSeek-R1-Distill-Qwen-32B es un modelo de lenguaje denso de 32.700 millones de parámetros (32,76 mil millones según los pesos en safetensors) obtenido por destilación del modelo de razonamiento DeepSeek-R1 sobre la base Qwen2.5-32B. Lo desarrolla DeepSeek AI y se distribuye bajo licencia MIT. El repositorio reseñado aquí es una reproducción de los pesos originales publicada por Exclusive Movies Ltd, que declara que todos los ficheros compartidos con el repositorio fuente son idénticos byte a byte (comparación sha256 de 15 ficheros) y que no ha entrenado, ajustado ni evaluado el modelo.

El modelo resuelve el problema de obtener capacidades de razonamiento tipo cadena de pensamiento (chain-of-thought) en un tamaño que cabe en una sola GPU de 80 GB en precisión completa y en GPUs de consumo con cuantización. Según la model card original, supera a OpenAI-o1-mini en diversos benchmarks y establece un nuevo estado del arte para modelos densos de su categoría. Es relevante porque combina un tamaño manejable (32B) con un rendimiento de razonamiento que hasta hace poco requería modelos mucho mayores o propietarios.

La arquitectura es un transformer denso tipo Qwen2, con licencia MIT, publicado en formato safetensors y compatible con transformers, text-generation-inference y endpoints compatibles. El repositorio ocupa 65,5 GB e incluye los pesos en precisión de entrenamiento (probablemente bfloat16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parámetros totales | 32.763.876.352 (32,76 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (formato de pesos safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen2 (tag `qwen2` en Hugging Face), con 32,76 mil millones de parámetros. No es un modelo de mezcla de expertos (MoE), por lo que todos los parámetros se activan en cada paso de inferencia. La model card original describe el proceso de destilación: DeepSeek-R1 se utiliza como profesor para generar datos de razonamiento que se emplean en el ajuste supervisado (SFT) de la base Qwen2.5-32B, de modo que el modelo pequeño aprende los patrones de cadena de pensamiento del modelo grande.

El entrenamiento del modelo profesor DeepSeek-R1 combinó dos etapas de SFT (con datos de arranque en frío, cold-start) y dos etapas de aprendizaje por refuerzo (RL) orientadas a descubrir patrones de razonamiento y alinear con preferencias humanas. La innovación destacable es que DeepSeek-R1-Zero demostró que las capacidades de razonamiento pueden incentivarse puramente mediante RL sin SFT previo, y que esas capacidades se transfieren a modelos densos más pequeños mediante destilación. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni detalles del proceso de destilación (temperatura, número de muestras, etc.).

## Capacidades

- Generación de texto y razonamiento multi-paso con cadenas de pensamiento largas (el modelo emplea etiquetas think para delimitar el razonamiento interno).
- Razonamiento matemático: la model card indica rendimiento destacado en tareas de matemáticas, superando a o1-mini según los benchmarks del autor original.
- Generación de código: capacidad de programación evaluada en los benchmarks del modelo profesor.
- Razonamiento científico y de sentido común.
- Conversación multi-turno (tag `conversational`).
- Autoverificación y reflexión durante el razonamiento (capacidades emergentes del entrenamiento con RL del modelo profesor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modelo está orientado a razonamiento multi-paso, pero no se documenta integración específica con frameworks de agentes.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales: modo de razonamiento (thinking), sin visión ni audio documentados.

## Casos de uso

- Resolución de problemas matemáticos y demostraciones: el modelo puede generar cadenas de pensamiento paso a paso para problemas de competición, cálculo simbólico o verificación de demostraciones, aprovechando la destilación del razonamiento de DeepSeek-R1 y su tamaño de 32B que permite ejecución local.
- Generación y revisión de código en producción: puede integrarse en pipelines de CI/CD para revisar parches, explicar errores de compilación o generar tests, con la ventaja de que el razonamiento explícito facilita la auditoría de las decisiones del modelo.
- Asistente de investigación técnica: para analizar papers, derivar fórmulas o contrastar hipótesis, el modelo puede exponer su razonamiento y permitir que el investigador verifique cada paso.
- Tutoría educativa de matemáticas y ciencias: el modo de razonamiento permite mostrar al estudiante el proceso de resolución, no solo la respuesta final, lo que es útil en plataformas de aprendizaje adaptativo.
- Análisis de datos y generación de scripts: dado un conjunto de datos o un problema de análisis, el modelo puede razonar sobre el enfoque, escribir el código de procesamiento y explicar los resultados.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo de 32B con licencia MIT, puede ejecutarse en infraestructura propia (on-premise) sin depender de APIs externas, lo que encaja en sectores regulados que no pueden enviar datos a terceros.
- Evaluación comparativa de razonamiento: como modelo de referencia abierto para experimentos de investigación sobre destilación y razonamiento, permite reproducir resultados sin acceso a modelos propietarios.

## Benchmarks y rendimiento

La model card original afirma que DeepSeek-R1-Distill-Qwen-32B supera a OpenAI-o1-mini en diversos benchmarks y logra un nuevo estado del arte para modelos densos, pero no se incluyen en la información proporcionada las tablas numéricas de resultados (MMLU, HumanEval, GSM8K, etc.). Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible. La única afirmación cualitativa es la superioridad frente a o1-mini en los benchmarks del autor original, verificable en el repositorio fuente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 65,5 GB (el tamaño del repositorio), por lo que requiere una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs menores con paralelismo de tensor.
- Cuantización a 8 bits: aproximadamente 33 GB de VRAM, viable en una RTX 4090 (24 GB) solo con cuantización a 4 bits o con offloading parcial.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 17-20 GB, cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB), y en GPUs de 16 GB con cuantización más agresiva y contexto reducido.
- GPU recomendadas: A100 80GB o H100 80GB para precisión completa; RTX 4090/3090 para cuantización 4 bits; múltiples RTX 4090 con tensor parallelism para bf16.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan en la información proporcionada integraciones con vLLM, llama.cpp u Ollama, aunque al ser un modelo Qwen2 es probable que existan conversiones GGUF de la comunidad (no verificadas aquí).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B | 32,76 B (denso) | no disponible | Supera a o1-mini según el autor | MIT | Hugging Face (reproducción) |
| DeepSeek-R1-Distill-Qwen-14B | 14 B (denso) | no disponible | Inferior al 32B según la familia de destilados | MIT | Hugging Face |
| DeepSeek-R1-Distill-Llama-70B | 70 B (denso) | no disponible | Superior al 32B según la familia de destilados | MIT | Hugging Face |
| OpenAI o1-mini | no disponible (propietario) | no disponible | Referencia de comparación del autor | Propietaria | API de OpenAI |

La comparación con o1-mini se basa en la afirmación cualitativa de la model card original; no se dispone de cifras numéricas en la información proporcionada. Los modelos de la misma familia (14B y 70B) son las alternativas naturales por tamaño y licencia.

## Limitaciones y advertencias

- El repositorio es una reproducción no oficial de los pesos originales; el publicador (Exclusive Movies Ltd) no ha entrenado, evaluado ni modificado el modelo, y las afirmaciones de rendimiento son del autor original (DeepSeek AI).
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos; la cadena de pensamiento explícita no garantiza la validez de la conclusión.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y el chino puede degradarse.
- Longitud de contexto no documentada en esta ficha; verificar en la configuración del modelo antes de usarlo con contextos largos.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas, pero conviene revisar los términos del repositorio fuente y las licencias de las dependencias (Qwen2).
- El modelo está orientado a razonamiento; puede generar respuestas excesivamente largas o repetitivas en tareas simples, un problema documentado en la familia R1.
- No se documentan capacidades de tool calling ni de visión; no asumir su disponibilidad.
- El tamaño de 65,5 GB en bfloat16 limita el despliegue a hardware de gama alta o a cuantizaciones que pueden degradar el rendimiento.

## Enlaces

- Repositorio reseñado: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Repositorio fuente: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Paper de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Repositorio GitHub de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Licencia MIT del proyecto: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
- arXiv del paper: https://arxiv.org/abs/2501.12948
