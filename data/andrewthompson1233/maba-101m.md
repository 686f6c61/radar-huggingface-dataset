# AndrewThompson1233/maba-101m

## Resumen

Maba-101M es un checkpoint preentrenado de 101.177.984 parámetros (96,3 millones en el núcleo de cómputo) desarrollado por AndrewThompson1233. Se trata de un modelo de lenguaje de tipo híbrido que combina recurrencia lineal (Gated DeltaNet de segunda generación, GDN-2) con atención de consultas agrupadas (GQA), lo que lo sitúa en la familia de arquitecturas recurrentes/state-space con atención híbrida. El modelo se publica junto con una evaluación comparativa frente a tres alternativas de presupuesto paramétrico equivalente (~101M): Qwen 3.8, Qwen 3.8 Flash Next y MiniCPM5.

La relevancia de esta ficha radica en que el autor presenta una arquitectura propia (Maba v1.1) con innovaciones concretas: reciclaje de bloques en dos pasadas (20 bloques físicos que rinden como 40 capas efectivas), residual con compuerta, cabeza de predicción multi-token (MTP) integrada para decodificación especulativa con k=2 y una reducción declarada del 76,2% en la caché KV frente a un transformer GQA equivalente. El modelo está entrenado exclusivamente con TinyStories (16 millones de tokens) y orientado a la generación de texto en inglés.

El modelo es pequeño (0,4 GB en el repositorio), se distribuye en safetensors con licencia MIT y está pensado como banco de pruebas arquitectónico más que como modelo de producción. Conviene leer los resultados de benchmarks con cautela: las tareas evaluadas son de 250 ejemplos cada una y la línea base de azar se sitúa en el 25%, por lo que las diferencias entre modelos son estrechas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Maba v1.1: híbrida GDN-2 (recurrencia lineal) + GQA, con residual con compuerta y cabeza MTP |
| Parametros totales | 101.177.984 |
| Parametros activos | No aplica (no es MoE); núcleo de cómputo: 96.327.040 |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 / float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (también bfloat16 / float32) |

Otros datos técnicos declarados: tamaño oculto 640, 20 capas físicas (15 GDN-2 + 5 GQA), 40 capas efectivas por reciclaje en dos pasadas, 10 cabezas de consulta con d_head=64, 2 cabezas KV, dimensión FFN 1.728 con SwiGLU, vocabulario de 32.768 tokens con rango de embedding 128, normalización RMSNorm y RoPE.

## Arquitectura y entrenamiento

La arquitectura Maba v1.1 es un transformer híbrido en el que el 75% de los bloques físicos emplean GDN-2 (Gated DeltaNet de segunda generación, un mecanismo de recurrencia lineal con compuertas) y el 25% restante emplea GQA clásica con 10 cabezas de consulta y 2 cabezas KV. El detalle diferencial es el reciclaje de bloques: los 20 bloques físicos se recorren en dos pasadas, dando lugar a 40 capas efectivas sin incrementar el número de parámetros. A esto se suman un residual con compuerta (gated residual), SwiGLU en la FFN, RMSNorm y RoPE. La cabeza MTP (multi-token prediction) con k=2 está integrada en el modelo y habilita decodificación especulativa.

