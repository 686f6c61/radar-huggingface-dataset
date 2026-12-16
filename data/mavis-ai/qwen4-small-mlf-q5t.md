# mavis-ai/Qwen4-Small-MLF-Q5T

## Resumen

mavis-ai/Qwen4-Small-MLF-Q5T es una compilación cuantizada en formato Q5T del modelo multimodal Qwen4-35B-A3B (Qwen Team, Alibaba), a la que se ha fusionado en la cabeza de salida el adaptador LoRA "Multilingual Fix" de LPFchan (Global v3.2, rango 37) con una intensidad de 0,6. El paquete está pensado para R.E.V.I.S., un sistema operativo cognitivo local para Mac, y se distribuye junto a su borrador MTP (multi-token prediction) para decodificación especulativa.

El modelo base es un transformer híbrido de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, más una tabla de embeddings de n-gramas de 20.000 millones de parámetros y un módulo MTP de 2.000 millones. La longitud de contexto nativa es de 1.048.576 tokens. La cuantización Q5T almacena los expertos enrutados como tensores con codificación trellis, lo que exige los kernels de decodificación de Q.E.L.V.A.R.I. (el motor de inferencia integrado en R.E.V.I.S.).

La relevancia de esta ficha radica en que no es un modelo autónomo: requiere un repositorio NGram externo colocado junto al directorio del paquete y no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. Está licenciado bajo Apache 2.0 y no implica entrenamiento alguno por parte de mavis-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; hidden size 2048 |
| Parametros totales | 35B en el modelo base (más 20B de tabla de embeddings de n-gramas y 2B del módulo MTP); el recuento del paquete cuantizado no está verificado |
| Parametros activos | 3B (256 expertos enrutados, 8 activos por token, más 1 experto compartido; tamaño intermedio de experto 512) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q5T con codificación trellis para los expertos enrutados; tabla NGram disponible en 8 bits afín (grupo 32) o BF16 completa |
| Idiomas soportados | No disponibles (el LoRA fusionado declara mejoras en más de 60 idiomas según su autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `trellis`); requiere tabla NGram externa en formato propio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet con 10 capas de Qwen Sparse Attention, cada una seguida de un bloque de mezcla de expertos con 256 expertos enrutados (8 activos por token) más un experto compartido, con tamaño intermedio de 512 y vocabulario de 248.320 tokens. Adicionalmente lee una tabla de embeddings de n-gramas de 20.000 millones de parámetros (bigramas y trigramas, 160.003.584 filas de 128 valores) en la capa 2, y cuenta con un módulo MTP de 2.000 millones para decodificación especulativa.

