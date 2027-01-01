# AlexDopico/minigolfo-alberti-v4-moe128g-ep163-ns5

## Resumen

minigolfo-alberti-v4-moe128g-ep163-ns5 es un modelo de lenguajes de arquitectura MoE (mixture of experts) publicado por AlexDopico bajo el paraguas del proyecto cervanteslabs. Deriva de la línea `alberti-v4` (checkpoint interno `#193`) y de los experimentos `moe128-sobre-alberti-v4` (`#212`, `#251`), y se presenta como un modelo "100 % puramente neuronal" sin memoria post-hoc de n-gramas, es decir, sin componentes de recuperación estadística externa al modelo.

El modelo tiene 674,3M parámetros totales con 61,2M activos por token, fruto de una configuración MoE `128×144` con top-6 y un experto compartido (`shared=448`), además de Latent-Key AttnRes con rango `r=32` aplicado sobre los 9 saltos de una topología U-Net. Se entrenó estrictamente sobre el conjunto `rubenfb23/parametro-golfo-train` (hasta 500.000 filas distintas en orden, 1,63 épocas, 814,1M tokens y 2,988 × 10¹⁷ FLOPs), lo que lo convierte en un modelo de escala pequeña y entrenamiento acotado, orientado a experimentación y reproducibilidad más que a rendimiento de frontera.

Su relevancia actual es limitada y de nicho: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentación disponible es una model card técnica muy breve centrada en métricas de entrenamiento y reproducibilidad (bpb held-out, comprobaciones de PR #149), sin datos de benchmarks estándar ni especificaciones de contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con topologia U-Net (9 saltos) y Latent-Key AttnRes (`r=32`); expertos `128×144` top-6 + `shared=448` |
| Parametros totales | 674,3M |
| Parametros activos | 61,2M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors; las evaluaciones se reportan en FP32) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el tag de idioma no figura en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño de 16,2 GB, creado el 2027-01-01 y actualizado el mismo día. El pipeline no está declarado.

## Arquitectura y entrenamiento

El modelo es una variante MoE sobre la familia `alberti-v4`. Según la model card, la configuración de expertos es `128×144` con routing top-6 y un experto compartido de dimensión 448, lo que da 674,3M parámetros totales y 61,2M activos. Sobre los 9 saltos de la topología U-Net se aplica Latent-Key AttnRes con rango `r=32`, una forma de atención con representaciones latentes de clave. El entrenamiento usa `expert_ns_iters=5` y una mezcla euclídea de checkpoints `ck_100 = 0,80·ck_100_ema + 0,20·ck_075`, conservando `ck_100_ema` por separado para reproducibilidad.

El entrenamiento se realizó estrictamente sobre `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`), con hasta 500.000 filas distintas en orden, 1,63 épocas, 814,1M tokens y 2,988 × 10¹⁷ FLOPs. Respecto a los checkpoints previos `#212`/`#251`, el cambio principal es el MoE `128×144` top-6 con `shared=448`, que añade unos 49M de tokens extra de entrenamiento en el mismo presupuesto de 3 × 10¹⁷ FLOPs. La model card no menciona RLHF, DPO ni etapas de ajuste por preferencias; tampoco detalla la composición del dataset ni el tokenizador.

## Capacidades

