# 1i23uy419234102/Folio

## Resumen

Folio es un modelo de investigación de 16,5 millones de parámetros desarrollado por Yuyue Li (cuenta 1i23uy419234102 en Hugging Face) que explora la escalabilidad de la longitud de contexto más allá de la memoria de la GPU mediante atención dispersa respaldada por SSD. En lugar de mantener todo el historial de claves y valores en VRAM, Folio aprende direcciones superficiales y comienza a recuperar filas históricas mientras tres capas locales calculan, de modo que dos bloques consumen como máximo 80 KiB de lecturas de índice y KV por paso de decodificación en el diseño de archivos separados del artículo.

El repositorio publica seis checkpoints en formato PyTorch (`.pt`) entrenados desde cero: variantes con currículo de recuperación intensiva (Folio-Mixed.pt, Full-Mixed.pt) y variantes de modelado de lenguaje sobre PG19 (Folio-LM.pt, Full-LM.pt, Folio-Joint-8k.pt, Folio-Joint.pt). Las dos arquitecturas tienen 16.575.398 y 16.654.080 parámetros respectivamente, operan sobre identificadores de token con vocabulario de 32k y requieren módulos PyTorch personalizados y kernels de Ascend, sin necesidad de código remoto de Transformers.

Su relevancia radica en que demuestra experimentalmente que un modelo pequeño puede superar a la atención completa emparejada en tareas de copia exacta de contexto largo (97,75 % frente a 38,48 % a 8k tokens para respuestas de 64 tokens), lo que lo convierte en una plataforma reproducible para estudiar mecanismos de memoria externa y recuperación dispersa en lugar de un modelo listo para producción. No tiene ajuste por instrucciones ni alineación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa respaldada por SSD (sparse-attention, long-context) y módulos PyTorch personalizados |
| Parametros totales | 16.575.398 (variante Folio) / 16.654.080 (variante Full) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k en Folio-Mixed; historial LM de 64k en Folio-Joint; pruebas de panel fijo de 1M |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt), solo tensores; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

Folio es un transformer de 16,5M de parámetros que sustituye la atención completa por un mecanismo de atención dispersa con almacenamiento externo en SSD. El modelo aprende direcciones superficiales que le permiten iniciar la recuperación de filas históricas mientras tres capas locales realizan su cómputo, solapando así la latencia de lectura de disco con el cálculo. En el diseño de archivos separados descrito en el artículo, dos bloques consumen como máximo 80 KiB de lecturas de índice y KV por paso de decodificación. La implementación emplea clases PyTorch propias y kernels para Ascend, e incluye cargador de datos, lector de páginas y código nativo en el repositorio de GitHub.

El entrenamiento cubre dos regímenes. Las variantes Mixed se entrenan con un currículo de recuperación intensiva desde cero (Folio-Mixed.pt) y se comparan con atención completa emparejada sobre los mismos pasajes (Full-Mixed.pt). Las variantes LM se entrenan sobre 335.544.320 tokens de entrada de PG19 (Folio-LM.pt, perplejidad 39,49 en test) frente a su pareja de atención completa (Full-LM.pt, perplejidad 39,95); Folio-Joint-8k.pt añade recuperación y modelado de lenguaje antes de extender el historial, y Folio-Joint.pt realiza 64 actualizaciones emparejadas adicionales con 64k de historial LM para las pruebas de generación y velocidad sobre SSD. Los datos provienen de PG19 y de tareas de recuperación controladas.

## Capacidades

- Modelado de lenguaje autoregresivo sobre vocabulario de 32k tokens (identificadores, no texto libre con tokenizador estándar).
- Recuperación de contexto largo mediante atención dispersa respaldada por SSD, con historial que excede la memoria de la GPU.
- Copia exacta de pasajes largos: 97,75 % a 8k tokens para respuestas de 64 tokens en Folio-Mixed frente a 38,48 % de la atención completa emparejada.
- Generación sobre flujos crecientes: Folio-Joint copia 43/64 pasajes fijos exactamente y 3/16 en la prueba de flujo creciente.
- Evaluación condicional a 1M de contexto: 0/128 pares correctos, lo que delimita el alcance actual del mecanismo.
- No dispone de ajuste por instrucciones, alineación de seguridad, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre mecanismos de memoria externa: usar Folio-Joint.pt y Full-LM.pt como pareja controlada para medir el efecto de la atención dispersa respaldada por SSD frente a atención completa con los mismos datos y presupuesto de parámetros.
- Estudio de recuperación en contexto largo: reproducir las pruebas de panel fijo de 1M y de flujo creciente para analizar curvas de acierto en función de la longitud del historial y del tamaño de la respuesta.
- Prototipado de decodificación con solapamiento de E/S: emplear el diseño de tres capas locales más recuperación anticipada como banco de pruebas para técnicas de prefetch de KV desde disco en GPUs con VRAM limitada.
- Análisis de perplejidad en modelado de lenguaje: evaluar Folio-LM.pt sobre PG19 (perplejidad 39,49) para estudiar si la atención dispersa degrada o mejora el modelado de lenguaje puro a esta escala.
- Docencia y reproducción de artículos: el repositorio incluye clases del modelo, cargador de datos, lector de páginas, fuentes nativas y comandos de evaluación, lo que permite reproducir las tablas del artículo sin infraestructura de Transformers.
- Benchmarking de kernels en Ascend: utilizar los kernels nativos incluidos para medir latencia de lecturas de índice y KV (hasta 80 KiB por paso en dos bloques) en hardware Ascend.
- Línea base para modelos pequeños de contexto largo: servir como referencia de 16,5M de parámetros al comparar arquitecturas dispersas alternativas en tareas de copia exacta y recuperación controlada.