El entrenamiento se realizó sobre el corpus TinyStories, con exactamente 16.000.000 de tokens, y el autor indica que los cuatro modelos comparados se entrenaron con idéntico presupuesto de datos y condiciones de evaluación. No se documenta en la información disponible el uso de RLHF, DPO ni fases de ajuste fino posteriores al preentrenamiento. La model card menciona una especificación arquitectónica completa, matemáticas de capas, motor de inferencia nativo en C++ y suites de test en un repositorio separado (maba-v1-architecture), y apunta a una arquitectura v2 con escalado de contexto superior al millón de tokens y decodificación O(1).

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a narrativa corta por el corpus de entrenamiento (TinyStories).
- Razonamiento básico de secuencias cortas y coherencia local dentro de la ventana de 4.096 tokens.
- Decodificación especulativa integrada mediante cabeza MTP con k=2, con función `spec_gen` que devuelve tasa de aceptación y número de pasos.
- Inferencia con caché KV reducida (10,0 MB para 4k tokens físicos y de runtime), lo que abarata el despliegue en memoria.
- Compatibilidad con la librería transformers y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking o etiquetas think: no disponible.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Investigación en arquitecturas recurrentes híbridas: el modelo sirve como referencia reproducible para comparar GDN-2 + GQA frente a transformers puros bajo un presupuesto de 101M parámetros y 16M tokens, con pesos y métricas publicados.
- Prototipado de decodificación especulativa: la cabeza MTP con k=2 y la función `spec_gen` permiten medir tasas de aceptación y aceleración en un entorno de 101M parámetros sin coste de GPU elevado.
- Generación de cuentos y narrativa breve: el entrenamiento sobre TinyStories hace que el modelo sea adecuado para producir relatos infantiles o textos sencillos en inglés con prompts de una o dos frases.
- Validación de motores de inferencia en C++: el repositorio de arquitectura incluye un motor nativo y suites de test, útil para verificar implementaciones propias contra los pesos oficiales.
- Docencia y experimentación en ajuste fino: con 0,4 GB de pesos y licencia MIT, es viable hacer fine-tuning completo o LoRA en una sola GPU de consumo para estudiar dinámicas de entrenamiento en modelos pequeños.
- Pruebas de despliegue con caché KV reducida: útil para medir el impacto en throughput (394,2 tok/s declarados) de arquitecturas con recurrencia lineal en comparación con GQA estándar.
- Benchmarking de referencia: las tablas de ARC-Easy, HellaSwag y Story-Cloze permiten replicar la evaluación y contrastar implementaciones alternativas de la misma arquitectura.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (3.000 tareas totales, 250 por tarea, mismo corpus y condiciones):

| Arquitectura | ARC-Easy (250) | HellaSwag (250) | Story-Cloze (250) | Val Loss (500 seq) | Val PPL (500 seq) |
|---|---|---|---|---|---|
| Maba v1.1 (101M) | 26,80% | 24,00% | 25,20% | 5,8787 | 357,34 |
| MiniCPM5 (101M) | 25,60% | 23,60% | 21,60% | 5,9476 | 382,84 |
| Qwen 3.8 Flash Next (101M) | 23,60% | 25,60% | 25,20% | 6,1351 | 461,80 |
| Qwen 3.8 (101M) | 25,20% | 23,60% | 25,60% | 6,1538 | 470,51 |
| Azar (baseline) | 25,00% | 25,00% | 25,00% | — | — |

Métricas de memoria y velocidad declaradas:

| Métrica | Maba v1.1 | Qwen 3.8 | Qwen 3.8 Flash Next | MiniCPM5 |
|---|---|---|---|---|
| KV cache (4k físico) | 10.240 KB (10,0 MB) | 10.240 KB (10,0 MB) | 2.560 KB (2,5 MB) | 43.008 KB (42,0 MB) |
| Reducción de KV cache | -76,2% | -76,2% | -94,0% | 0,0% (baseline) |
| Throughput de inferencia | 394,2 tok/s | 171,4 tok/s | 157,5 tok/s | 278,2 tok/s |
| Velocidad de entrenamiento (4x L4) | 38.400 tok/s | ~1.360 tok/s | ~1.290 tok/s | ~9.455 tok/s |
| Margen de razonamiento | +0,2237 | +0,1809 | +0,1618 | +0,1754 |

