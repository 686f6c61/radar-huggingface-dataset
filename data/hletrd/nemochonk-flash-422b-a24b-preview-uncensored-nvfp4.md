# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una version cuantizada en formato NVFP4 del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "abliterated" (sin rechazo de contenido) del modelo Mistral de la familia "mistral-5" / "nemochonk". Lo publica el usuario hletrd en Hugging Face, no el desarrollador original, y esta pensado para ejecucion local de un modelo multimodal de gran tamano (image-text-to-text) en GPUs con soporte de cuantizacion FP4 (Blackwell, por ejemplo).

El modelo base es un transformer de 422 000 millones de parametros totales con 24 000 millones activos (esquema Mixture-of-Experts, como indica el sufijo A24B). Esta receta NVFP4 reduce el repo a 269,9 GB en `compressed-tensors`, con licencia mistral-5-ecosystem-open-weight-license y acceso restringido (gated).

Es relevante porque permite ejecutar un modelo MoE de mas de 400B en configuraciones de memoria desconocidas para el peso full-precision, pero con las advertencias habituales de un derivative no oficial, abliterated y cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deducido del nombre 422B-A24B); detalles no disponibles |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA), via `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (tag `license:other`) |
| Formato de pesos | compressed-tensors / NVFP4 (safetensors, no confirmado en la informacion) |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna del modelo base ni sobre sus datos de entrenamiento. El nombre indica un MoE con 422B parametros totales y 24B activos, y los tags `mistral`, `mistral-5` y `nemochonk` sugieren un modelo de la familia Mistral 5. El pipeline `image-text-to-text` y el tag `image-text-to-text` confirman capacidades multimodales de vision y texto.

Sobre el proceso de entrenamiento, alineamiento (RLHF, DPO) e innovaciones tecnicas no hay informacion disponible. El modelo es una variante "abliterated" (etiqueta del autor), que corresponde a una eliminacion de la capa de rechazo aplicada a los pesos, y posteriormente cuantizada a NVFP4 con `compressed-tensors`, el formato de cuantizacion de NVIDIA para modelos de lenguaje.

## Capacidades

- Generacion de texto y razonamiento, con esquema Mixture-of-Experts de 24B parametros activos.
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`): admite imagenes como entrada junto a texto, aunque los detalhes exactos de la entrada multimodal no estan documentados.
- Sin filtros de rechazo ("uncensored", "abliterated"): responde a practicamente cualquier solicitud, incluidas las que otros modelos rechazarian.
- Tool calling, agentes, multi-step reasoning, capacidades de codigo, matematicas y thinking mode: no confirmadas en la informacion proporcionada; no disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Generacion local de gran capacidad en Blackwell: el formato NVFP4 permite cargar un MoE de 422B con 24B activos en una o varias GPUs con aceleracion FP4, donde el modelo full-precision seria inviable.
- Investigacion sobre cuantizacion y ablacion: como derivado abliterated y cuantizado de un modelo oficial, sirve para estudiar la degradacion sustancial entre full precision y NVFP4, y el efecto del abliterated en la calidad.
- Evaluacion de seguridad y red teaming: al eliminar los rechazos, permite analizar sesgos, riesgos y contenido que modelos alineados no generan.
- Prototipado de aplicaciones multimodales (image-text-to-text) en entornos locales con hardware de gama alta.
- Pruebas comparativas de despliegue con `compressed-tensors` / FP4 frente a otras cuantizaciones (GGUF, AWQ, FP8).
- Aplicaciones creativas o de ficcion sin restricciones de contenido, con las advertencias legales y de politica de contenido aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en el repo. La unica metrica objetiva disponible es el tamano del repo: 269,9 GB en formato NVFP4.

## Requisitos de hardware

- Tamano del repo: 269,9 GB. El formato NVFP4 requiere GPUs con soporte de cuantizacion FP4 (linea NVIDIA Blackwell, por ejemplo B200), o bien descompresion a FP16/BF16 en GPUs con VRAM suficiente; en ese ultimo caso el requisito de VRAM se dispara a varios centenares de GB.
- No cabe en GPUs de consumo (RTX 4090 y similares) en la configuracion NVFP4.
- Para ejecucion en GPU, se plantean opciones de tipo NVIDIA TensorRT-LLM y motores con soporte de `compressed-tensors`, no documentadas en la informacion.
- Despliegue con vLLM, llama.cpp, Ollama o TGI: no disponible (no confirmado para NVFP4 en esta ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables con especificaciones verificables.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 | 422B / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Restringido (gated) |
| Modelo base (NemoChonk-Flash-422B-A24B-Preview-Uncensored) | 422B / 24B activos | no disponible | no disponible | no disponible |
| Modelo oficial mistral-5 equivalente | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

## Limitaciones y advertencias

- Es un derivado no oficial publicado por un usuario (hletrd), no por Mistral ni NVIDIA; la fiabilidad de la cuantizacion y del proceso de abliterated no esta verificada.
- La cuantizacion NVFP4 solo es aprovechable en hardware con soporte FP4; su impacto en la calidad no esta documentado por el autor.
- Variante "uncensored/abliterated": puede generar contenido danino, sesgado o ilegal; requiere filtros y politicas de contenido adicionales para uso en produccion.
- Acceso restringido (gated): hay que aceptar las condiciones en Hugging Face para descargar.
- Licencia `mistral-5-ecosystem-open-weight-license` con tag `license:other`: las condiciones comerciales, de redistribucion y de uso horno dependen de esta licencia; consultar antes de produccion.
- Sin idiomas ni contexto documentados en el repo; no se conoce la degradacion multilingue tras la cuantizacion.
- Riesgo de alucinacion propio de un modelo de 422B cuantizado a 4 bits y con rechazos eliminados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Modelo base en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
