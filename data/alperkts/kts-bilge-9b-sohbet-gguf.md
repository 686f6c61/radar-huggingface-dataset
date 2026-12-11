# AlperKTS/KTS-Bilge-9B-Sohbet-GGUF

## Resumen

KTS-Bilge-9B-Sohbet es un modelo de lenguaje conversacional e instructivo de 9.031.693.312 parámetros (aproximadamente 9B), desarrollado por el usuario independiente AlperKTS como un fine-tune de la familia Bilge de TÜBİTAK BİLGEM. Se construye sobre `BILGEM-AI/Bilge-9B-base` y se distribuye en formato GGUF cuantizado (Q8_0 y Q4_K_M), lo que lo hace directamente ejecutable en llama.cpp, LM Studio y Ollama sin parches adicionales.

El modelo está orientado a turco como idioma principal (75 por ciento del entrenamiento) con soporte secundario de inglés (25 por ciento), y emplea la plantilla de chat ChatML. Su entrenamiento se realizó mediante SFT con QLoRA sobre 19.500 ejemplos, incluyendo 2.423 diálogos multiturno en turco, con `assistant_only_loss=True` para un ajuste limpio de los turnos del asistente.

La relevancia práctica de esta ficha radica en que es una adaptación comunitaria (no oficial de TÜBİTAK) que corrige un problema concreto de parada de turno: el valor por defecto de `repeat_penalty` de 1.1 en el modelo base rompía el token de parada `<|im_end|>` de ChatML, y el autor lo fija de forma persistente en 1.0 dentro de los metadatos GGUF. La etiqueta del modelo incluye `qwen3`, lo que sugiere una arquitectura derivada de la familia Qwen3, aunque la model card no detalla la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun el tag `qwen3`; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `-c 4096` y se mencionan escenarios de 4K y 8K de contexto |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); BF16 en el repo transformers |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia personalizada, `license: other`) |
| Formato de pesos | GGUF (Q8_0, Q4_K_M) y safetensors BF16 en el repo base |
| Tamano del repo | 15,1 GB |
| Plantilla de chat | ChatML (`<|im_start|>` / `<|im_end|>`) |
| Modelo base | AlperKTS/KTS-Bilge-9B-Sohbet (fine-tune) sobre BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

La model card no documenta en detalle la arquitectura interna, pero los tags indican herencia de Qwen3 y el modelo base es `BILGEM-AI/Bilge-9B-base`, desarrollado por TÜBİTAK BİLGEM. El fine-tune conversacional se realizó mediante SFT con QLoRA sobre un conjunto de 19.500 ejemplos, con una composición aproximada del 75 por ciento en turco y 25 por ciento en inglés, e incluye 2.423 diálogos multiturno en turco. Se empleó `assistant_only_loss=True`, de modo que la pérdida se calcula únicamente sobre los turnos del asistente, lo que mejora la calidad de las respuestas en conversaciones multiturno.

La innovación técnica destacable es la corrección del parámetro de muestreo: el valor `repeat_penalty` de 1.1 heredado del modelo base interfería con el token de parada `<|im_end|>` de ChatML, provocando que el modelo no cerrara turnos correctamente. El autor fija `general.sampling.penalty_repeat=1.00` dentro de los metadatos del GGUF, de forma que llama.cpp, LM Studio y Ollama aplican el valor correcto por defecto y se elimina el problema de bloqueo en el token de fin de turno. No se documentan fases de RLHF o DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional e instruccional en turco e inglés, con foco en respuestas directas y útiles.
- Conversación multiturno con gestión de contexto de diálogo, entrenada específicamente con 2.423 diálogos multiturno en turco.
- Seguimiento de instrucciones mediante plantilla ChatML, con parada limpia de turno gracias al ajuste de `repeat_penalty` a 1.0.
- Capacidad de información factual y respuestas de conocimiento general (la model card muestra ejemplos verificados de preguntas de historia y geografía de Turquía).
- Ejecución local sin conexión mediante llama.cpp, LM Studio y Ollama, con API compatible con OpenAI a través de `llama-server`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede mantener diálogos multiturno con contexto de hasta 4K-8K tokens y responde de forma directa, adecuado para chatbots de soporte en empresas turcas que necesiten despliegue local sin depender de APIs externas.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M ocupa unos 5,2 GB y requiere 6-8 GB de VRAM, por lo que cabe en RTX 3060, 4060 o 4070, permitiendo prototipado y demos en hardware asequible.
- Inferencia de alta velocidad en servidores con RTX 3090: la variante Q8_0 alcanza 71,75 tok/s de generación y 1.113 tok/s de procesamiento de prompt, adecuada para aplicaciones interactivas con baja latencia.
- Integración en pipelines de desarrollo mediante la API compatible con OpenAI de `llama-server`: permite sustituir un endpoint remoto por un servidor local en herramientas que ya usen el formato OpenAI, útil para pruebas y entornos con requisitos de privacidad.
- Asistente educativo o de consulta factual en turco: el modelo responde a preguntas de conocimiento general (geografía, historia) con salidas verificadas en la model card, apropiado para aplicaciones de consulta rápida en turco.
- Generación de respuestas asistidas en inglés: con el 25 por ciento de entrenamiento en inglés, puede emplearse para tareas conversacionales bilingües turco-inglés en entornos donde se requiera cambio de idioma dentro de la misma aplicación.
- Evaluación y experimentación con modelos turcos de código abierto: sirve como base para investigadores que quieran estudiar fine-tunes comunitarios sobre la familia Bilge y comparar comportamientos de parada de turno y calidad conversacional.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye mediciones de rendimiento de inferencia en RTX 3090:

| Formato | Tamano de archivo | VRAM requerida | Generacion (RTX 3090) | Prompt (RTX 3090) |
|---|---:|---|---:|---:|
| Q4_K_M | ~5,2 GB | 6-8 GB (4K ctx ~6 GB; 8K ctx ~7-8 GB) | 75+ tok/s | no disponible |
| Q8_0 | ~9,0 GB | 12 GB+ (8K ctx ~10,8 GB) | 71,75 tok/s | 1.113 tok/s |
| BF16 (transformers) | ~17,0 GB | 20-24 GB (pico medido ~18,7 GB) | 33,5 tok/s | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere 6-8 GB (4K de contexto ~6 GB, 8K ~7-8 GB); Q8_0 requiere 12 GB o más (8K de contexto ~10,8 GB); BF16 requiere 20-24 GB con un pico medido de ~18,7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 3080 12 GB, RTX 3090, RTX 4080 y RTX 4090 para Q8_0; RTX 3060, RTX 4060 y RTX 4070 para Q4_K_M; A100 para BF16 y despliegues de mayor escala.
- Cabe en GPU de consumo: sí, tanto Q4_K_M en GPUs de 6-8 GB como Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server` con interfaz web y API compatible con OpenAI, y `llama-cli` en terminal), LM Studio, Ollama (incluida ejecución directa desde Hugging Face con `ollama run hf.co/...`) y transformers en BF16.
- Latencia y throughput: en RTX 3090, Q8_0 genera 71,75 tok/s con 1.113 tok/s de prompt; Q4_K_M supera los 75 tok/s de generación; BF16 alcanza 33,5 tok/s.
- Parámetros de muestreo recomendados: `temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.0` y `stop="<|im_end|>"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet | ~9B | no disponible (ejemplos a 4K-8K) | tr, en | bilge-community-1.0 | GGUF, safetensors | Fine-tune comunitario sobre Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | tr, en | bilge-community-1.0 | safetensors | Modelo base oficial de TÜBİTAK BİLGEM, sin ajuste conversacional |
| KTS-Bilge-9B-Sohbet (BF16) | ~9B | no disponible | tr, en | bilge-community-1.0 | safetensors | Misma variante en precisión completa, requiere 20-24 GB de VRAM |

No se dispone de información sobre otros modelos comparables de la misma categoría (9B, turco prioritario) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tune comunitario independiente y no es una versión oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, ni está respaldado, patrocinado, certificado o validado por estas instituciones.
- La licencia `bilge-community-1.0` es personalizada y de tipo `other`; es imprescindible revisar sus términos en el enlace de licencia antes de cualquier uso comercial.
- El soporte de idiomas se limita a turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No se publican resultados de benchmarks de calidad, por lo que no es posible comparar su rendimiento objetivo con alternativas.
- Riesgo de alucinación inherente a los modelos de 9B: las respuestas factuales deben verificarse, especialmente en dominios especializados.
- La longitud de contexto no está especificada en la model card; los ejemplos usan 4K y se mencionan escenarios de 8K, por lo que contextos mayores no están garantizados.
- Es crítico mantener `repeat_penalty=1.0`: valores distintos (como el 1.1 heredado del modelo base) rompen el token de parada `<|im_end|>` y provocan que el modelo no cierre los turnos correctamente.
- No se documentan capacidades de tool calling, agentes, visión ni otras modalidades; no deben asumirse en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo BF16 en transformers: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia bilge-community-1.0: https://bilge.gov.tr/license
- Sitio de Bilge: https://bilge.gov.tr/license
