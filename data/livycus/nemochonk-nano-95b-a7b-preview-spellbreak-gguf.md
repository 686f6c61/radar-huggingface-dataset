# livycus/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Spellbreak-GGUF es una cuantización GGUF comunitaria del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones activos por token (según la nomenclatura A7B del identificador). El autor del repositorio es el usuario livycus, que ha fusionado el adaptador LoRA de "des-censura" publicado por spellbreak sobre la cuantización UD-Q8_K_XL sin pérdidas de unsloth, para ofrecer una alternativa drop-in al GGUF original.

El problema que resuelve esta variante es doble: por un lado, reduce el peso del modelo a formato GGUF cuantizado (el repositorio ocupa 58,0 GB) para su ejecución en motores de inferencia locales; por otro, aplica un LoRA de "uncensoring" que relaja los filtros de contenido del modelo original. La arquitectura MoE con unos 7B parámetros activos hace que el modelo sea viable en hardware de consumo a pesar de sus casi 95B parámetros totales.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran tamaño con activación dispersa, cuantizaciones GGUF de alta fidelidad (Q8_K_XL) y adaptadores comunitarios que modifican el comportamiento de seguridad del modelo. El modelo soporta 49 idiomas según los metadatos del Hub y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; nomenclatura A7B indica ~7B parámetros activos |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7.000 millones (según nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; este repo deriva de UD-Q8_K_XL (Q8_K_XL), y el README recomienda BF16/FP16 para mmproj y Q8 para MTP |
| Idiomas soportados | 49: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (safetensors LoRA fusionado en la cuantización) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture-of-Experts desarrollado por mistralai. Los metadatos del Hub indican 95.192.439.439 parámetros totales, y la denominación A7B sugiere que alrededor de 7.000 millones de parámetros están activos por token, lo que permite un coste de cómputo de inferencia más próximo a un modelo de 7B que a uno de 95B.

Esta variante concreta no es un entrenamiento nuevo, sino una fusión: el LoRA de "uncensoring" de spellbreak se ha aplicado sobre la cuantización UD-Q8_K_XL sin pérdidas de unsloth, según la especificación y los archivos de configuración de spellbreak. El README afirma que el resultado puede considerarse una alternativa drop-in descensurada al modelo estándar de unsloth en cuanto a compatibilidad con motores de inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La model card menciona soporte multimodal (se recomienda usar un mmproj FP16/BF16 de unsloth para inferencia multimodal) y un componente MTP (Multi-Token Prediction) para drafting, lo que tiene relación con decodificación especulativa. También menciona el parámetro `reasoning_effort` con valores `low`, `high` y `max`, lo que indica un modo de razonamiento configurable. El README hace referencia a etiquetas think en el contexto de la inferencia con razonamiento; no se detalla la implementación técnica de ese modo.

## Capacidades

- Generación de texto conversacional multilingüe en 49 idiomas.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`low`, `high`, `max`).
- Inferencia multimodal, según la model card, siempre que se empareje con el mmproj FP16/BF16 de unsloth.
- Drafting con Multi-Token Prediction (MTP), recomendado en Q8 de unsloth.
- Comportamiento "uncensored" derivado de la fusión del LoRA de spellbreak, es decir, filtros de contenido relajados frente al modelo base.
- No se documenta explícitamente en la información disponible si soporta tool calling, function calling o uso agéntico; no disponible.

## Casos de uso

