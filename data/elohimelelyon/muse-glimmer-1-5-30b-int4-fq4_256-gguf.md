# ElohimElElyon/Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF es un reempaquetado en formato GGUF de los pesos ya cuantizados a INT4 del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario ElohimElElyon sobre el modelo base de meta-models. Incluye el modelo principal de 30B parámetros densos en cuantización FQ4_256, el codificador de visión (`mmproj`) en Q4_1, Q8_0 y BF16, y un modelo borrador DFlash2 para decodificación especulativa. La conversión es bit-exacta: reproduce los pesos originales de Meta sin recuantización.

La relevancia de esta variante radica en su orientación a hardware con arquitectura Pascal (NVIDIA Tesla P100 y Quadro GP100): la cuantización FQ4_256 está optimizada para ejecución sobre instrucciones `half2` de GPUs GP100. El modelo cubre tareas de imagen-texto-a-texto (entrada multimodal) con una ventana de contexto y soporte de idiomas que no se detallan en la información disponible. La licencia es Apache 2.0, lo que permite uso comercial con las obligaciones propias de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (transformador multimodal, con codificador de visión separado `mmproj` y borrador especulativo DFlash2) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones; etiquetado comercial como 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FQ4_256 (modelo principal y DFlash2); Q4_1 + Q8_0 + BF16 (codificador de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido; el repo de origen es INT4) |

Datos adicionales del repositorio:

| Fichero | Tamano | Rol |
|---|---|---|
| `Muse-Glimmer-1.5-30B-INT4-FQ4_256.gguf` | 14,4 GB | Modelo principal (denso, FQ4_256) |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` | 1,67 GB | Codificador de visión (Q4_1 + Q8_0 + BF16, bit-exacto) |
| `dflash-Muse-Glimmer-1.5-30B-INT4-FQ4_256.gguf` | 1,76 GB | Borrador especulativo DFlash2 (FQ4_256) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo transformador denso: un modelo de lenguaje principal de aproximadamente 27,85 mil millones de parámetros emparejado con un codificador de visión (`mmproj`) que alimenta la entrada de imagen al espacio de texto. La cuantización reproduce los pesos INT4 originales de Meta sin recuantizar (FQ4_256 para el lenguaje y el borrador; Q4_1, Q8_0 y BF16 para la visión), lo que garantiza la exactitud de bits respecto al modelo de origen.

La innovación destacable de esta variante es la cuantización FQ4_256 implementada en un fork propio de `llama.cpp` llamado `el-diablo`, ajustada para ejecución con instrucciones `half2` en NVIDIA Tesla P100 y Quadro GP100 (arquitectura Pascal). El paquete incluye además un modelo borrador DFlash2 complementario que permite decodificación especulativa: un modelo auxiliar de 1,76 GB que propone tokens que el modelo principal verifica, acelerando la generación. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en el rol de asistente (modo `conversational`).
- Entrada multimodal de imagen y texto a texto (`image-text-to-text`), mediante el codificador de visión `mmproj`.
- Descripción de imágenes, preguntas y respuestas sobre contenido visual y tareas de comprensión de imagen.
- Decodificación especulativa mediante el modelo borrador DFlash2, con verificación del modelo principal.
- Inferencia compatible con endpoints (etiqueta `endpoints_compatible`).
- Cuantización optimizada para GPU Pascal (P100 / GP100) con ejecución `half2`.
- No se detalla en la información disponible el soporte de tool calling, agentes, matemáticas, visión avanzada o modo de razonamiento explícito.

## Casos de uso

- **Atención al cliente sobre documentación visual**: el modelo puede recibir capturas de pantalla, formularios o imágenes junto a preguntas en lenguaje natural y responder en conversación multi-turno, gracias a la entrada `image-text-to-text` y al perfil conversacional del paquete.
- **Descripción automática de imágenes en catálogos**: generación de descripciones y metadatos a partir de fotos de producto, desplegando el modelo con el codificador de visión incluido (`mmproj`) en un pipeline de inferencia por lotes.
- **Accesibilidad web**: constante descripción y respuesta a preguntas sobre imágenes para usuarios con discapacidad visual, usando el modelo en un servicio de backend que recibe la imagen y devuelve texto.
- **Análisis de gráficas y capturas de métricas**: el componente visual permite interpretar diagramas e imágenes de paneles de control y responder preguntas sobre su contenido en un asistente interno.
- **Inferencia local en estaciones de trabajo con GPUs Pascal**: aprovechando la cuantización FQ4_256 y el fork `el-diablo`, el modelo puede desplegarse en equipos con Tesla P100 o Quadro GP100 sin necesidad de GPUs de generación más reciente.
- **Borradores o asistentes de redacción multimodal**: redacción asistida a partir de una imagen de referencia (por ejemplo, una diapositiva o un boceto) en un editor integrado.
- **Investigación en decodificación especulativa**: el paquete incluye el borrador DFlash2 junto al modelo principal, lo que permite validar la aceleración por decodificación especulativa en entornos controlados con esa arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el paquete completo suma aproximadamente 17,8 GB (14,4 GB modelo principal + 1,67 GB visión + 1,76 GB borrador DFlash2). Con el borrador especulativo, se espera un consumo cercano a los 18 GB de memoria en total; sin el borrador, alrededor de 16 GB.
- **GPU recomendadas**: NVIDIA Tesla P100 (16 GB) o Quadro GP100 (16 GB), hardware para el que la cuantización FQ4_256 está optimizada en el fork `el-diablo`. La etiqueta `gp100`/`pascal` confirma esa orientación.
- **Compatibilidad en GPU de consumo**: no consta explícitamente; la `mmproj` (1,67 GB) y el borrador (1,76 GB) caben en GPUs de consumo, pero el modelo principal de 14,4 GB requiere al menos 16 GB de VRAM (por ejemplo, tarjetas de esa capacidad). No se dispone de confirmación de compatibilidad con AMD, Apple Silicon ni con `llama.cpp` estándar.
- **Opciones de despliegue**: `el-diablo` (fork de `llama.cpp` de ElohimElElyon) es el único runtime indicado que carga los pesos FQ4_256; el `llama.cpp` estándar no puede cargar esta cuantización. VLLM, Ollama, TGI no están confirmados en la información disponible.
- **Latencia y throughput estimados**: no disponibles.
- **Aviso importante**: la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan los mecanismos de carga para entornos gestionados con `llama.cpp` estándar.

## Comparativa con modelos similares

No se dispone de datos comparables de modelos alternativos de la misma categoría en la información proporcionada (parámetros, contexto, rendimiento, disponibilidad). El propio autor referencia el modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4` y su asistente `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` como origen; esta variante añade el empaquetado GGUF bit-exacto y la cuantización FQ4_256. No hay más alternativas identificadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 (base) | ~27,85B (INT4) | No disponible | Apache 2.0 (segun esta variante) | Pesos INT4 | Disponible en Hugging Face |
| Muse-Glimmer-1.5-30B-INT4-assistant (DFlash2) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| Esta variante (GGUF FQ4_256) | ~27,85B | No disponible | Apache 2.0 | GGUF | Disponible en Hugging Face |

