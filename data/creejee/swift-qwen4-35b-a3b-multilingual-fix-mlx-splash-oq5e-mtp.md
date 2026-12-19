# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp es una cuantización de 5 bits en formato MLX del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario CreeJee. Se trata de una variante optimizada para ejecución en Apple Silicon mediante la librería MLX, con pipeline image-text-to-text y arquitectura de mezcla de expertos (MoE) según la etiqueta qwen4_moe. El modelo incorpora decodificación especulativa mediante MTP (multi-token prediction) y una variante denominada "Splash" que, según la model card, reduce el peso efectivo de 39,1 GiB a aproximadamente 24,7 GiB mediante offload de n-gramas a SSD.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 19 de diciembre de 2026 y su model card es un borrador que anuncia una "pasada final de sincronización" del README. No se dispone de información sobre el entrenamiento del modelo base, los datos utilizados ni resultados de benchmarks.

La licencia declarada es Apache 2.0, heredada del modelo base. El tamaño del repositorio es de 42,0 GB, coherente con una cuantización de 5 bits de un modelo MoE de aproximadamente 35B parámetros totales y 3B activos, aunque el recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen4_moe); detalles internos no disponibles |
| Parametros totales | ~35B (según el nombre del modelo; no verificado) |
| Parametros activos | ~3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (oQ5e-mtp); expertos enrutados a 5 bits, PLE a 5 bits, MTP a 8 bits |
| Idiomas soportados | no disponible (el nombre indica "Multilingual-Fix", sin lista explícita) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); repo de 42,0 GB |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) según la etiqueta qwen4_moe, con aproximadamente 35B parámetros totales y 3B activos según el nombre del modelo, aunque estos datos no están verificados. La cuantización aplica 5 bits a los expertos enrutados y a la capa PLE (probablemente "parallel linear embedding" o similar, no especificado), y 8 bits al módulo MTP (multi-token prediction) con identificador "1207". Además, la model card menciona componentes denominados "Baguvics v1.0" y "LPFchan v3.2" en precisión de 8 bits y pasada única, sin más detalles técnicos.

No se dispone de información sobre el entrenamiento del modelo base ukisai/Swift-Qwen4-35B-A3B: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. La innovación técnica destacable de esta variante es la combinación de MTP para decodificación especulativa y el modo "Splash" con offload de n-gramas a SSD, que según la model card reduce el peso en memoria de 39,1 GiB a 24,7 GiB.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones (etiqueta conversational).
- Capacidades multilingües declaradas en el nombre ("Multilingual-Fix"), sin lista de idiomas.
- Decodificación especulativa mediante MTP (multi-token prediction) para acelerar la inferencia.
- Modo "Splash" con offload de n-gramas a SSD para reducir el uso de memoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito (thinking): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local en Apple Silicon: el modelo acepta entradas de imagen y texto y puede ejecutarse en un Mac con memoria unificada suficiente gracias al formato MLX y al modo Splash con offload a SSD.
- Prototipado de aplicaciones de visión y lenguaje en entornos de desarrollo sin GPU dedicada: al ser una cuantización de 5 bits compatible con MLX, permite probar pipelines image-text-to-text en portátiles Apple.
- Evaluación de técnicas de cuantización MoE: el repositorio sirve como referencia para estudiar el impacto de cuantizar expertos enrutados a 5 bits y MTP a 8 bits en un modelo de ~35B.
- Experimentación con decodificación especulativa: el módulo MTP integrado permite medir ganancias de velocidad frente a decodificación autoregresiva estándar en MLX.
- Investigación sobre offload de n-gramas a SSD: el modo Splash es un caso de estudio para reducir la huella de memoria en inferencia local.
- Generación de descripciones de imagen en aplicaciones de accesibilidad o catalogación: el pipeline image-text-to-text permite generar texto a partir de imágenes en local, aunque no hay datos de calidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39,1 GiB en modo completo y ~24,7 GiB con offload de n-gramas a SSD (según la model card). El tamaño del repositorio es de 42,0 GB.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (chips M-series); no se indica compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: no disponible para GPU dedicadas. En Apple Silicon, requiere un equipo con al menos ~40 GB de memoria unificada para el modo completo, o ~25 GB para el modo Splash con SSD.
- Opciones de despliegue: librería MLX (library_name: mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp | ~35B totales / ~3B activos (no verificado) | no disponible | Apache 2.0 | MLX (safetensors), 5 bits | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | ~35B totales / ~3B activos (no verificado) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (MoE de ~35B en MLX). Los datos del modelo base tampoco están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el soporte multilingüe se declara en el nombre pero no se detalla la lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no tiene licencia explícita en la información disponible, lo que conviene verificar antes de uso en producción.
- El repositorio tiene 0 descargas y 0 likes, y la model card es un borrador que anuncia una "pasada final de sincronización"; el estado del modelo no está validado por la comunidad.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir del nombre.
- La cuantización de 5 bits puede degradar la calidad respecto al modelo base; no hay benchmarks que lo cuantifiquen.
- El modo Splash depende de offload a SSD, lo que puede introducir latencia adicional y requerir almacenamiento rápido.
- Los componentes "Baguvics v1.0" y "LPFchan v3.2" no están documentados; su función y efecto en la calidad son desconocidos.
- Compatibilidad limitada a MLX/Apple Silicon; no hay soporte declarado para otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
