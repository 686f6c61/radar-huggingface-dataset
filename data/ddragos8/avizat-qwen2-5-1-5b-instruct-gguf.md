# ddragos8/avizat-qwen2.5-1.5b-instruct-GGUF

## Resumen

AVIZAT Qwen2.5-1.5B-Instruct es un ajuste fino (QLoRA v2) del modelo Qwen/Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario ddragos8 en Hugging Face y distribuido unicamente en formato GGUF cuantizado Q4_K_M. El modelo está especializado en procedimientos administrativos rumanos: según la model card, se entrenó exclusivamente con datos sintéticos de trámites administrativos en rumano, sin PII real de ciudadanos, sin solapamiento con un catálogo real denominado RoAdmin-Bench y sin contaminación de datos.

La relevancia de este modelo es acotada y de nicho: demuestra un flujo completo de especialización de un modelo pequeño (1.5B parámetros) mediante QLoRA regularizado más cuantización con llama-imatrix, orientado a dominios administrativos rumanos y a despliegues locales ligeros. No es un modelo de propósito general ni compite en benchmarks abiertos; sus datos de rendimiento y licencia no están publicados en la información disponible.

El repositorio ocupa 2.0 GB, cuenta con 340 descargas y 0 likes, fue creado el 28 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5; detalles internos no disponibles) |
| Parametros totales | 1.543.714.304 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (calibración con llama-imatrix sobre 80 segmentos sintéticos de train.jsonl) |
| Idiomas soportados | Rumano (dominio de entrenamiento, según la model card); "no disponibles" como listado oficial en metadatos |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo Qwen2.5-1.5B-Instruct.Q4_K_M.gguf); safetensors no disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. Sobre esa base se aplicó un ajuste QLoRA v2 con los siguientes hiperparámetros declarados: r=16, lora_alpha=16, lora_dropout=0.05, learning rate 1e-4, neftune_noise_alpha=5.0 y parada temprana a media época (half-epoch early stopping). El autor describe el entrenamiento como multi-tarea regularizado y basado exclusivamente en datos sintéticos de procedimientos administrativos rumanos, con cero PII real, cero solapamiento con el catálogo real RoAdmin-Bench y cero contaminación.

Tras el ajuste, el modelo se cuantizó a Q4_K_M con llama-imatrix, calibrando la matriz de importancia estrictamente con 80 segmentos sintéticos del archivo train.jsonl. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas adicionales de DPO o RLHF más allá del ajuste supervisado sobre el modelo instruct. Tampoco se detallan innovaciones técnicas adicionales ni datos sobre decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en el Hub).
- Especialización declarada en procedimientos administrativos rumanos, según el autor.
- Capacidad de ajuste a instrucciones (hereda el formato instruct de Qwen2.5; etiquetas think no declaradas en la model card).
- Soporte multilingüe: no disponible; el entrenamiento se declara en rumano, y el modelo base Qwen2.5 es multilingüe, pero el modelo card no lo detalla.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente de trámites administrativos en rumano: responder consultas sobre procedimientos (documentos necesarios, plazos, tasas) a partir de la especialización del ajuste, con riesgo de alucinación que debe mitigarse con fuentes verificadas.
- Chatbot de atención al ciudadano de alcance limitado: desplegado en local con un runtime GGUF, para orientar sobre procedimientos antes de derivar a un sistema oficial real.
- Prototipado de sistemas documentales en administración pública rumana: como punto de partida para evaluar la viabilidad de asistentes de bajo coste en entornos con restricciones de hardware.
- Evaluación de contaminación y calidad de datos sintéticos: el propio diseño (cero PII, cero solapamiento con RoAdmin-Bench) lo convierte en objeto de estudio metodológico para investigar entrenamiento con datos sintéticos.
- Despliegue en entornos con hardware modesto: su tamaño de 1.5B cuantizado a Q4_K_M permite ejecución en CPU o GPU consumer para tareas de generación de texto ligera.
- Base para nuevos ajustes: puede servir como modelo inicial para experimentos de QLoRA adicionales sobre dominios administrativos relacionados, gracias al formato GGUF y al esquema de cuantización documentado.
- Educación sobre pipelines QLoRA + imatrix: sirve como ejemplo reproducible de cuantización calibrada con llama-imatrix sobre datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluación en rumano administrativo (RoAdmin-Bench), y no hay tablas comparativas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M de ~1.5B parámetros, del orden de 1–1.5 GB de pesos; el overhead de contexto (no especificado) elevaría el consumo total, orientativamente 2–3 GB.
- GPU recomendadas: no disponibles explícitamente; por tamaño, cualquier GPU consumer con ≥4 GB de VRAM es candidata, y también CPU.
- Cabe en GPU consumer: sí, como indica el tamaño del repositorio (2.0 GB), en tarjetas como RTX 3060/4060 o superiores; en tarjetas con menos de 4 GB habría que reducir contexto.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; los tags del Hub incluyen endpoints_compatible y el formato GGUF; vLLM y TGI no se han documentado para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVIZAT Qwen2.5-1.5B-Instruct (este) | 1.5B | No disponible | No disponible (sin benchmarks) | No disponible | GGUF Q4_K_M en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en la información (modelo base) | No disponible aquí | No disponible en la información | Widely available (según la información del Hub) |
| Otros ajustes QLoRA de 1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables documentados en la información proporcionada; la única referencia segura es el propio modelo base Qwen/Qwen2.5-1.5B-Instruct.

## Limitaciones y advertencias

- Licencia no declarada: el uso comercial es incierto hasta que el autor concrete la licencia del ajuste y se respete la licencia del modelo base Qwen2.5.
- Riesgo de alucinación: especializado en trámites administrativos mediante datos sintéticos; no debe usarse como fuente de verdad legal o administrativa oficial.
- Entrenamiento exclusivamente sintético: puede presentar brechas frente a procedimientos reales y a variaciones regionales no cubiertas en el dataset.
- Contexto no documentado: no se especifica la ventana de contexto heredada del modelo base ni su comportamiento con contexto largo.
- Idiomas: la model card declara rumano; en otros idiomas el comportamiento puede degradarse respecto al modelo base.
- Metadatos incompletos: sin pipeline declarado, sin lista oficial de idiomas y sin información sobre tool calling o razonamiento multi-paso; el uso en producción requiere evaluación propia.
- Sesgos: no se documentan análisis de sesgos ni de robustez.
- Repositorio pequeño y poco validado (340 descargas, 0 likes): sin evidencia pública de uso extendido ni auditorías independientes.

## Enlaces

- Hugging Face: https://huggingface.co/ddragos8/avizat-qwen2.5-1.5b-instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
