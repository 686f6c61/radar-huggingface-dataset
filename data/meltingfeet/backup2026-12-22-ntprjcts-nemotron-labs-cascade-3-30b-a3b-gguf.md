# meltingfeet/Backup2026-12-22-ntprjcts-Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Esta ficha cubre la cuantización GGUF publicada por el usuario meltingfeet del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura híbrida Nemotron-H (atención y capas Mamba) orientado a generación de texto, razonamiento, uso de herramientas y codificación agéntica. El identificador indica 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, un patrón típico de los MoE eficientes de NVIDIA. Repo de 205,3 GB con pesos en formato GGUF, creado el 22 de diciembre de 2026.

El modelo original procede de NVIDIA Labs (nvidia/Nemotron-Labs-Cascade-3-30B-A3B) y este repositorio redistribuye una cuantización para llama.cpp con ficheros imatrix. La relevancia práctica es que permite desplegar un MoE de 30B con solo ~3B activos en entornos donde no cabe el modelo en precisión completa, manteniendo soporte conversacional y tool calling. El acceso está restringido (gated) y requiere aceptar las condiciones de licencia en Hugging Face.

La licencia es OpenMDW-1.1 (etiquetada como "other" en la tarjeta), un esquema de licencia para modelos abiertos con condiciones específicas de uso, por lo que es imprescindible revisar el texto de la licencia antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H MoE híbrida (atención + Mamba), etiqueta `nemotron_h_moe` |
| Parámetros totales | 30B (según identificador del modelo; no verificado en la información disponible) |
| Parámetros activos | ~3B (según identificador "A3B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (múltiples niveles no especificados), con imatrix |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (para llama.cpp); repo base en safetensors presumiblemente |

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h_moe`, una evolución híbrida del diseño Nemotron-H de NVIDIA que combina capas de atención con capas Mamba (State Space Model) y una capa de mezcla de expertos (MoE). Esta combinación busca un equilibrio entre atención de largo alcance y eficiencia computacional, reduciendo el coste por token al activar únicamente un subconjunto de expertos. La etiqueta `mixture-of-experts` y el sufijo `A3B` sugieren que solo ~3.000 millones de parámetros se activan por token, lo que abarata la inferencia frente a un modelo denso de 30B.

No se ha proporcionado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Las etiquetas relevantes del modelo (`agentic-coding`, `reasoning`, `tool-use`, `conversational`) indican que fue entrenado específicamente para uso agéntico, razonamiento y tool calling. El repositorio GGUF incluye cuantizaciones con imatrix, lo que indica que meltingfeet aplicó la metodología de importancia por matriz para mejorar la fidelidad de los cuantizados.

## Capacidades

- Generación de texto en modo conversacional (tag `conversational`).
- Razonamiento y razonamiento de varios pasos (`reasoning`).
- Codificación agéntica (`agentic-coding`): trabajos de programación en entornos con herramientas.
- Tool calling / function calling (`tool-use`).
- Soporte de flujos de agentes y multi-step reasoning.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistentes de codificación integrados en IDE: el modelo puede recibir diffs, ficheros y documentación y proponer cambios de código cumpliendo instrucciones conversacionales, aprovechando sus etiquetas `agentic-coding` y `conversational`.
- Pipelines de agentes con tool calling: integración en frameworks como LangChain, LlamaIndex o agentes propios que invocan funciones (APIs, búsquedas, ejecución de comandos) gracias a la capacidad `tool-use`.
- Automatización de revisión de código en CI/CD: uso como generador de parches y explicaciones de cambios en un entorno local con llama.cpp, sin necesidad de GPU de gran memoria por el reducido número de parámetros activos.
- Chatbots técnicos de atención interna: despliegue con llama.cpp u Ollama en servidores con GPU consumer, ofreciendo conversación multi-turno con el modelo MoE.
- Generación de documentación y resúmenes técnicos: el modo conversacional permite producir explicaciones de código, informes y changelogs a partir de contexto textual.
- Experimentación y evaluación de IAs abiertas: al ser un modelo GGUF con imatrix, es útil para desarrolladores que desean probar arquitecturas MoE híbridas Mamba/atención en hardware modesto.
- Razonamiento multi-paso en tareas de planificación: agente que descompone tareas y decide qué herramienta llamar en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. A modo orientativo, un modelo MoE de 30B totales con GGUF Q4 ronda los 15-20 GB de peso (cifra no confirmada en la información; no debe usarse como dato de ficha).
- GPUs recomendadas: no disponible. Con 3B parámetros activos, una RTX 4090 (24 GB) podría alojar cuantizaciones bajas; las cuantizaciones de mayor calidad podrían requerir A100/H100 o varias GPU. El tamaño total del repo (205,3 GB) indica la presencia de múltiples cuantizaciones y no debe confundirse con el tamaño de un solo fichero.
- ¿Cabe en GPU consumer? No disponible de forma concluyente sin los tamaños por fichero.
- Opciones de despliegue: llama.cpp (soporte nativo, tag `llama.cpp`), Ollama (compatible con GGUF), servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (este, GGUF) | 30B totales / ~3B activos | Nemotron-H MoE híbrida (atención+Mamba) | no disponible | OpenMDW-1.1 | Hugging Face (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información de benchmarks ni de especificaciones de modelos comparables en la búsqueda realizada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar.
- La cuantización GGUF introduce pérdida de precisión frente al modelo original en safetensors; las etiquetas y el rendimiento del modelo base pueden no conservarse exactamente.
- La licencia OpenMDW-1.1 impone condiciones; es necesario revisar el texto completo antes de uso comercial.
- Al ser un repo de terceros (meltingfeet), no existe garantía de mantenimiento, soporte ni fidelidad de la cuantización respecto al modelo oficial de NVIDIA.
- Riesgo de alucinación propio de los modelos de lenguaje: no se ha publicado documentación sobre mitigaciones.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no disponible; no se debe asumir un contexto largo para agentes o conversaciones extensas sin verificarlo.
- El tamaño del repo (205,3 GB) implica un consumo de disco elevado si se descargan todas las cuantizaciones.
- El recuento de parámetros no está verificado en la información disponible; las cifras de VRAM deben calcularse a partir de los tamaños reales de cada fichero GGUF.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-22-ntprjcts-Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
