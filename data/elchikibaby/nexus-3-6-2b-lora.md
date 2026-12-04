# Elchikibaby/NEXUS-3.6-2B-LoRA

## Resumen

NEXUS 3.6-2B-LoRA es un ajuste fino mediante LoRA sobre el modelo base Qwen3.5-2B de Alibaba, publicado por el usuario Elchikibaby bajo la marca ZYVORA. Está orientado a tareas de programación: generación, explicación y corrección de código en lenguajes como Python, Lua/Luau, JavaScript, Java, C++ y SQL, con soporte declarado para castellano e inglés. El repositorio ocupa solo 0,1 GB, lo que es coherente con un adaptador LoRA y no con los pesos completos del modelo.

El modelo se entrenó con Unsloth sobre un conjunto de aproximadamente 10 069 conversaciones que combina CodeFeedback, Luaucoder, Magicoder OSS/Evol-Instruct y OpenHermes-2.5-Spanish. La inclusión de este último dataset sugiere un esfuerzo por mantener capacidades conversacionales en español, mientras que los datasets de código aportan la especialización técnica.

La relevancia práctica del modelo es acotada: se trata de un proyecto personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni pipeline declarado. Su interés principal reside en ser un ejemplo de ajuste LoRA de bajo coste sobre una base de 2B parámetros, potencialmente desplegable en dispositivos móviles mediante cuantización GGUF Q4_K_M, como indica el propio autor para su uso en PocketPal AI en iPhone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B); ajuste mediante LoRA |
| Parametros totales | 2B (modelo base); el adaptador LoRA publicado no declara su número de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M mencionado por el autor; safetensors para los pesos LoRA |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-2B, un transformer decoder-only de 2 000 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA utilizando la librería Unsloth, que optimiza el entrenamiento de adaptadores de bajo rango mediante kernels personalizados y gestión eficiente de memoria. No se especifican en la información disponible el rango del adaptador, el alpha, la tasa de aprendizaje ni el número de épocas.

El dataset de entrenamiento comprende aproximadamente 10 069 conversaciones procedentes de cuatro fuentes: CodeFeedback (instrucciones de código con feedback), Luaucoder (especializado en Lua/Luau), Magicoder OSS/Evol-Instruct (generación de código diversa) y OpenHermes-2.5-Spanish (conversación general en español). No se documenta si hubo fases de RLHF o DPO posteriores al ajuste supervisado, ni el número total de tokens de entrenamiento. La combinación de datasets técnicos con un corpus conversacional en español apunta a un objetivo de asistente de programación bilingüe.

## Capacidades

- Generación de código en Python, Lua/Luau, JavaScript, Java, C++ y SQL, según la model card.
- Explicación de código y corrección de errores (la card menciona "escribe, explica y arregla código").
- Conversación multi-turno en español e inglés, apoyada por el corpus OpenHermes-2.5-Spanish.
- Especialización en Lua/Luau derivada del dataset Luaucoder, poco habitual en modelos generalistas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión ni audio.
- No se declaran capacidades matemáticas específicas más allá de las heredadas del modelo base.

## Casos de uso

- Asistencia de programación en Lua/Luau para desarrollo de mods y scripts de Roblox: el dataset Luaucoder aporta ejemplos específicos del ecosistema, lo que lo hace adecuado para autocompletar y explicar scripts de este dominio.
- Generación de snippets en Python para scripts de automatización: el modelo puede producir funciones cortas y explicarlas en español, útil en entornos educativos o de prototipado rápido.
- Revisión de código y detección de errores en proyectos pequeños: dado su tamaño de 2B, encaja en flujos de revisión automatizada de bajo coste donde no se requiere razonamiento profundo.
- Traducción técnica entre español e inglés en contextos de programación: la combinación de datasets de código en inglés con OpenHermes en español permite explicar conceptos técnicos en ambos idiomas.
- Despliegue en dispositivos móviles: el autor indica el uso del archivo GGUF Q4_K_M en PocketPal AI para iPhone, lo que lo hace viable como asistente de código offline en el teléfono.
- Prototipado de asistentes conversacionales bilingües de bajo coste: al ser un adaptador LoRA sobre una base Apache 2.0, se puede integrar en pipelines de experimentación sin grandes requisitos de infraestructura.
- Enseñanza de fundamentos de SQL y Java: puede generar ejemplos y explicaciones en castellano para alumnos principiantes, aunque con las cautelas propias de un modelo de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 4-5 GB para el modelo base de 2B; en cuantización Q4_K_M, alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantizaciones de 4 bits basta con 2-3 GB, por lo que cabe en GPUs de gama de entrada e incluso en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; también en Apple Silicon mediante llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors si se fusiona el adaptador con la base; Unsloth para reentrenamiento o fusión del LoRA.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NEXUS 3.6-2B-LoRA | 2B (base) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste LoRA personal, sin benchmarks |
| Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | Hugging Face (unsloth) | Modelo generalista original, sin especialización en código |
| Qwen2.5-Coder-1.5B | 1.5B | 32 768 tokens (según familia Qwen2.5-Coder) | Apache 2.0 | Hugging Face, ampliamente usado | Especializado en código, con benchmarks publicados |
| StarCoder2-3B | 3B | 16 384 tokens | BigCode OpenRAIL-M | Hugging Face | Especializado en código, licencia con restricciones de uso |

La comparación con Qwen2.5-Coder-1.5B y StarCoder2-3B es orientativa: ambos son alternativas establecidas para generación de código en el rango de 1,5-3B parámetros, con documentación y evaluaciones públicas que NEXUS 3.6 no ofrece. La ventaja diferencial de NEXUS 3.6 es su soporte declarado de español y su especialización en Lua/Luau, ausente en los otros dos.

## Limitaciones y advertencias

- Proyecto personal sin tracción: cero descargas y cero likes en el momento de la consulta, sin revisión comunitaria.
- Ausencia total de benchmarks: no hay evidencia cuantitativa de su rendimiento en código ni en español.
- Modelo base de 2B parámetros: capacidad limitada para razonamiento complejo, contextos largos y tareas de código de gran escala.
- Contexto no declarado: se desconoce la ventana máxima, lo que dificulta planificar su uso en repositorios grandes.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en APIs y sintaxis de lenguajes menos representados en el dataset.
- El dataset de entrenamiento (unas 10 069 conversaciones) es reducido; puede haber sobreajuste a los estilos de CodeFeedback y Luaucoder.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El uso en iPhone vía PocketPal AI con Q4_K_M implica pérdida de precisión adicional respecto a los pesos originales.
- No se documenta el pipeline de la tarea, lo que puede complicar la integración automática en algunas herramientas.
- La fecha de creación indicada (2026-11-30) es futura respecto a la mayoría de referencias, lo que sugiere posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Elchikibaby/NEXUS-3.6-2B-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth: https://github.com/unslothai/unsloth
- PocketPal AI: https://pocketpal.ai
- Dataset CodeFeedback: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset Magicoder: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset OpenHermes-2.5-Spanish: https://huggingface.co/datasets/bertin-project/OpenHermes-2.5-Spanish
