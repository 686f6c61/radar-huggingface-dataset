# beyoru/Qwen3.5-SafeProbe-2B

## Resumen

Qwen3.5-SafeProbe-2B es un modelo de clasificación de seguridad (guardrail) desarrollado por el usuario beyoru y publicado en Hugging Face. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1.540 millones de parámetros, y se orienta específicamente a la extracción de características y la detección de contenido inseguro, inyección de prompts y ataques de jailbreak. Su pipeline declarado es text-classification y su licencia es Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en la plataforma.

El modelo se posiciona como una sonda ligera ("probe") para sistemas de moderación y firewalls de LLM, con etiquetas que apuntan a casos de uso de seguridad como llm-guard, llm-firewall y detección de prompt-injection. Está etiquetado como ligero y de inferencia rápida, y declara soporte para inglés y vietnamita, además de una etiqueta genérica de multilingüe. La fecha de creación del repositorio es el 5 de noviembre de 2026 y la última actualización el 9 de noviembre de 2026.

La relevancia de este modelo radica en la creciente necesidad de capas de seguridad deterministas y de bajo coste que se sitúen delante de modelos generativos en producción. Al derivar de un modelo de 2B y publicarse con pesos safetensors, es desplegable en infraestructura modesta, aunque su naturaleza de sonda de clasificación implica que su salida debe interpretarse como una señal de seguridad y no como generación de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.541.753.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, vi (etiqueta adicional: multilingual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint Qwen/Qwen3.5-2B, por lo que hereda la arquitectura transformer densa del modelo base con aproximadamente 1.540 millones de parámetros. La información disponible no detalla la composición del dataset de ajuste fino, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO; tampoco se especifican innovaciones como decodificación especulativa o atención lineal. La etiqueta "probe" y el pipeline de text-classification sugieren que el ajuste se orienta a producir representaciones o puntuaciones de seguridad más que a la generación abierta, y la etiqueta custom_code indica que la carga requiere código personalizado del repositorio.

## Capacidades

- Clasificación de seguridad de contenido (safety guardrail) sobre entradas de texto.
- Detección de prompt-injection y de intentos de jailbreak.
- Extracción de características (feature-extraction) para pipelines de moderación.
- Integración como capa de firewall de LLM (llm-guard, llm-firewall).
- Soporte declarado de inglés y vietnamita, con etiqueta multilingüe adicional.
- Inferencia ligera y rápida según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede puntuar mensajes de usuario como señal de seguridad antes de publicarlos, aprovechando su naturaleza de clasificador ligero para procesar alto volumen con bajo coste.
- Firewall de LLM en producción: se sitúa delante de un modelo generativo para filtrar prompts maliciosos, usando las etiquetas de prompt-injection y jailbreak-detection como criterios de bloqueo.
- Detección de jailbreaks en asistentes conversacionales: analiza turnos de entrada para identificar intentos de eludir las políticas del sistema antes de que lleguen al modelo principal.
- Enrutado y pre-filtrado en pipelines RAG: clasifica consultas entrantes para decidir si requieren revisión humana o pueden pasar al generador, reduciendo carga sobre modelos mayores.
- Investigación en seguridad de IA: sirve como sonda de referencia para estudiar la separabilidad de prompts maliciosos frente a benignos en representaciones de un modelo de 2B.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~1,5B en safetensors, puede ejecutarse en GPUs de consumo para tareas de clasificación de baja latencia.
- Soporte a comunidades vietnamitas: cubre moderación en vietnamita e inglés, útil para plataformas con audiencia en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6,2 GB solo para pesos.
- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB para pesos, más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB; en 4 bits, alrededor de 0,8 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más en fp16 y en 4 GB o más con cuantización.
- Opciones de despliegue: transformers (librería declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI, y la etiqueta custom_code puede requerir código específico del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-SafeProbe-2B | ~1,54B | no disponible | Clasificación de seguridad | apache-2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~1,54B (no confirmado) | no disponible | Generación general | no disponible | no disponible |
| Alternativas de guardrail de propósito general | no disponible | no disponible | Moderación | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas.
- Requiere código personalizado (custom_code) para su carga, lo que añade complejidad de integración y riesgo de incompatibilidades con versiones de transformers.
- Cobertura lingüística limitada declarada a inglés y vietnamita; el rendimiento en castellano no está documentado.
- No se documentan métricas de falsos positivos ni falsos negativos, esenciales para calibrar un guardrail en producción.
- Riesgo de que la sonda de seguridad sea eludida por ataques adversariales no vistos en el ajuste.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la condición de acceso gated debe respetarse.
- Al ser un clasificador de seguridad, no debe usarse como generador de texto ni como sustituto de un modelo conversacional.
- No hay información sobre longitud de contexto soportada, lo que limita la planificación de entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/beyoru/Qwen3.5-SafeProbe-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
