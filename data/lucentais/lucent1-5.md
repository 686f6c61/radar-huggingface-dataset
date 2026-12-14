# LucentAIs/Lucent1.5

## Resumen

Lucent 1.5 es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) orientado a código y conversación, publicado por LucentAIs (KirkAI, subsidiaria de Kirk Industries LLC). No se trata de un modelo entrenado desde cero: es un fine-tune del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, sobre el que se aplicó un adaptador QLoRA entrenado con un currículo por etapas y posteriormente se fusionó (merge) en una copia del modelo base en precisión de 16 bits. El resultado es un checkpoint estándar de Transformers listo para usarse con `AutoModelForCausalLM`.

La relevancia de este modelo es limitada y conviene ser explícito: el propio autor lo describe como experimental y el volumen de datos de entrenamiento es de 122 ejemplos originales repartidos en seis generaciones de currículo. La evaluación publicada consiste en un cuestionario fijo de cinco preguntas (identidad, aritmética, razonamiento temporal, una expresión de código y manejo de incertidumbre) en el que el modelo obtiene 3/5 (60 %). Es decir, el modelo hereda la práctica totalidad de sus capacidades del base Qwen2.5-Coder-7B-Instruct, y el fine-tune aporta un ajuste de estilo y comportamiento más que conocimiento nuevo.

Arquitectura transformer decoder-only de la familia Qwen2, contexto de 32.768 tokens heredado del base, licencia Apache 2.0 y pesos en safetensors de 16 bits (15,2 GB en el repositorio). Es un modelo de nicho, útil como ejemplo de pipeline de fine-tune con Unsloth y merge de adaptadores, no como alternativa de producción a modelos con benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tune con QLoRA fusionado |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | No disponible en el repositorio (solo se publican pesos en 16 bits); compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | No disponible (el base Qwen2.5-Coder soporta multilingue, pero el autor no declara lista de idiomas) |
| Licencia | Apache 2.0 (siguiendo el modelo base) |
| Formato de pesos | safetensors (Transformers, 16 bits) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2 con aproximadamente 7,6 mil millones de parámetros, derivado directamente de Qwen2.5-Coder-7B-Instruct. El proceso de entrenamiento consistió en aplicar un adaptador QLoRA sobre el modelo base, entrenado con un currículo por etapas ("six staged curriculum generations") compuesto por 122 ejemplos originales, y después fusionar el adaptador en una copia del base para producir un checkpoint de 16 bits. No hay entrenamiento desde cero, ni datos de preentrenamiento propios, ni información publicada sobre número de tokens de entrenamiento, composición del dataset, RLHF o DPO.

La innovación técnica destacable no está en la arquitectura (que es la del base) sino en el método: uso de Unsloth para el fine-tune eficiente y merge del adaptador para distribuir un modelo único sin dependencias de PEFT. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido. El contexto de 32.768 tokens y el tokenizador son los del base Qwen2.5-Coder.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Asistencia en código: explicación de conceptos de programación, generación de fragmentos y resolución de expresiones, heredado de Qwen2.5-Coder-7B-Instruct.
- Razonamiento aritmético y temporal básico (evaluado de forma superficial en el cuestionario del autor).
- Manejo explícito de incertidumbre en algunos casos (una de las cinco preguntas del quiz).
- Soporte de tool calling / function calling: no documentado por el autor; el base lo soporta, pero no hay evidencia de que el fine-tune lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas por el autor; dependen del base.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de código en entornos de desarrollo: el modelo puede explicar conceptos como diccionarios de Python o estructuras de datos, integrándose vía Transformers en un script local para pruebas rápidas de UX conversacional.
- Ejemplo educativo de pipeline de fine-tune: sirve para demostrar el flujo completo QLoRA + merge con Unsloth sobre un base conocido, útil en cursos o tutoriales de ajuste fino.
- Generación de documentación técnica breve: puede redactar explicaciones de fragmentos de código en un pipeline interno, siempre con revisión humana dado el riesgo de error.
- Base para experimentos de alineación de estilo: al ser un merge de un adaptador pequeño, es un punto de partida para estudiar cómo 122 ejemplos modifican el comportamiento de un modelo de 7 B.
- Chat de soporte interno no crítico: para consultas de programación de baja responsabilidad donde un fallo no tenga consecuencias graves y haya revisión posterior.
- Evaluación comparativa de metodologías de merge: útil para investigadores que quieran medir el impacto de fusionar adaptadores QLoRA frente a usar el adaptador por separado con PEFT.
- No recomendado para atención al cliente en producción, generación de código autónoma en CI/CD ni tareas que requieran precisión verificada, por la ausencia de benchmarks y el tamaño mínimo del dataset.

