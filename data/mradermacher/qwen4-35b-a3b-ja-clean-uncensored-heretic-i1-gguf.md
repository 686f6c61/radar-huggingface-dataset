# mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF` es un repositorio de cuantizaciones GGUF (formato i1, generadas con imatrix) del modelo base `OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic`, una variante del Qwen4 de 35B en arquitectura MoE (mixture of experts) con aproximadamente 3B de parametros activos, orientada a japones e ingles y sometida a un proceso de "abliteration" o decensurado (etiquetas `uncensored`, `decensored`, `abliterated`). El autor de las cuantizaciones es mradermacher, conocido por publicar versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware de consumo o servidores modestos mediante cuantizacion de 1 a 6 bits, con un rango de tamanos que va de 20,1 GB (IQ1_S) a aproximadamente 36,7 GB (Q4_K_M). Al ser una variante "heretic/uncensored", elimina o reduce las capas de rechazo del modelo original, lo que resulta relevante para casos de uso que requieren respuestas sin filtros de seguridad, pero introduce riesgos legales y de contenido que deben evaluarse antes de su despliegue en produccion.

El repo acumula 45.497 descargas y ocupa 687,6 GB en el Hub, e incluye ficheros imatrix para generar cuantizaciones propias. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, no disponible el detalle exacto de capas y expertos |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B de parametros totales |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL, entre otras |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de un modelo de 35B. La variante `ja-clean-Uncensored-Heretic` ha sido sometida a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y ajuste especifico para japones e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

Las cuantizaciones i1 de mradermacher se generan con un fichero imatrix (importance matrix) que pondera la cuantizacion por la importancia de cada tensor, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repo incluye el fichero `imatrix.gguf` (0,5 GB) para que el usuario pueda generar sus propias cuantizaciones. El modelo es multimodal (vision): la model card indica que los ficheros `mmproj` estan en el repositorio estatico asociado.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento y generacion de codigo (heredados del modelo base Qwen4, aunque no se documentan benchmarks especificos).
- Capacidad multimodal de vision (el modelo es un modelo de vision segun la model card; los ficheros mmproj estan en el repo estatico).
- Comportamiento "uncensored/decensored": responde sin los filtros de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues limitadas a japones e ingles segun la model card.

## Casos de uso

- Generacion de texto en japones para aplicaciones de contenido editorial: el modelo esta ajustado especificamente para japones y puede generar texto fluido en ese idioma, util para redaccion, resumenes y traduccion ja-en.
- Chat conversacional sin filtros en entornos de investigacion: la variante uncensored permite estudiar el comportamiento del modelo sin los sesgos de rechazo, util para analisis de seguridad y alineacion.
- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU, y las cuantizaciones IQ2/IQ3 (22-31 GB) caben en GPUs de 24 GB.
- Procesamiento de imagenes con el modulo de vision: el modelo soporta vision, por lo que puede usarse para descripcion de imagenes y analisis visual en japones, cargando el fichero mmproj del repo estatico.
- Generacion de codigo en pipelines de desarrollo: el modelo base Qwen4 tiene capacidades de codigo; la cuantizacion Q4_K_M es la recomendada por el autor para uso general ("fast, recommended").
- Despliegue en servidores con llama.cpp u Ollama: el formato GGUF permite integrar el modelo en entornos de inferencia local sin necesidad de GPUs de datacenter, con cuantizaciones desde 20 GB.
- Ajuste fino o experimentacion con cuantizaciones propias: el fichero imatrix incluido permite generar cuantizaciones personalizadas con distintos niveles de calidad y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (IQ1_S) y 37 GB (Q4_K_M) solo para pesos; hay que sumar el overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPUs recomendadas: A100 80 GB, H100 80 GB para cuantizaciones Q4_K_M o superiores; RTX 4090 (24 GB) para cuantizaciones IQ2/IQ3 (22-28 GB); configuraciones multi-GPU para Q4 y superiores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones IQ2_XXS a IQ3_M (22,2-28,2 GB, aunque las de 28 GB requieren margen adicional); en GPUs de 16 GB no cabe ninguna cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-Uncensored-Heretic (este) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | GGUF (i1 y estatico) y transformers |
| Qwen4-35B-A3B (modelo base original) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | transformers, GGUF de terceros |
| Modelos MoE de ~30B con ~3B activos (p. ej. variantes de la familia Qwen3-MoE) | ~30B totales / ~3B activos | no disponible | Apache 2.0 | transformers, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es una variante "uncensored/abliterated": ha eliminado los mecanismos de rechazo, por lo que puede generar contenido sensible, ofensivo o ilegal segun el contexto. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir informacion falsa, especialmente en cuantizaciones de baja precision (IQ1, IQ2).
- Limitaciones de idioma: solo japones e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proceso de abliteration puede entrar en conflicto con las politicas de uso del modelo base original; se recomienda revisar los terminos de Qwen4 antes de desplegar en produccion.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- El modelo es multimodal pero los ficheros mmproj no estan en este repo, sino en el repositorio estatico asociado; hay que descargarlos por separado para usar la vision.
- El tamano del repo (687,6 GB) implica que la descarga completa es inviable en la mayoria de entornos; conviene descargar solo la cuantizacion deseada.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-ja-clean-Uncensored-Heretic
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-ja-clean-Uncensored-Heretic-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
