# Eureka-COM/GlimmerMosaic-GGUF

## Resumen

GlimmerMosaic-GGUF es una conversión a formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Eureka-COM. Se trata de una cuantización directa del modelo base en BF16 sin entrenamiento adicional, pensada para su uso con llama.cpp y otras herramientas compatibles con GGUF. El modelo cuenta con 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) y está orientado a generación de texto conversacional.

La relevancia de esta publicación radica en que ofrece seis variantes de cuantización (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 en 15 particiones) con tamaños que van desde 13,68 GB hasta 55,73 GB, lo que permite desplegar un modelo de casi 28 mil millones de parámetros en GPUs de consumo como una RTX 4090 de 24 GB o incluso en tarjetas de 16 GB con las cuantizaciones más agresivas. El autor documenta mediciones de VRAM observadas en una A100 80GB con contexto de 4.096 tokens.

La ficha se publica el 27 de diciembre de 2026 y, en el momento de la consulta, presenta 0 descargas y 0 likes, lo que indica que es una publicación reciente y sin validación comunitaria todavía. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B, detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean 4.096 tokens (`-c 4096`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 (15 particiones) |
| Idiomas soportados | no disponible (la model card incluye ejemplos en japonés e inglés, pero no declara idiomas oficiales) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en safetensors/BF16 según el repositorio de origen |

## Arquitectura y entrenamiento

La model card de Eureka-COM no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B de Meta: no se especifica si es un transformer denso, MoE o híbrido, ni se indica la longitud de contexto nativa ni los datos de entrenamiento. Lo único confirmado es el número de parámetros (27.854.794.240) y que el modelo base es de tipo text-generation, con etiqueta `conversational` en el Hub.

En cuanto al proceso de esta publicación concreta, Eureka-COM convirtió la versión BF16 de Meta a GGUF para texto y generó cinco cuantizaciones adicionales a partir de la versión no cuantizada. No hubo entrenamiento adicional ni ajuste fino. La model card advierte explícitamente de que el modelo no admite entrada de imágenes ni vídeo y que la técnica de cuantización empleada difiere de la usada por las cuantizaciones oficiales de Meta. El proceso de conversión se realizó con llama.cpp (versión b13731 verificada en las pruebas de funcionamiento). La model card menciona el uso de una opción `--reasoning-budget` en los ejemplos de ejecución, pero no se describe un modo de razonamiento dedicado.

## Capacidades

- Generación de texto y completado de texto en inglés y japonés (verificado en pruebas básicas de carga y generación).
- Conversación multi-turno: el modelo está etiquetado como `conversational` en el Hub.
- Compatibilidad con el ecosistema llama.cpp y con endpoints compatibles con la API de Hugging Face (`endpoints_compatible`).
- Ejecución con control de razonamiento mediante el parámetro `--reasoning-budget` de llama.cpp, observable en los comandos de ejemplo de la model card.
- No soporta entrada de imagen ni de vídeo (indicado explícitamente por el autor).
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas o razonamiento avanzado en la información disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de 24 GB: la variante Q4_K_M (16,94 GB) permite ejecutar un modelo de casi 28 mil millones de parámetros íntegramente en una RTX 4090 o similar, sin depender de servicios en la nube.
- Entorno de desarrollo con GPU de 16 GB: la variante Q3_K_M (13,68 GB, 12,94 GiB observados de VRAM) permite cargar el modelo en tarjetas de 16 GB, aunque el autor advierte de que el margen para el sistema operativo es reducido.
- Investigación y evaluación reproducibilidad: el repositorio incluye los archivos de suma de verificación SHA-256 y el dataset de evaluación de texto largo `Eureka-COM/GlimmerMosaic-Eval`, lo que permite reproducir conversiones y comparar cuantizaciones.
- Despliegue de bajo coste en inferencia autohospedada: al ser GGUF compatible con llama.cpp, el modelo puede ejecutarse en CPU (con cuantizaciones bajas y penalización de latencia significativa) o en GPU consumer, sin necesidad de infraestructura de clústeres.
- Procesamiento de texto para aplicaciones en japonés: aunque no se declaran oficialmente los idiomas soportados, los ejemplos de la model card están en japonés y las pruebas básicas verifican respuestas en ese idioma.
- Integración en flujos con la API de Hugging Face: la etiqueta `endpoints_compatible` permite desplegar el modelo a través de Inference Endpoints si el proveedor soporta GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que solo se verificó la carga y la capacidad de generar texto corto en inglés y de responder a una pregunta en japonés («東京»), y que las variantes se comportaron correctamente. También advierte de que no se ha medido la diferencia de calidad entre cuantizaciones. El dataset de evaluación de texto largo mencionado no se acompaña de resultados numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (mediciones del autor en NVIDIA A100 80GB, contexto de 4.096 tokens, consulta corta, valor máximo observado):
  - Q3_K_M: 13,68 GB de archivo / 12,94 GiB de VRAM.
  - Q4_K_M: 16,94 GB de archivo / 15,80 GiB de VRAM.
  - Q5_K_M: 19,81 GB de archivo / 18,32 GiB de VRAM.
  - Q6_K: 22,87 GB de archivo / 21,00 GiB de VRAM.
  - Q8_0: 29,61 GB de archivo / 26,98 GiB de VRAM.
  - BF16 en 15 particiones: 55,73 GB de archivo / 50,14 GiB de VRAM.
- GPU recomendadas: el autor verificó en NVIDIA A100 80GB. Por tamaño de VRAM, encajan en RTX 4090 24GB (Q3_K_M a Q6_K), RTX 3090/4080 16GB solo con Q3_K_M o Q4_K_M según margen, y GPUs de 32 GB o más para Q8_0. No hay datos verificados en otras GPU.
- Cabe en GPU consumer: sí, con Q3_K_M (12,94 GiB) y Q4_K_M (15,80 GiB) en tarjetas de 16 GB, aunque el autor advierte de que el margen es mínimo para el sistema.
- Opciones de despliegue: llama.cpp (comandos `llama-cli` documentados con la versión b13731), compatibilidad declarada con endpoints (`endpoints_compatible`). No se documenta vLLM, TGI, Ollama ni otros.
- Latencia y throughput: no disponibles. Los ejemplos usan `--no-show-timings` y no se reportan métricas por segundo.
- Nota: las mediciones corresponden a una única consulta corta con contexto de 4.096; contextos mayores o prompts largos incrementarán la VRAM necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GlimmerMosaic-GGUF (esta publicacion) | 27,9 mil M | no disponible (ejemplos con 4.096) | apache-2.0 | GGUF | Hugging Face (0 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B (Meta, modelo base) | no disponible en la fuente | no disponible | no disponible en la fuente | BF16 | Hugging Face (repositorio oficial de Meta) |
| Cuantizaciones oficiales de Meta del mismo modelo | no disponible | no disponible | no disponible | no disponible | Mencionadas como distintas en método, sin datos en la fuente |

No se dispone en la información proporcionada de resultados de benchmarks ni de modelos comparables de la misma categoría con los que establecer una comparativa de rendimiento. La única referencia directa es el modelo base de Meta del que deriva esta publicación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se desconocen los datos de entrenamiento del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible. Las pruebas documentadas se limitan a completado de texto corto y una pregunta factual simple.
- Limitaciones de idioma y contexto: no se declaran oficialmente los idiomas soportados; las pruebas solo cubren inglés y japonés. La longitud de contexto nativa no está documentada y solo se verifica con 4.096 tokens.
- Restricciones de licencia: la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las condiciones estándar de la licencia. Existe también un archivo `USAGE_POLICY.md` en el repositorio cuya contenido concreto no se ha podido consultar.
- Calidad de cuantización no medida: el autor manifiesta explícitamente que la diferencia de calidad entre cuantizaciones no se ha medido.
- Compatibilidad limitada: no se ha verificado en otros motores de inferencia distintos de llama.cpp; no hay evidencia de funcionamiento en vLLM, TGI u Ollama.
- VRAM en 16 GB: el autor advierte de que Q4_K_M deja casi sin margen memoria para el sistema en GPUs de 16 GB.
- Advertencia sobre el proceso: la cuantización de Eureka-COM difiere de la de Meta; no hay evidencia de que el resultado sea equivalente a las cuantizaciones oficiales.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; el autor indica que no se ha confirmado el funcionamiento en cada máquina.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio del modelo original en BF16: https://huggingface.co/Eureka-COM/GlimmerMosaic
- Dataset de evaluación de texto largo: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval
- Lista de sumas SHA-256: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/LICENSE
- Política de uso: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/USAGE_POLICY.md
- Versión de llama.cpp verificada: https://github.com/ggml-org/llama.cpp/releases/tag/b13731
