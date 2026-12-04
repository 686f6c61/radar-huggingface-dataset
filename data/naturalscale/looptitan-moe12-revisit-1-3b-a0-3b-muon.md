# NaturalScale/LoopTitan-MoE12-Revisit-1.3B-A0.3B-Muon

## Resumen

LoopTitan-MoE12-Revisit-1.3B-A0.3B-Muon es un modelo de lenguaje de tipo mezcla de expertos (MoE) con capas recurrentes ("looped"), desarrollado por NaturalScale dentro del proyecto LoopTitan del Data Mining Lab. Se trata de un modelo base entrenado desde cero, no ajustado por instrucciones, cuyo propósito es servir como banco de pruebas reproducible para investigar qué aporta el reuso de parámetros (revisit) en arquitecturas MoE. El modelo se publica junto al artículo "LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?" (arXiv 2611.34821).

La arquitectura almacena 12 capas a anchura 1280 con 64 expertos por capa (tamaño oculto de experto 432); las 6 capas centrales se ejecutan dos veces con un factor residual de 0,5, de modo que el modelo almacena 12 capas pero ejecuta 18. Cuenta con 1,32B parámetros sin embeddings (1,71B con embedding de entrada y cabeza de salida, la cifra que muestra Hugging Face) y 0,31B parámetros activos por token, contando cada visita de las capas recurrentes.

Su relevancia es fundamentalmente investigadora: forma parte de una familia de 8 diseños arquitectónicos entrenados cada uno con dos optimizadores (AdamW y Muon) sobre 5.000 millones de tokens de DCLM, lo que permite aislar el efecto del reuso de parámetros frente a otras variantes de diseño. La licencia MIT y el tamaño contenido lo hacen apto para experimentación en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped MoE); 12 capas almacenadas, 18 ejecutadas |
| Parametros totales | 1,32B sin embeddings; 1,71B con embedding de entrada y cabeza de salida (1.706.561.280) |
| Parametros activos | 0,31B por token, contando cada visita de las capas recurrentes |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con custom_code, requiere transformers) |

## Arquitectura y entrenamiento

El modelo es un MoE estándar "loopeado": 12 capas a anchura 1280, 64 expertos por capa y tamaño oculto de experto 432. Las 6 capas centrales se recorren dos veces (dos visitas) con el residual escalado por 0,5, lo que da lugar a 18 capas efectivas en tiempo de ejecución a partir de 12 almacenadas. En el artículo esta configuración se denomina "MoE-12 + 1 visit". Es un modelo base, no ajustado por instrucciones.

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), empleando el optimizador Muon. El modelo forma parte de una comparativa de 8 diseños (MoE estándar, expertos más finos, más profundo y estrecho, distribución de expertos, unrolled, el bucle, una visita adicional y el doble de expertos), cada uno entrenado con AdamW y con Muon. La innovación técnica central es el reuso de parámetros mediante recurrencia de profundidad con compartición de pesos, y la comparación sistemática del efecto de ese reuso bajo distintos optimizadores. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición interna del dataset más allá de DCLM.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (sin ajuste por instrucciones).
- Modelado de lenguaje y estimación de probabilidad de secuencias (métrica BPB sobre DCLM).
- Razonamiento y generación de código: no evaluadas ni declaradas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card; resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El reuso de parámetros permite, en teoría, mayor profundidad efectiva con menor número de parámetros almacenados, pero no se declaran capacidades específicas derivadas de ello.

## Casos de uso

- Investigación sobre reuso de parámetros: el modelo sirve como punto de comparación reproducible para estudiar el efecto del "revisit" en MoE frente al MoE estándar y otras variantes, gracias a sus resultados BPB publicados sobre DCLM.
- Reproducción de experimentos de optimizadores: al existir la variante entrenada con Muon y su contraparte con AdamW en la misma familia, permite aislar el efecto del optimizador en arquitecturas loopeadas.
- Estudio de eficiencia parámetros/rendimiento: con 0,31B activos por token y 1,71B almacenados, es útil para analizar el equilibrio entre capacidad almacenada y cómputo por token en despliegues con restricciones de memoria.
- Fine-tuning como base para tareas en inglés: al ser un modelo base de 1,3B no-embedding con licencia MIT, puede ajustarse para clasificación, resumen o generación de dominio específico en entornos de investigación.
- Evaluación de metodologías de medición: sus métricas BPB sobre splits held-out de DCLM permiten validar pipelines de evaluación de modelado de lenguaje.
- Docencia y experimentación académica: el tamaño contenido (repo de 6,8 GB) y la licencia permisiva facilitan su uso en cursos y laboratorios de arquitecturas de lenguaje.
- Análisis de arquitecturas recurrentes en producción: útil para prototipar sistemas que requieran profundidad efectiva alta con huella de memoria reducida, aunque sin garantías de rendimiento en tareas downstream no evaluadas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Test BPB | 0,962134 | Splits held-out de DCLM; no verificado |
| Validation BPB | 0,964069 | Splits held-out de DCLM; no verificado |
| Delta test vs MoE estandar (Muon) | -12,24 mBPB | Mejora declarada por el autor |

En la comparativa de los 8 diseños con Muon, las diferencias en test mBPB frente al MoE estándar fueron: expertos más finos -0,9; más profundo y estrecho -4,2; distribución de expertos -3,4; unrolled -3,3; el bucle -3,7; una visita adicional -12,2; doble de expertos -9,9. Con AdamW las cifras fueron: -4,2, -6,9, -5,9, -8,9, -9,0, -14,8 y -14,3 respectivamente. Estos datos proceden del autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 1,71B parámetros en fp16 requiere en torno a 3,4 GB solo para pesos; en cuantización de 8 bits, aproximadamente 1,7 GB; en 4 bits, en torno a 0,9 GB, más overhead de activaciones y caché KV (no documentado).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, debería caber en GPUs de consumo con suficiente VRAM, pero no se confirma compatibilidad ni cuantizaciones.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de pesos, pero no hay datos oficiales de soporte ni de cuantización.
- Opciones de despliegue: requiere transformers con custom_code (tags loeloop, custom_code); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-Revisit-1.3B-A0.3B-Muon | 1,71B (1,32B sin embeddings) | 0,31B | no disponible | MIT | MoE loopeado, base, inglés |
| MoE estandar (misma familia, Muon) | comparable | no disponible | no disponible | MIT | Referencia interna de la comparativa; +12,24 mBPB peor en test |
| Otras variantes LoopTitan (8 diseños) | comparables | no disponible | no disponible | MIT | Familia de comparación del mismo paper |

No se dispone en la información proporcionada de comparaciones con modelos de otras familias (por ejemplo, MoE de tamaño similar de otros desarrolladores). Los datos de la tabla se limitan a la propia familia LoopTitan.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no debe esperarse que siga instrucciones ni mantenga formato conversacional de forma fiable.
- Idioma limitado al inglés según la model card; no se declaran capacidades multilingües.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Riesgo de alucinación inherente a un modelo base entrenado solo con 5.000 millones de tokens; no se han publicado evaluaciones de veracidad.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben interpretarse con cautela.
- Sin datos de sesgos, filtrado de datos ni evaluaciones de seguridad.
- Requiere custom_code y la librería transformers; no se documenta compatibilidad con runtimes de inferencia habituales (vLLM, llama.cpp, etc.).
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigación sin garantías de calidad downstream, su uso en producción exige validación propia.
- No hay información sobre cuantizaciones oficiales ni sobre el impacto de cuantizar en el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-Revisit-1.3B-A0.3B-Muon
- Página del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Colección de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Artículo (arXiv): https://arxiv.org/abs/2611.34821
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
