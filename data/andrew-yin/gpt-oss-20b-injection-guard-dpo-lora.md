# andrew-yin/gpt-oss-20b-injection-guard-dpo-lora

## Resumen

El modelo `andrew-yin/gpt-oss-20b-injection-guard-dpo-lora` es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) con un término adicional RPO (Reward Preference Optimization), construido sobre el modelo `openai/gpt-oss-20b` tras fusionar previamente un adaptador SFT de una etapa anterior. Lo desarrolla el usuario andrew-yin y su propósito es actuar como guarda de inyección de prompts: detectar y neutralizar intentos de prompt injection en las entradas del modelo base.

El adaptador no es un modelo autónomo: es un delta de pesos LoRA que debe fusionarse sobre la cadena SFT + base para funcionar. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. Se trata de la primera ejecución de DPO del autor (stage 2) y forma parte de una familia de adaptadores que culmina en versiones posteriores (v2 y v3), donde este adaptador sigue contribuyendo con un peso de 0,2 en la mezcla final.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de alineación de seguridad mediante DPO sobre un modelo abierto de 20B; por otro, advierte de que el adaptador, por sí solo, no es desplegable y requiere un pipeline de fusión específico. El modelo base `openai/gpt-oss-20b` es un transformer denso de 20B parámetros con licencia Apache 2.0, pero los detalles de arquitectura, contexto y entrenamiento del adaptador no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre `openai/gpt-oss-20b` (transformer denso, detalles no disponibles) |
| Parametros totales | no disponible (el adaptador es un delta; el modelo base tiene 20B según su nombre) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del proceso de fusión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango entrenado con DPO más un término RPO. El punto de partida no es el modelo base limpio, sino el resultado de fusionar un adaptador SFT de la etapa 1 (stage 1) sobre `openai/gpt-oss-20b` en la revisión `6cee5e81`. Por tanto, el orden de fusión es obligatorio: primero el adaptador SFT, después este LoRA de DPO. El autor indica explícitamente que el resultado final es el modelo fusionado que se publica en un repositorio companion.

La innovación técnica principal es el uso de DPO con un término RPO para alinear el modelo hacia el rechazo de inyecciones de prompt, en lugar de un simple SFT. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de preferencias, ni los hiperparámetros del LoRA (rango, alpha, dropout). Tampoco se especifica si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Detección y mitigación de prompt injection: el adaptador está entrenado para reconocer y rechazar instrucciones maliciosas embebidas en el prompt del usuario.
- Alineación de seguridad mediante preferencias: el uso de DPO + RPO sugiere una optimización hacia respuestas seguras frente a respuestas vulnerables.
- Herencia de capacidades del modelo base: al fusionarse sobre `openai/gpt-oss-20b`, conserva las capacidades del modelo base (generación de texto, razonamiento, código), aunque no se documentan explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada para el adaptador.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Filtro de entrada en aplicaciones LLM: el adaptador se fusiona sobre el modelo base y se sitúa como primera capa de defensa para clasificar prompts de usuario y bloquear intentos de inyección antes de que lleguen al modelo de producción.
- Evaluación de robustez de pipelines RAG: se puede usar para generar respuestas controladas ante documentos envenenados, midiendo la tasa de éxito de ataques de prompt injection en un sistema de recuperación.
- Guardarraíl en asistentes conversacionales: al heredar el contexto del modelo base, permite gestionar conversaciones multi-turno donde el atacante intenta escalar privilegios a lo largo de varios mensajes.
- Investigación en alineación: sirve como punto de partida reproducible para estudiar el efecto de DPO + RPO en la resistencia a inyecciones, comparando con el adaptador SFT de la etapa 1.
- Base para mezclas de adaptadores: el autor lo reutiliza en las versiones v2 y v3 con pesos de mezcla (0,2 en v3), por lo que es útil como componente en experimentos de model merging.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0 y un adaptador pequeño (0,1 GB), se puede integrar en pipelines internos sin coste de licencia, siempre que se respete la licencia del modelo base.
- Auditoría de seguridad de agentes: se puede emplear para probar si un agente con tool calling es susceptible a instrucciones inyectadas en las herramientas, aunque la información sobre tool calling del adaptador no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,1 GB, pero requiere el modelo base `openai/gpt-oss-20b` fusionado. Para 20B parámetros en FP16 se necesitan aproximadamente 40 GB de VRAM; en cuantización de 8 bits, unos 20 GB; en 4 bits, unos 10-12 GB. Estas cifras son estimaciones genéricas para un modelo de 20B y no están confirmadas en la información disponible.
- GPU recomendadas: A100 40GB o 80GB, H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para cuantizaciones de 8 bits o 4 bits.
- ¿Cabe en consumer GPU? Sí, en RTX 4090 o RTX 3090 con cuantización de 4 bits, siempre que se fusione el adaptador y se cuantice el modelo resultante.
- Opciones de despliegue: al ser un adaptador PEFT, requiere fusión previa con el adaptador SFT y el modelo base; después se puede servir con vLLM, TGI o llama.cpp tras conversión a GGUF. Ollama es viable solo si se genera un GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andrew-yin/gpt-oss-20b-injection-guard-dpo-lora | Adaptador sobre 20B | no disponible | DPO + RPO para prompt injection | apache-2.0 | Hugging Face |
| andrew-yin/gpt-oss-20b-injection-guard-v2 | Mezcla de adaptadores sobre 20B | no disponible | Mezcla de dos adaptadores DPO | no disponible | Hugging Face |
| andrew-yin/gpt-oss-20b-injection-guard-v3 | Mezcla de adaptadores sobre 20B | no disponible | Mezcla con adaptador entrenado por recompensa | no disponible | Hugging Face |
| openai/gpt-oss-20b | 20B | no disponible | Modelo base sin alineación específica de seguridad | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador no es autónomo: debe fusionarse primero el adaptador SFT de la etapa 1 y después este LoRA; invertir el orden o usarlo directamente sobre el modelo base produce un resultado incorrecto.
- Es la primera ejecución de DPO del autor (stage 2) y fue reemplazado como entrada de competición por las versiones v2 y v3; su rendimiento puede ser inferior al de estas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de falsos positivos/negativos en la detección de inyecciones.
- No se especifican los idiomas soportados; la cobertura multilingüe es desconocida.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base `openai/gpt-oss-20b`; verificar compatibilidad para uso comercial en producción.
- Al ser un adaptador de seguridad, existe riesgo de que un atacante lo eluda con prompts adversariales no vistos durante el entrenamiento DPO; no se han publicado métricas de robustez.
- El repositorio tiene un tamaño de 0,1 GB, lo que sugiere un rango LoRA bajo; la capacidad de modificar el comportamiento del modelo base puede ser limitada en comparación con un fine-tuning completo.

## Enlaces

- Hugging Face: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Versión v2: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v2
- Versión v3: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v3
