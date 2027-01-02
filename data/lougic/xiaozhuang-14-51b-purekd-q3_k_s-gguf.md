# lougic/Xiaozhuang-14.51B-PureKD-Q3_K_S-GGUF

## Resumen

Xiaozhuang 14.51B PureKD Q3_K_S GGUF es una exportacion cuantizada en Q3_K_S de un modelo de mezcla de expertos (MoE) podado y destilado, derivado de Qwen/Qwen3.5-35B-A3B-Base y publicado por el usuario lougic. El modelo esta especializado en generacion de respuestas de personaje en chino a partir de memoria, escena, intervenciones del interlocutor y analisis previo, un caso de uso de dialogo de personaje dentro de un entorno de investigacion.

El proceso de construccion parte de un backbone textual de 35B con DPO224 fusionado. Mediante poda guiada por frecuencias de enrutamiento (80% contenido y 20% plantilla) se conservaron 96 de 256 expertos candidatos por capa, manteniendo los 40 bloques, los expertos compartidos y el enrutamiento top-8. Los parametros textuales pasaron de 34.660.610.688 a 14.514.844.288. Posteriormente se aplico una destilacion pura de 32 pasos sobre 512 ejemplos y se cuantizo el estudiante BF16 con el codificador de referencia de llama.cpp b13368, sin matriz de importancia, produciendo un archivo GGUF de 6.479.016.224 bytes con una media de 3,571 bits por parametro.

Su relevancia practica es acotada pero concreta: permite ejecutar un MoE de 14,5B en una GPU de portatil de 8 GB con un pico de tarjeta observado de 6.111 MiB y una decodificacion mediana de 55,08 token/s en el escenario medido por el autor. El propio autor recomienda la variante Mix291 para calidad de respuesta y mantiene esta Q3_K_S como referencia de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos, top-8, 40 bloques, expertos compartidos) |
| Parametros totales | 14.514.844.288 (pesos completos declarados en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite nativo; en la evaluacion se uso contexto de 1.536 tokens |
| Tipos de cuantizacion | Q3_K_S (media de 3,571 bits por parametro, 6.479.016.224 bytes) |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye cabecera y bloques de informacion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen3.5-35B-A3B-Base. Sobre un backbone textual de 35B con DPO224 fusionado se aplico una poda de expertos guiada por la frecuencia de enrutamiento por capa, con ponderacion 80:20 entre contenido y plantilla normalizados. Se retuvieron 96 de 256 expertos candidatos por capa, manteniendo intactos los 40 bloques, los expertos compartidos y el enrutamiento top-8. El resultado redujo los parametros textuales de 34.660.610.688 a 14.514.844.288.

La fase de destilacion (lote 234) entreno todos los parametros durante 32 pasos de destilacion pura con profesor sobre 512 ejemplos. La cuantizacion (lote 246) se realizo directamente desde el estudiante BF16 con el codificador de referencia de llama.cpp b13368, sin matriz de importancia, generando un GGUF Q3_K_S con cabecera de archivo y bloques de informacion. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF adicional.

## Capacidades

- Generacion de texto en chino orientada a dialogos de personaje, condicionada por memoria, escena, palabras del interlocutor y analisis.
- Formato conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento de contexto acotado: la evaluacion del autor emplea prompts habituales con contexto de 1.536 tokens y hasta 256 tokens nuevos por respuesta.
- Ejecucion local en hardware de consumo mediante llama.cpp con soporte de Qwen3.5 MoE.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling, agentes o modo de pensamiento explicito.

## Casos de uso

- Dialogo de personaje en chino para investigacion: el modelo recibe memoria, escena y analisis y devuelve una respuesta coherente con la situacion; su tamano de 14,5B en Q3_K_S permite iterar localmente sobre variantes de prompting sin depender de servicios externos.
- Prototipado de videojuegos o narrativa interactiva en chino: se puede integrar un personaje con estado de memoria y escena usando llama-server o un binding de llama.cpp por debajo de 8 GB de VRAM, lo que facilita pruebas en un portatil.
- Evaluacion de tecnicas de poda y destilacion: al conservar los 40 bloques y el enrutamiento top-8 con un recorte de 96/256 expertos, sirve como punto de comparacion reproducible frente al backbone Qwen3.5-35B-A3B y frente a la variante Mix291.
- Experimentos de cuantizacion sin matriz de importancia: el archivo se genero con el codificador de referencia de llama.cpp b13368 y un peso medio de 3,571 bits por parametro, por lo que es util para medir la perdida de calidad de Q3_K_S frente a cuantizaciones de mayor precision.
- Despliegue en entornos con GPU de 8 GB: el pico observado de 6.111 MiB en una RTX 5060 Laptop con 38 de 41 unidades de colocacion en GPU deja margen para el escritorio y para ajustar `-ngl` en tarjetas mas pequenas.
- Reproduccion de evaluaciones comparativas: el repositorio incluye ejemplos y un script `run_gguf.py` con comprobacion de tokenizacion y generacion de casos, util para replicar el protocolo de comparacion con Mix291 en el mismo hardware.

## Benchmarks y rendimiento

Datos de la comparativa emparejada del autor (ejecucion 294), en Windows con RTX 5060 Laptop de 8 GB, 38/41 unidades de colocacion en GPU, contexto 1.536, lote y microlote 128, 224 peticiones por compilacion, 200 prompts regulares con decodificacion greedy de hasta 256 tokens nuevos y evaluacion ciega por un juez de IA:

| Metrica | Q3_K_S | Mix291 |
|---|---:|---:|
| Tamano GGUF (GiB) | 6,034 | 6,797 |
| Bueno o mejor | 115/200 | 140/200 |
| Excelente | 14/200 | 20/200 |
| Errores duros claros | 7/200 | 4/200 |
| Decodificacion mediana (token/s) | 55,08 | 52,08 |
| Finalizacion mediana (s) | 0,970 | 0,941 |
| Pico de tarjeta completa (MiB) | 6.111 | 6.857 |

La ganancia de Mix291 en "bueno o mejor" fue de 12,5 puntos porcentuales (intervalo del 95%: +3,5 a +21,5) sobre 12.000 remuestreos bootstrap estratificados; los intervalos de "excelente" y de "error duro" cruzan el cero. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GiB para el archivo GGUF Q3_K_S; el pico de tarjeta completa medido por el autor fue de 6.111 MiB incluyendo escritorio.
- GPU recomendadas: RTX 5060 Laptop 8 GB es el equipo de referencia del autor con 38 de 41 unidades de colocacion en GPU; cualquier GPU con al menos 8 GB puede alojar el modelo con `-ngl` ajustado.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con llama.cpp que soporte Qwen3.5 MoE; en tarjetas menores habria que reducir `-ngl` y descargar capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server, con `-c 1536 -b 128 -ub 128 -np 1 -ngl 38` segun el ejemplo del autor); no se documentan otras opciones como vLLM, Ollama o TGI para esta revision.
- Latencia y throughput: 55,08 token/s de decodificacion mediana y 0,970 s de finalizacion mediana en el equipo de referencia; el autor advierte que la longitud mediana de salida fue de 42 tokens frente a 38,5 en Mix291, por lo que una decodificacion mas rapida no implica necesariamente una respuesta mas corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el protocolo del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaozhuang 14.51B PureKD Q3_K_S | 14.514.844.288 | no disponible (evaluado a 1.536) | 115/200 bueno o mejor; 55,08 token/s; 6.111 MiB | apache-2.0 | GGUF en Hugging Face (revision q3-246) |
| Xiaozhuang 14.51B PureKD Mix291 | no disponible en la informacion (mismo proceso de poda) | no disponible | 140/200 bueno o mejor; 52,08 token/s; 6.857 MiB | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-35B-A3B-Base | 34.660.610.688 (parametros textuales del backbone antes de podar) | no disponible | no evaluado en este protocolo | no disponible | modelo base en Hugging Face |

