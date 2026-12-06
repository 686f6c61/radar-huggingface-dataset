# Cortex-AI-Company/NOVA-Tendo-3.8

## Resumen

NOVA-Tendo-3.8 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct en su version cuantizada a 4 bits, publicado por el usuario Cortex-AI-Company en Hugging Face. Se trata, por tanto, de un modelo derivado de la familia Qwen2.5 de Alibaba, especializada en generacion y compresion de codigo, sobre el que se ha aplicado un entrenamiento adicional con la libreria Unsloth y TRL de Hugging Face. El resultado conserva la arquitectura transformer decoder-only de Qwen2 y un total de 1.543.714.304 parametros.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado para generacion de texto conversacional en ingles. Su relevancia practica es limitada: se trata de una publicacion con cero descargas y cero likes en el momento de redactar esta ficha, sin model card detallada, sin datos de entrenamiento publicados y sin benchmarks. No obstante, al estar construido sobre Qwen2.5-Coder-1.5B-Instruct, hereda las capacidades base de ese modelo para tareas de codigo y conversacion.

El interes de esta ficha radica en documentar un caso tipico de fine-tuning ligero con Unsloth sobre un modelo pequeno (1.5B), un escenario habitual para desarrolladores que quieren adaptar un modelo de codigo a un dominio concreto con recursos limitados. La ausencia de informacion sobre el dataset de ajuste y de evaluacion hace imposible recomendar su uso en produccion sin una validacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | El modelo base de partida esta en 4 bits (bnb-4bit); los pesos publicados son safetensors sin cuantizar declarada en la model card |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y sesgos de atencion (QKV bias) caracteristicos de la familia Qwen2. El modelo parte de la version Instruct de Qwen2.5-Coder-1.5B, que ya incorpora un ajuste supervisado y preferencias para seguir instrucciones y generar codigo.

El entrenamiento adicional se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO o simplemente SFT, ni la configuracion de hiperparametros. La model card solo menciona que el entrenamiento fue "2x mas rapido" con Unsloth. No hay informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y comprension de codigo en multiples lenguajes de programacion, heredada del modelo base Qwen2.5-Coder.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Capacidad multilingue limitada: la model card declara solo ingles, aunque el modelo base Qwen2.5 tiene cobertura multilingue que podria haberse degradado o conservado sin documentar.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero no hay evidencia de que este ajuste lo conserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente de codigo en el IDE: el modelo puede autocompletar y explicar fragmentos de codigo en ingles, aprovechando la base Qwen2.5-Coder. Adecuado para prototipos locales por su tamano reducido.
- Generacion de tests unitarios: dado un fragmento de codigo, puede proponer casos de prueba, una tarea para la que el modelo base esta entrenado.
- Traduccion de codigo entre lenguajes: conversion de fragmentos de Python a JavaScript o similares, con validacion humana posterior.
- Chatbot de soporte tecnico en ingles: conversaciones multi-turno sobre errores de programacion y documentacion, limitado por la ventana de contexto no confirmada.
- Fine-tuning posterior sobre dominio especifico: al ser un modelo pequeno y con licencia Apache 2.0, sirve como punto de partida para ajustes adicionales en entornos con una sola GPU consumer.
- Experimentacion academica y evaluacion de tecnicas de ajuste: util como caso de estudio de fine-tuning con Unsloth sobre modelos de 1.5B.
- Prototipado rapido de pipelines de generacion de codigo: integrable con transformers y text-generation-inference para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 1-1,5 GB de pesos, con un total de 2-3 GB incluyendo contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP16; para 4 bits basta con 4 GB.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas, incluidas las integradas de gama alta.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta presente), llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repo), vLLM.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Tendo-3.8 | 1,54B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens | DeepSeek License | Hugging Face |

El modelo base Qwen2.5-Coder-1.5B-Instruct es la alternativa mas directa y documentada; NOVA-Tendo-3.8 no aporta informacion que justifique su uso frente a la base salvo que el ajuste especifico se haya validado en el dominio de interes, cosa que no se puede confirmar con los datos disponibles.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinacion en generacion de codigo y texto, comun en modelos de 1,5B; requiere validacion humana en produccion.
- Idioma declarado solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ventana de contexto no confirmada para este ajuste; no asumir los 32.768 tokens del modelo base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo derivado no incluye garantias ni evaluacion de calidad.
- Cero descargas y cero likes en Hugging Face: sin validacion por parte de la comunidad.
- El modelo base de partida esta cuantizado a 4 bits (bnb-4bit), lo que puede introducir perdida de precision respecto al modelo original en FP16.
- No hay informacion sobre si conserva tool calling, capacidades de agente o modo thinking del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Tendo-3.8
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Familia Qwen2.5-Coder: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
