# EthicalSecurity-Agency-ceo/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo DeepSeek-R1-Distill-Qwen-7B, un modelo de lenguaje de 7.615.616.512 parámetros derivado del Qwen 7B de Alibaba y destilado a partir de DeepSeek-R1. Lo publica el usuario EthicalSecurity-Agency-ceo, aunque la model card indica que las cuantizaciones las ha realizado bartowski con llama.cpp (release b4514) empleando el método imatrix.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de 7B en hardware con recursos limitados, ofreciendo múltiples niveles de cuantización (desde f32 hasta Q2_K_L) para adaptarse a distintos presupuestos de VRAM y RAM. Es relevante porque permite desplegar localmente un modelo con capacidad de razonamiento en formato GGUF, compatible con entornos como LM Studio, llama.cpp y Ollama.

El repositorio ocupa 147,5 GB y agrupa todos los ficheros de cuantización. El formato de prompt indicado en la model card es `<｜begin▁of▁sentence｜>{system_prompt}<｜User｜>{prompt}<｜Assistant｜>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen 7B destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32, f16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, Q3_K_XL, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q2_K_L, Q3_K_S |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base DeepSeek-R1-Distill-Qwen-7B es un transformer de 7.615.616.512 parámetros obtenido mediante destilación de DeepSeek-R1 sobre la arquitectura Qwen 7B. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de este repositorio concreto es el proceso de cuantización: todas las variantes se generaron con llama.cpp (release b4514) usando la opción imatrix con un dataset específico, lo que mejora la calidad de las cuantizaciones de baja precisión. Las variantes con sufijo `_L` (Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_XL, Q2_K_L) emplean Q8_0 para los pesos de embedding y salida, lo que según la model card mejora la calidad respecto a las variantes estándar del mismo nivel.

## Capacidades
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento: el modelo base es una destilación de DeepSeek-R1, orientado a tareas de razonamiento; la model card no detalla el modo de razonamiento explícito.
- Capacidad de seguir un formato de prompt específico con tokens especiales (`<｜begin▁of▁sentence｜>`, `<｜User｜>`, `<｜Assistant｜>`).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión, audio: no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_M (4,68 GB) o Q5_K_M (5,44 GB) permiten ejecutar el modelo en GPU consumer con 8 GB de VRAM, usando llama.cpp o LM Studio.
- Despliegue en portátiles y equipos con poca RAM: las variantes Q3_K_M (3,81 GB) o IQ3_M (3,57 GB) permiten inferencia en CPU con memoria limitada, a costa de menor calidad.
- Prototipado de asistentes conversacionales: el formato de prompt con system prompt y turnos User/Assistant permite construir chatbots multi-turno en local sin depender de APIs externas.
- Evaluación de modelos de razonamiento en entornos aislados: al ser un GGUF ejecutable offline, es adecuado para pruebas de razonamiento en entornos sin conexión o con requisitos de privacidad.
- Integración en pipelines de generación de texto por lotes: llama.cpp permite ejecución por línea de comandos o mediante servidor local, facilitando el procesamiento de grandes volúmenes de texto.
- Experimentación con cuantizaciones imatrix: el repositorio ofrece un rango amplio de niveles de cuantización para comparar calidad frente a tamaño en un mismo modelo base.
- Uso en Apple Silicon: las variantes Q4_1 y Q4_0 incluyen repacking online para ARM, lo que según la model card mejora los tokens/watt en silicio de Apple.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: f32 30,47 GB; f16 15,24 GB; Q8_0 8,10 GB; Q6_K 6,25 GB; Q5_K_M 5,44 GB; Q4_K_M 4,68 GB; Q3_K_M 3,81 GB; Q2_K_L 3,55 GB (tamaños de fichero según la model card; la VRAM real añade overhead de contexto KV).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 8 GB de VRAM; las de Q3 y Q2 caben en GPUs de 6 GB o menos, aunque la model card advierte de calidad reducida.
- Opciones de despliegue: llama.cpp (release b4514 para la cuantización), LM Studio (mencionado explícitamente en la model card), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es DeepSeek-R1-Distill-Qwen-7B (7.615.616.512 parámetros, formato original en safetensors), del que este repositorio es una versión cuantizada en GGUF con múltiples niveles de precisión.

## Limitaciones y advertencias
- La licencia no está indicada en la información del repositorio; debe consultarse la licencia del modelo base (deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) antes de uso comercial.
- Los idiomas soportados no están documentados en la información disponible.
- La longitud de contexto no está indicada en la información disponible.
- Las cuantizaciones de baja precisión (Q3, Q2, IQ3) tienen calidad reducida según la propia model card; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 147,5 GB, por lo que descargar la rama completa no es práctico; la model card indica descargar ficheros individuales.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-19; no hay evidencia de validación por la comunidad.
- La model card del repositorio corresponde a la de bartowski (quantized_by: bartowski), no a una model card propia del publicador EthicalSecurity-Agency-ceo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio original de cuantizaciones (bartowski): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp/
- Release de llama.cpp b4514: https://github.com/ggerganov/llama.cpp/releases/tag/b4514
- Dataset imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- LM Studio: https://lmstudio.ai/
