# foqunty/fitkoc-qwen-v4-gguf

## Resumen

fitkoc-qwen-v4-gguf es un ajuste fino (finetune) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario foqunty en Hugging Face y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de la arquitectura Qwen3 de Alibaba, un transformer denso de aproximadamente 4.022 millones de parámetros (4B), y ha sido entrenado y convertido mediante Unsloth, una herramienta que acelera el ajuste fino y la exportación a cuantizaciones GGUF. La única cuantización publicada es Q4_K_M, lo que reduce el peso del repositorio a unos 2,5 GB.

El interés de este modelo es limitado pero concreto: se trata de un derivado comunitario de Qwen3-4B-Instruct-2507, una base ya de por sí competente en instrucciones, razonamiento y código, adaptada presumiblemente a un dominio o estilo particular (el nombre "fitkoc" no se explica en la model card). Al estar en GGUF Q4_K_M, puede ejecutarse en hardware de consumo modesto, lo que lo hace atractivo para prototipos locales y despliegues en CPU o GPU de gama media.

No obstante, la información publicada es muy escasa: no se documentan datos de entrenamiento, licencia, idiomas, benchmarks ni el propósito del ajuste. Cualquier evaluación seria debe remitirse al modelo base Qwen3-4B-Instruct-2507, cuyas especificaciones sí están documentadas por el autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B-Instruct-2507 soporta 262.144 tokens nativos, ampliables; no confirmado para este finetune) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (el modelo base es multilingue, con especial enfasis en ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors solo como referencia de parametros en el repo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). Qwen3-4B-Instruct-2507 es la variante "instruct" no-thinking de la familia Qwen3, optimizada para respuestas directas sin modo de razonamiento extendido. Sobre esta base, foqunty aplicó un ajuste fino supervisado (SFT) mediante Unsloth y exportó el resultado a GGUF en cuantización Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las técnicas de alineación aplicadas en el finetune. La model card únicamente indica que el entrenamiento se realizó "2x más rápido con Unsloth" y que se incluye un Modelfile de Ollama para despliegue. No se documentan innovaciones técnicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional e instrucciones generales, heredadas de Qwen3-4B-Instruct-2507.
- Razonamiento multi-paso y resolución de problemas, en la línea del modelo base.
- Generación de código y matemáticas a nivel de un modelo de 4B.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3, no verificada específicamente en este finetune).
- Capacidades multilingües del modelo base (inglés, chino y otros idiomas), no confirmadas para este ajuste.
- Compatibilidad con llama.cpp (`llama-cli`, `llama-mtmd-cli`) y Ollama mediante el Modelfile incluido.
- No se documentan capacidades de visión, audio ni modo thinking explícito en este finetune.

## Casos de uso

- Prototipado local en estaciones de trabajo: al ser un GGUF Q4_K_M de ~2,5 GB, puede cargarse en llama.cpp u Ollama en portátiles con 8 GB de RAM, lo que permite experimentar con un modelo de 4B sin infraestructura cloud.
- Asistentes conversacionales de dominio específico: si el finetune "fitkoc" está orientado a un vertical concreto (no documentado), podría usarse como chatbot especializado; conviene validar su comportamiento antes de producción.
- Generación de código en entornos con recursos limitados: para autocompletado o explicación de fragmentos en editores locales, aprovechando la base Qwen3-4B-Instruct-2507.
- Pipeline de CI/CD para tareas de texto: clasificación, resumen o extracción de entidades en lotes pequeños, ejecutando el modelo en CPU con llama.cpp.
- Educación y experimentación: como ejemplo práctico de finetune con Unsloth y exportación a GGUF para quienes aprenden el flujo completo.
- Despliegue en dispositivos edge: con 2,5 GB de pesos, es viable en mini-PC o Raspberry Pi de gama alta (con expectativas de latencia moderadas).
- Base para nuevos finetunes: al ser un GGUF, no es directamente reentrenable, pero sirve como referencia de comportamiento del ajuste original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB en Q4_K_M (pesos) más overhead de contexto; en la práctica, 4-6 GB de VRAM/RAM para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 (sobrada); A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf foqunty/fitkoc-qwen-v4-gguf --jinja`), Ollama (Modelfile incluido), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| fitkoc-qwen-v4-gguf | ~4B | no disponible | no disponible | GGUF Q4_K_M | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | 262.144 tokens (nativo) | Apache 2.0 (modelo base) | safetensors, GGUF | Hugging Face oficial |
| Llama 3.2 3B Instruct | ~3B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face oficial |
| Phi-3.5-mini-instruct | ~3,8B | 128.000 tokens | MIT | safetensors, GGUF | Hugging Face oficial |

La comparación directa con el modelo base es la más relevante: fitkoc-qwen-v4-gguf es un derivado no oficial, sin licencia declarada ni benchmarks, mientras que Qwen3-4B-Instruct-2507 ofrece documentación completa y licencia Apache 2.0. Para uso en producción, el modelo base es la opción recomendada salvo que se valide específicamente el comportamiento del finetune.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o evitar el despliegue en producción.
- Sin documentación de datos de entrenamiento: riesgo de sesgos desconocidos y de comportamientos no alineados introducidos por el finetune.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en dominios especializados no cubiertos por el dataset de ajuste.
- Solo una cuantización disponible (Q4_K_M): no hay opciones de mayor precisión (Q8, FP16) ni de menor tamaño (Q2, Q3) para distintos presupuestos de hardware.
- Contexto no confirmado: aunque el modelo base soporta 262K tokens, el finetune podría haber reducido la ventana efectiva; no hay datos al respecto.
- Idiomas no documentados: no se garantiza un buen rendimiento en castellano; el modelo base está optimizado para inglés y chino.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria, lo que aumenta el riesgo de artefactos defectuosos o comportamiento impredecible.
- El nombre "fitkoc" no se explica: se desconoce el dominio o propósito del ajuste, lo que dificulta evaluar su idoneidad para casos concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-v4-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo base Qwen3-4B-Instruct-2507 (referencia): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
