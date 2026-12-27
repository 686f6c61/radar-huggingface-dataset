# empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF

## Resumen

OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO, publicado por Empero el 26 de diciembre de 2026. Parte de MiniCPM5-15B-A2.5B de OpenBMB, que fue modificado por master-is-six para eliminar sus rechazos (abliterated), y posteriormente afinado con SFT y DPO sobre el dataset OpenFrontier-10K. El objetivo declarado de la release es medir experimentalmente el efecto de un dataset viral sobre el rendimiento del modelo.

La arquitectura subyacente es MiniCPM5-15B-A2.5B, con 15.002.556.640 parametros totales segun los metadatos del Hub; por el nombre del modelo se trata de una arquitectura MoE con unos 2.500 millones de parametros activos, aunque el dato no aparece de forma explicita en la model card. El modelo se distribuye en cuatro cuantizaciones GGUF (Q2_K, Q4_K_M, Q8_0 y BF16) para ejecutarse en llama.cpp y runtimes compatibles.

Su relevancia es fundamentalmente de investigacion: la model card documenta que el proceso de ajuste degrada el rendimiento en matematicas frente al modelo fuente (79 de 128 problemas correctos en MATH-500 frente a 101 del original, p = 0,002). Se publica como una release automatica sin entrenamiento de seguridad adicional, bajo licencia de solo investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5-15B-A2.5B (previsiblemente MoE; la model card no lo detalla de forma explicita) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | no disponible (el nombre del modelo indica A2.5B, unos 2.500 millones) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa -c 16384) |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Empero Research License v1.0 (solo investigacion no comercial) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Inventario de ficheros GGUF:

| Fichero | Cuantizacion | Tamano (GB decimales) | Perplejidad | 4 preguntas simples | Notas |
|---|---|---:|---:|---:|---|
| Q4_K_M | Q4_K_M | 9,116 | 11,39 | 4 de 4 | Recomendado para la mayoria de usuarios |
| Q8_0 | Q8_0 | 15,972 | 10,94 | 4 de 4 | Practicamente identico a BF16 en la comprobacion |
| BF16 | BF16 | 30,028 | 10,93 | 4 de 4 | Referencia a precision completa |
| Q2_K | Q2_K | 5,584 | 15,43 | 3 de 4 | Claramente peor; solo para memoria muy ajustada |

Q4_K_M y Q2_K se generaron con importance matrix construida a partir de texto de Wikipedia y ejemplos del dataset.

## Arquitectura y entrenamiento

El modelo deriva de MiniCPM5-15B-A2.5B (OpenBMB), sobre el que master-is-six produjo la version MiniCPM5-15B-A2.5B-Uncensored-Abliterated con licencia Apache-2.0. Empero tomo esa base, aplico SFT y DPO (direct preference optimization) sobre el dataset OpenFrontier-10K de aimar00 y publico el checkpoint resultante como empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO, del que este repo es la conversion a GGUF.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros del SFT/DPO; remite a la model card principal del checkpoint BF16 para los resultados completos, el detalle de entrenamiento y el analisis del dataset. Las cuantizaciones se generaron con llama.cpp (commit 358311e5), con importance matrix en Q4_K_M y Q2_K. El modelo usa etiquetas think: cada respuesta comienza con un bloque de razonamiento que debe eliminarse para el usuario final. Las mediciones de MATH-500 se realizaron sobre el checkpoint BF16, no sobre los ficheros GGUF.

## Capacidades

- Generacion de texto conversacional en ingles mediante pipeline text-generation.
- Modo de razonamiento explicito: las respuestas abren con un bloque de etiquetas think que conviene recortar en produccion.
- Razonamiento matematico, pero claramente degradado frente al modelo fuente (79/128 en MATH-500 frente a 101/128, p = 0,002).
- Modelo abliterated: los rechazos del modelo fuente fueron eliminados y no se anadio entrenamiento de seguridad.
- Plantilla de chat embebida en el fichero GGUF (compatible con --jinja en llama.cpp).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se declara ingles.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre el efecto de datasets virales: el proposito explicito de la release es medir que ocurre con un modelo tras SFT y DPO con un dataset popular; sirve como punto de referencia para replicar el experimento con otros checkpoints.
- Evaluacion comparativa de cuantizaciones GGUF: los cuatro ficheros permiten medir la perdida por cuantizacion (perplejidad 15,43 en Q2_K frente a 10,93 en BF16) en un mismo modelo y runtime, util para estudios de memoria-calidad.
- Experimentos de seguridad y alineacion: al ser un modelo abliterated sin entrenamiento de seguridad adicional, es un caso de estudio para equipos de red-teaming que quieran medir tasas de cumplimiento de peticiones sensibles antes de disenar salvaguardas.
- Inferencia local en llama.cpp para pruebas academicas: con Q4_K_M (9,116 GB) el modelo cabe en GPU de consumo alta (24 GB) y permite experimentar con decodificacion de razonamiento y recorte de etiquetas think en un entorno controlado.
- desarrollo de pipelines de investigacion con `llama-server`: la plantilla de chat embebida y el endpoint compatible con --jinja permiten integrar el modelo en scripts de evaluacion automatica con los ajustes recomendados (temp 0,6, top-p 0,95, top-k 50, contexto 16.384).
- Analisis de dataset OpenFrontier-10K: el modelo sirve como sonda del contenido del dataset con el que fue entrenado, por ejemplo para estudiar distribuciones de respuestas o sesgos introducidos por los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para los ficheros GGUF. La model card principal si reporta, sobre el checkpoint BF16, la evaluacion en 128 problemas de MATH-500:

