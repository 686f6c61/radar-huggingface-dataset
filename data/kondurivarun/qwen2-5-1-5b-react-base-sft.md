# kondurivarun/qwen2.5-1.5b-react-base-sft

## Resumen

`kondurivarun/qwen2.5-1.5b-react-base-sft` es un ajuste fino por supervisión (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario kondurivarun en Hugging Face. Su propósito declarado, según las etiquetas del repositorio, es el entrenamiento para razonamiento y uso de herramientas en bucle ReAct (Reason + Act) con capacidad de tool calling y comportamiento de agente conversacional. El modelo conserva la arquitectura y el tamaño del checkpoint base: 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) en precisión completa.

El ajuste se realizó con la librería Unsloth, según las etiquetas del Hub, y el resultado se distribuye en formato safetensors compatible con transformers y con text-generation-inference. Es relevante como ejemplo de especialización ligera de un modelo pequeño para tareas de agente, un patrón cada vez más habitual para desplegar asistentes con tool calling en hardware de consumo. El repositorio está restringido (gated): requiere aceptar las condiciones de acceso en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2 con 1.543.714.304 parámetros. Sobre ese checkpoint se aplicó un ajuste fino supervisado (SFT) orientado a trazas de razonamiento y acción estilo ReAct, con soporte de tool calling y conversación multi-turno, según las etiquetas `sft`, `tool-calling`, `agent` y `react` del repositorio. El entrenamiento se llevó a cabo con Unsloth, una librería de optimización de fine-tuning que reduce el consumo de memoria y acelera el entrenamiento de modelos pequeños y medianos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del ajuste más allá de la metodología SFT y la herramienta Unsloth. Tampoco se documentan hiperparámetros ni la duración del entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento en bucle ReAct (Reason + Act): el ajuste está orientado a producir trazas de pensamiento y acciones intercaladas.
- Tool calling / function calling, según las etiquetas del repositorio.
- Comportamiento de agente con razonamiento multi-paso, orientado a tareas que requieren invocar herramientas.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües: limitadas al inglés según la etiqueta `en`; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio ni modo de pensamiento extendido en la información disponible.

## Casos de uso

- Asistentes de agente con herramientas: el modelo puede integrarse en un bucle ReAct que alterna razonamiento y llamadas a funciones (APIs, búsqueda, cálculo), aprovechando su ajuste específico para tool calling.
- Automatización de flujos conversacionales: atención al cliente o soporte técnico en inglés con conversaciones multi-turno, desplegable en hardware modesto gracias a su tamaño de 1,5B parámetros.
- Orquestación de tareas simples en pipelines de agentes: como planificador ligero que decide qué herramienta invocar en cada paso antes de delegar en modelos mayores.
- Prototipado rápido de agentes: validación de prompts y flujos ReAct en entornos de desarrollo con una sola GPU de consumo, antes de escalar a modelos mayores.
- Generación de código asistida por herramientas: el modelo puede emitir llamadas a funciones de ejecución o análisis estático dentro de un entorno de desarrollo.
- Evaluación comparativa de métodos de SFT: como referencia reproducible para estudiar el efecto del ajuste ReAct sobre un modelo base pequeño con licencia Apache 2.0.
- Despliegue en entornos con restricciones de memoria: inferencia en GPUs de 8-16 GB o en CPU mediante cuantización, para tareas de agente de baja latencia y alcance limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en torno a 4-6 GB en la práctica.
- VRAM estimada con cuantización de 8 bits: aproximadamente 1,6-2 GB de pesos.
- VRAM estimada con cuantización de 4 bits: aproximadamente 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16; GPUs de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 6-8 GB o más, y en CPU con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama son compatibles con la familia Qwen2.5-1.5B pero no están declarados explícitamente para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kondurivarun/qwen2.5-1.5b-react-base-sft | 1,5B | No disponible | SFT para ReAct y tool calling | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | Instrucción general | Apache 2.0 | Público en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Instrucción general | Apache 2.0 | Público en Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | No disponible en esta ficha | Instrucción general | Llama 3.2 Community License | Público en Hugging Face |

El modelo se diferencia de su base por el ajuste específico para agentes ReAct y tool calling; frente a alternativas de tamaño similar, mantiene la licencia permisiva Apache 2.0, aunque su acceso está restringido y su soporte idiomático declarado se limita al inglés.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base y de los datos de ajuste, no descritos.
- Riesgo de alucinación: propio de un modelo de 1,5B parámetros; en tareas de agente, las llamadas a herramientas pueden ser incorrectas o inventadas, por lo que se recomienda validación externa.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada en esta ficha y debe consultarse en la model card del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el modelo tiene 0 descargas y 1 like en el momento de la consulta, sin benchmarks publicados; no se recomienda su uso en producción sin evaluación propia. El ajuste SFT no garantiza adherencia estricta al formato de tool calling.
- Al ser un ajuste de un modelo pequeño, su capacidad de razonamiento multi-paso es limitada frente a modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-base-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Librería Unsloth: https://github.com/unslothai/unsloth
- Documentación de transformers: https://huggingface.co/docs/transformers
- Text Generation Inference: https://huggingface.co/docs/text-generation-inference
