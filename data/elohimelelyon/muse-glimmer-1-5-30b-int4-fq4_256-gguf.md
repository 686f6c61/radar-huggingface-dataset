# ElohimElElyon/Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF es un reempaquetado en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-INT4 de `meta-models`, publicado por el usuario ElohimElElyon. El objetivo es ofrecer los pesos cuantizados originales del modelo en un formato cargable por inferencia local, sin recuantizar: se preservan las cuantizaciones de origen (`FQ4_256` para el LLM y el draft, y una mezcla de `Q4_1`, `Q8_0` y `BF16` para el codificador de visión `mmproj`).

El modelo principal es denso, de aproximadamente 30.000 millones de parámetros en su versión de origen (27.854.794.240 parámetros en los metadatos del Hub), con pipeline `image-text-to-text`, orientado a conversación multimodal y con licencia Apache 2.0. El repositorio ocupa 17,8 GB e incluye tres artefactos: el modelo principal, el `mmproj` de visión y un modelo borrador DFlash2 para decodificación especulativa.

La relevancia técnica de esta ficha radica en la cuantización `FQ4_256`, diseñada para ejecución con `half2` en tarjetas NVIDIA Tesla P100 y Quadro GP100 (arquitectura Pascal). No obstante, es imprescindible usar un fork concreto de `llama.cpp`, `metanoia.cpp`, porque `llama.cpp` estándar no puede cargar los pesos `FQ4_256`. El registro creado en el Hub data del 27 de diciembre de 2026 y contaba con 2.082 descargas en el momento de redactar la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo denso multimodal, imagen-texto-a-texto) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub; el autor lo describe como 30B denso) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FQ4_256 (LLM y DFlash2); Q4_1 + Q8_0 + BF16 (mmproj de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de ficheros del repositorio:

| Fichero | Tamaño | Función |
|---|---|---|
| `Muse-Glimmer-1.5-30B-INT4-FQ4_256.gguf` | 14,4 GB | Modelo principal (30B denso, `FQ4_256`) |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` | 1,67 GB | Codificador de visión (`Q4_1` + `Q8_0` + `BF16`, bit-exact) |
| `dflash-Muse-Glimmer-1.5-30B-INT4-FQ4_256.gguf` | 1,76 GB | Modelo borrador DFlash2 para decodificación especulativa (`FQ4_256`) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un LLM denso de aproximadamente 30B parámetros acompañado de un codificador de visión independiente (`mmproj`), lo que configura un sistema multimodal de entrada imagen-texto y salida de texto. El autor indica que el LLM y el modelo borrador DFlash2 emplean cuantización `FQ4_256`, mientras que el `mmproj` usa una combinación de `Q4_1`, `Q8_0` y `BF16`. No se especifican el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto.

Sobre el entrenamiento no hay datos en la información proporcionada: no se indica número de tokens, composición del dataset, uso de RLHF o DPO, ni detalles del proceso de alineación. El reempaquetado en GGUF es bit-exact respecto a `meta-models/Muse-Glimmer-1.5-30B-INT4`, es decir, no se ha recuantizado ni modificado los pesos. La innovación técnica más destacable del repositorio es la inclusión de un modelo borrador DFlash2 para decodificación especulativa, orientada a acelerar la generación.

## Capacidades

- Generación de texto conversacional multimodal: el pipeline es `image-text-to-text` y el modelo incluye codificador de visión, por lo que acepta imágenes junto con texto.
- Conversación multi-turno: la tarjeta de modelo etiqueta el repositorio como `conversational` y compatible con endpoints.
- Decodificación especulativa: incluye un modelo borrador DFlash2 empleado conjuntamente con el modelo principal para acelerar la inferencia.
- Razonamiento, código, matemáticas, tool calling y uso de agentes: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local sobre GPU Pascal: el modelo puede desplegarse en una NVIDIA Tesla P100 o Quadro GP100 usando `metanoia.cpp`, aprovechando la ruta `half2` optimizada para estas arquitecturas y el reparto de pesos bit-exact.
- Descripción y comprensión de imágenes en entornos sin conexión: con el `mmproj` de visión, el modelo recibe una imagen y texto y genera una respuesta conversacional, adecuado para entornos con requisitos de privacidad donde no se puede enviar los datos a la nube.
- Servidores de inferencia compatibles con endpoints: el repositorio está etiquetado como `endpoints_compatible`, por lo que puede exponerse mediante una pasarela de endpoints HTTP para integrarlo en aplicaciones internas.
- Aceleración de generación con decodificación especulativa: el fichero `dflash` actúa como borrador en una configuración de speculative decoding, reduciendo el coste por token en despliegues con hardware limitado como la P100.
- Evaluación y prototipado de modelos cuantizados `FQ4_256`: para equipos que investigan formatos de cuantización, el repositorio permite comparar el reparto bit-exact con el original de `meta-models`.
- Aplicaciones conversacionales con entrada de imágenes y contexto acotado: gestión de diálogo en el que el usuario adjunta capturas, fotografías o diagramas y pide descripciones, extracción de información o preguntas sobre la imagen; la longitud exacta de contexto no está publicada, así que el contexto efectivo debe validarse en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos GGUF suman aproximadamente 16,07 GB (14,4 GB del LLM + 1,67 GB del `mmproj`) sin el borrador; añadiendo `dflash` se alcanzan unos 17,8 GB. A ello hay que sumar memoria para el KV cache, de la que no se publica estimación.
- GPU recomendadas: el autor indica que los ficheros `FQ4_256` están optimizados para NVIDIA Tesla P100 y Quadro GP100 (Pascal, ejecución `half2`), y que las GPUs Ampere, Ada o Hopper no están soportadas por el formato.
- Cabida en GPU de consumo: no disponible. No hay referencia a RTX, modelos Ampere, Ada o Hopper.
- Opciones de despliegue: `metanoia.cpp`, un fork de `llama.cpp` del propio autor que implementa `FQ4_256`. `llama.cpp` estándar no puede cargar los pesos `FQ4_256`. No consta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF (este) | 27,85B (30B denso) | no disponible | Apache 2.0 | Hugging Face, requiere `metanoia.cpp` | GGUF bit-exact con `FQ4_256`, orientado a Pascal (P100/GP100) |
| Muse-Glimmer-1.5-30B-INT4 (base) | 27,85B | no disponible | Apache 2.0 | Hugging Face | Pesos de origen en cuantización INT4, sin reempaquetar a GGUF |
| Muse-Glimmer-1.5-30B-INT4-assistant (borrador) | no disponible | no disponible | Apache 2.0 (según base) | Hugging Face | Modelo borrador DFlash2 para decodificación especulativa |
| Otros modelos multimodales GGUF de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables concretos en la información proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: `llama.cpp` estándar no carga los pesos `FQ4_256`; solo funciona con el fork `metanoia.cpp` del autor. Esto impide usar Ollama, LM Studio, vLLM u otras herramientas basadas en `llama.cpp` sin modificación.
- Restricción de hardware: el formato está sintonizado para NVIDIA Tesla P100 y Quadro GP100; otras arquitecturas no están soportadas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad, sesgos o tasas de alucinación para esta versión.
- Contexto: la longitud de contexto no está disponible, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- Idiomas: no se indican los idiomas soportados; la calidad multilingüe no está verificada.
- Sesgos: no hay información sobre evaluación de sesgos en la información proporcionada.
- Modelo base de terceros: el reempaquetado depende de los pesos originales de `meta-models/Muse-Glimmer-1.5-30B-INT4`, por lo que los plazos y condiciones de disponibilidad de estos afectan al repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del fork `metanoia.cpp` antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/ElohimElElyon/Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo borrador DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio de inferencia: https://github.com/ElohimElElyon/metanoia.cpp