## Benchmarks y rendimiento

El autor solo publica un cuestionario interno de cinco preguntas con resultado 3/5 (60 %), que él mismo califica como "smoke check" y no como benchmark. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Quiz interno del autor (5 preguntas) | 3/5 (60 %) | Identidad, aritmética, razonamiento temporal, expresión de código e incertidumbre; no es un benchmark |
| MMLU / HumanEval / GSM8K | No disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 18-20 GB para contextos moderados.
- GPU recomendadas para 16 bits: A100 40 GB, H100, L40S, RTX A6000 (48 GB). En RTX 4090 (24 GB) cabe con contexto limitado y `device_map="auto"`.
- GPU consumer: cabe en RTX 3090/4090 (24 GB) en 16 bits con contexto reducido; en GPUs de 8-16 GB es necesario cuantizar (GGUF Q4_K_M ~4,5-5 GB, AWQ/GPTQ 4 bits ~4-5 GB).
- Opciones de despliegue: Transformers (soporte nativo), llama.cpp/Ollama y vLLM/TGI tras convertir los pesos a los formatos correspondientes; el repositorio no incluye copias cuantizadas.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucent 1.5 | ~7,6 B | 32.768 | Solo quiz interno 3/5 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | ~7,6 B | 32.768 | Amplios (HumanEval, MBPP, etc. publicados por Qwen) | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-6.7B-Instruct | ~6,7 B | 16.384 | Publicados por DeepSeek | Licencia propia permisiva con restricciones | Hugging Face |
| CodeLlama-7B-Instruct | ~6,7 B | 16.384 | Publicados por Meta | Llama 2 Community License | Hugging Face |

La comparación relevante es con su propio base: Lucent 1.5 no aporta mejoras verificables sobre Qwen2.5-Coder-7B-Instruct y sí añade incertidumbre al no publicar benchmarks. Para uso en producción, el base es la opción racional.

## Limitaciones y advertencias

- Dataset de entrenamiento mínimo (122 ejemplos): el fine-tune no puede aportar conocimiento sustancial nuevo y el riesgo de sobreajuste a esos ejemplos es alto.
- Evaluación insuficiente: un quiz de cinco preguntas no establece fiabilidad; el autor lo reconoce explícitamente.
- Alucinación: el modelo puede producir afirmaciones incorrectas sobre código, aritmética, razonamiento e identidad propia.
- Sin acceso a herramientas, repositorios ni información actual salvo que la aplicación lo proporcione.
- Idiomas no declarados: no hay garantía de calidad fuera de los idiomas del base.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar los términos del base y las obligaciones de atribución.
- El repositorio contiene solo pesos; no incluye servicio de inferencia ni aplicación de chat.
- Sin descargas ni validación de la comunidad (0 descargas, 0 likes en el momento de la consulta): no hay evidencia externa de calidad.
- Para producción, revisar cada respuesta; no apto para código autónomo sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucentAIs/Lucent1.5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Unsloth (herramienta de fine-tune): https://unsloth.ai/
- Sitio del autor (KirkAI): https://kirkclient.com/
