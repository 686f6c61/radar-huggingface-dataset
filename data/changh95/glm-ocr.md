# changh95/GLM-OCR

## Resumen

GLM-OCR es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) de documentos, desarrollado originalmente por Z.ai / Zhipu AI. Con 0,9 mil millones de parámetros, combina un codificador visual CogViT de 0,4B con un decodificador de texto GLM-0.5B para extraer texto, tablas en HTML, fórmulas en LaTeX y campos estructurados en JSON a partir de imágenes de documentos.

La ficha que nos ocupa, `changh95/GLM-OCR`, no es el modelo original sino un port de terceros empaquetado para hardware Tenstorrent p150, publicado con la herramienta tt-model-manager 0.1.0. Los pesos son idénticos a los del repositorio oficial de Z.ai y no han sido modificados; lo que cambia es el motor de inferencia, que ejecuta el codificador visual y el prefill como grafos tt-nn trazados y el decodificador mediante un megakernel por token.

Es relevante porque demuestra la portabilidad de modelos OCR compactos a aceleradores alternativos (no GPU) y porque el modelo base ofrece extracción estructurada con esquema JSON, algo útil para automatizar el procesamiento de facturas, formularios y documentos escaneados en entornos de investigación o procesamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador CogViT (0,4B) + decodificador de texto GLM-0.5B |
| Parametros totales | 0,9B (aproximadamente 900 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 6144 tokens de imagen (aproximadamente 4,8 megapíxeles); límite de tokens de texto no disponible |
| Tipos de cuantizacion | pesos del decodificador en bfp8, cabeza de salida en bf16 (en el port para p150) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint del repositorio oficial; el port descarga los pesos de `zai-org/GLM-OCR` (commit 2e85a62840ccac27daa451df36c736c4636b8628) |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Tamano del repo | 0,9 GB |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo sigue un esquema de visión-lenguaje de dos etapas. El codificador visual CogViT tiene 0,4B parámetros y 24 bloques transformer que operan sobre parches de 14 x 14 píxeles, con fusión de parches 2 x 2 en un único token. La salida del codificador entra como tokens de imagen en un decodificador de texto GLM-0.5B de 16 capas con posiciones rotatorias 3D, que genera la respuesta token a token. Las imágenes se redimensionan con la regla oficial hasta un máximo de 6144 tokens de imagen (unos 4,8 megapíxeles).

En este port para p150, el codificador visual y el prefill se ejecutan en el dispositivo como grafos tt-nn trazados, uno por cada bucket de tamaño; el decodificador emite cada token como un lanzamiento de un megakernel (pesos del decodificador en bfp8, cabeza de salida en bf16), con decodificación greedy, muestreo y penalización de repetición en el dispositivo. El redimensionado y la decodificación de imágenes se ejecutan en la CPU host. El paquete incluye el preprocesado oficial, la plantilla de prompt, los tokens de parada, los prompts de tarea de la model card y la limpieza de Markdown del SDK oficial. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card remite al informe técnico original.

## Capacidades

- Reconocimiento de texto en imágenes de documentos (tarea `text`, prompt "Text Recognition:").
- Reconocimiento de tablas con salida en HTML (tarea `table`).
- Reconocimiento de fórmulas con salida en LaTeX (tarea `formula`).
- Extracción de información estructurada: rellena un esquema JSON con los campos encontrados en el documento (tarea `extract` con `schema`).
- Acepta prompts libres además de los prompts de tarea predefinidos, hasta el límite `GLMOCR_MAX_PROMPT_TOKENS`.
- Formatos de imagen de entrada: PNG, JPEG, WebP, BMP, TIFF y GIF (primer fotograma); las páginas PDF deben rasterizarse previamente.
- Servidor HTTP propio en el puerto 20000 con ruta nativa `/ocr` (multipart, JSON o imagen cruda) y ruta compatible con OpenAI `/v1/chat/completions` (imagen como data URL base64).
- Soporte de streaming SSE de deltas de texto y de los parámetros `temperature`, `top_k`, `top_p`, `repetition_penalty`, `seed` y `max_new_tokens`.
- No se documentan capacidades de tool calling, agentes, visión general (más allá de OCR) ni audio.

## Casos de uso

- Digitalización de facturas y recibos: la tarea `extract` con un esquema JSON permite obtener número de factura, fecha de vencimiento e importes directamente como campos estructurados, listos para volcar a un sistema contable.
- Extracción de tablas de informes financieros: la tarea `table` devuelve HTML que puede parsearse a pandas o a una hoja de cálculo, útil para informes anuales o estados de resultados escaneados.
- Conversión de artículos científicos a Markdown: combinando las tareas `text` y `formula` se obtiene el cuerpo del texto y las ecuaciones en LaTeX, lo que facilita la reutilización en gestores de referencias o wikis.
- Procesamiento offline de archivos históricos: al ejecutarse en un único p150 con un servidor local, encaja en flujos de digitalización de archivos que no pueden enviar documentos a servicios en la nube por confidencialidad.
- Automatización de formularios administrativos: con un esquema JSON por tipo de formulario, el modelo rellena los campos a partir de una foto o escaneo, reduciendo la entrada manual en ventanillas o back office.
- Prototipado e investigación en OCR: el límite de 6144 tokens de imagen y la salida en formatos estándar (HTML, LaTeX, JSON) permiten construir pipelines de evaluación reproducibles sobre corpus propios.
- Integración en aplicaciones con cliente OpenAI: la ruta `/v1/chat/completions` permite reutilizar el SDK oficial de OpenAI apuntando a `localhost:20000`, lo que simplifica migrar prototipos existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del port no incluye cifras de MMLU, HumanEval, GSM8K ni métricas OCR como precisión de caracteres o de tablas; únicamente afirma que la salida en p150 es idéntica a la referencia en float32 para el ejemplo incluido.

## Requisitos de hardware

- Hardware específico: una tarjeta Tenstorrent p150 (mesh `P150`); no se ejecuta en GPU convencionales con este paquete.
- Espacio en disco: aproximadamente 2,7 GB libres para el checkpoint (se descarga una vez a la caché de Hugging Face) más la imagen de contenedor.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`) y Docker.
- Despliegue: `tt serve changh95/GLM-OCR` o, sin la CLI, `tt-model serve changh95/GLM-OCR`; el servidor escucha en el puerto 20000 o el siguiente libre.
- Arranque: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Concurrencia: una petición a la vez.
- VRAM, latencia y throughput: no disponibles (el hardware objetivo no es GPU y no se publican métricas de rendimiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de imagen | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| GLM-OCR (este port) | 0,9B | hasta 6144 tokens (aprox. 4,8 MP) | apache-2.0 | Tenstorrent p150 | OCR con salida HTML, LaTeX y JSON |
| zai-org/GLM-OCR (original) | 0,9B | hasta 6144 tokens | apache-2.0 | GPU convencional | Mismo modelo, motor de inferencia distinto |
| Alternativas de OCR de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Es un port de terceros, no afiliado ni respaldado por Z.ai / Zhipu AI; para detalles de entrenamiento hay que consultar la model card original.
- Solo OCR: no es un modelo conversacional ni un asistente general; las tareas fuera de reconocimiento de documentos no están soportadas.
- Una imagen por petición y una petición simultánea por dispositivo; no apto para cargas de alta concurrencia.
- Las páginas PDF deben rasterizarse a imagen antes de enviarlas.
- El modelo está entrenado con los prompts de la model card; los prompts libres pueden degradar la calidad.
- El límite de 6144 tokens de imagen (unos 4,8 MP) puede truncar documentos de muy alta resolución o páginas densas.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación en la extracción estructurada: los campos JSON deben validarse en producción.
- Sesgos conocidos: no disponibles.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del SDK oficial.
- El arranque inicial requiere compilación de kernels (varios minutos), lo que afecta a despliegues con arranques frecuentes.

## Enlaces

- Repositorio del port: https://huggingface.co/changh95/GLM-OCR
- Modelo original: https://huggingface.co/zai-org/GLM-OCR
- Informe técnico: https://arxiv.org/abs/2603.10910
- SDK oficial: https://github.com/zai-org/GLM-OCR
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