El adaptador fusionado es un LoRA de rango 37 aplicado únicamente sobre la capa de salida, resuelto en un solo paso mediante regresión ridge sobre las activaciones del propio modelo, sin entrenamiento por gradiente. Según su autor, reduce caracteres chinos simplificados espurios, empalmes entre sistemas de escritura y palabras en inglés sueltas en más de 60 idiomas. En este paquete se aplica a intensidad 0,6, y mavis-ai no ha reproducido las cifras del autor del adaptador. No se ha realizado ningún entrenamiento adicional por parte de mavis-ai; se trata de una derivada cuantizada sin datos.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`): acepta imagen y texto como entrada.
- Razonamiento y generación de código y matemáticas, heredados del modelo base.
- Decodificación especulativa mediante el módulo MTP incluido en el paquete.
- Mejora multilingüe en la cabeza de salida gracias al LoRA fusionado (más de 60 idiomas según el autor del adaptador).
- Contexto largo de hasta 1.048.576 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: el pipeline declarado es image-text-to-text, pero no se detallan tareas concretas.

## Casos de uso

- Asistente local en Mac con R.E.V.I.S.: el paquete está diseñado específicamente para ejecutarse en Q.E.L.V.A.R.I. sobre macOS 27 o posterior, con decodificación especulativa mediante el módulo MTP, lo que permite mantener conversaciones multi-turno con contexto de hasta 1.048.576 tokens sin salir del equipo.
- Atención al cliente multilingüe: el LoRA fusionado reduce empalmes entre sistemas de escritura y palabras en inglés sueltas en más de 60 idiomas, lo que resulta adecuado para conversaciones con usuarios de idiomas diversos donde el modelo base tiende a mezclar chino simplificado.
- Procesamiento de documentos largos con imagen y texto: el pipeline image-text-to-text y el contexto de un millón de tokens permiten analizar informes extensos con figuras en una sola pasada.
- Generación de código en flujos locales de desarrollo: el modelo base está orientado a código y razonamiento; en un entorno R.E.V.I.S. se puede integrar como asistente de programación sin conexión a servicios externos.
- Investigación sobre cuantización trellis: el paquete sirve como referencia para estudiar la codificación trellis de expertos MoE y su decodificación con kernels específicos en Apple Silicon.
- Evaluación de adaptadores de corrección multilingüe: al fusionar el LoRA a intensidad 0,6, permite comparar el comportamiento frente al adaptador a escala 1,0 y frente al modelo base sin adaptador.
- Despliegue en entornos con requisitos de privacidad: al ser 100 % local y no requerir servicios en la nube, encaja en escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona figuras de KLD y velocidad medidas con la tabla NGram de 8 bits, pero no incluye los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 25,4 GB; la tabla NGram de 8 bits ocupa 23,04 GB (21,5 GiB) y la de BF16 completa 40,96 GB (38,1 GiB). El total en memoria debe sumar el paquete más la tabla NGram elegida; no se dispone de una cifra oficial de memoria en ejecución.
- GPU recomendadas: no disponible; el paquete está orientado a Apple Silicon (etiqueta `apple-silicon`) y a macOS 27 o posterior.
- Compatibilidad con GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: exclusivamente Q.E.L.V.A.R.I., el motor integrado en R.E.V.I.S. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que las cifras de velocidad se midieron con la tabla NGram de 8 bits, pero no las incluye.
- Requisito adicional: es obligatorio colocar un repositorio NGram (`mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram`) en una carpeta hermana del paquete; sin él, la carga se rechaza con el código `unsupportedProfile`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MLF-Q5T | 35B totales / 3B activos (base) + 20B NGram + 2B MTP | 1.048.576 | Apache 2.0 | Solo Q.E.L.V.A.R.I. en macOS 27+ |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos + 20B NGram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos BF16 oficiales; ecosistema estándar |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA rango 37 sobre capa de salida | No aplica | Apache 2.0 | Adaptador para el modelo base |

El paquete de mavis-ai se diferencia del modelo oficial por la cuantización Q5T con codificación trellis, la fusión del LoRA a intensidad 0,6 y la dependencia de Q.E.L.V.A.R.I.; el modelo oficial y el adaptador por separado ofrecen mayor portabilidad pero mayor huella de memoria.

## Limitaciones y advertencias

- Dependencia estricta de Q.E.L.V.A.R.I. y macOS 27 o posterior: no es ejecutable en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Requiere un repositorio NGram externo colocado junto al paquete; si falta o está dentro del directorio, la carga se rechaza.
- La cuantización Q5T introduce pérdida de precisión frente a los pesos BF16 originales; no se han publicado métricas de degradación (KLD) en la información disponible.
- El LoRA se aplica a intensidad 0,6 en lugar de la escala 1,0 con la que su autor publicó las cifras; mavis-ai no ha reproducido esos resultados.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles de forma oficial; las mejoras multilingües provienen de la descripción del autor del adaptador.
- Licencia Apache 2.0: permite uso comercial, pero los derechos del modelo base y del adaptador permanecen con sus autores originales.
- El recuento de parámetros del paquete no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tabla NGram 8 bits: `mavis-ai/Qwen4-Small-NGram-Q8`
- Tabla NGram completa: `mavis-ai/Qwen4-Small-NGram`
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter): https://x.com/mavis_ai_jp
