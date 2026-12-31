# digarcia33/parametro-golfo-stack4-dynk

## Resumen

`digarcia33/parametro-golfo-stack4-dynk` es un conjunto de cinco checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) de un modelo de lenguaje causal entrenado desde cero dentro del proyecto Parámetro golfo (etapa Minigolfo) de CervantesLabs. El modelo tiene 392.293.170 parámetros y se ha entrenado sobre 835.000.000 tokens del corpus `rubenfb23/parametro-golfo-train`, con un presupuesto de cómputo de 2,9138e+17 FLOPs (97,13 % del presupuesto Minigolfo de 3×10¹⁷).

Está orientado a las cuatro lenguas del ámbito lingüístico peninsular: español, catalán, gallego y euskera. Su relevancia radica en que publica checkpoints intermedios con evaluación BPB por idioma en cada corte, lo que permite analizar la curva de aprendizaje y la evolución del rendimiento multilingüe, además de servir como referencia reproducible para entrenamientos de escala Minigolfo.

El entrenamiento se realizó con semilla 101 en una NVIDIA GeForce RTX 5090 durante 5,274 GPU-horas. El repo ocupa 7,8 GB y requiere `trust_remote_code=True` por el `auto_map` personalizado incluido en cada checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM de arquitectura personalizada (código y `auto_map` propio, requiere `trust_remote_code=True`) |
| Parámetros totales | 392.293.170 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo de lenguaje causal de 392.293.170 parámetros entrenado desde cero con código propio publicado en el repositorio de DAG00DAG33 (`parametro-golfo`, commit `2ce21fd37f1e49ff8fa4cf12a36857f4d64b59e1`). Cada checkpoint incluye un `auto_map` de Hugging Face que hace necesario cargar el modelo con `trust_remote_code=True`. No se han publicado en la información disponible detalles sobre tipo de transformer, mecanismos de atención, posición o función de activación.

El entrenamiento consumió 835.000.000 tokens del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con 2,9138e+17 FLOPs (`6ND`), lo que supone el 97,13 % del presupuesto Minigolfo de 3×10¹⁷ FLOPs. Se empleó semilla 101 y 5,274 GPU-horas en una NVIDIA GeForce RTX 5090. No se indica el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Generación de texto autoregresiva en español, catalán, gallego y euskera (modelo causal-lm).
- Modelado de lenguaje y puntuación mediante bits-per-byte (BPB) por idioma, con evaluación oficial held-out v1.2.
- Capacidad multilingüe limitada a los cuatro idiomas etiquetados en la ficha (es, ca, gl, eu).
- Clasificación y continuaciones condicionadas por prefijo (`prefix_token_id=1` según la evaluación publicada).
- Checkpoints intermedios para análisis de trayectoria de entrenamiento y reanudación.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre leyes de escala en modelos pequeños: los cinco checkpoints permiten medir la evolución del BPB por idioma entre el 10 % y el 100 % del entrenamiento y validar presupuestos de cómputo de la etapa Minigolfo.
- Experimentos multilingües peninsulares: uso del modelo como línea base para tareas de modelado de lenguaje en español, catalán, gallego y euskera con un único checkpoint de 392 M de parámetros.
- Benchmarking reproducible de hardware: los datos de entrenamiento (5,274 GPU-horas en RTX 5090, FLOPs `6ND`) permiten calibrar rendimiento de entrenamiento en GPU de consumo y contrastar con otras implementaciones.
- Punto de partida para fine-tuning downstream: por su licencia apache-2.0 y tamaño contenido, es adecuado como base para clasificación de texto, generación controlada o adaptación con LoRA en tareas de idiomas cooficiales.
- Evaluación de pipelines de carga con código remoto: sirve como caso de prueba para integrar modelos que requieren `trust_remote_code=True` en entornos de despliegue.
- Docencia y prototipado sobre entrenamiento desde cero: la publicación de checkpoints intermedios y semilla fija (101) facilita cursos y reproducibilidad de experimentos de entrenamiento de LLM.

## Benchmarks y rendimiento

Evaluación oficial BPB held-out v1.2 (`prefix_token_id=1`). Menor valor es mejor.

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|---|---|---|---|---|
| ck_010 | 1,0757 | 1,1967 | 1,2531 | 1,3863 | 1,1975 |
| ck_025 | 0,9840 | 1,0848 | 1,1441 | 1,2515 | 1,0897 |
| ck_050 | 0,9359 | 1,0274 | 1,0861 | 1,1844 | 1,0339 |
| ck_075 | 0,9188 | 1,0048 | 1,0641 | 1,1597 | 1,0132 |
| ck_100 | 0,8958 | 0,9756 | 1,0346 | 1,1227 | 0,9849 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia, 392 M de parámetros en FP32 suponen ~1,57 GB de pesos y en BF16 ~0,78 GB, a los que hay que sumar caché KV y activaciones.
- GPU recomendadas: no disponible. El entrenamiento se realizó en NVIDIA GeForce RTX 5090; por tamaño, el modelo es desplegable en GPU de consumo con suficientes VRAM.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (392 M), aunque la ficha no documenta pruebas específicas.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al usar `auto_map` propio requiere `transformers` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (tamaño o tarea) para establecer una comparativa fiable.

## Limitaciones y advertencias

- Modelo entrenado con 835 M de tokens y 392 M de parámetros: capacidad limitada y alto riesgo de incoherencias en generación abierta.
- Solo se documenta entrenamiento en cuatro idiomas; el rendimiento en otros idiomas no está garantizado ni evaluado.
- Diferencia notable de rendimiento entre idiomas: el BPB de EU (1,1227) es considerablemente mayor que el de ES (0,8958) en el checkpoint final.
- Requiere `trust_remote_code=True`: implica ejecutar código publicado por terceros en el entorno de inferencia, con el riesgo de seguridad asociado.
- No se documentan longitudes de contexto máximas, tokens especiales ni plantilla de chat, por lo que el uso conversacional no está soportado explícitamente.
- No hay información sobre sesgos, alineación, RLHF o filtrado del corpus de entrenamiento.
- Licencia apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia, pero el modelo no tiene garantías de idoneidad para producción.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack4-dynk
- Código y arquitectura (commit del autor): https://github.com/DAG00DAG33/parametro-golfo/commit/2ce21fd37f1e49ff8fa4cf12a36857f4d64b59e1
- Proyecto Parámetro golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
