# elrashid/gate-gemma-2-9b-it-l21

## Resumen

`elrashid/gate-gemma-2-9b-it-l21` es un modelo derivado de `google/gemma-2-9b-it` desarrollado por el usuario elrashid, orientado a tareas de seguridad en IA (guardrail) y clasificación de prompts mediante el uso de autoencoders dispersos (sparse autoencoders, SAE) sobre la capa 21 del modelo base. El sufijo `l21` indica que el artefacto está vinculado a la capa 21 del transformer de Gemma 2 9B, lo que sugiere un uso centrado en interpretabilidad mecanicista y extracción de características internas para decidir si un prompt debe permitirse o bloquearse.

El modelo se distribuye bajo un acuerdo de acceso restringido (gated) con licencia de tipo research-use-access-agreement, lo que limita su uso a investigación previa aceptación de condiciones en Hugging Face. El repositorio aparece con tamaño 0.0 GB en el momento de la consulta y sin descargas ni likes registrados, lo que indica que los pesos pueden no estar publicados íntegramente o que el artefacto es de muy reciente creación.

Su relevancia radica en que combina un modelo base consolidado (Gemma 2 9B instruct, con 9.000 millones de parámetros y ventana de contexto de 8.192 tokens) con una técnica de interpretabilidad aplicada a filtrado de contenido, un enfoque poco común frente a los guardrails clásicos basados en clasificadores dedicados o en system prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 2 9B) con SAE sobre capa 21 |
| Parametros totales | 9.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor del modelo base; no confirmado para el derivado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | research-use-access-agreement (acceso restringido) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it`, un transformer decoder-only de 9.000 millones de parámetros entrenado por Google con atención por ventanas deslizantes y atención global alternadas, vocabulario de 256.000 tokens y 8.192 tokens de contexto. Sobre ese backbone, el autor introduce un autoencoder disperso (SAE) entrenado sobre las activaciones de la capa 21, lo que permite descomponer las representaciones internas en características interpretables y usar esas características como señal para clasificar o filtrar prompts.

La información disponible no detalla el número de tokens de entrenamiento del SAE, la composición del dataset de prompts utilizada para calibrar la compuerta (gate), ni si hubo ajuste fino adicional con RLHF o DPO sobre el modelo base. Tampoco se especifica el método exacto de agregación de características ni el umbral de decisión de la compuerta. Los tags indican explícitamente las áreas `ai-safety`, `guardrail`, `sparse-autoencoder`, `interpretability`, `quantization` y `prompt-classification`, lo que confirma la intención del artefacto.

## Capacidades

- Clasificación de prompts como permitidos o bloqueados mediante una compuerta derivada de características SAE de la capa 21.
- Extracción de características interpretables de las activaciones internas del modelo base.
- Hereda las capacidades de generación de texto, razonamiento, código y matemáticas de Gemma 2 9B instruct (no verificadas específicamente en este derivado).
- Soporte de conversaciones multi-turno dentro de la ventana de contexto del modelo base.
- Capacidad multilingüe heredada de Gemma 2 (no confirmada en la información disponible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Filtrado de prompts en pipelines de moderación: la compuerta puede evaluar cada prompt de entrada y decidir si se permite antes de pasar al modelo generador, usando características interpretables de la capa 21 en lugar de un clasificador opaco.
- Investigación en interpretabilidad mecanicista: permite estudiar qué características internas de Gemma 2 se activan ante prompts maliciosos o sensibles, facilitando análisis de circuitos y representaciones.
- Auditoría de seguridad de sistemas LLM: al exponer las características activadas, el equipo puede justificar por qué un prompt fue bloqueado, algo difícil con guardrails basados solo en puntuaciones de salida.
- Detección temprana de jailbreaks: la compuerta puede operar sobre la representación interna antes de generar texto, reduciendo el coste frente a generar y luego filtrar.
- Análisis de sesgos y contenido sensible en corpus: aplicar el SAE para etiquetar características asociadas a temáticas específicas y construir estadísticas sobre un conjunto de prompts.
- Prototipado de guardrails ligeros: combinado con cuantización, el artefacto puede servir como componente de un sistema de seguridad en entornos de investigación con recursos limitados.
- Evaluación comparativa de técnicas de seguridad: usar la compuerta como línea base frente a clasificadores dedicados (Llama Guard, ShieldGemma) en estudios académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Gemma 2 9B: aproximadamente 18-20 GB en FP16/BF16, unos 10-12 GB en cuantización de 8 bits y 6-8 GB en cuantización de 4 bits (estimaciones basadas en el tamaño del modelo base, no confirmadas para este derivado).
- GPU recomendadas para el modelo base: A100 40 GB, H100 80 GB, L40S o RTX 4090 24 GB para FP16; RTX 3090 24 GB o RTX 4080 16 GB en cuantización de 4-8 bits.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, RTX 4080) si se cuantiza a 4 u 8 bits; en FP16 requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con Gemma 2 en formatos estándar; para el componente SAE y la compuerta será necesario código específico del autor (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gate-gemma-2-9b-it-l21 | 9.000 M (base) | 8.192 tokens (base) | Guardrail con SAE en capa 21 | research-use-access-agreement | Gated en Hugging Face |
| google/gemma-2-9b-it | 9.000 M | 8.192 tokens | LLM instruct generalista | Gemma Terms of Use | Público con aceptación |
| Llama Guard 3 (8B) | 8.000 M | 128.000 tokens (base Llama 3.1) | Clasificador de seguridad | Llama 3.1 Community License | Público con aceptación |
| ShieldGemma 9B | 9.000 M | 8.192 tokens | Clasificador de seguridad | Gemma Terms of Use | Público con aceptación |

## Limitaciones y advertencias

- Licencia `research-use-access-agreement`: el uso comercial no está permitido sin acuerdo explícito; además el repositorio es gated y requiere aceptar condiciones.
- El repositorio figura con tamaño 0.0 GB, por lo que los pesos pueden no estar disponibles o estar incompletos; verificar antes de planificar su uso.
- No hay información pública sobre sesgos, tasas de falsos positivos/negativos de la compuerta ni sobre el dataset de calibración.
- El componente SAE está entrenado sobre una capa concreta (21) de Gemma 2 9B; cambios en la versión del modelo base o en la tokenización pueden invalidar la compuerta.
- Riesgo de alucinación heredado del modelo base si se usa para generación; el propósito declarado es de clasificación, no de generación libre.
- Idiomas soportados no documentados; la cobertura multilingüe de la compuerta no está garantizada.
- No se documentan mecanismos de resistencia a ataques adversariales específicos contra el SAE ni contra la compuerta.
- La fecha de creación (2026-07-04) y la ausencia de descargas indican un artefacto sin validación comunitaria; usar con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/gate-gemma-2-9b-it-l21
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- DOI asociado: 10.57967/hf/9434
