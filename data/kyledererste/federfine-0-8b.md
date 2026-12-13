# KyleDerErste/federfine-0.8b

## Resumen

federfine-0.8b es un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-0.8B-Base, desarrollado por el usuario KyleDerErste y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es muy específico: limpiar dictados de voz en alemán e inglés, transformando transcripciones en bruto (con muletillas, repeticiones y errores de reconocimiento automático del habla) en texto limpio y fiel al significado original. El modelo no es un asistente generalista, sino un componente especializado dentro de un pipeline de dictado.

Con 752.393.024 parámetros reales y un tamaño de repositorio de 1,5 GB, se trata de un modelo compacto que puede ejecutarse en hardware modesto. La arquitectura subyacente es la del Qwen3.5 de 0,8B, un transformer de la familia Qwen3.5, y el ajuste se realizó sobre la revisión concreta `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68` del modelo base. El modelo forma parte del ecosistema del proyecto feder, una herramienta de dictado open source, y se posiciona como el modelo público de referencia para la limpieza de transcripciones, así como punto de partida para adaptaciones privadas mediante LoRA.

La relevancia de este modelo radica en su enfoque de privacidad: se entrenó exclusivamente con pares sintéticos públicos, sin transcripciones ni grabaciones personales, lo que lo hace apto para despliegues locales donde los datos del usuario no salen del dispositivo. Su contrato de prompt es explícito y restringido, lo que facilita su integración determinista en aplicaciones de dictado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (guardado en BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los parámetros (752.393.024 entrenables) del Qwen3.5-0.8B-Base, un transformer de la familia Qwen3.5. El entrenamiento se realizó durante 1 época con un tamaño de lote efectivo de 16, optimizador AdamW con tasa de aprendizaje 8e-6, precisión mixta FP16 con GradScaler y gradient checkpointing sobre una GPU Tesla T4. Los pesos finales se guardaron en BF16.

El conjunto de datos de entrenamiento es el split sintético público balanceado de `KyleDerErste/federfine-data` (revisión `3ff5704cee78069bdd97b2b1a4e0bd67660d3a7b`), compuesto por 3.834 pares de entrenamiento, 1.054 identidades exactas y 200 pares de validación. El autor declara que no se incluyeron transcripciones ni grabaciones personales. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado. La innovación principal no es arquitectónica sino de contrato de uso: el modelo espera una única línea de JSON ordenado con los campos `raw` (texto bruto) y `terms` (lista de términos), y devuelve la transcripción limpia seguida de EOS.

## Capacidades

- Limpieza de dictados de voz en alemán e inglés: elimina muletillas, repeticiones y errores típicos del reconocimiento automático del habla.
- Preservación de términos: mantiene los términos incluidos en el campo `terms` del prompt (por ejemplo, nombres propios o jerga técnica), con una tasa de recuerdo del 94,44 % en validación.
- Cumplimiento estricto del contrato de prompt JSON de una línea con campos `raw` y `terms`.
- Salida determinista orientada a la transcripción limpia, sin explicaciones ni texto adicional.
- Capacidad multilingüe limitada a alemán e inglés.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Limpieza de dictados en aplicaciones de voz a texto: el modelo recibe la transcripción bruta del ASR y devuelve texto limpio, integrándose como etapa posterior al reconocimiento en herramientas de dictado como el proyecto feder.
- Procesamiento local con privacidad: al ser un modelo de 0,8B y entrenado solo con datos sintéticos, puede ejecutarse en el dispositivo del usuario sin enviar transcripciones a servidores externos.
- Normalización de notas de voz en alemán: convierte dictados con muletillas y correcciones sobre la marcha en texto legible para actas de reuniones o notas personales.
- Preprocesado para pipelines de documentación: limpia borradores dictados antes de pasarlos a un modelo mayor de resumen o generación.
- Base para adaptación LoRA privada: el autor lo presenta explícitamente como punto de partida para ajustes locales con vocabulario o estilo propios de una organización.
- Preservación de terminología técnica: gracias al campo `terms`, se pueden forzar nombres de productos, siglas o jerga sectorial para que no se corrompan durante la limpieza.
- Integración en asistentes de escritura por voz: como etapa de postprocesado de bajo coste computacional en entornos con GPU modesta.

## Benchmarks y rendimiento

Resultados publicados por el autor para la versión v0.4.0:

| Benchmark | Exact | Preserved | WER | CER | Term Recall | Distractor Rate |
|---|---:|---:|---:|---:|---:|---:|
| `examples.jsonl` (12) | 91,67 % | 100,0 % | 0,0351 | 0,0031 | — | — |
| `meaning.jsonl` (24) | 91,67 % | — | 0,0124 | 0,0024 | — | — |
| `validation.jsonl` (200) | 75,50 % | 100,0 % | 0,0255 | 0,0075 | 94,44 % | 0,0 % |
| `intent_cases.jsonl` (24) | 87,50 % | — | 0,0339 | 0,0220 | — | — |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1,5 GB solo para pesos, más overhead de activaciones y contexto; en FP16 similar. Con cuantización a 8 bits podría rondar 1 GB, y a 4 bits por debajo de 1 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16/FP16; el entrenamiento se realizó en una Tesla T4, lo que indica que la inferencia cabe holgadamente en GPUs de gama media.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: transformers con safetensors; para cuantización sería necesario generar pesos GGUF y usar llama.cpp u Ollama, o emplear vLLM/TGI si se convierte el formato. El autor no documenta despliegues oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| federfine-0.8b | 752 M | No disponible | Apache 2.0 | Limpieza de dictados de/en |
| Qwen3.5-0.8B-Base | ~0,8 B | No disponible | Apache 2.0 | Modelo base generalista |
| Modelos de limpieza de dictado comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos directamente comparables en la misma categoría de limpieza de dictado con este tamaño y licencia.

## Limitaciones y advertencias

- Ámbito restringido: solo limpia dictados en alemán e inglés; no es un asistente conversacional ni responde preguntas generales.
- Contrato de prompt estricto: espera una única línea de JSON con campos `raw` y `terms`; entradas fuera de formato pueden producir salidas incorrectas.
- Riesgo de alucinación: aunque el distractor rate en validación es 0,0 %, el modelo podría alterar el contenido en entradas atípicas o fuera de distribución.
- Exact match en validación del 75,50 %: una cuarta parte de los casos no coincide exactamente con la referencia, aunque el WER es bajo (0,0255).
- Entrenado solo con datos sintéticos: el rendimiento en dominios reales muy específicos (jerga, acentos, ruido) no está validado.
- Longitud de contexto no documentada: no se especifica cuántos tokens admite, lo que limita el diseño de dictados largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin benchmarks frente a alternativas: no hay evidencia comparativa publicada con otros modelos de limpieza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KyleDerErste/federfine-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/KyleDerErste/federfine-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio del proyecto feder: https://github.com/KyleDerZweite/federfine
