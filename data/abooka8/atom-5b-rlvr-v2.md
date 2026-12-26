# abooka8/ATOM-5B-RLVR-v2

## Resumen

ATOM-5B-RLVR-v2 es un modelo de lenguaje bilingüe (inglés y ruso) obtenido mediante post-entrenamiento sobre Qwen/Qwen3.5-4B. Lo publica el usuario abooka8 en Hugging Face y se distribuye bajo licencia Apache 2.0. El modelo declara 4.539.265.536 parámetros únicos, por lo que se encuadra en la clase "hasta 5B".

Su rasgo diferencial es el entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO, orientado a mejorar tareas de razonamiento, matemáticas, código y uso de herramientas sin depender de solucionadores programáticos ni de enrutado de herramientas en tiempo de inferencia. En la evaluación "solver-free" de 740 tareas que publica el autor obtiene 608/740 (82,16 %), frente a 585/740 (79,1 %) de Qwen3.5-4B Base en modo off, una diferencia de +23 tareas con p = 5,152e-03 en un test exacto de McNemar bilateral.

Es relevante ahora porque el autor recomienda ya una versión posterior de la misma línea, ATOM-5B-Instruct-v1.0, y porque existen versiones SFT posteriores (ATOM-5B-SFT-v4) con puntuaciones superiores en el mismo conjunto de evaluación. Para quien evalúe modelos pequeños de razonamiento bilingüe inglés-ruso, la ficha documenta tanto sus resultados como sus caveats metodológicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (modelo base); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 parámetros únicos (clase <=5B, según el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (en la evaluación se mencionan presupuestos de generación de 512 y 1536 tokens, no longitud de contexto) |
| Tipos de cuantizacion | No disponible; el repo incluye pesos en GGUF además de safetensors |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se post-entrena con RLVR (Reinforcement Learning with Verifiable Rewards) usando GRPO, según las etiquetas y la model card. La model card enfatiza que las puntuaciones se miden con cero solucionadores programáticos y cero enrutado de herramientas en tiempo de inferencia, es decir, que el modelo debe resolver las tareas por sí mismo.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases adicionales de RLHF o DPO. La model card sí describe el protocolo de evaluación: conjuntos fijos con SHA-256 publicados, reutilizados durante el desarrollo, por lo que no constituyen un conjunto de test prístino. También reporta pruebas de significación exactas de McNemar bilateral frente al modelo base y frente a otros modelos de la línea ATOM y a Nanbeige4.3-3B-BF16.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento y resolución de problemas de matemáticas, lógica y documentos, con puntuaciones desglosadas en la model card.
- Generación de código Python, consultas SQL y tareas de tipo MBPP.
- Uso de herramientas (categoría "tools" en la evaluación), aunque con la restricción de que los resultados publicados se obtuvieron sin enrutado de herramientas en tiempo de inferencia.
- Razonamiento multi-paso mediante presupuestos de tokens de pensamiento (el autor evalúa configuraciones "Off" y "Think512"; la model card no menciona etiquetas think explícitamente, solo presupuestos de tokens).
- Capacidad multimodal declarada en las etiquetas del repositorio (image-text-to-text), no desarrollada en la model card.
- Español no está declarado como idioma soportado.

## Casos de uso

- Resolución de problemas matemáticos en un pipeline de evaluación o tutorización: el modelo reporta 96/100 en GSM8K y 75/100 en MATH-500 en el protocolo solver-free del autor, de modo que puede emplearse como solucionador autónomo en entornos donde no se permite invocar un intérprete de código.
- Generación y revisión de código Python y SQL: obtiene 40/40 en las tareas python y sql del conjunto V1-Dev-240 y 56/100 en MBPP; es adecuado para asistencia de código en un rango de 4-5B de parámetros, donde el coste de inferencia en GPU consumer es bajo.
- Atención al cliente bilingüe inglés-ruso: el modelo está entrenado en ambos idiomas y puede mantener conversaciones multi-turno, aunque la longitud de contexto no está publicada y debe verificarse en la model card del modelo base.
- Extracción y razonamiento sobre documentos: 40/40 en la categoría documents del conjunto V1-Dev-240, útil para resúmenes, clasificación y preguntas sobre texto estructurado.
- Razonamiento lógico en agentes de un solo paso: 38/40 en la categoría logic, empleable como componente de decisión en flujos de automatización donde no se requiera encadenar herramientas externas.
- Evaluación comparativa de modelos pequeños de razonamiento: la model card publica tablas de significación estadística y un desglose por tarea que facilitan reproducir la comparación frente a Qwen3.5-4B Base, Nanbeige4.3-3B y otras variantes ATOM.

## Benchmarks y rendimiento

Los resultados proceden del protocolo solver-free definido por el autor. El propio autor advierte de que los conjuntos de evaluación se reutilizaron durante el desarrollo y no son un test prístino.

| Modelo (<=5B) | Total (740) | Public-500 | V1-Dev (240) | EXT-200 (GSM8K/MBPP) | HARD-EXT (300) | MATH/MMLU-Pro/RU-HARD | Media tok / límites |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B Base (Off) | 585/740 (79,1 %) | 378/500 (75,6 %) | 207/240 (86,2 %) | 153/200 (96/57) | 225/300 (75,0 %) | 73 / 68 / 84 | 622,3 / 38 |
| ATOM-5B-SFT-v2 (Off) | 589/740 (79,6 %) | 366/500 (73,2 %) | 223/240 (92,9 %) | 150/200 (94/56) | 216/300 (72,0 %) | 68 / 67 / 81 | 604,5 / 44 |
| ATOM-5B-SFT-v3 (Off) | 601/740 (81,2 %) | 377/500 (75,4 %) | 224/240 (93,3 %) | 150/200 (97/53) | 227/300 (75,7 %) | 75 / 71 / 81 | 571,9 / 33 |
| ATOM-5B-RLVR-v2 (Off) | 608/740 (82,2 %) | 378/500 (75,6 %) | 230/240 (95,8 %) | 152/200 (96/56) | 226/300 (75,3 %) | 75 / 69 / 82 | 585,5 / 39 |
| ATOM-5B-RLVR-v2 (Think512) | — | — | — | — | 212/300 (70,7 %) | 69 / 58 / 85 | 1028,0 / 65 |
| ATOM-5B-SFT-v4 (Off) | 614/740 (83,0 %) | 381/500 (76,2 %) | 233/240 (97,1 %) | 152/200 (97/55) | 229/300 (76,3 %) | 76 / 69 / 84 | 571,2 / 39 |
| Nanbeige4.3-3B-BF16 (B1536) | 519/740 (70,1 %) | 334/500 (66,8 %) | 185/240 (77,1 %) | 142/200 (84/58) | 192/300 (64,0 %) | 44 / 73 / 75 | 1239,7 / 23 |

Desglose por tarea de ATOM-5B-RLVR-v2 en V1-Dev-240:

| Tarea | Aciertos | Precisión |
|---|---:|---:|
| documents | 40/40 | 100,0 % |
| python | 40/40 | 100,0 % |
| sql | 40/40 | 100,0 % |
| logic | 38/40 | 95,0 % |
| math | 37/40 | 92,5 % |
| tools | 35/40 | 87,5 % |

Pruebas de significación exactas de McNemar (dos colas) destacadas:

| Comparación | Split | Delta | Corregidos | Empeorados | p exacta |
|---|---|---:|---:|---:|---:|
| ATOM-5B-RLVR-v2 vs Qwen3.5-4B Base (Off) | 740 (todos) | +23 | 43 | 20 | 5,152e-03 |
| ATOM-5B-RLVR-v2 vs Qwen3.5-4B Base (Off) | Public-500 | +0 | 19 | 19 | 1,000e+00 |
| ATOM-5B-RLVR-v2 vs Qwen3.5-4B Base (Off) | V1-Dev-240 | +23 | 24 | 1 | 1,550e-06 |
| ATOM-5B-RLVR-v2 vs ATOM-5B-SFT-v2 (Off) | 740 (todos) | +19 | 28 | 9 | 2,563e-03 |
| ATOM-5B-RLVR-v2 vs Nanbeige4.3-3B-BF16 (B1536) | HARD-EXT-300 | +34 | 62 | 28 | 4,379e-04 |
| ATOM-5B-RLVR-v2 vs ATOM-5B-SFT-v4 (Off) | 740 (todos) | -6 | 22 | 28 | 4,799e-01 |

## Requisitos de hardware

- El tamaño del repositorio es de 16,3 GB, lo que corresponde a los pesos en safetensors en alta precisión (BF16 para 4.539 millones de parámetros ronda los 9 GB, más el GGUF y otros artefactos; el desglose exacto no está publicado).
- VRAM estimada: no disponible en la información proporcionada. El autor no publica requisitos de memoria ni latencias.
- El tamaño de 4,5B parámetros permite, en términos generales, inferencia en GPU consumer de 24 GB con cuantización de 8 bits o inferior, pero este dato no está confirmado en la model card y debe validarse en la práctica.
- Opciones de despliegue: transformers (librería declarada) y GGUF, lo que permite usar llama.cpp u Ollama; el repositorio está marcado como "endpoints_compatible". No se confirma soporte específico en vLLM o TGI.
- Latencia y throughput: no disponibles. Sólo se publica la eficiencia de generación en HARD-EXT-300 (media de 585,5 tokens y 39 casos que alcanzan el límite de longitud).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado solver-free (740) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-5B-RLVR-v2 | 4.539M (clase <=5B) | No disponible | 608/740 (82,2 %) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | 585/740 (79,1 %) | No indicada en la información | Hugging Face |
| ATOM-5B-SFT-v4 | No disponible | No disponible | 614/740 (83,0 %) | No indicada | Hugging Face |
| Nanbeige4.3-3B-BF16 | ~3B (según nombre) | No disponible | 519/740 (70,1 %) | No indicada | Hugging Face |

## Limitaciones y advertencias

- Los conjuntos de evaluación se reutilizaron durante el desarrollo, según reconoce el autor; no son un conjunto de test prístino y las cifras pueden estar sobreestimadas.
- En Public-500 el modelo no mejora al base Qwen3.5-4B (378/500 en ambos, p = 1,000e+00); las ganancias se concentran en V1-Dev-240.
- ATOM-5B-SFT-v4 obtiene 614/740 frente a 608/740 de este modelo, aunque la diferencia no es significativa (p = 0,48). El autor recomienda ya ATOM-5B-Instruct-v1.0.
- La configuración Think512 rinde peor en HARD-EXT-300 (212/300 frente a 226/300 en Off) y multiplica el consumo de tokens (1028 frente a 585), con más casos que alcanzan el límite de longitud.
- La model card no describe sesgos conocidos, riesgo de alucinación, ni datos de entrenamiento; no se puede evaluar su comportamiento en dominios sensibles.
- Los idiomas soportados son únicamente inglés y ruso; no hay evidencia de rendimiento en castellano.
- La licencia es Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que no figura en la información disponible y conviene revisar antes de producción.
- La etiqueta image-text-to-text aparece en los metadatos, pero la model card no documenta capacidades de visión; no debe asumirse su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ATOM-5B-RLVR-v2
- Modelo recomendado de la misma línea: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
