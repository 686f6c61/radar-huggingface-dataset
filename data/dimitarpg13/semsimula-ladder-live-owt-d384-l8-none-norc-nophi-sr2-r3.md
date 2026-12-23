# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-r3

## Resumen

SR2-NP-L8-R3 es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo conservativo basado en mecánica lagrangiana y potenciales escalares, con ocho capas y sin bloque de atención ni fuerzas de par. Se entrenó sobre OpenWebText (532,48 millones de tokens) como parte de un estudio de ablación preinscrito ("ladder study") de generación 3.

Su relevancia es metodológica más que de rendimiento: la variante R3 sustituye el cálculo del flujo de cada capa (una resolución de autovalores en doble precisión sobre una matriz de Gram de 32×32) por una serie de Taylor en precisión simple sobre el espacio de factores de baja dimensión. El objetivo es demostrar que un integrador de bajo coste reproduce la dinámica del modelo con una pérdida de perplejidad dentro de la banda preinscrita del 1 %. El resultado declarado es una perplejidad de validación de 49,66 frente a 49,27 de su gemelo SR2-NP-L8 (+0,8 %).

Es un artefacto de investigación reproducible, con predicciones registradas antes de leer resultados y auditorías de fuga causal, no un modelo pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo conservativo con potencial escalar y mecánica lagrangiana, 8 capas, sin bloque de atención ni fuerzas de par |
| Parametros totales | 76.594.057 (76,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (librería pytorch; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es una alternativa no-transformer al bloque de atención: cada capa define un flujo conservativo derivado de un potencial gaussiano anisotrópico en un espacio de Fock, integrado mediante un esquema BAOAB (CFC, "fully conservative") sobre geometría riemanniana con geodésicas y métrica de Jacobi. El modelo tiene ocho capas, no incluye fuerzas de par ("no-pair-force") y su dinámica se integra de forma exacta para cada modo de baja dimensión. La etiqueta "sr2" corresponde a la serie de pasos ("series step"): el flujo de baja dimensión se calcula con una serie de Taylor en precisión simple sobre un espacio de factores de 32 dimensiones, en lugar de resolver un SVD de Jacobi por token en doble precisión.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con semilla, lotes, lotes de evaluación y calendario idénticos a los de SR2-NP-L8, de modo que ambos modelos son gemelos que difieren solo en el integrador. La ejecución se realizó en una sola sesión sobre una GPU RTX PRO 6000 Blackwell de 102 GB, 15,4 horas a unos 1,7 s por paso y un pico de memoria de entrenamiento de 42,6 GB. El autor declara siete auditorías de fuga en entrenamiento (SCAF) todas limpias, con perturbación futura exactamente 0 y |τ| máximo de 9,5e-07 nats, además de una sonda causal superada en sus tres ejecuciones.

## Capacidades

- Generación de texto autoregresiva en inglés, con perplejidad de validación de 49,66 en bloques de 512 tokens sobre OpenWebText.
- Modelado de lenguaje a nivel de token mediante dinámica conservativa, útil como banco de pruebas de integradores físicos.
- Capacidad de "thinking mode" o razonamiento explícito: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo está entrenado y etiquetado únicamente en inglés.
- Visión, audio u otras modalidades: no disponible.
- Capacidad experimental destacable: integración de flujos mediante serie de Taylor ("series step") con convergencia registrada (la cola de la serie, `r3tail`, se mantuvo por debajo de 1e-6 en las 650 lecturas, con máximo de 1,4e-11).

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como referencia reproducible para estudiar si un integrador aproximado (serie de Taylor) reproduce la dinámica de un integrador exacto (resolución de autovalores), comparando perplejidad y error de splitting entre gemelos.
- Estudio de ablación de integradores numéricos: con pesos y calendario idénticos a SR2-NP-L8, permite aislar el efecto del esquema de integración sobre el error de posición y velocidad de cada capa (mejoras declaradas del 21 % y el 32 %).
- Validación de metodología preinscrita: las predicciones R3T1, R3T2 y R3T3 se registraron antes de leer el resultado, por lo que el modelo es un caso de estudio de práctica científica reproducible en machine learning.
- Auditoría de fuga causal en modelos generativos: las sondas SCAF y la sonda causal entrenada documentadas permiten reutilizar el modelo como ejemplo de verificación de que la generación no filtra información futura.
- Enseñanza de mecánica lagrangiana aplicada a modelos de lenguaje: el modelo ilustra cómo definir un potencial escalar, una métrica de Jacobi y un integrador BAOAB para generar texto, con magnitudes medibles (rigidez, ω·Δt, error de splitting).
- Línea base de bajo coste para experimentos de física informada: con 76,6 M de parámetros y un repo de 0,3 GB, es viable reproducir el entrenamiento completo (532,48 M de tokens) en una sola GPU de gama alta para comparar variantes del integrador.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (perplejidad de validación en OpenWebText, bloque 512, media de las tres últimas evaluaciones de 500 pasos):

| Modelo | Tokens | Parámetros | Perplejidad (settled) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-R3 (este modelo), series step | 0,53 B | 76,6 M | 49,66 | — |
| SR2-NP-L8, eigensolve | 0,53 B | 76,6 M | 49,27 | +0,8 % |
| GPT-2 emparejado por tokens (W2), mismo calendario | 0,53 B | 33,7 M | 48,37 | +2,7 % |
| FF14, GPT-2 emparejado por parámetros | 0,53 B | 76,6 M | 44,07 | +12,7 % |

Detalles adicionales declarados: mejor perplejidad de 47,86 en el paso 31.000 (SR2-NP-L8: 47,43 en el mismo paso) y perplejidad final de 49,47. Las tres evaluaciones que componen la media son 49,62, 49,88 y 49,47. La métrica está marcada como `verified: false` en el model-index. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M de parámetros en precisión simple, los pesos ocupan aproximadamente 0,3 GB, por lo que la inferencia cabría holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor entrenó en una RTX PRO 6000 Blackwell de 102 GB (pico de entrenamiento de 42,6 GB, 15,4 horas para 32.500 pasos). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: sí, por tamaño de pesos (0,3 GB), aunque no hay datos publicados de latencia en consumer.
- Opciones de despliegue: no disponible; la model card solo indica `library_name: pytorch`, sin referencias a vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos en GGUF.
- Latencia y throughput estimados: no disponible para inferencia; en entrenamiento, aproximadamente 1,7 s por paso con lote de 32 y secuencia de 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-R3 (este modelo) | 76,6 M | no disponible | 49,66 | cc-by-4.0 | Hugging Face, pesos PyTorch |
| SR2-NP-L8 (gemelo, eigensolve) | 76,6 M | no disponible | 49,27 | no disponible en la información | Hugging Face |
| GPT-2 emparejado por tokens (W2) | 33,7 M | no disponible | 48,37 | no disponible en la información | Hugging Face |
| FF14 (GPT-2 emparejado por parámetros) | 76,6 M | no disponible | 44,07 | no disponible en la información | Hugging Face |

La comparativa relevante es interna al proyecto semsimula: el modelo R3 se sitúa a 0,8 % de su gemelo con integrador exacto y a 2,7 % del GPT-2 emparejado por tokens, mientras que el GPT-2 emparejado por parámetros (FF14) obtiene una perplejidad un 12,7 % mejor. No se dispone de comparación con modelos externos de la misma categoría (no-transformer conservativos) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinación: no evaluado; el modelo está entrenado con 532,48 M de tokens y presenta una perplejidad alta (49,66), coherente con un modelo pequeño de investigación, no con un asistente fiable.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada y las evaluaciones se hicieron con bloques de 512 tokens.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveat estadístico: se entrenó una sola semilla de cada modelo, por lo que el autor reconoce que la diferencia del 0,8 % no puede atribuirse con certeza al integrador; la predicción R3T1 se cumplió cerca del borde de la banda del 1 %.
- Sin comparación de velocidad: los dos gemelos se entrenaron en tarjetas distintas, por lo que no hay evidencia de que la serie de Taylor sea más rápida que la resolución de autovalores.
- Rigidez numérica: el 65,3 % de las lecturas de ω·Δt superaron 2 en el paso 32.500 (mediana 2,32); el autor lo interpreta como rigidez del flujo, no como inestabilidad, pero es un indicador a vigilar en extensiones del modelo.
- Ausencia de herramientas de despliegue estándar: no hay pesos GGUF, ni integración documentada con vLLM, llama.cpp u Ollama, lo que dificulta su uso fuera de PyTorch.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y la métrica de perplejidad figura como no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-r3
- Gemelo SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- GPT-2 emparejado por parámetros (FF14): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección "series step": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-series-step-no-eigensolve-6b2b1bbfecbdfadcebd0d7a3
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de diseño y verificación (route3): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/route3_design/06_Verification_and_Cost.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