## Limitaciones y advertencias

- **Compatibilidad de runtime restringida**: los pesos FQ4_256 solo se cargan en el fork `el-diablo`; `llama.cpp` estándar no los soporta. Esto limita el despliegue fuera de ese entorno.
- **Orientación a hardware específico**: la cuantización está optimizada para GPUs Pascal (P100/GP100); no se confirma su rendimiento ni funcionamiento en GPUs más modernas.
- **Idiomas**: no se dispone de la lista de idiomas soportados; no se puede garantizar cobertura multilingüe de producción.
- **Contexto**: la longitud de contexto no está documentada, lo que impide planificar cargas con entradas largas.
- **Riesgo de alucinación**: no consta evaluación de tendencia a alucinaciones en la información disponible; en tareas de imagen-texto conviene validar salidas antes de publicarlas.
- **Sesgos**: no se describe un análisis de sesgos del modelo base ni de esta variante.
- **Licencia**: Apache 2.0 permite uso comercial, pero exige mantener avisos de copyright y la licencia; al ser un reempaquetado de terceros, verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4` antes de distribuirlo.
- **Datos de entrenamiento no disponibles**: no se conoce la composición del dataset, número de tokens ni si hubo ajuste fino con RLHF/DPO, lo que impide evaluar la calidad de alineación.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validación comunitaria publicada.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ElohimElElyon/Muse-Glimmer-1.5-30B-INT4-FQ4_256-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Fork de llama.cpp (`el-diablo`): https://github.com/ElohimElElyon/el-diablo
