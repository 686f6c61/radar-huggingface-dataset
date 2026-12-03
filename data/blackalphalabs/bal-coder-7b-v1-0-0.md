# BlackAlphaLabs/bal-coder-7b-v1.0.0

## Resumen

BAL Coder 7B v1.0.0 es un modelo de lenguaje especializado en ingeniería de software, desarrollado por BlackAlphaLabs. Se distribuye como un modelo GGUF fusionado y cuantizado, derivado de un ajuste fino con QLoRA sobre Qwen/Qwen2.5-Coder-7B-Instruct. El objetivo declarado es doble: actuar como asistente de programación full-stack y como tutor adaptativo de ingeniería de software, con especial énfasis en el ecosistema JavaScript/TypeScript (Node.js, Express, React, NestJS, MERN) y Python.

El modelo conserva la arquitectura transformer del Qwen2.5-Coder-7B-Instruct original, con aproximadamente 7.615 millones de parámetros. La innovación principal no reside en la arquitectura, sino en el ajuste fino y en un sistema de modos de respuesta controlables mediante instrucciones de sistema: modo completo (código de producción más razonamiento arquitectónico), modo conceptual (explicaciones sin código) y modo sintaxis (generación de código concisa).

Es relevante para quienes buscan un asistente de código local, desplegable en Ollama o llama.cpp, con licencia Apache 2.0 y sin dependencia de un modelo base separado, ya que los pesos fusionados están incluidos en la distribución GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B-Instruct), modelo fusionado |
| Parámetros totales | 7.615.616.512 (~7,6 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de aproximadamente 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con QLoRA utilizando el framework Unsloth, orientado a dominios de ingeniería de software: JavaScript, TypeScript, MERN, NestJS y Python. Posteriormente, el adaptador LoRA se fusionó con el modelo base y el resultado se convirtió a formato GGUF y se cuantizó en variantes Q4_K_M y Q5_K_M.

La distribución es un modelo fusionado autónomo: no requiere descargar el modelo base de Qwen por separado ni cargar adaptadores PEFT/LoRA en inferencia. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. La model card no documenta innovaciones arquitectónicas propias más allá del ajuste fino y el sistema de modos de respuesta por prompt de sistema.

## Capacidades

- Generación de código en JavaScript, TypeScript, Python, React, Node.js, Express, NestJS y MongoDB (stack MERN).
- Generación de implementaciones modulares con estructura de producción y patrones de arquitectura multi-repositorio.
- Modos de respuesta adaptativos mediante instrucciones de sistema: modo completo (código y razonamiento arquitectónico), modo conceptual (`no_code`, explicaciones sin código) y modo sintaxis (`code_only`, código conciso).
- Función de tutoría de ingeniería de software: explicaciones conceptuales, analogías y descripción de flujos de sistema.
- Razonamiento paso a paso en el contexto de asistencia al desarrollo.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con runtimes GGUF: Ollama y llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistencia de programación local en el editor: el modelo puede desplegarse con Ollama y usarse para autocompletar y generar funciones en TypeScript, JavaScript o Python dentro de un flujo de desarrollo sin conexión a servicios en la nube.
- Desarrollo backend con NestJS: generación de controladores, servicios, módulos y DTOs siguiendo patrones modulares de NestJS, adecuado por su ajuste específico en este framework.
- Construcción de aplicaciones MERN: el modelo puede producir código para las capas de MongoDB, Express, React y Node.js de forma coordinada, gracias a su entrenamiento en el stack completo.
- Tutoría y formación de desarrolladores: en modo conceptual (`no_code`) sirve para explicar conceptos de ingeniería de software, flujos de sistema y arquitectura sin volcar código, útil en contextos educativos.
- Prototipado rápido de servicios Python: generación de implementaciones de servicios y estructuras de proyecto en Python para validación temprana de ideas.
- Revisión y estructuración de arquitectura multi-repositorio: el modelo está orientado a patrones de arquitectura de múltiples repositorios y código de producción, por lo que puede asistir en la planificación de estructura de proyectos.
- Despliegue en VPS o entornos con recursos limitados: al distribuirse en GGUF Q4_K_M/Q5_K_M, puede ejecutarse en servidores sin GPU dedicada de gran capacidad mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~7,6 mil millones de parámetros en Q4_K_M se requiere típicamente en torno a 5-6 GB de memoria, y en Q5_K_M algo más, aunque estas cifras no están confirmadas en la documentación del autor.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: el formato GGUF y las cuantizaciones Q4_K_M/Q5_K_M están diseñados para reducir requisitos de almacenamiento y memoria, lo que sugiere viabilidad en GPU de consumo, pero no se confirman modelos concretos.
- Opciones de despliegue: Ollama y llama.cpp (compatibilidad declarada). También se menciona compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 4,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BAL Coder 7B v1.0.0 | ~7,6 B | No disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M) | Ajuste QLoRA sobre Qwen2.5-Coder-7B-Instruct, enfoque JS/TS/MERN/NestJS/Python |
| Qwen2.5-Coder-7B-Instruct | ~7,6 B | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF (versiones comunitarias) | Modelo base; mayor disponibilidad de formatos y variantes de cuantización |
| Alternativas de código de ~7B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documentan datos sobre sesgos; al derivar de Qwen2.5-Coder-7B-Instruct, puede heredar sesgos presentes en los datos de entrenamiento de dicho modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar APIs, funciones o estructuras inexistentes, especialmente en frameworks menos representados en el ajuste fino.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar tareas con ventanas largas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados que requieran invocación de funciones.
- El modelo se publica como versión beta (`v1.0.0-beta-GGUF` según la model card), con posible inestabilidad en el comportamiento.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las obligaciones de atribución derivadas del modelo base Qwen.
- Solo hay dos variantes de cuantización (Q4_K_M y Q5_K_M); no se ofrecen formatos de mayor precisión ni safetensors en esta distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackAlphaLabs/bal-coder-7b-v1.0.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Framework de ajuste fino (Unsloth): https://github.com/unslothai/unsloth
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor referenciado en la model card: https://huggingface.co/jehanweerasuriya