| Configuracion | Modelo fuente | OpenFrontier SFT | OpenFrontier DPO |
|---|---:|---:|---:|
| Ajustes por defecto | 101 de 128 | 82 de 128 | 79 de 128 |
| Ajustes recomendados por el autor original (temp 1.0, top-p 0.95, sin top-k) | 99 de 128 | 74 de 128 | no disponible |

Diferencia principal frente al modelo fuente con los mejores ajustes de cada uno: 101 frente a 82 (p = 0,005); con ajustes por defecto, 79 frente a 101 (p = 0,002). La propia model card concluye que el proceso empeoro el rendimiento matematico en todas las etapas medidas y recomienda usar el modelo fuente para matematicas. No hay datos de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de los ficheros: Q2_K 5,584 GB, Q4_K_M 9,116 GB, Q8_0 15,972 GB, BF16 30,028 GB (tamanos decimales de los ficheros, sin contar el overhead del runtime ni la cache KV para 16.384 tokens).
- GPU de datacenter o profesional: BF16 encaja en una A100 40 GB o H100 80 GB; Q8_0 cabe en una A100 40 GB con contexto limitado.
- GPU de consumo: Q4_K_M y Q2_K caben en tarjetas de 24 GB (RTX 4090, RTX 3090) y, en el caso de Q2_K, en tarjetas de 8-12 GB con contexto reducido; Q8_0 encaja en tarjetas de 24 GB solo con contexto corto (verificar overhead real).
- Despliegue: solo llama.cpp ha sido probado por el autor (commit 358311e5); la model card indica que en Ollama y LM Studio se puede cargar el fichero directamente con los mismos ajustes de muestreo, pero no fueron probados. vLLM y TGI no estan mencionados.
- Latencia y throughput: no disponible. El autor recomienda dejar espacio en el contexto para el bloque de etiquetas think de cada respuesta.
- Ajustes de lanzamiento sugeridos: `llama-server -m <fichero> --jinja -c 16384 --temp 0.6 --top-p 0.95 --top-k 50`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF | 15B totales (A2.5B segun el nombre) | no disponible (ejemplo con 16.384) | 79/128 en MATH-500 (BF16) | Empero Research License 1.0, solo investigacion | Hub, formatos GGUF |
| MiniCPM5-15B-A2.5B (OpenBMB) | 15B totales (A2.5B) | no disponible | 101/128 en MATH-500 segun la model card de Empero | no disponible en la informacion proporcionada | Hub |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (master-is-six) | 15B totales (A2.5B) | no disponible | no disponible | Apache-2.0 | Hub |
| empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO (BF16) | 15B totales (A2.5B) | no disponible | 79/128 en MATH-500 con ajustes por defecto | Empero Research License 1.0 | Hub, pesos sin cuantizar |

## Limitaciones y advertencias

- Modelo abliterated sin entrenamiento de seguridad adicional: la model card advierte explicitamente de no desplegarlo sin evaluacion y salvaguardas propias; se espera una alta tasa de cumplimiento de peticiones sensibles.
- Degradacion en matematicas documentada: 79/128 en MATH-500 frente a 101/128 del modelo fuente; para matematicas, usar el modelo fuente.
- Riesgo de alucinacion: no cuantificado; se trata de un modelo de 15B (2,5B activos) en modo de razonamiento, por lo que requiere verificacion de salidas antes de uso en produccion.
- Licencia restringida: Empero Research License v1.0 es solo para investigacion no comercial; cualquier uso comercial exige una licencia separada contactando hello@empero.org.
- Solo ingles declarado; no se documenta soporte multilingue.
- La cuantizacion Q2_K pierde calidad de forma notable (perplejidad 15,43 frente a 10,93 en BF16; 3 de 4 en la pregunta simple); reservarla para entornos con memoria muy limitada.
- Las medidas de perplejidad y las cuatro preguntas de control son una comprobacion de funcionamiento, no un benchmark; la propia model card lo advierte.
- Solo se ha probado en llama.cpp (commit 358311e5); Ollama y LM Studio se mencionan sin prueba; vLLM/TGI no estan soportados de forma documentada.
- Todas las respuestas incluyen un bloque de etiquetas think; es necesario reservar presupuesto de contexto y recortarlo antes de mostrarlo al usuario final.
- Dataset de entrenamiento OpenFrontier-10K de origen comunitario y no detallado en la model card de GGUF; se desconoce su composicion y sesgos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una release reciente (creada el 26 de diciembre de 2026) con validacion comunitaria nula.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF
- Modelo base BF16: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo MiniCPM5 original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo abliterated fuente: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Empero: https://empero.org
