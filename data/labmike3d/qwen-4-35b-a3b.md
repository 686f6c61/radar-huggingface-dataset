# LabMike3D/Qwen-4-35B-A3B

## Resumen

Qwen-4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen, con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). La ficha que nos ocupa, LabMike3D/Qwen-4-35B-A3B, es un repositorio derivado que redistribuye y documenta una cuantizacion GGUF del modelo base, concretamente la variante GSQ-RCO-IQ3_S producida por ISTA-DASLab, junto con el proyector multimodal mmproj en BF16 y una tabla n-gram cuantizada a Q8_0.

El modelo resuelve el problema de ejecutar un LLM multimodal de gran tamano en hardware de consumo. Segun la model card, la cuantizacion GSQ-RCO-IQ3_S permite alcanzar 80-85 tokens por segundo en una RTX 3060 de 12 GB con 32 GB de RAM DDR4 usando llama.cpp, frente a los aproximadamente 65 tokens por segundo de la cuantizacion UD-IQ3_S de Unsloth. La ventana de contexto recomendada es de 131.072 tokens (128K).

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo paquete: un modelo MoE de 35B con vision, una cuantizacion de 3 bits optimizada para GPUs de gama media y un flujo de despliegue documentado paso a paso para llama.cpp. El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun el sufijo A3B) |
| Longitud de contexto | 131.072 tokens (128K, valor recomendado en llama.cpp) |
| Tipos de cuantizacion | GGUF IQ3_S (GSQ-RCO-IQ3_S); tabla n-gram en Q8_0; proyector mmproj en BF16; comparativa con UD-IQ3_S |
| Idiomas soportados | Ingles (tag `en`); no se documentan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 ficheros + mmproj BF16 + ngram Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado al modelo de lenguaje mediante un proyector multimodal (el fichero mmproj-Qwen4-35B-A3B-BF16.gguf). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha concreta es la cuantizacion GSQ-RCO (desarrollada por IST Austria Distributed Algorithms and Systems Lab), una variante de cuantizacion de 3 bits que, segun la model card, mejora el rendimiento en aproximadamente un 25-30% frente a UD-IQ3_S en el mismo hardware. El despliegue requiere combinar dos ficheros split (00001-of-00002 y 00002-of-00002), donde el segundo se obtiene renombrando la tabla n-gram Q8_0, y anadir el mmproj BF16 para habilitar la entrada de imagenes. Los parametros de muestreo recomendados son temp 1.0, top-p 0.95, top-k 20 y min-p 0.0.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Comprension de imagenes (vision): el pipeline image-text-to-text y el proyector mmproj habilitan entrada de imagenes junto con texto.
- Generacion de codigo, con enfasis documentado en HTML, CSS y JavaScript.
- Edicion quirurgica de codigo: la model card afirma que el modelo modifica solo los elementos solicitados sin reescribir el codigo circundante.
- Screenshot-to-code: conversion de capturas de pantalla de interfaces web en implementaciones funcionales.
- Prompt engineering para flujos de ComfyUI (generacion de video, imagen y TTS).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Screenshot-to-code para prototipado web: a partir de una captura de una landing page, el modelo genera una version funcional en HTML, JS y CSS. Es adecuado porque combina vision y generacion de codigo en un unico modelo y la model card lo documenta como caso principal.
- Edicion de codigo en produccion: el modelo puede aplicar cambios localizados sobre un codigo existente sin alterar el resto del fichero, lo que reduce el riesgo de regresiones en revisiones de codigo asistidas.
- Asistente de diseno UI/UX en local: con 128K de contexto y vision, permite iterar sobre capturas y especificaciones de diseno en una estacion de trabajo sin conexion a la nube.
- Refinamiento de prompts para ComfyUI: el modelo ayuda a iterar prompts para generacion de video, imagen y TTS, tarea documentada por el autor de la ficha.
- Despliegue en equipos de gama media: con 80-85 tokens por segundo en una RTX 3060 de 12 GB, es viable como asistente diario en una estacion de trabajo con 32 GB de RAM.
- Analisis de imagenes con contexto largo: la ventana de 128K permite procesar documentos extensos acompanados de imagenes en una sola pasada.
- Prototipado rapido de interfaces a partir de mockups: util en equipos pequenos que necesitan pasar de diseno a codigo sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es de velocidad de inferencia en hardware concreto:

| Cuantizacion | Origen | Velocidad (tokens/s) | Notas |
|---|---|---|---|
| GSQ-RCO-IQ3_S | ISTA-DASLab | 80-85 | Vision habilitada, funcionamiento fluido |
| UD-IQ3_S | Unsloth | ~65 | Referencia comparativa |

Medido en una NVIDIA RTX 3060 de 12 GB con 32 GB de RAM DDR4 y los mismos ajustes de llama.cpp.

## Requisitos de hardware

- VRAM estimada: la cuantizacion IQ3_S de un modelo de 35B ocupa aproximadamente 13-15 GB en disco; con el reparto entre GPU y RAM del ejemplo documentado cabe en 12 GB de VRAM con offload a RAM del sistema.
- GPU recomendadas: la model card valida una RTX 3060 de 12 GB con 32 GB de RAM DDR4. No se documentan pruebas en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB segun la documentacion del autor; no se especifican otros modelos de consumo.
- Opciones de despliegue: llama.cpp (motor documentado). No se mencionan vLLM, Ollama ni TGI.
- Rendimiento estimado: 80-85 tokens por segundo con GSQ-RCO-IQ3_S y vision activada en el hardware de referencia; ~65 tokens por segundo con UD-IQ3_S.
- Parametros de contexto recomendados: `-c 131072`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (GSQ-RCO-IQ3_S) | 35B totales / 3B activos | 128K | 80-85 t/s en RTX 3060 12 GB | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (UD-IQ3_S, Unsloth) | 35B totales / 3B activos | 128K | ~65 t/s en RTX 3060 12 GB | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base, sin cuantizar) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- No se han publicado benchmarks de calidad (razonamiento, codigo, matematicas), por lo que las afirmaciones de la model card sobre edicion quirurgica de codigo no estan cuantificadas.
- La cuantizacion a 3 bits (IQ3_S) implica perdida de precision frente a los pesos originales; no se documenta la degradacion medida.
- El repositorio tiene 0 descargas y 2 likes, y un tamano de 0.0 GB declarado, lo que sugiere que los pesos pueden no estar alojados directamente en esta ficha; la model card indica descargar los ficheros desde el repositorio de ISTA-DASLab.
- El despliegue requiere renombrar manualmente la tabla n-gram Q8_0 como segundo fichero split, un paso propenso a errores.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.
- La fecha de creacion del repositorio es 2026-12-07, posterior a la fecha habitual de consulta; conviene verificar la vigencia de los enlaces y del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion provienen de terceros (Qwen Team e ISTA-DASLab) cuyas condiciones deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LabMike3D/Qwen-4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ficheros de la cuantizacion: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main
- Motor de inferencia llama.cpp: https://github.com/ggml-org/llama.cpp
- Video demostrativo: https://www.youtube.com/watch?v=KWWApkWECRw