## Benchmarks y rendimiento

| Metrica | Folio | Full (atención completa emparejada) |
|---|---|---|
| Copia exacta a 8k, respuestas de 64 tokens (Folio-Mixed vs Full-Mixed) | 97,75 % | 38,48 % |
| Perplejidad en test de PG19 (Folio-LM vs Full-LM) | 39,49 | 39,95 |
| Copia exacta en panel fijo de 1M (Folio-Joint) | 43/64 pasajes | no disponible |
| Copia exacta en flujo creciente (Folio-Joint) | 3/16 pasajes | no disponible |
| Prueba condicional a 1M (Folio-Joint) | 0/128 pares | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; los pesos ocupan 0,4 GB en el repositorio y los checkpoints individuales son de decenas de megabytes, por lo que el cuello de botella es el almacenamiento SSD para el historial KV, no la VRAM.
- GPU recomendadas: no disponible; la implementación usa kernels de Ascend, por lo que el soporte en GPUs NVIDIA/AMD no está confirmado.
- Cabe en GPU de consumo: sí por tamaño de parámetros (16,5M), aunque la ruta de ejecución depende de los kernels personalizados y de la lectura desde SSD.
- Opciones de despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI; requiere los módulos PyTorch personalizados y el lector de páginas del repositorio de GitHub.
- Latencia y throughput: el artículo reporta lecturas de hasta 80 KiB de índice y KV por paso de decodificación en dos bloques con el diseño de archivos separados; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio (Folio-Joint) | 16,5M | 64k de historial LM; pruebas a 1M | 97,75 % copia exacta a 8k; perplejidad PG19 39,49 | Apache-2.0 | Hugging Face, formato .pt |
| Full (atención completa emparejada) | 16,7M | Limitado por memoria de GPU | 38,48 % copia exacta a 8k; perplejidad PG19 39,95 | Apache-2.0 (mismo repo) | Hugging Face, formato .pt |
| Alternativas de atención dispersa de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: sin ajuste por instrucciones ni alineación de seguridad, no apto para uso en producción orientado a usuarios.
- Rendimiento condicional a 1M de contexto de 0/128 pares: el mecanismo de recuperación no generaliza a todas las consultas largas.
- En flujo creciente solo copia 3/16 pasajes exactos, muy por debajo del 43/64 del panel fijo, lo que indica fragilidad con historiales que crecen.
- Opera sobre identificadores de token de vocabulario 32k, no sobre texto libre con un tokenizador estándar; requiere el pipeline de datos del repositorio.
- Solo inglés; sin capacidades multilingües.
- Dependencia de kernels Ascend y módulos PyTorch personalizados: no hay integración con ecosistemas estándar (Transformers, vLLM, llama.cpp).
- Sesgos conocidos: no documentados; el entrenamiento con PG19 (libros en inglés de dominio público) puede introducir sesgos de dominio y estilo literario.
- Riesgo de alucinación: no evaluado en la documentación; al ser un modelo de 16,5M sin alineación, la generación libre no es fiable.
- Restricciones de licencia: Apache-2.0 para los checkpoints, lo que permite uso comercial, pero la ausencia de alineación y de evaluación de seguridad desaconseja su despliegue directo.

## Enlaces

- Hugging Face: https://huggingface.co/1i23uy419234102/Folio
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/1i23uy419234102/Folio-Data
- Artículo (DOI): https://doi.org/10.5281/zenodo.25587950
- Código e instrucciones: https://github.com/Mr-Skeleton-Max/Folio
- Guía de inicio rápido: https://github.com/Mr-Skeleton-Max/Folio#quick-start
