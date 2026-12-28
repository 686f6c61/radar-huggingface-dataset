# nbKPS/Inkling-Small-REAP192-Refit-BF16

## Resumen

Inkling-Small REAP192-Refit-BF16 es una variante podada por expertos del modelo multimodal MoE Inkling-Small, publicado por el usuario nbKPS (Kith Precision Services) sobre el modelo base ThinkingMachines/Inkling-Small. Aplica la técnica REAP (Routing-aware Expert Pruning, Lasby et al., 2025) para reducir los expertos enrutados por capa de 256 a 192, es decir, un recorte del 25 % de los expertos, manteniendo el resto de la arquitectura intacta.

Tras la poda, el autor reajusta ("refit") capa por capa las proyecciones down de los expertos enrutados y los pesos del router para aproximar las salidas del modelo original. El resultado se distribuye en BF16 como pesos fuente para cuantización e investigación; los tensores modificados se documentan en `HEAL_MANIFEST.json` y el resto es idéntico byte a byte al corte de 192 expertos.

Es relevante porque reduce el coste de inferencia y el tamaño del modelo respecto al base sin cambiar el código de carga, y sirve como punto de partida para builds GGUF cuantizados listos para servir con Annul. El repositorio ocupa 403,1 GB y acumula 63 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Inkling, tipo `inkling_mm_model`) |
| Parametros totales | no disponible (el recuento está sin verificar y no se debe inferir del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 como formato fuente; existen builds GGUF cuantizados en un repositorio hermano (nbKPS/Inkling-2-Small-Lean-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo base ThinkingMachines/Inkling-Small) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es una poda estructurada de Inkling-Small: un modelo multimodal con capas MoE en las que los expertos enrutados pasan de 256 a 192 por capa. No es un reentrenamiento: la poda elimina el 25 % de los expertos enrutados y, después, el autor aplica un refit por capas que ajusta las proyecciones down de los expertos enrutados y los pesos del router para reproducir las salidas del modelo original. Los tensores afectados y las estadísticas de ajuste por capa se recogen en `HEAL_MANIFEST.json`; el resto de tensores es byte-idéntico al corte de 192 expertos.

La técnica subyacente es REAP (Lasby et al., 2025), un método de poda de expertos guiado por el enrutamiento. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se especifican innovaciones como decodificación especulativa (el repositorio menciona "SoloSpec sin drafter" solo para los builds GGUF servidos con Annul). El modelo carga con el mismo código que el original.

## Capacidades

- Generación de texto y razonamiento propios de un modelo multimodal de la familia Inkling, con capacidad de procesamiento de múltiples modalidades según la arquitectura `inkling_mm_model`.
- Capacidad MoE con 192 expertos enrutados por capa tras la poda.
- Carga directa con el mismo código de inferencia que el modelo base, sin cambios en la API.
- Pesos fuente BF16 pensados para cuantización posterior y para conversión a GGUF.
- Capacidades de tool calling, agentes, thinking mode o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Cuantización y publicación de builds GGUF: los pesos fuente BF16 permiten generar versiones cuantizadas para uso en producción y en hardware de consumo, y el repositorio hermano nbKPS/Inkling-2-Small-Lean-GGUF ya ofrece builds cuantizados listos para servir.
- Servicio nativo multi-lane con Annul: los builds GGUF derivados de este modelo pueden servirse con `annul_vellum_serve`, incluyendo SoloSpec sin drafter, en AMD Strix Halo y Apple Silicon, usando Annul desde el commit 692ca88 o posterior.
- Investigación en poda de MoE: el repo conserva el manifiesto `HEAL_MANIFEST.json` con los tensores modificados y las estadísticas de ajuste por capa, lo que lo convierte en material reutilizable para estudiar el efecto del refit tras aplicar REAP.
- Comparativas de calidad tras poda: al cargar con el mismo código que Inkling-Small (256 expertos), permite comparar directamente las salidas del modelo original frente al recorte de 192 expertos en tareas propias del usuario.
- Inferencia en hardware con memoria limitada: al reducir un 25 % los expertos enrutados por capa, el modelo ofrece una variante más pequeña del base adecuada para entornos con restricciones de VRAM, siempre que se cuantice a partir de los pesos BF16.
- Despliegue en plataformas ARM y APUs: los builds cuantizados derivados están orientados explícitamente a AMD Strix Halo y Apple Silicon, escenarios donde el modelo base de mayor tamaño no cabría o sería ineficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento de la poda son las estadísticas de ajuste por capa del refit, recogidas en `HEAL_MANIFEST.json`, que pueden consultarse en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 403,1 GB en BF16, pero el recuento de parámetros está sin verificar y no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo?: no disponible para los pesos BF16; los builds GGUF cuantizados del repositorio hermano están orientados a AMD Strix Halo y Apple Silicon, lo que sugiere despliegue en equipos de consumo con cuantización, aunque no se publican cifras de VRAM.
- Opciones de despliegue: Annul (`annul_vellum_serve`), desde el commit 692ca88 o posterior, con soporte nativo multi-lane y SoloSpec sin drafter; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Expertos enrutados por capa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-Small (base) | 256 | no disponible | other | ThinkingMachines/Inkling-Small |
| Inkling-Small REAP192-Refit-BF16 | 192 (poda + refit de router y down projections) | no disponible | other (licencia del base) | nbKPS/Inkling-Small-REAP192-Refit-BF16 |
| Inkling-2-Small-Lean-GGUF | no disponible (builds cuantizados derivados) | no disponible | no disponible | nbKPS/Inkling-2-Small-Lean-GGUF |

Otros modelos comparables fuera de la familia Inkling: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo podado: el 25 % de los expertos enrutados por capa ha sido eliminado, por lo que puede degradar la calidad respecto del Inkling-Small original (256 expertos) en dominios especializados. La magnitud de esa degradación no se documenta en la información disponible.
- El refit solo ajusta las proyecciones down de los expertos enrutados y los pesos del router; el resto de la arquitectura no se ha reentrenado.
- El recuento de parámetros no está verificado y no debe derivarse del tamaño de los pesos (403,1 GB); cualquier estimación de VRAM debe hacerse tras verificar el número real de parámetros.
- Licencia "other": se aplica la licencia del modelo original ThinkingMachines/Inkling-Small. No se detallan restricciones de uso comercial en la información disponible; hay que consultar la licencia del modelo base antes de desplegar en producción.
- Idiomas soportados, longitud de contexto y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos, sin evaluación publicada en la información disponible.
- Los pesos BF16 no son directamente "listos para servir": para despliegue práctico en hardware de consumo hay que cuantizar o usar los builds GGUF del repositorio hermano.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Inkling-Small-REAP192-Refit-BF16
- Modelo base: https://huggingface.co/ThinkingMachines/Inkling-Small
- Repositorio de builds GGUF cuantizados: https://huggingface.co/nbKPS/Inkling-2-Small-Lean-GGUF
- Repositorio Annul: https://github.com/Kith-Precision-Services/annul
- Paper de REAP: https://arxiv.org/abs/2510.13999
- Contacto del autor: info@kithps.com (Kith Precision Services)
