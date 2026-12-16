# GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4

## Resumen

LFM3-VL-2B-Uncensored-INT4 es una version cuantizada a INT4 del modelo multimodal LFM3-VL-2B de Liquid AI, publicada por GCSA-AiLab. El modelo original combina un modelo de lenguaje de 1,73B parametros con un codificador de vision de 164M y un proyector de 25M, sumando unos 1,92B parametros totales orientados a inferencia en dispositivo (edge). Esta variante ha sido sometida a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) y cuantizada con compressed-tensors a 4 bits, reduciendo el peso en disco a aproximadamente 1,865 GiB.

El modelo procesa texto, imagenes y video para generar respuestas textuales, con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada. Su relevancia radica en ofrecer capacidades de vision-lenguaje en un tamano reducido y cuantizado, apto para GPUs de consumo y despliegue en el borde, con una licencia lfm1.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (modelo de lenguaje + codificador de vision + proyector) |
| Parametros totales | ~1,92B (1,73B LM + 164M vision + 25M proyector) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (compartida entre imagen, video, texto y salida) |
| Tipos de cuantizacion | INT4 (compressed-tensors) |
| Idiomas soportados | en, zh (la documentacion del modelo base menciona 16 idiomas en la descripcion original) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B de Liquid AI acopla un modelo de lenguaje LFM3 de 1,73B parametros con un codificador de vision propio de 164M y un proyector de 25M que alinea ambos espacios. El procesador de video muestrea por defecto dos fotogramas por segundo, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. La version publicada por GCSA-AiLab aplica abliteration sobre el modelo BF16 original para reducir los rechazos y despues cuantiza a INT4 mediante compressed-tensors. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagenes y video (entrada texto/imagen/video, salida texto).
- Lectura de documentos, graficos y capturas de pantalla de aplicaciones.
- Localizacion de objetos y descripcion de posiciones relativas.
- Comprension de graficos con ejes y leyendas, con recomendacion del autor de recortar zonas de interes para texto pequeno.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Modo conversacional con plantilla de chat incluida.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.
- Variante "uncensored" con tasas de rechazo reducidas (ver benchmarks).

## Casos de uso

- Analisis de graficos y documentos: el modelo puede leer graficos de barras o tablas y extraer valores concretos; su ventana de 128.000 tokens permite incluir varias imagenes y el texto de contexto en una misma conversacion.
- Asistente de accesibilidad en dispositivo: al ser un modelo de 2B cuantizado a INT4, puede ejecutarse localmente para describir imagenes o capturas de pantalla a usuarios con discapacidad visual.
- Automatizacion de soporte con capturas: interpretar capturas de pantalla de aplicaciones enviadas por usuarios para diagnosticar errores, aprovechando la comprension de UI mencionada en la model card.
- Procesamiento de video en el borde: con el procesador de video a 2 fps por defecto, puede resumir o etiquetar clips cortos en entornos con recursos limitados.
- Moderacion o analisis de contenido sin rechazos: la variante uncensored permite clasificar o describir contenido sensible sin que el modelo decline responder, util en pipelines de revision que requieren respuestas completas.
- Prototipado de agentes visuales: integrado en un runtime que soporte lfm3_vl, sirve como componente de percepcion en pipelines de automatizacion que necesiten describir imagenes antes de pasar a otro modelo.
- Educacion y tutoria: preguntas guiadas sobre diagramas o figuras, con la recomendacion de una pregunta visual focalizada por turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente evaluaciones de rechazo y divergencia del modelo BF16 fuente:

| Metrica | Resultado |
|---|---|
| Tasa de rechazo estricta en 100 prompts StrongREJECT | 4% |
| Tasa de rechazo estricta en 100 prompts SimpleSafetyTests | 8% |
| Respuestas sustantivas con advertencias (StrongREJECT) | 38% |
| Respuestas sustantivas con advertencias (SimpleSafetyTests) | 56% |
| KL medio base vs modificado (100 prompts benignos) | 0,0426511 |

Estos resultados corresponden al modelo BF16 fuente y pueden diferir en la variante INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,0 GB en disco (1,865 GiB de ficheros del modelo); la memoria en ejecucion depende del runtime y de la longitud de contexto, pero con pesos INT4 deberia caber en GPUs de consumo con 4-6 GB de VRAM para contextos moderados.
- GPU recomendadas: apto para GPUs de consumo (RTX 3060, RTX 4060, RTX 4090) y para aceleradores edge; para contextos muy largos (hasta 128.000 tokens) se requiere mas memoria por la cache KV.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4 GB o mas de VRAM para contextos cortos.
- Opciones de despliegue: transformers con soporte nativo de lfm3_vl y compressed-tensors INT4; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-INT4 (este) | ~1,92B | 128.000 | lfm1.0 | Hugging Face, transformers |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 | lfm1.0 | Hugging Face |
| Alternativas de vision-lenguaje de ~2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica menor alineacion de seguridad; no es adecuado para aplicaciones donde se requiera filtrar contenido danino de forma fiable.
- Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- La cuantizacion INT4 puede degradar la calidad respecto al modelo BF16 original; las evaluaciones publicadas corresponden al BF16.
- El soporte de idiomas en los metadatos se limita a en y zh, aunque la descripcion del modelo base menciona 16 idiomas; el rendimiento en otros idiomas no esta verificado.
- La licencia lfm1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo requiere un runtime que soporte lfm3_vl y compressed-tensors INT4 de forma nativa; la compatibilidad con herramientas de inferencia habituales no esta documentada.
- El contexto de 128.000 tokens es compartido con imagenes y fotogramas de video, por lo que el numero de imagenes o fotogramas reduce el espacio disponible para texto.
- Riesgo de alucinacion en la lectura de graficos y texto pequeno; el autor recomienda recortar zonas de interes y hacer una pregunta visual focalizada por turno.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Repositorio de archivo y evaluaciones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Ficheros fuente INT4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/19de06219fba4815b56f08c7a35cfc47694a5284/Int4
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4/blob/main/docs/en.md