- Generación de texto autoregresiva como capacidad base implícita en un modelo de lenguajes.
- Razonamiento y matemáticas: no disponible; no hay benchmarks ni descripción de capacidades.
- Generación de código: no disponible; no hay evidencia en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no declara idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Reproducibilidad como capacidad destacada: la model card reporta comprobaciones de reproducibilidad numérica (PR #149 en FP32: `future_diff = 0.0`, `batch_diff = 3.05e-5`, `logsumexp_err = 2.38e-7`).

## Casos de uso

- Investigación en arquitecturas MoE de escala pequeña: el modelo sirve para estudiar el efecto de configuraciones `128×144` top-6 con experto compartido y de Latent-Key AttnRes sobre una topología U-Net, con un presupuesto de entrenamiento explícito (814,1M tokens, 2,988 × 10¹⁷ FLOPs) y métricas bpb held-out publicadas.
- Reproducción de experimentos de entrenamiento: la model card documenta el dataset exacto (commit de `rubenfb23/parametro-golfo-train`), el número de épocas y la mezcla de checkpoints, lo que permite replicar el pipeline y comparar resultados checkpoint a checkpoint.
- Evaluación de técnicas de routing de expertos: con 128 expertos, top-6 y un experto compartido, es un banco de pruebas para analizar carga de expertos, sparsity y calidad de routing en modelos de menos de 1.000M de parámetros.
- Estudio de compresión de modelos: los 674,3M totales frente a 61,2M activos hacen del modelo un caso de análisis de la relación entre parámetros totales, parámetros activos y calidad medida en bits por byte (bpb).
- Validación de Latent-Key AttnRes: permite comparar checkpoints con y sin esta técnica sobre la misma base de datos y el mismo presupuesto de FLOPs.
- Experimentos académicos de modelos de lenguajes en castellano: el proyecto (cervanteslabs, dataset `parametro-golfo-train`) sugiere un enfoque hispanohablante, aunque la model card no confirma idiomas; cualquier uso en producción requeriría validación previa.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Únicamente reporta bits por byte en el conjunto held-out v1.2 en FP32 para distintos checkpoints:

| Checkpoint | bpb_heldout v1.2 (FP32) |
|---|---|
| ck_010 | 1,1733 |
| ck_025 | 1,0496 |
| ck_050 | 0,9936 |
| ck_075 | 0,9648 |
| ck_100 | 0,9456 |
| ck_100_ema | 0,9469 |

Comprobaciones de reproducibilidad (PR #149, FP32): `future_diff = 0.0`, `batch_diff = 3.05e-5`, `logsumexp_err = 2.38e-7`. No hay comparación con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia basada en el tamaño: 674,3M parámetros totales implican aproximadamente 2,7 GB en FP32, 1,35 GB en FP16/BF16 y alrededor de 0,7 GB en cuantización de 8 bits; con cuantización de 4 bits bajaría de 0,5 GB. Son estimaciones calculadas a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponible; el autor no publica requisitos de hardware.
- Cabe en GPU de consumo: por tamaño, sí, en tarjetas con 4 GB o más de VRAM en FP16/BF16; no hay validación publicada.
- Opciones de despliegue: no disponible; el repo solo publica safetensors y no menciona integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Los únicos puntos de referencia citados en la model card son los checkpoints predecesores del mismo proyecto (`alberti-v4` `#193`, `moe128-sobre-alberti-v4` `#212` y `#251`), de los que no se dispone de especificaciones detalladas.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-alberti-v4-moe128g-ep163-ns5 | 674,3M | 61,2M | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| alberti-v4 (#193) | no disponible | no disponible | no disponible | no disponible | no disponible |
| moe128-sobre-alberti-v4 (#212, #251) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluación de sesgos ni documentación sobre la composición del dataset de entrenamiento más allá del identificador del repositorio.
- Riesgo de alucinación: no evaluado. Con 814,1M tokens de entrenamiento y un modelo de 674,3M parámetros totales, la cobertura de conocimiento es acotada y la generación de hechos fiables no está garantizada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados; cualquier uso multilingüe o con contextos largos requiere evaluación propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; no hay cláusulas adicionales documentadas en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes y se creó y actualizó el mismo día, por lo que no existe evidencia de uso en producción. La model card no documenta tokenizador, plantilla de prompt, formato de chat ni pipeline de inferencia. Los pesos publicados ocupan 16,2 GB, un tamaño desproporcionado frente a los 674,3M de parámetros del modelo, lo que sugiere que el repositorio puede contener múltiples checkpoints o ficheros auxiliares; conviene inspeccionar el contenido antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AlexDopico/minigolfo-alberti-v4-moe128g-ep163-ns5
- Dataset de entrenamiento citado: `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`); no se ha proporcionado URL directa.
- No se han encontrado papers, blogs, repositorios de código ni demos en la información disponible.