Advertencia: con 250 ejemplos por tarea y una línea base de azar del 25%, las diferencias de 1-3 puntos porcentuales entre modelos no son estadísticamente concluyentes por sí solas. Los datos de throughput y velocidad de entrenamiento provienen exclusivamente del autor y no se han replicado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,2 GB (101M parámetros × 2 bytes); en float32, unos 0,4 GB. Con caché KV de 10 MB para 4k tokens, el modelo cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para reproducir las cifras de throughput declaradas se usaron 4x NVIDIA L4 en entrenamiento. Para inferencia, una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes.
- GPU de consumo: sí, cabe en todas las GPU de consumo actuales, incluidas las de gama de entrada con 4-8 GB de VRAM.
- Opciones de despliegue: la model card documenta carga vía `transformers` con `safetensors` y un paquete propio (`maba.model`, `maba.config`, `maba.tokenizer`, `maba.generate`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 394,2 tok/s declarados por el autor en las condiciones de su benchmark; no hay mediciones independientes disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composición | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Maba v1.1 (101M) | 101,18M | 4.096 | 75% GDN-2 + 25% GQA, 40 capas efectivas | MIT | Mejor val loss (5,8787) y PPL (357,34) del grupo |
| Qwen 3.8 (101M) | 101,15M | No disponible | 75% GDN + 25% GQA, 20 capas | No disponible | Val loss 6,1538; PPL 470,51 |
| Qwen 3.8 Flash Next (101M) | 101,13M | No disponible | 75% GDN + 25% QSA (sparse), 20 capas | No disponible | Val loss 6,1351; PPL 461,80; mejor KV cache (2,5 MB) |
| MiniCPM5 (101M) | 100,40M | No disponible | 100% GQA, 28 capas | No disponible | Val loss 5,9476; PPL 382,84; peor KV cache (42 MB) |

Los tres modelos de comparación son variantes de ~101M parámetros definidas por el propio autor para el experimento controlado; no se dispone de información pública adicional sobre ellos en la documentación proporcionada. La comparativa debe interpretarse como un estudio interno del autor, no como una evaluación de modelos comerciales reales.

## Limitaciones y advertencias

- Corpus de entrenamiento muy restringido: solo 16 millones de tokens de TinyStories, lo que limita severamente el conocimiento del mundo, el vocabulario efectivo y la capacidad de razonamiento fuera del dominio narrativo infantil.
- Idioma: únicamente inglés; no hay evidencia de capacidades multilingües.
- Contexto corto: 4.096 tokens, insuficiente para tareas de documentación larga o agentes con historial extenso.
- Riesgo elevado de alucinación y de incoherencia fuera del dominio de entrenamiento, dado el tamaño y la naturaleza del corpus.
- Sesgos: no documentados por el autor; al derivarse de TinyStories, cabe esperar un sesgo hacia estructuras narrativas simples y vocabulario limitado.
- Benchmarks con muestras pequeñas (250 ejemplos por tarea) y línea base de azar del 25%: las ventajas declaradas sobre los competidores son estrechas y no deben tomarse como evidencia robusta de superioridad.
- Cifras de throughput y velocidad de entrenamiento no replicadas de forma independiente.
- Licencia MIT: permite uso comercial, pero el modelo no está diseñado ni validado para producción; no hay garantías de calidad ni de seguridad.
- Dependencia de un paquete propio (`maba`) no estándar para la carga y generación; la integración con ecosistemas como vLLM, llama.cpp u Ollama no está documentada.
- El autor redirige a repositorios separados para la especificación arquitectónica y el motor en C++; sin ellos, la reproducibilidad completa del entorno de inferencia queda condicionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrewThompson1233/maba-101m
- Repositorio de arquitectura v1: https://huggingface.co/AndrewThompson1233/maba-v1-architecture
- Repositorio de arquitectura v2 en Hugging Face: https://huggingface.co/AndrewThompson1233/maba-v2-architecture
- Repositorio de arquitectura v2 en GitHub: https://github.com/AndrewThompson1233/maba-v2-architecture
- Logo del modelo: https://huggingface.co/AndrewThompson1233/maba-101m/resolve/main/assets/logo.svg
- Gráfico de comparación de benchmarks: https://huggingface.co/AndrewThompson1233/maba-101m/resolve/main/assets/benchmark_comparison.svg
- Gráfico de comparación de arquitecturas: https://huggingface.co/AndrewThompson1233/maba-101m/resolve/main/assets/architecture_comparison.svg
