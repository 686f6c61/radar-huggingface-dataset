# aflah/qwen2.5-1.5b-clean

## Resumen

`aflah/qwen2.5-1.5b-clean` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 del modelo `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario aflah. El objetivo del ajuste es especializar el modelo base en el uso de herramientas (tool calling), entrenándolo sobre el subconjunto "clean" de 10.000 ejemplos del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`.

El modelo conserva la arquitectura Qwen2 del original (transformer decoder-only con 1.543.714.304 parámetros, aproximadamente 1,5 mil millones) y el repositorio incluye el checkpoint consolidado en safetensors junto con el tokenizador y la plantilla de chat. Se publica bajo el pipeline `text-generation` y es compatible con text-generation-inference y endpoints.

Es relevante como ejemplo de especialización ligera y reproducible de un modelo pequeño para tareas de invocación de funciones, un caso de uso creciente en pipelines de agentes. Sin embargo, la información pública del repositorio es mínima (0 descargas, 0 likes, sin licencia ni idiomas declarados) y no se han publicado benchmarks ni métricas de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó longitud de secuencia 4.096 |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5, no declarados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16), con tokenizador y plantilla de chat en el repo |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5 con 1.543.714.304 parámetros. El ajuste fue de parámetros completos en precisión BF16 sobre el subconjunto "clean" de 10.000 ejemplos del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`, orientado a tool calling.

Los hiperparámetros declarados en la model card son: una época de entrenamiento, longitud de secuencia de 4.096 tokens, tamaño de batch efectivo de 16, tasa de aprendizaje de 1e-5, sin sequence packing y con FlashAttention 2. No se mencionan fases de RLHF, DPO u otras etapas de alineamiento adicionales, ni datos sobre el número total de tokens procesados o la composición detallada del dataset. La innovación principal es la especialización en invocación de herramientas sobre un modelo base pequeño, lo que reduce el coste de inferencia frente a alternativas de mayor tamaño.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Tool calling / function calling, reforzado mediante SFT sobre el subconjunto Dolci de uso de herramientas.
- Razonamiento multi-paso y uso en agentes: el ajuste está orientado a "tool deference" (deferencia a herramientas), es decir, a que el modelo decida cuándo invocar una función externa.
- Capacidades multilingües: no declaradas en la ficha; dependen del modelo base.
- Capacidades de código y matemáticas: no evaluadas ni declaradas específicamente en la información disponible.
- Modo de pensamiento con etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Agentes con invocación de funciones: el modelo puede generar llamadas estructuradas a APIs externas en flujos de automatización, aprovechando el SFT específico sobre Dolci tool-use para reducir errores de formato en la llamada.
- Asistentes de atención al cliente con integración de herramientas: al ser un modelo de 1,5B, permite desplegar un asistente conversacional que consulte bases de datos o sistemas de tickets con coste de inferencia bajo.
- Enrutamiento de consultas en pipelines RAG: el modelo puede decidir qué herramienta o retriever invocar antes de responder, actuando como planificador ligero dentro de un sistema mayor.
- Automatización de tareas internas (calendario, correo, CRM): integrado mediante function calling en flujos de trabajo donde la latencia y el coste importan más que la profundidad de razonamiento.
- Prototipado rápido de agentes en desarrollo: su tamaño permite ejecutarlo en una GPU de consumo y validar diseños de tool calling antes de escalar a modelos mayores.
- Clasificación y extracción estructurada con esquemas: el modelo puede devolver JSON o argumentos de función a partir de texto libre, útil en pipelines de extracción de datos.
- Evaluación de datasets de tool use: sirve como baseline ajustado para comparar estrategias de SFT sobre Dolci frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de tool calling, y el repositorio no reporta comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo de pesos, más overhead de KV cache y activaciones; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el repo), endpoints compatibles; vLLM, llama.cpp y Ollama son viables si se generan los formatos correspondientes, aunque el autor no publica versiones GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-1.5b-clean | ~1,5B | No disponible (entrenado a 4.096) | Tool calling (SFT sobre Dolci) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (según documentación de Qwen2.5) | Instrucciones generales | Apache 2.0 (según documentación de Qwen2.5) | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | ~1,2B | 128.000 tokens (según documentación de Meta) | Instrucciones generales | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (según documentación de Hugging Face) | Instrucciones generales | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; deben verificarse antes de usarse en producción. El modelo objeto de esta ficha no declara licencia ni idiomas, lo que dificulta la comparación directa en esos ejes.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del ajuste ni se confirma que herede la del modelo base; el uso comercial requiere verificación previa.
- Idiomas no declarados: aunque el modelo base Qwen2.5 es multilingüe, la ficha no confirma el soporte tras el ajuste.
- Riesgo de alucinación: como todo modelo de 1,5B, la precisión factual es limitada y el ajuste en tool calling no elimina errores en la generación de argumentos o en la decisión de invocar herramientas.
- Sesgos conocidos: no se documentan sesgos específicos del ajuste; los sesgos del modelo base Qwen2.5-1.5B-Instruct persisten.
- Contexto limitado: el entrenamiento usó secuencias de 4.096 tokens y la ficha no declara la ventana efectiva tras el ajuste; no se recomienda asumir el contexto extendido del modelo base sin verificación.
- Sin benchmarks ni evaluación: no hay métricas que confirmen la mejora frente al modelo base en tool calling, por lo que el rendimiento real es desconocido.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Especialización estrecha: el ajuste sobre 10.000 ejemplos de Dolci puede degradar capacidades generales del modelo base no relacionadas con tool calling; no se reportan evaluaciones de olvido catastrófico.
- Fecha de creación en los metadatos (2026-12-17): conviene verificar la autenticidad y procedencia del repositorio antes de integrarlo en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen2.5-1.5b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
