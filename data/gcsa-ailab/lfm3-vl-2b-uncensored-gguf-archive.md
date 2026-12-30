# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Archive es un archivo comunitario de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por GCSA-AiLab. El modelo original de Liquid AI combina un lenguaje LFM3 de 1,73B de parámetros con un codificador de visión propio de 164M y un proyector de 25M, para un total aproximado de 1,92B de parámetros, y está orientado a la comprensión de imágenes y vídeo en dispositivo (edge) con una ventana de contexto de 128.000 tokens.

Esta variante concreta aplica modificaciones denominadas Abliterix en las proyecciones de atención, con el objetivo de reducir el comportamiento de rechazo (refusal). El repositorio no contiene un único modelo, sino una colección de pesos en GGUF en cinco niveles de cuantización (Q4_K_M, Q6_K, Q8_0, F16 y BF16), cada uno con su archivo `mmproj` asociado para el procesamiento de imágenes.

Su relevancia actual radica en que permite ejecutar un modelo visión-lenguaje de menos de 2B parámetros en hardware de consumo, con una cuantización Q4_K_M de tan solo 1,377 GiB, algo relevante para despliegues en el borde, prototipado rápido y experimentación en entornos con recursos limitados. El repositorio registra 3.155 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: modelo de lenguaje LFM3 + codificador de visión (164M) + proyector (25M) |
| Parametros totales | Aproximadamente 1,92B (1,73B lenguaje + 164M visión + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, fotogramas de vídeo, texto y salida generada |
| Tipos de cuantizacion | GGUF: Q4_K_M (1,377 GiB), Q6_K (1,683 GiB), Q8_0 (2,072 GiB), F16 (3,582 GiB), BF16 (3,582 GiB) |
| Idiomas soportados | El modelo original declara 16 idiomas; el repositorio etiqueta en y zh (la documentación propia está en 8 idiomas) |
| Licencia | Otras, LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (con archivos `mmproj` para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal compuesto por un modelo de lenguaje LFM3 de 1,73B parámetros y un codificador de visión propio de 164M entrenado por Liquid AI, conectados mediante un proyector de 25M parámetros. La entrada es multimodal (texto, imagen o vídeo) y la salida es texto. El procesador de vídeo upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de 128.000 tokens, que es compartida entre todas las modalidades y la generación.

Esta variante comunitaria aplica cambios Abliterix sobre las proyecciones de atención, una técnica de edición de pesos que busca reducir las direcciones de activación asociadas al rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO. Tampoco se especifica en la información disponible el número de capas, cabezas de atención ni detalles del tokenizador. La cuantización se limita a los cinco formatos GGUF listados, y el autor advierte de que los cambios en las proyecciones de atención pueden alterar el comportamiento de rechazo y las salvaguardas, por lo que recomienda validar el formato exacto en la tarea objetivo antes de usarlo.

## Capacidades

- Generación de texto e interacción conversacional (etiqueta `conversational`).
- Comprensión de imagen: descripción de contenido visual y lectura de documentos, gráficos y capturas de interfaz de aplicación (pipeline `image-text-to-text`).
- Comprensión de vídeo: el procesador upstream muestrea dos fotogramas por segundo, con soporte dependiente de un procesador y un runtime compatibles.
- Localización de objetos y descripción de posiciones relativas según la documentación del modelo original.
- Multilingüismo: el modelo original declara 16 idiomas, incluido el chino; el repositorio etiqueta inglés y chino.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Procesamiento de documentos en dispositivo: digitalización de recibos, formularios o capturas de pantalla en dispositivos con poca memoria, aprovechando el tamaño de 1,377 GiB en Q4_K_M y la ventana de 128.000 tokens para incluir varias imágenes y su contexto textual.
- Accesibilidad: descripción de escenas, carteles o interfaces para aplicaciones de apoyo a personas con discapacidad visual, ejecutables localmente sin enviar imágenes a servicios externos.
- Análisis de capturas de aplicaciones: interpretación de pantallas y gráficos en herramientas de soporte técnico o QA, donde el modelo puede leer textos y elementos de la interfaz y devolver un resumen en texto.
- Clasificación y etiquetado de imágenes a escala: extracción de atributos visuales y metadatos textuales en pipelines de curación de datasets, con la cautela de validar calidad por lote.
- Prototipado de asistentes de vídeo ligeros: análisis de clips cortos con muestreo de dos fotogramas por segundo, integrado en un runtime que soporte el proyector de visión.
- Investigación sobre seguridad y comportamiento de rechazo: comparación entre el modelo base y esta variante modificada con Abliterix, con el objetivo de medir cambios en tasas de rechazo y contenidos generados.
- Evaluación de cuantizaciones: el archivo ofrece cinco formatos para medir el compromiso entre calidad, tamaño y velocidad en el modelo original antes de fijar una versión en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de pesos según cuantización: Q4_K_M 1,377 GiB; Q6_K 1,683 GiB; Q8_0 2,072 GiB; F16 y BF16 3,582 GiB (descargas de archivos completos del repositorio: 11,7 GB).
- VRAM estimada: debe sumarse el peso de los tensores más el contexto KV, el `mmproj` y las activaciones; para Q4_K_M cabe holgadamente por debajo de 4 GB en configuración típica, y para F16/BF16 se requiere espacio adicional más allá de los 3,582 GiB.
- GPUs recomendadas: no se especifican; por tamaño, cabe en GPUs de consumo como RTX 3060 y superiores, y en GPUs de datacenter como A100 o H100 sin necesidad de ellas.
- Cabe en GPU de consumo: previsiblemente sí en todas las cuantizaciones, siempre que se use un runtime con soporte de este modelo y se respete la ventana de contexto configurada.
- Opciones de despliegue: el formato GGUF es compatible con runtimes tipo llama.cpp, aunque el autor exige un runtime que soporte LFM3-VL y la carga del `mmproj` correspondiente al mismo repositorio GGUF. La etiqueta del repositorio incluye `endpoints_compatible`.
- Latencia y throughput: no disponible; dependen de la cuantización, del runtime y de la resolución y número de imágenes de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiquidAI/LFM3-VL-2B | ~1,92B (1,73B LM + 164M visión + 25M proyector) | 128.000 tokens | LFM Open License v1.0 | Hugging Face, pesos originales |
| LFM3-VL-2B-Uncensored-GGUF-Q4_K_M | ~1,92B en GGUF Q4_K_M (1,377 GiB) | 128.000 tokens | LFM Open License v1.0 | Hugging Face (repositorio separado) |
| LFM3-VL-2B-Uncensored-GGUF-Q8_0 | ~1,92B en GGUF Q8_0 (2,072 GiB) | 128.000 tokens | LFM Open License v1.0 | Hugging Face (repositorio separado) |
| Otros VLM de ~2B | Benchmark comparativo no disponible en la información suministrada | No disponible | No disponible | No disponible |

No se dispone de comparaciones frente a otros modelos de visión-lenguaje de tamaño similar (por ejemplo, familias alternativas de 2B-3B con capacidad de imagen) en la información proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el propio autor advierte de que el comportamiento de rechazo se ha atenuado y de que el modelo puede generar contenido sensible, controvertido o inapropiado.
- Alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación visual, por lo que las descripciones y lecturas de documentos deben verificarse.
- No apto para todos los públicos: el autor lo desaconseja en entornos públicos, con usuarios menores de edad o en aplicaciones con requisitos altos de seguridad.
- Responsabilidad legal y ética: los usuarios asumen la responsabilidad de cumplir la legislación y las normas éticas locales, así como de cualquier consecuencia derivada del uso.
- Uso recomendado en investigación: el autor aconseja investigación, pruebas o entornos controlados, y evitar su despliegue directo en producción o en aplicaciones comerciales de cara al público.
- Falta de garantías de seguridad: no se ha realizado una optimización de seguridad rigurosa y el editor del repositorio declara no responsabilizarse de las consecuencias de su uso.
- Idiomas y contexto: el repositorio etiqueta inglés y chino; no se detalla el rendimiento en los 16 idiomas declarados por el modelo original. La ventana de 128.000 tokens es compartida, de modo que vídeo y múltiples imágenes reducen el margen para texto.
- Soporte de vídeo: requiere un procesador y un runtime compatibles; no cualquier build de llama.cpp lo cubrirá.
- Licencia: LFM Open License v1.0, no licencia abierta estándar; conviene revisar las condiciones del archivo LICENSE antes de uso comercial.
- Cambios Abliterix: pueden alterar el comportamiento de rechazo y las salvaguardas; hay que validar el formato y la calidad exactos en la tarea objetivo.
- Repositorio de archivo: contiene cinco variantes; descargar el repositorio completo implica varios GB, y cada variante debe usar su `mmproj` correspondiente del mismo repositorio.

## Enlaces

- Repositorio principal (archivo GGUF): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0
- Variante F16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/technical-en.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/main
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/LICENSE
