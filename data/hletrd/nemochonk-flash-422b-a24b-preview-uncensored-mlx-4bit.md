# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una versión cuantizada en 4 bits para MLX del modelo multimodal NemoChonk-Flash-422B-A24B-Preview-Uncensored de Xylolabs, un derivado "abliterated" (sin mecanismos de rechazo) de la familia Mistral 5 Flash Preview, desarrollada conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Se trata de un modelo de texto e imagen a texto que combina una arquitectura de mezcla de expertos (MoE) con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token, lo que le permite ofrecer capacidades de nivel frontera con un coste computacional comparable al de modelos mucho más pequeños.

El modelo destaca especialmente en tareas agénticas y de programación, incluyendo uso de herramientas de varios pasos y tareas de largo horizonte, gracias a su ventana de contexto de 1 millón de tokens. Incorpora además múltiples niveles de esfuerzo de razonamiento (low, high, max) para ajustar latencia y precisión por petición.

Esta ficha concreta corresponde a la cuantización MLX de 4 bits publicada por el usuario hletrd (repo de 236,6 GB), pensada para ejecutarse en Apple Silicon mediante Metal. Los expertos enrutados se mantienen en OCP MXFP4 nativo sin pérdida, las proyecciones de texto no enrutadas usan 8 bits afines calibrados y los pesos de visión permanecen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `mistral_large5`; multimodal texto+imagen |
| Parametros totales | 422,1 B (modelo base) |
| Parametros activos | 24,1 B |
| Longitud de contexto | 1 M tokens |
| Tipos de cuantizacion | MLX 4 bits: expertos enrutados en OCP MXFP4 (group_size=32), proyecciones de texto no enrutadas en 8 bits afines (group_size=64), vision en BF16; 4,48 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other`) |
| Formato de pesos | Safetensors MLX + `tekken.json`; tokenizador n4-v6 (~262k vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |
| Tamano del repositorio | 236,6 GB |
| Libreria | mlx |
| Descargas | 329 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia `mistral_large5` con 422,1 B de parámetros totales y 24,1 B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. Soporta entrada multimodal (texto e imagen), lo que lo convierte en un modelo image-text-to-text. El modelo base original fue sometido a un proceso de "abliteration" por Xylolabs para eliminar los mecanismos de rechazo (refusal), produciendo la variante Uncensored.

La versión MLX-4bit aplica cuantización híbrida: los expertos enrutados permanecen bit-exactos en MXFP4 nativo (`group_size=32`), las proyecciones de texto no enrutadas se cuantizan a 8 bits afines con calibración (`group_size=64`) y las capas de visión se mantienen en BF16. El tokenizador es n4-v6 con vocabulario de ~262k tokens (`tekken.json`). No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esos datos no están disponibles en la información proporcionada.

Una particularidad técnica relevante: el soporte de `mlx-lm` para `mistral_large5` está pendiente, por lo que el repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) junto a los safetensors MLX estándar.

## Capacidades

- Generación de texto y razonamiento con múltiples niveles de esfuerzo (low, high, max) configurables por petición.
- Comprensión multimodal de imágenes: entrada de texto e imagen, salida de texto.
- Programación y copiloto de código, con especial énfasis del autor en cargas de trabajo agénticas y de código.
- Uso de herramientas (tool calling / function calling) y tareas multi-paso de largo horizonte.
- Flujos agénticos extendidos gracias a la ventana de contexto de 1 M de tokens.
- Capacidad multilingüe: no disponible (el autor no documenta el conjunto de idiomas soportados).
- Modelo "uncensored"/abliterated: se han eliminado los rechazos por defecto del modelo base.
- Compatible con el formato de chat de `mistral-common` mediante `ChatCompletionRequest`.

## Casos de uso

- Copiloto de programación en producción: el modelo puede generar y refactorizar código con tool calling integrado en pipelines de CI/CD, aprovechando su fortaleza declarada en cargas de código y su contexto de 1 M de tokens para razonar sobre repositorios completos.
- Agentes autónomos multi-paso: tareas largas que requieren mantener estado durante muchas interacciones se benefician de la ventana de 1 M tokens y de los niveles de esfuerzo de razonamiento ajustables según la complejidad de cada paso.
- Análisis de documentos extensos combinados con imágenes: al aceptar imagen y texto, puede procesar informes con gráficos, capturas o diagramas dentro de un mismo contexto muy largo.
- Investigación y experimentación con modelos sin filtros de rechazo: utilizable para estudiar el comportamiento de modelos abliterated, evaluar sesgos o comparar frente al modelo base original.
- Asistentes de razonamiento técnico: con esfuerzo `max` el modelo prioriza precisión en tareas de matemáticas o lógica complejas, sacrificando latencia; con `low` sirve para consultas rápidas y bien definidas.
- Prototipado en Apple Silicon: al estar cuantizado en MLX 4 bits, permite experimentar localmente con un modelo de 422 B en equipos con memoria unificada usando Metal.
- Evaluación de cuantización: útil para comparar calidad frente al modelo nativo usando las métricas KL/Top-1 publicadas por el autor.

## Benchmarks y rendimiento

El autor publica métricas de calidad de la cuantización frente al modelo nativo `mistralai/NemoChonk-Flash-422B-A24B-Preview` (WikiText-2, Mistral v15 chat y texto retenido, 160×512 tokens, incluyendo el desplazamiento por abliteración):

| Variante | Tamaño | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,53 GB | 4,48 | 0,01869 | 0,01922 | 0,01551 | 0,02132 | 95,09% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 236,6 GB en disco; la inferencia MLX con pesos de ~236,53 GB requiere memoria unificada equivalente o superior (equipos Apple Silicon de alta capacidad, por ejemplo configuraciones de 256 GB o más).
- Esta cuantización está orientada a MLX/Metal en Apple Silicon; no es directamente ejecutable en GPU NVIDIA o AMD sin conversión de formato.
- El modelo base en precisión de servicio documenta como hardware de referencia 8×H100, 4×H200 o 2×B200/B300; no cabe en GPU de consumo.
- Opciones de despliegue: MLX con el cargador `mlx_mistral_large5.py` incluido en el repo (soporte upstream de `mlx-lm` para `mistral_large5` pendiente); para el modelo base, los formatos habituales del ecosistema Mistral.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos cuantitativos de modelos comparables (rendimiento, contexto, licencia). La model card menciona que el modelo base "iguala el rendimiento frontera de otros modelos abiertos" y tiene una fortaleza particular en cargas agénticas y de código, pero no incluye nombres ni cifras concretas de comparación.

| Modelo | Parámetros totales/activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1 B / 24,1 B | 1 M | Mistral 5 Ecosystem Open-Weight | MLX 4-bit en HF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base modificado) | 422,1 B / 24,1 B | 1 M | Mistral 5 Ecosystem Open-Weight | nativo en HF |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (modelo origen) | 422,1 B / 24,1 B | 1 M | Mistral 5 Ecosystem Open-Weight | origen en HF |

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje y agravado por el requisito de contexto muy largo (1 M tokens). El autor no publica evaluaciones de alucinación.
- El modelo está "abliterated"/uncensored: los rechazos por defecto se han eliminado, por lo que puede producir contenido que el modelo original rechazaría. Requiere salvaguardas externas en producción.
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal u otras decisiones de alto impacto sin revisión humana.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe sin verificarlo.
- Licencia "Mistral 5 Ecosystem Open-Weight License": es una licencia "other", con términos propios que hay que revisar en el LICENSE.md del repositorio antes de uso comercial; no es Apache-2.0 ni MIT.
- La cuantización introduce una pequeña degradación de calidad medida en KL medio de 0,01869 y Top-1 del 95,09% frente al modelo nativo.
- El soporte de `mlx-lm` para `mistral_large5` está pendiente, por lo que la integración depende del cargador personalizado incluido en el repositorio.
- El recuento de parámetros de la ficha de HF no está verificado; los requisitos de memoria deben calcularse a partir del tamaño efectivo del repo (~236,6 GB), no del número de parámetros.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit)
- [Modelo base Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored](https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored)
- [Repositorio Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-4bit/)
- [ml-explore/mlx](https://github.com/ml-explore/mlx)
- [Mistral en Hugging Face](https://huggingface.co/mistralai)
- [BENCHMARKS.md (en el repositorio)](https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md)
