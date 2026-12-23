# lynxpurr/ZhenLM-140M-SFT-v2e-30b

## Resumen

ZhenLM-140M-SFT-v2e-30b es un modelo de lenguaje decoder-only bilingüe (chino-inglés) entrenado desde cero por el autor independiente lynxpurr dentro del proyecto `pretrain-lab`. Cuenta con 137.847.552 parámetros exactos (etiqueta de familia "140M") y una arquitectura Transformer clásica con RoPE, RMSNorm pre-norm, SwiGLU y embeddings atados, con una ventana de contexto de 1024 tokens y vocabulario BPE de 32.000 tokens.

El modelo se preentrenó con 30.000 millones de tokens (59,88 % inglés, 40,12 % chino) durante 6,83 días en una única GPU RTX 5070 Ti de 16 GB, y posteriormente se ajustó con 250 millones de tokens de SFT (mezcla `sft-mix-v2e`, máscara solo en el asistente, 25 % de mezcla de preentrenamiento). Es la variante con corpus de preentrenamiento 10 veces mayor que su predecesor ZhenLM-140M-SFT-v2e (3B → 30B tokens).

Su relevancia es fundamentalmente metodológica y educativa: demuestra un pipeline completo de entrenamiento from-scratch reproducible en hardware de consumo, con evaluación controlada entre ambas variantes. El propio autor lo describe explícitamente como un artefacto de aprendizaje e investigación, no como un modelo de producción ni competidor de modelos abiertos modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: RoPE + RMSNorm (pre-norm) + SwiGLU + embeddings atados |
| Parametros totales | 137.847.552 (d_model 768, 16 capas, 12 cabezas, head_dim 64, FFN hidden 2048) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Q8_0 GGUF (166 MiB, despliegue por defecto); F16 (311 MiB, opcional); Q4_K_M no es fiel |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (compatible con Ollama) |
| Vocabulario | 32.000 BPE (ByteLevel); especiales `<|endoftext|>`=0, `<|im_start|>`=1, `<|im_end|>`=2 |
| Plantilla de chat | `<|im_start|>{role}\n{content}<|im_end|>\n`; prompt de generación `<|im_start|>assistant\n` |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only convencional con atención por RoPE, normalización RMSNorm en configuración pre-norm, activación SwiGLU en la FFN (hidden 2048, múltiplo de 64) y pesos de embedding atados entre entrada y salida. No incorpora innovaciones como atención lineal, decodificación especulativa ni arquitecturas híbridas SSM.

El preentrenamiento consumió 30.000 millones de tokens en 457.764 pasos durante 6,83 días sin interrupciones, con pérdida de validación de 2,7868 sobre un split retenido de la misma mezcla. Las fuentes son FineWeb-Edu `sample-100BT` (35/140 archivos, ODC-BY 1.0), Cosmopedia v2 de smollm-corpus (18/104 archivos, sintético, ODC-BY) y SkyPile-150B (45/437 archivos, Skywork Community License) para chino; cada archivo está fijado por revisión y SHA-256 en un manifiesto, con eliminación de casi-duplicados entre volcados (13,4 % de eliminación observada en SkyPile). El SFT usó 250.001.408 tokens de `sft-mix-v2e` (minimind_dataset `sft_t2t_mini` más muestras sintéticas propias de calibración, formato, utilidad, concisión y pares de instrucción de traducción), con pérdida de validación de 1,4848. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto bilingüe chino-inglés en conversaciones multi-turno con plantilla de chat.
- Charla básica (chit-chat) y explicaciones sencillas.
- Fragmentos cortos de código.
- Seguimiento de formato: instrucciones como "responde con un único número".
- Traducción a nivel de patrón: en→zh funciona en frases simples (`Knowledge is power.` → 知识是力量。); las frases complejas derivan.
- Traducción zh→en y otros patrones de instrucción de traducción en un conjunto reducido.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Demostración local de aprendizaje: ejecutar el modelo cuantizado Q8_0 (166 MiB) en un portátil o GPU de consumo para ilustrar el ciclo completo de preentrenamiento y SFT desde cero, con fines didácticos.
- Charla bilingüe de baja latencia: conversaciones cortas en chino o inglés en entornos sin conexión, aprovechando la ventana de 1024 tokens para diálogos de pocos turnos.
- Traducción de frases simples en→zh: patrones de instrucción de traducción para oraciones cortas y directas, donde el modelo muestra su mejora más visible respecto a la variante de 3B tokens.
- Seguimiento estricto de formato: tareas de extracción o respuesta con formato fijo ("responde con un único número") en prototipos de pipelines.
- Generación de fragmentos de código cortos: ejemplos ilustrativos o snippets mínimos en contextos de enseñanza, sin expectativa de corrección funcional.
- Investigación sobre escalado de corpus en modelos pequeños: comparar de forma controlada el efecto de 3B frente a 30B tokens de preentrenamiento con datos y protocolo idénticos, gracias a la evaluación publicada.
- Banco de pruebas de cuantización: evaluar la fidelidad de Q8_0 frente a F16 y documentar el fallo de Q4_K_M en modelos de 140M.