- Despliegue local de un modelo de gran tamaño en un único equipo: al ser MoE con ~7B activos y estar en GGUF Q8_K_XL, el modelo puede ejecutarse en motores como llama.cpp o Ollama con hardware de gama alta de consumo, manteniendo una calidad próxima a un modelo de 95B totales.
- Investigación sobre des-censura y alineación: la fusión del LoRA de spellbreak permite estudiar el efecto de adaptadores LoRA sobre los filtros de seguridad de un modelo base sin reentrenamiento completo.
- Generación de texto multilingüe para 49 idiomas: útil en aplicaciones de traducción, redacción o atención al cliente que requieran cobertura de idiomas poco habituales como nepalí, uzbeko, oriya o maltés.
- Evaluación comparativa de cuantizaciones GGUF: el repositorio sirve como alternativa directa a la UD-Q8_K_XL de unsloth para comparar el efecto de la fusión LoRA en benchmarks propios (el README enlaza una imagen de benchmarks de spellbreak).
- Razonamiento con effort variable: el parámetro `reasoning_effort` permite ajustar el coste de inferencia en aplicaciones donde se necesita razonamiento profundo (por ejemplo, análisis de código o resolución de problemas matemáticos) frente a respuestas rápidas para chat.
- Generación de texto asistida multimodal: con el mmproj FP16/BF16 de unsloth, el flujo puede atender tareas de descripción de imágenes o question answering visual, aunque esta capacidad depende del archivo auxiliar y no es nativa del GGUF principal.
- Decodificación especulativa en producción: combinando el MTP Q8 de unsloth se puede acelerar la generación en motores compatibles, útil en despliegues con alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza una imagen de benchmarks de spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored, pero no se han extractado cifras concretas en la información proporcionada, por lo que no se muestran números.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 58,0 GB, lo que corresponde aproximadamente a ~8 bits por parámetro sobre 95,19B parámetros. La VRAM necesaria ronda los 60 GB en Q8_K_XL (más overhead del runtime y, si se usa multimodal o MTP, los archivos auxiliares). No se dispone de cifras oficiales para otras cuantizaciones en toda su gama.
- GPU recomendadas: para Q8_K_XL completo, GPU con 80 GB de VRAM (A100 80GB, H100 80GB) o configuraciones multi-GPU; con cuantizaciones menores del modelo base (no presentes en este repo) cabría en GPUs de 24-48 GB.
- GPU de consumo: en una sola RTX 4090 (24 GB) no cabe el archivo Q8_K_XL de este repositorio; sería necesario recurrir a cuantizaciones más agresivas del modelo base (no disponibles aquí) o a descarga dinámica en RAM y ejecución parcial CPU+GPU.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF; el README indica compatibilidad de motor equivalente a la UD-Q8_K_XL de unsloth, por lo que debería funcionar en motores GGUF estándar. Para multimodal, emparejar con el mmproj FP16/BF16 de unsloth; para drafting, el MTP Q8 de unsloth.
- Latencia y throughput: no disponibles. Al ser MoE con ~7B activos, se espera un coste por token más próximo a un 7B que a un 95B, pero no se han publicado medidas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Spellbreak-GGUF (este modelo) | 95.192.439.439 | ~7B (según A7B) | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF |
| merceal: mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | HF |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en HF (Q8_K_XL, mmproj, MTP) |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | no disponible | no disponible | no disponible | no disponible | LoRA y safetensors en HF |

## Limitaciones y advertencias

- El LoRA de des-censura relaja los filtros de contenido del modelo base; esto implica un riesgo mayor de generar contenido inapropiado o sensible y de incumplir las políticas de uso de la licencia Mistral 5 Ecosystem Open-Weight, que conviene revisar en LICENSE.md antes de usar en producción.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license), no una licencia open source estándar; existen restricciones de uso comercial y obligaciones adicionales definidas en el texto de la licencia que deben consultarse.
- No se dispone de resultados de benchmarks verificados de este modelo ni de la variante descensurada; la imagen de benchmarks enlazada procede del autor del LoRA y no se ha comprobado su reproducibilidad.
- No se ha documentado la longitud de contexto, lo que impide planificar tareas de contexto largo sin verificación adicional.
- Como modelo MoE de 95B totales, el requisito de almacenamiento (58,0 GB en este repo) y la necesidad de archivos auxiliares (mmproj, MTP) añaden complejidad operativa frente a modelos densos más pequeños.
- El uso multimodal depende del mmproj de unsloth y no está incluido en este repositorio; sin él, el GGUF es solo de texto.
- La fusión de LoRA sobre cuantización GGUF puede ocultar diferencias de comportamiento respecto al modelo safetensors o al LoRA sin fusionar; se recomienda validar en el motor de inferencia objetivo.
- Riesgo de alucinación no cuantificado en la información disponible; como en todo LLM, debe verificarse en aplicaciones sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo sin validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/livycus/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización de unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- LoRA de spellbreak: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Autores de la fusión: https://huggingface.co/spellbreak y https://huggingface.co/unsloth y https://huggingface.co/mistralai
- Licencia: https://huggingface.co/livycus/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-GGUF/blob/main/LICENSE.md
