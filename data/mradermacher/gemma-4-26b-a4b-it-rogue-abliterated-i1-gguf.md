# mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF

## Resumen

`mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF` es una coleccion de cuantizaciones GGUF (formato i1, generadas con imatrix) del modelo `italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated`, una variante "abliterated" y sin censura del modelo Gemma 4 de 26B en configuracion MoE con aproximadamente 4B de parametros activos (segun la nomenclatura A4B). El modelo base parte de la familia Gemma 4 de Google, ajustada para instrucciones ("it") y posteriormente modificada por el autor `italianconcerto` para eliminar mecanismos de rechazo.

La relevancia de esta ficha radica en que ofrece un modelo de arquitectura MoE con ventana de contexto amplia y capacidades multimodales (el README indica explicitamente que es un modelo de vision), empaquetado en cuantizaciones que van desde 8,4 GB (IQ1_S) hasta mas de 18 GB (Q5_K_S), lo que permite desplegarlo en GPUs de consumo con diferentes compromisos de calidad. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que introduce una ambiguedad que conviene revisar antes de uso comercial.

El repositorio acumula 5.439 descargas y fue creado el 15 de diciembre de 2026. El tamano total del repo es de 301 GB, reflejando la gran cantidad de variantes de cuantizacion disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun nomenclatura A4B y tag `moe`; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B) segun metadatos del Hub |
| Parametros activos | ~4B (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S (y variantes adicionales listadas en el README) |
| Idiomas soportados | Ingles (`language: en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google, ver advertencias) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es `italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated`, derivado de la familia Gemma 4 de Google en su variante instruct ("it") de 26B parametros con arquitectura MoE y aproximadamente 4B de parametros activos. La nomenclatura "A4B" indica expertos activos de ~4B, lo que reduce el coste computacional por token frente a un modelo denso de 26B. El tag `moe` en la model card confirma esta arquitectura.

Sobre el modelo base se aplico un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a la variante "Rogue-Abliterated", orientada a reducir los mecanismos de negativa del modelo. El README tambien indica que se trata de un modelo de vision, lo que sugiere que el modelo base conserva capacidades multimodales (proyector mmproj, disponible en el repositorio estatico de cuantizaciones). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

Las cuantizaciones de este repositorio se generaron con el metodo i1 de mradermacher, que emplea un fichero imatrix (0,2 GB) para ponderar la cuantizacion por importancia de los tensores. El README indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento y generacion de codigo: capacidades inferidas de la familia Gemma 4, no verificadas en la model card.
- Capacidades multimodales (vision): el README indica explicitamente "This is a vision model"; los ficheros mmproj se encuentran en el repositorio estatico `mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF`.
- Modo "uncensored"/"abliterated": el modelo ha sido modificado para reducir rechazos ante solicitudes que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- **Generacion de texto sin filtros editoriales en entornos de investigacion**: el modelo puede emplearse en estudios sobre seguridad de LLM y eficacia de tecnicas de abliteration, comparando respuestas del modelo original frente a la variante modificada. Es adecuado porque la modificacion es precisamente el objeto de estudio.
- **Asistente conversacional local en ingles**: con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_S (18,1 GB) puede desplegarse en una GPU de 24 GB (RTX 4090) para conversaciones multi-turno en ingles, aprovechando la arquitectura MoE para obtener mayor velocidad de generacion que un modelo denso de 26B.
- **Procesamiento de documentos con vision**: al ser un modelo multimodal, puede usarse para extraer informacion de imagenes y documentos escaneados en ingles, cargando el fichero mmproj junto con la cuantizacion GGUF en llama.cpp.
- **Prototipado de pipelines de generacion en CPU/GPU mixta**: las cuantizaciones de baja precision (IQ2_XXS de 9,4 GB, IQ3_S de 12,3 GB) permiten ejecutar el modelo en equipos con 12-16 GB de VRAM o en configuraciones parcialmente offloaded a CPU, utiles para desarrollo y pruebas.
- **Generacion de contenido creativo sin restricciones tematicas**: para casos donde el modelo original rechaza temas legitimos (ficcion, roleplay, analisis de contenido sensible), la variante abliterated ofrece menos negativas, siempre que el uso cumpla con la legislacion aplicable.
- **Evaluacion comparativa de cuantizaciones**: el repositorio incluye mas de 20 variantes de cuantizacion, lo que permite estudiar el impacto de la precision en la calidad de salida para un modelo MoE de 26B, util en trabajos de investigacion sobre cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (segun tamano del fichero GGUF, con overhead adicional de contexto y KV cache):
  - i1-IQ1_S (8,4 GB): ~10-12 GB de VRAM con contexto moderado.
  - i1-IQ2_XXS (9,4 GB) a i1-IQ2_M (10,5 GB): ~11-13 GB.
  - i1-IQ3_S (12,3 GB) a i1-Q3_K_L (13,9 GB): ~14-16 GB.
  - i1-Q4_K_M (16,9 GB): ~18-20 GB, recomendado por el autor.
  - i1-Q5_K_S (18,1 GB): ~20-22 GB.
- **GPU recomendadas**: RTX 4090 (24 GB) para Q4_K_M/Q5_K_S; RTX 3090 (24 GB) equivalente; GPUs de 16 GB (RTX 4080, A4000) para Q3/IQ3; GPUs de 12 GB para IQ2 con contexto reducido o descarga parcial a CPU.
- **Cabe en consumer GPU**: si, en RTX 4090/3090 para cuantizaciones Q4-Q5, y en GPUs de 12-16 GB para cuantizaciones IQ2/IQ3.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los ficheros mmproj permiten inferencia multimodal en llama.cpp. vLLM y TGI no consumen GGUF directamente (requeririan el modelo base en safetensors).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. La arquitectura MoE con ~4B activos sugiere generacion mas rapida que un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF | ~25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 (enlace a licencia Gemma 4) | GGUF (i1) | Variante abliterated, multimodal, solo ingles declarado |
| italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated | ~25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar; pesos completos |
| mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF | ~25,2B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | GGUF (estaticas) | Cuantizaciones estaticas; incluye ficheros mmproj |
| Gemma 4 26B A4B-it original (Google) | ~26B totales / ~4B activos (MoE) | no disponible | Licencia Gemma 4 | safetensors | Modelo original con filtros de seguridad intactos |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento cuantitativas con alternativas.

## Limitaciones y advertencias

- **Ambiguedad de licencia**: la model card declara `license: apache-2.0` pero el `license_link` apunta a la licencia de Gemma 4 de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`), que impone restricciones adicionales (uso comercial permitido con condiciones, politica de uso prohibido). Conviene verificar la licencia aplicable antes de uso comercial.
- **Modelo abliterated**: la eliminacion de mecanismos de rechazo reduce las salvaguardas del modelo original. Puede generar contenido inapropiado, danino o ilegal en funcion del prompt; el despliegue en produccion requiere filtros externos.
- **Solo ingles declarado**: no se garantiza calidad en castellano ni en otros idiomas, aunque el modelo pueda generar texto en ellos.
- **Riesgo de alucinacion**: inherente a los LLM; no hay datos especificos sobre tasas de alucinacion de esta variante ni del impacto de la abliteration en la fidelidad factual.
- **Cuantizaciones de muy baja precision**: las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S degradan notablemente la calidad (el propio autor las etiqueta como "for the desperate" o "very low quality"); no son recomendables para produccion.
- **Contexto no documentado**: se desconoce la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- **Modelo de vision con ficheros separados**: los mmproj no estan en este repositorio sino en el repositorio estatico; hay que descargarlos por separado para usar la capacidad multimodal.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa del impacto de la abliteration ni de las cuantizaciones i1 en el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