## Benchmarks y rendimiento

Evaluación con decodificación greedy, misma plantilla de chat, mismo tokenizador y misma sesión de evaluación para ambos modelos. La comparación es controlada: la única diferencia es el corpus de preentrenamiento (3B vs 30B tokens).

| Metrica | v2e (base 3B) | v2e-30b (este modelo) | Lectura |
|---|---|---|---|
| Pérdida / PPL de validación SFT | 1,6065 / 4,847 | 1,4848 / 4,320 | mejora robusta |
| PPL de validación de preentrenamiento (distribución 3B) | 16,192 | 15,807 | mejora robusta |
| Repetición rep-4 en holdout ↓ | 0,138 | 0,106 | mejora robusta |
| Repetición rep-4 en dev ↓ | 0,055 | 0,105 | peor: más verboso |
| holdout-90 (basado en reglas) | 59/90 | 60/90 | ruido (McNemar p≈1,0) |
| dev-18 (basado en reglas) | 17/18 | 16/18 | ruido |
| Bloque de traducción | 4/14 | 7/14 | mejora real a nivel de bloque |
| Bloque de calibración | 6/6 | 4/6 | regresión real |
| Bloque de matemáticas | 1/14 | 1/14 | plano: los datos no arreglan la aritmética |

La mejora de +1/90 en holdout no es evidencia de salto de capacidad; los desplazamientos por bloque (traducción +3, calibración −2) se cancelan parcialmente. Dos intentos de corregir la calibración fallaron y se documentan como resultados negativos: `v2h` (sobreponderación de muestras de calibración) provocó rechazo excesivo con holdout 56/90; `v2i` (66 diálogos contrastivos dirigidos) logró calibración 5/6 pero perdió 5 puntos netos en otras áreas.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 GGUF ocupa 166 MiB de pesos; F16 ocupa 311 MiB. Con overhead de contexto y runtime, cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090, RTX 5070 Ti) o incluso CPU; el entrenamiento se realizó en una única RTX 5070 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), text-generation-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhenLM-140M-SFT-v2e-30b | 137,8M | 1024 | zh, en | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| ZhenLM-140M-SFT-v2e | 137,8M | 1024 | zh, en | Apache-2.0 | Hugging Face (mismo autor, base 3B tokens) |
| GPT-2 (referencia de clase) | 124M | 1024 | en | MIT | Hugging Face |

La comparación directa más informativa es con su predecesor v2e: mismo tamaño, misma receta de SFT y misma arquitectura, con mejora en pérdida, perplejidad, repetición y traducción, pero regresión en calibración. El autor sitúa la clase de conocimiento del modelo en torno a GPT-2. No se dispone de comparativas con otros modelos pequeños bilingües en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento: 30B tokens y 140M parámetros siguen siendo de clase GPT-2; el modelo alucina nombres, fechas y detalles (por ejemplo, "Toronto" como capital de Canadá). No debe usarse como fuente de conocimiento.
- Calibración: el modelo fabrica con confianza hechos de eventos futuros (Juegos Olímpicos de invierno de 2034 → "北京"; verano de 2044 → "东京"). Es más fluido pero igual de poco fiable en hechos que su predecesor.
- Aritmética y razonamiento: el bloque de matemáticas puntúa 1/14 en ambas variantes; los datos de SFT no corrigen la aritmética.
- Traducción: funciona a nivel de patrón en frases simples; las frases complejas derivan.
- Contexto: ventana de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas: únicamente chino e inglés.
- Licencia: el modelo es Apache-2.0, pero los corpus de entrenamiento incluyen SkyPile-150B bajo Skywork Community License y FineWeb-Edu sujeto a los términos de uso de Common Crawl; los corpus brutos no se redistribuyen (véanse `NOTICE` y `DATA_LICENSE.md`).
- Uso en producción: el autor lo declara explícitamente no apto para QA factual, decisiones de producción, consejo médico o legal ni usos críticos de seguridad.
- Cuantización: Q4_K_M no es fiel; el despliegue por defecto debe ser Q8_0 o F16.
- Repetición: el modelo es más verboso que la variante 3B en el conjunto de desarrollo (rep-4 0,105 frente a 0,055).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b
- Variante predecesora: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e
- Informe de despliegue: https://github.com/lynxpurr/pretrain-lab/blob/develop/reports/2026-12-18-deploy-v2e30b.md
- Repositorio del proyecto: https://github.com/lynxpurr/pretrain-lab
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- smollm-corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- SkyPile-150B: https://huggingface.co/datasets/Skywork/SkyPile-150B
- minimind_dataset: https://huggingface.co/datasets/jingyaogong/minimind_dataset
