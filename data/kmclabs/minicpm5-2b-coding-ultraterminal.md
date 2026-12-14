# KMCLabs/MiniCPM5-2B-Coding-UltraTerminal

## Resumen

MiniCPM5-2B-Coding-UltraTerminal es un ajuste fino (fine-tuning) del modelo base openbmb/MiniCPM5-2B-Base, desarrollado por KMCLabs (identificado como KMC15 en la model card) y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está orientado a generación de texto en inglés y ha sido entrenado sobre el dataset harness-hub/UltraTerminal, lo que sugiere una especialización en tareas de terminal, línea de comandos y entornos de codificación agéntica.

Con aproximadamente 2.516 millones de parámetros (2,5B) en precisión FP16, se posiciona en la categoría de modelos pequeños optimizados para despliegue eficiente. Su relevancia radica en la creciente demanda de modelos compactos capaces de operar en entornos de desarrollo y terminal sin requerir infraestructura de GPU de gran escala, aunque la información pública disponible sobre el ajuste es muy limitada.

El repositorio ocupa 5,0 GB e incluye pesos en formato safetensors compatibles con transformers y text-generation-inference. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que indica un flujo de trabajo de fine-tuning acelerado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según tags del repositorio) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openbmb/MiniCPM5-2B-Base, etiquetada como Llama en los metadatos del repositorio, lo que corresponde a un transformer decoder-only. Los pesos se publican en precisión FP16 (16-bit) y el repositorio ocupa 5,0 GB, coherente con un modelo de 2,5B parámetros en ese formato.

El ajuste fino se realizó sobre el dataset harness-hub/UltraTerminal utilizando Unsloth y la librería TRL de Hugging Face, según declara el autor, lo que permitió un entrenamiento "2x más rápido". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas del ajuste.

## Capacidades

- Generación de texto conversacional en inglés, según los tags `conversational` y `text-generation`.
- Especialización probable en tareas de terminal y línea de comandos, derivada del dataset UltraTerminal utilizado en el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el nombre "UltraTerminal" sugiere orientación a flujos agénticos de terminal.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia en línea de comandos: el modelo puede generar comandos de shell y explicar su funcionamiento en inglés, aprovechando su ajuste sobre el dataset UltraTerminal para tareas de terminal.
- Automatización de scripts de terminal: generación y corrección de scripts bash o similares en pipelines de desarrollo, dado su enfoque en entornos de línea de comandos.
- Integración en herramientas de desarrollo local: al ser un modelo de 2,5B parámetros en FP16, puede desplegarse en estaciones de trabajo con GPU consumer para asistencia de código en tiempo real.
- Chat conversacional técnico en inglés: su tag `conversational` lo hace apto para asistentes de soporte técnico en inglés con requisitos de recursos moderados.
- Prototipado de agentes de terminal: el ajuste sobre datos de terminal lo convierte en candidato para experimentos de agentes que ejecutan comandos en entornos controlados.
- Evaluación comparativa de fine-tunes: al ser un ajuste ligero sobre MiniCPM5-2B-Base, sirve como referencia para estudiar el efecto del dataset UltraTerminal en tareas de codificación y terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5-6 GB para los pesos (2,5B × 2 bytes = ~5 GB) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 4-bit (si se genera): aproximadamente 1,5-2 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6-8 GB de VRAM en FP16.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B-Coding-UltraTerminal | ~2,5B | No disponible | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-2B-Base (modelo base) | ~2,5B | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen2.5-Coder-1.5B / 3B | 1,5B / 3B | 32K (referencia externa) | Apache 2.0 (referencia externa) | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | 128K (referencia externa) | Llama 3.2 Community License (referencia externa) | Hugging Face |

Los datos de modelos comparables externos se incluyen como referencia general de categoría; no se dispone de benchmarks del modelo evaluado para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo en inglés, puede presentar sesgos lingüísticos y culturales propios de datasets en inglés.
- Riesgo de alucinación: no evaluado; los modelos de 2,5B tienden a tener mayor tasa de alucinación que modelos de mayor escala, especialmente en tareas de código.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base openbmb/MiniCPM5-2B-Base debe verificarse por si impone condiciones adicionales.
- Caveats para producción: repositorio con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación detallada del dataset UltraTerminal; requiere validación propia antes de uso en producción. El ajuste se realizó con Unsloth/TRL, pero no se documentan hiperparámetros ni proceso de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/KMCLabs/MiniCPM5-2B-Coding-UltraTerminal
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-Base
- Dataset: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Unsloth: https://github.com/unslothai/unsloth
