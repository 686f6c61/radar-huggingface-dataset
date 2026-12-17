# JINJIN3/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`JINJIN3/kanana-1.5-8b-instruct-2505-Persona-LORA` es un fine-tuning mediante LoRA del modelo `kakaocorp/kanana-1.5-8b-instruct-2505`, un transformer de 8.000 millones de parametros desarrollado originalmente por Kakao Corp. El adaptador ha sido entrenado por el usuario JINJIN3 utilizando Unsloth y TRL, y se distribuye en formato safetensors con licencia Apache 2.0.

El propósito declarado en la model card es el ajuste de "persona" sobre el modelo instructivo base, es decir, adaptar el estilo y comportamiento conversacional del modelo a un perfil concreto. La relevancia de esta ficha es limitada: se trata de un adaptador comunitario sin métricas publicadas, sin documentación de entrenamiento y con cero descargas en el momento de la consulta, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que contiene únicamente los pesos del adaptador LoRA y no el modelo completo. El modelo base, Kanana 1.5 8B Instruct (2505), es un modelo de la familia Kanana de Kakao, orientado a generación de texto e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, según tags del repo); adaptador LoRA sobre `kakaocorp/kanana-1.5-8b-instruct-2505` |
| Parametros totales | 8B en el modelo base; tamaño del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre `kakaocorp/kanana-1.5-8b-instruct-2505`, un transformer decoder-only de 8B parámetros. Los tags del repositorio indican el uso de Unsloth, TRL y la librería `llama`, lo que sugiere un pipeline de fine-tuning supervisado (SFT) con las herramientas estándar del ecosistema Hugging Face. La model card menciona que el entrenamiento se realizó "2x faster with Unsloth", pero no detalla hiperparámetros, rango del LoRA, número de pasos, dataset utilizado ni si hubo etapas de RLHF o DPO.

No se dispone de información sobre la composición del dataset de ajuste, el número de tokens vistos durante el entrenamiento ni innovaciones técnicas específicas del adaptador. El nombre del repositorio ("Persona-LORA") sugiere que el objetivo del ajuste es dotar al modelo de un perfil de personalidad o estilo conversacional concreto, pero no se documenta cuál.

## Capacidades

- Generación de texto en inglés heredada del modelo base Kanana 1.5 8B Instruct.
- Ajuste de persona o estilo conversacional (según el nombre del repositorio), sin documentación del perfil concreto.
- Capacidad de seguir instrucciones (el modelo base es "instruct").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de chatbots con personalidad: el adaptador permite cargar el modelo base y superponer el LoRA para obtener respuestas con un estilo conversacional específico, útil en demos y pruebas de concepto.
- Experimentación académica con fine-tuning ligero: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un modelo de 8B, útil para investigadores que quieran replicar el flujo.
- Evaluación de técnicas de personalización: permite comparar el comportamiento del modelo base frente al ajustado en tareas de consistencia de estilo.
- Generación de texto en inglés con tono controlado: para aplicaciones donde se requiera un registro concreto (por ejemplo, asistente formal o informal) en inglés.
- Base para fine-tunings derivados: al ser un adaptador LoRA pequeño (0,1 GB), puede combinarse o fusionarse con otros adaptadores en experimentos de composición.
- Investigación sobre riesgos de adaptadores comunitarios: útil para estudiar cómo adaptadores sin documentación pueden alterar el comportamiento del modelo base y qué salvaguardas aplicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa ~0,1 GB; el modelo base de 8B requiere aproximadamente 16 GB en FP16/BF16, ~8-10 GB en cuantización 8-bit y ~5-6 GB en cuantización 4-bit.
- GPU recomendadas: A100, H100 o L40S para servicio en producción en precisión completa; RTX 4090 (24 GB) para FP16 o cuantización 8-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 (FP16/8-bit) y en GPUs de 8-12 GB (RTX 3080, RTX 4070) con cuantización 4-bit mediante llama.cpp o similar.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado con el LoRA; llama.cpp/Ollama tras fusionar y cuantizar el adaptador en el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JINJIN3/kanana-1.5-8b-instruct-2505-Persona-LORA | 8B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8B | No disponible | Apache 2.0 | Hugging Face (modelo base oficial) |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | Hugging Face |

El adaptador no aporta mejoras verificables frente al modelo base ni frente a alternativas de la misma categoría; la comparación relevante es con el propio `kanana-1.5-8b-instruct-2505` sin ajustar, cuyas especificaciones completas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Adaptador comunitario sin documentación de entrenamiento, dataset ni evaluación; riesgo alto de comportamiento impredecible.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por la comunidad.
- Idiomas limitados al inglés según la model card; no se garantiza comportamiento correcto en castellano.
- Riesgo de alucinación heredado del modelo base y potencialmente acentuado por el ajuste de persona.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `kakaocorp/kanana-1.5-8b-instruct-2505` antes de desplegar.
- No se especifica el perfil de persona ajustado, por lo que el comportamiento resultante es desconocido hasta su evaluación empírica.
- El adaptador requiere cargar el modelo base de 8B, con los requisitos de hardware asociados.

## Enlaces

- Hugging Face: https://huggingface.co/JINJIN3/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