La comparativa disponible se limita a los dos builds del propio autor y al backbone de origen; no hay datos publicados que permitan situar el modelo frente a alternativas externas de tamano o tarea equivalentes.

## Limitaciones y advertencias

- El propio autor recomienda Mix291 para calidad de respuesta; Q3_K_S se conserva como referencia de cuantizacion y muestra un mayor numero de errores duros (7/200 frente a 4/200).
- La evaluacion se basa en un unico rol de personaje, un unico juez de IA y 200 prompts; el autor advierte explicitamente de que no permite extrapolar un ranking general.
- El modelo esta orientado exclusivamente al chino (etiqueta de idioma zh); no hay evidencia de rendimiento multilingue.
- Riesgo de alucinacion: no se publican metricas de fidelidad factual ni de tasas de alucinacion fuera del dialogo de personaje evaluado.
- La generacion se valido con decodificacion greedy y un limite de 256 tokens nuevos; no se documentan pruebas con muestreo, contextos largos ni tool calling.
- La cuantizacion Q3_K_S se realizo sin matriz de importancia, lo que puede penalizar la calidad respecto a cuantizaciones guiadas por importancia; no se cuantifica esa perdida mas alla de la tabla del autor.
- Uso comercial: la licencia declarada es apache-2.0, pero el autor remite a un archivo NOTICE con modificaciones y terminos que conviene revisar antes de un uso en produccion.
- Requiere una build de llama.cpp con soporte de Qwen3.5 MoE; versiones no compatibles no cargaran el modelo.
- El repositorio no tiene descargas ni valoraciones registradas en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Q3_K_S-GGUF
- Variante Mix291: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF
- Informe tecnico (chino): https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/REPORT.md
- Informe tecnico (ingles): https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/REPORT.en.md
- Sumas SHA-256: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Q3_K_S-GGUF/blob/q3-246/WEIGHTS.sha256
- Aviso de modificaciones y terminos: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Q3_K_S-GGUF/blob/q3-246/NOTICE.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
