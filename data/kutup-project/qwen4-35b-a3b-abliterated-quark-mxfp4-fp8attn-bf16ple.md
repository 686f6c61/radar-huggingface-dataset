# kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE

## Resumen

`kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE` es una cuantización de precisión mixta del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicada por el usuario kutup-project. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parámetros nominales y aproximadamente 40.650 millones de parámetros totales según los metadatos del Hub, diseñado para tareas multimodales de imagen-texto-a-texto.

La relevancia de esta ficha radica en que combina tres técnicas poco habituales en un mismo artefacto: cuantización MXFP4 mediante AMD Quark (formato OCP Microscaling), atención en FP8 y capas de embeddings posicionales (PLE) en BF16. Está orientada a GPUs AMD RDNA4 (gfx1201), lo que la convierte en una opción específica para despliegue en hardware AMD reciente más que en un modelo de propósito general.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención en FP8 y PLE en BF16 |
| Parametros totales | 40.654.219.923 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (Quark, OCP MX) para pesos; FP8 para atención; BF16 para PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts del tipo `qwen4_moe`, con atención en precisión FP8 y capas PLE (embeddings posicionales) mantenidas en BF16, mientras que el resto de pesos se cuantizan a MXFP4 mediante AMD Quark. Esta combinación busca reducir el tamaño del checkpoint (64,9 GB en el repositorio) manteniendo la fidelidad en los componentes más sensibles a la cuantización.

La variante "abliterated" procede de un proceso de eliminación de direcciones de rechazo en el espacio de activaciones, orientado a reducir los mecanismos de censura del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco hay datos sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes junto con texto de entrada.
- MoE con aproximadamente 3.000 millones de parámetros activos por token (según el nombre del modelo), lo que reduce el coste computacional por inferencia frente a un denso de tamaño equivalente.
- Compatible con `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Variante "abliterated": menor tendencia a rechazar peticiones, orientada a usos sin filtros de contenido.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en GPUs AMD RDNA4 (gfx1201): el formato MXFP4 con Quark está específicamente optimizado para esta arquitectura, por lo que es adecuado para entornos con hardware AMD reciente donde se quiera evitar la dependencia de CUDA.
- Investigación sobre cuantización MXFP4: el modelo sirve como referencia para evaluar la pérdida de calidad al combinar MXFP4 en pesos con FP8 en atención y BF16 en PLE.
- Evaluación de técnicas de abliteration: útil para estudiar cómo afecta la eliminación de direcciones de rechazo al rendimiento en tareas multimodales.
- Inferencia multimodal con requisitos de memoria reducidos: el checkpoint de 64,9 GB permite ejecutar un MoE de ~40B en GPUs con menos VRAM que la versión en BF16.
- Prototipado de asistentes de imagen-texto sin restricciones de contenido, en entornos de investigación controlados.
- Benchmarking comparativo de cuantizaciones: permite contrastar MXFP4 frente a otras cuantizaciones del mismo modelo base (Qwen/Qwen4-35B-A3B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 64,9 GB, por lo que la inferencia completa requiere al menos ~65-70 GB de VRAM si se carga todo en memoria; con descarga parcial de expertos (offloading) puede reducirse.
- GPU recomendadas: AMD RDNA4 (gfx1201) por el soporte nativo de MXFP4 y FP8 en Quark; no se especifican modelos concretos.
- Compatibilidad con GPU consumer: no disponible; el tamaño del checkpoint supera la VRAM de la mayoría de GPUs consumer actuales (24 GB), salvo con offloading.
- Opciones de despliegue: `transformers` (librería declarada); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE | 40,65B totales (~3B activos según nombre) | no disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | Apache 2.0 | Público en HF |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B nominales | no disponible | no disponible | Público en HF |

La diferencia principal frente a los dos modelos base es la cuantización MXFP4/FP8/BF16 y la orientación a hardware AMD RDNA4. El modelo base de Qwen no está abliterated y presumiblemente se distribuye en BF16.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- La variante "abliterated" elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado y limita su uso en producción con usuarios finales.
- La cuantización MXFP4 puede degradar la calidad respecto al modelo base en BF16; no hay benchmarks publicados que cuantifiquen esta pérdida.
- Sin información sobre longitud de contexto, idiomas soportados ni capacidades de tool calling, no es posible garantizar su idoneidad para aplicaciones que dependan de estas funciones.
- El modelo está optimizado para AMD RDNA4 (gfx1201); el rendimiento en GPUs NVIDIA u otras arquitecturas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated de origen: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
