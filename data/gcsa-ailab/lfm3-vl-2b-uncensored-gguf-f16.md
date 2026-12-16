# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16

## Resumen

LFM3-VL-2B-Uncensored-GGUF-F16 es una cuantizacion en formato GGUF de precision F16 del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de un modelo de vision-lenguaje (image-text-to-text) de aproximadamente 1.728 millones de parametros, disenado para entornos edge y con soporte para ingles y chino. La variante "Uncensored" implica que se ha modificado el comportamiento de rechazo del modelo base, presumiblemente mediante tecnicas de abliteration (la etiqueta "abliterix" aparece en los metadatos).

El modelo resuelve tareas de comprension de imagen y texto en dispositivos con recursos limitados, empaquetado como GGUF para su uso con llama.cpp y otros backends compatibles. Su relevancia radica en ofrecer una alternativa de vision-lenguaje de bajo coste computacional, con un proyector visual separado (mmproj) que permite procesar imagenes junto con texto. El repositorio ocupa 3.8 GB e incluye tanto el modelo principal como el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B, familia LFM3) |
| Parametros totales | 1.728.801.600 (~1.73B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unica incluida en este repo) |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (LFM3-VL-F16.gguf + mmproj-LFM3-VL-F16.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo pertenece a la familia LFM3-VL de LiquidAI, orientada a dispositivos edge, y se distribuye como modelo multimodal image-text-to-text con un proyector visual independiente (mmproj). El tag "lfm3_vl" y la referencia al modelo base LiquidAI/LFM3-VL-2B confirman que se trata de una variante de vision-lenguaje.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La variante "Uncensored" indica una modificacion del comportamiento de rechazo respecto al modelo base, etiquetada con "abliterix", pero no se especifica la metodologia exacta ni el alcance de los cambios.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text).
- Comprension de imagenes combinada con texto, mediante el proyector visual mmproj.
- Soporte multilingue limitado a ingles y chino.
- Capacidad conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Orientado a despliegue en entornos edge.
- Comportamiento de rechazo debilitado respecto al modelo base (variante "Uncensored").
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en dispositivos edge: el modelo puede generar descripciones textuales de imagenes en entornos con recursos limitados gracias a su tamano de ~1.73B parametros y su empaquetado GGUF.
- Asistencia visual en aplicaciones de accesibilidad: integrado en apps que describen el contenido de una imagen al usuario en ingles o chino.
- Clasificacion y etiquetado de imagenes en pipelines locales: uso con llama.cpp para procesar lotes de imagenes sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones multimodal: al ser un GGUF F16 con proyector incluido, permite experimentar con vision-lenguaje en portatiles o equipos de gama media.
- Analisis de capturas de pantalla o documentos escaneados: extraccion de informacion textual y contextual de imagenes en flujos de trabajo locales.
- Investigacion sobre comportamiento de modelos sin censura: la variante "Uncensored" permite estudiar diferencias de comportamiento respecto al modelo base en tareas de vision-lenguaje.
- Chat multimodal en aplicaciones de escritorio: integracion en interfaces conversacionales que aceptan imagenes como entrada, con soporte para ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 3.5-4 GB para los pesos del modelo mas el proyector visual, segun el tamano del repo (3.8 GB) y los 1.73B parametros.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano, cabe en GPUs consumer con 6-8 GB de VRAM o superiores.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con al menos 6 GB de VRAM en F16 (no confirmado en la documentacion).
- Opciones de despliegue: llama.cpp (requiere una build que soporte LFM3-VL y su proyector F16), oMLX (mencionado en la model card), y backends compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-F16 | ~1.73B | no disponible | en, zh | lfm1.0 | GGUF F16 |
| LiquidAI/LFM3-VL-2B (base) | ~1.73B | no disponible | en, zh | lfm1.0 | no disponible |
| Alternativas de vision-lenguaje de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- La variante "Uncensored" debilita las salvaguardas del modelo base; la propia model card advierte de que los cambios en el comportamiento de rechazo pueden reducir la seguridad y recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion no cuantificado en la documentacion; aplica el riesgo habitual de modelos de vision-lenguaje de ~1.73B parametros.
- Soporte de idiomas limitado a ingles y chino; no se documenta castellano.
- La licencia lfm1.0 ("other") impone condiciones de uso que deben revisarse antes de un uso comercial; la model card exige conservar avisos de licencia, copyright y atribucion al redistribuir.
- Requiere una build de llama.cpp que soporte LFM3-VL y el proyector F16; una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- El proyector visual (mmproj) debe mantenerse junto al modelo para la entrada de imagenes.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub; no hay historial de uso ni descargas que permitan validar su adopcion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio fuente (version anterior): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16/blob/main/docs/zh-CN.md
