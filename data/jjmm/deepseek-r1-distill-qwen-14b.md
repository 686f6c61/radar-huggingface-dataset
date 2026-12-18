# jjmm/DeepSeek-R1-Distill-Qwen-14B

## Resumen

DeepSeek-R1-Distill-Qwen-14B es un modelo de razonamiento de tipo denso de 14.770.033.664 parámetros, destilado por DeepSeek a partir de su modelo de razonamiento DeepSeek-R1 sobre la base de Qwen2.5-14B. La ficha analizada corresponde a una réplica alojada por el usuario `jjmm` en Hugging Face, que reproduce el checkpoint original de `deepseek-ai` bajo licencia MIT. El modelo está orientado a generación de texto conversacional con capacidades reforzadas de razonamiento matemático y de código.

El interés de esta variante radica en que traslada a un tamaño manejable (14B) los patrones de cadena de pensamiento aprendidos por DeepSeek-R1 mediante aprendizaje por refuerzo a gran escala, sin necesidad de ejecutar el modelo completo de 671B parámetros. Según la documentación del modelo original, los modelos destilados de la familia R1 superan en diversos benchmarks a modelos densos de su misma escala y, en el caso de la variante de 32B, a OpenAI-o1-mini.

La arquitectura subyacente es Qwen2 (transformer denso, sin mezcla de expertos), con pesos en formato safetensors y soporte para `transformers` y text-generation-inference. El repositorio ocupa 29,5 GB, lo que corresponde a los pesos en precisión completa (bf16/fp16) más los ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (sin MoE) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-14B soporta hasta 128K tokens; el dato no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible en la ficha; al ser safetensors en bf16/fp16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponible (la ficha no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 29,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con 14.770.033.664 parámetros. No emplea mezcla de expertos: todos los parámetros participan en cada paso de inferencia. La ficha no detalla el número de capas, dimensión oculta ni cabezas de atención, por lo que esos datos se consideran no disponibles en la información proporcionada.

El entrenamiento se realizó por destilación: DeepSeek generó datos de razonamiento (cadenas de pensamiento) con el modelo DeepSeek-R1 completo y ajustó con ellos modelos densos de las familias Qwen2.5 y Llama3. Según la documentación del modelo original, la destilación de los patrones de razonamiento de un modelo grande a uno pequeño rinde mejor que descubrir esos patrones mediante RL directamente en el modelo pequeño. El pipeline de DeepSeek-R1 combinó dos etapas de RL (descubrimiento de patrones de razonamiento y alineamiento con preferencias humanas) y dos etapas de SFT con datos de arranque en frío. El modelo destilado de 14B hereda el comportamiento de razonamiento del modelo profesor, incluyendo la generación de cadenas de pensamiento extensas antes de la respuesta final.

## Capacidades

- Generación de texto conversacional en modo multi-turno.
- Razonamiento explícito mediante cadenas de pensamiento largas (el modelo emite etiquetas think antes de la respuesta; en producción conviene filtrar o gestionar ese contenido).
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y comprensión de código.
- Auto-verificación y reflexión sobre sus propias respuestas, comportamiento emergente del entrenamiento con RL del modelo profesor.
- Soporte de tool calling / function calling: no disponible de forma explícita en la ficha; el modelo base Qwen2.5 sí lo soporta, pero no se confirma para esta destilación.
- Capacidades de agente y razonamiento multi-paso: parcialmente, gracias a las cadenas de pensamiento; no se documenta un modo agente específico.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Resolución de problemas matemáticos y de lógica en entornos educativos o de análisis: el modelo genera cadenas de pensamiento paso a paso, lo que permite inspeccionar el razonamiento y usarlo como tutor o generador de explicaciones detalladas.
- Asistencia en programación: generación de funciones, depuración y explicación de código, aprovechando su entrenamiento en tareas de código y su capacidad de razonar sobre el problema antes de escribir la solución.
- Generación de datos sintéticos de razonamiento: al producir trazas de cadena de pensamiento de calidad, puede usarse para crear datasets de entrenamiento para modelos más pequeños o para ajuste fino de dominio.
- Análisis y verificación de pipelines de datos: tareas de razonamiento multi-paso sobre especificaciones, esquemas o reglas de negocio, donde la transparencia del razonamiento ayuda a auditar las conclusiones.
- Chatbot técnico especializado: atención a desarrolladores con conversaciones multi-turno sobre documentación, errores y arquitectura, siempre que se gestione el contenido de las etiquetas think en la salida.
- Evaluación comparativa de modelos de razonamiento: como referencia densa de 14B para medir el impacto de la destilación frente a modelos entrenados con RL desde cero en la misma escala.
- Prototipado en local de asistentes de razonamiento: al caber en GPUs de consumo con cuantización, permite experimentar con flujos de razonamiento antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reproduce la introducción general de la familia DeepSeek-R1 y menciona que los modelos destilados rinden excepcionalmente bien en benchmarks, pero la tabla de resultados no está incluida en el contenido proporcionado. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 30 GB de pesos, por lo que se necesitan del orden de 32-40 GB de VRAM considerando caché KV y overhead.
- VRAM estimada con cuantización de 8 bits: aproximadamente 15-16 GB de pesos, viable en GPUs de 24 GB.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): aproximadamente 8-9 GB de pesos, viable en GPUs de consumo de 12-16 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 para bf16; una RTX 4090 (24 GB) es suficiente con cuantización de 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, con cuantización (RTX 3090/4090 de 24 GB en 8 bits; RTX 4070/4080 de 12-16 GB en 4 bits).
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), vLLM, llama.cpp (mediante conversión a GGUF), Ollama y LM Studio (con GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B (esta ficha) | 14,77B | No disponible en la ficha | Cadena de pensamiento destilada de R1 | MIT | Hugging Face (réplica `jjmm` y original `deepseek-ai`) |
| DeepSeek-R1-Distill-Qwen-32B | 32B (aprox.) | No disponible en la ficha | Cadena de pensamiento destilada de R1 | MIT | Hugging Face (`deepseek-ai`) |
| DeepSeek-R1-Distill-Llama-8B | 8B (aprox.) | No disponible en la ficha | Cadena de pensamiento destilada de R1 | MIT | Hugging Face (`deepseek-ai`) |
| Qwen2.5-14B-Instruct | 14B (aprox.) | Hasta 128K tokens (según documentación de Qwen) | Sin modo de razonamiento explícito | Licencia Qwen (no MIT) | Hugging Face (`Qwen`) |

La comparativa se limita a los datos disponibles: los modelos destilados de la familia R1 comparten licencia MIT y enfoque de razonamiento, mientras que la base Qwen2.5-14B-Instruct difiere en licencia y en no exponer cadenas de pensamiento largas por defecto.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de razonamiento destilado, puede generar cadenas de pensamiento plausibles pero incorrectas; conviene verificar las conclusiones en tareas críticas.
- Contenido de razonamiento en la salida: el modelo emite etiquetas think con cadenas de pensamiento extensas, lo que incrementa la longitud de la respuesta y el consumo de tokens; es necesario filtrarlas o gestionarlas en producción.
- Idiomas: la ficha no declara idiomas soportados; el comportamiento multilingüe no está garantizado y debe validarse empíricamente.
- Contexto: la longitud de contexto no está confirmada en la ficha; no asumir 128K sin verificar en la configuración del modelo.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; los sesgos heredados de los datos de entrenamiento de Qwen2.5 y de los datos de destilación de R1 no están cuantificados.
- Licencia: MIT, permisiva para uso comercial, pero la réplica `jjmm` no es el repositorio oficial; para producción conviene usar el checkpoint original de `deepseek-ai` y verificar su integridad.
- Repositorio réplica: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento ni de validación de la copia.
- Tool calling y modo agente: no confirmados para esta destilación; si se necesitan, deben probarse antes de integrarlos en un pipeline.

## Enlaces

- Repositorio analizado: https://huggingface.co/jjmm/DeepSeek-R1-Distill-Qwen-14B
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Paper de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Repositorio GitHub de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Licencia MIT del proyecto: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Referencia arXiv: https://arxiv.org/abs/2501.12948
