# APLUX-Pandora/Qwen3-VL-4B

## Resumen

APLUX-Pandora/Qwen3-VL-4B es una adaptación del modelo Qwen3-VL-4B-Instruct de Alibaba Qwen, redistribuida por APLUX-Pandora en un formato propietario denominado AIDEM y empaquetada con un SDK específico (Pandora Model SDK) para su ejecución en NPU de Qualcomm. El modelo resuelve la inferencia multimodal (texto, imágenes, vídeo offline y flujos de vídeo decodificados por hardware) sobre SoCs como QCS8550, QCS9075, QCS8625 y QCS8275, con un backend adicional PNPU para Hexagon v73+.

La relevancia de esta publicación es que traslada un modelo visión-lenguaje de 4.000 millones de parámetros a un entorno de cómputo en el borde (edge), utilizando un decodificador con ventana de contexto Multi-CL de 8.192 tokens y un codificador visual con 5 cubetas de relación de aspecto e inyección visual DeepStack de 3 capas. El repositorio ocupa 54,9 GB e incluye artefactos específicos por dispositivo, cuantizaciones variadas del modelo de lenguaje y el proyector multimodal.

No obstante, conviene señalar que la ficha pública no documenta datos de entrenamiento adicionales, benchmarks, idiomas soportados ni un número de parámetros validado más allá del valor nominal de 4B derivado del nombre y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-4B-Instruct): decodificador de lenguaje + codificador visual ViT con proyector mmproj y DeepStack de 3 capas |
| Parametros totales | 4B (nominal; no desglosado en la ficha) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (ventana Multi-CL) |
| Tipos de cuantizacion | LM: Q4_0 (por defecto), Q4_K_M; ViT: Q8_0 (por defecto), mmproj-F16, mmproj-F32; formato QNN/QNN248 en targets por SoC |
| Idiomas soportados | no disponible |
| Licencia | other (`aplux-pandora-model-adaptations`); ficheros originales bajo Apache-2.0 |
| Formato de pesos | AIDEM (SDK Pandora) y paquetes cifrados `.pnpu` (PNPU backend); no se mencionan safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-VL-4B-Instruct, un transformer multimodal compuesto por un codificador visual con 5 cubetas de relación de aspecto, una etapa de inyección denominada DeepStack visual de 3 capas y un decodificador de lenguaje de aproximadamente 4.000 millones de parámetros con ventana de contexto Multi-CL de 8.192 tokens. APLUX-Pandora no documenta modificaciones arquitectónicas propias ni reentrenamiento: la ficha indica explícitamente que el modelo está basado en Qwen3-VL-4B-Instruct y que el foco está en la conversión a formatos ejecutables (AIDEM y `.pnpu`) para NPU de Qualcomm.

En cuanto a entrenamiento, no hay información pública sobre el número de tokens, la composición del dataset, ni sobre etapas de RLHF o DPO cuando menos para esta distribución. Se conservan, presumiblemente, los procesos del modelo base, pero la ficha no lo acredita con cifras. Tampoco se documenta ningún método de decodificación especulativa ni optimizaciones de atención más allá de la ventana Multi-CL. La particularidad técnica destacable es la doble vía de despliegue: por un lado, targets QNN248 (`targets/qcs8550_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`, `qcs9075_qnn248`) integrados con Aidlux LMS sin instalación separada de QNN; por otro, paquetes universales `.pnpu` cifrados para Hexagon v73+, con combinaciones probadas LM Q4_0 + ViT Q8_0 (opción por defecto), Q4_K_M, mmproj-F16 y mmproj-F32.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (`image-text-to-text`), incluyendo descripción y razonamiento visual.
- Procesamiento de vídeo offline y de flujos de vídeo decodificados por hardware ("live hardware-decoded video streams") sobre NPU Qualcomm.
- Codificación visual con 5 cubetas de relación de aspecto, lo que permite manejar entradas gráficas con proporciones heterogéneas.
- Inyección visual DeepStack en 3 capas, lo que favorece la integración de la información visual en niveles intermedios del decodificador.
- Ventana de contexto Multi-CL de 8.192 tokens, suficiente para conversaciones cortas y flujos de vídeo con marcos individuales.
- API Python (`pandora_qwen3_vl.LanguageModel`) con `generate`, incluyendo parámetros de muestreo (`do_sample`, `temperature`, `top_p`, `top_k`, `repetition_penalty`, `presence_penalty`) y `max_new_tokens`.
- Demostración web incluida en el repositorio de GitHub del proyecto.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la ficha.
- Capacidades multilingües: no disponible en la ficha.

## Casos de uso

- Inspección visual en dispositivos de borde (edge): ejecutar el modelo en un SoC QCS8550 o similar para describir cámaras de seguridad, cajeros, CNC o drones sin enviar datos a la nube, aprovechando los paquetes `.pnpu` y el backend QNN248.
- Asistentes embebidos con cámara: robots colaborativos o dispositivos de kiosco que combinan una consulta textual con una imagen en directo para guiar al operario, gracias a la ventana de 8.192 tokens y a la gestión de múltiples proporciones de imagen.
- Análisis de vídeo offline en placas industriales: procesar clips grabados por la NPU para etiquetar escenas, detectar eventos anómalos o resumir contenido, con el decodificador de vídeo por hardware evitando cargas de CPU.
- Validación de calidad visual en líneas de producción: comprobar piezas, inspeccionar etiquetas o verificar defectos con consultas en lenguaje natural y cuantización Q4_0/Q4_K_M para minimizar memoria.
- Subtitulado y descripción accesible: generar descripciones concisas de fotogramas concretos (como en el ejemplo de la model card) para formación interna, documentación o accesibilidad, con `max_new_tokens` bajo (64) para respuestas breves.
- Prototipado de aplicaciones multimodales con SDK propio: integrar `pandora_qwen3_vl` en una aplicación Python para explorar casos antes de portar a C/C++ sobre Aidlux LMS, aprovechando la demo web como referencia.
- Evaluación de viabilidad en entornos con NPU Qualcomm: usar el modelo como pruebas de concepto en dispositivos compatibles (QCS8550, QCS8625, QCS8275, QCS9075, Hexagon v73+) para estimar memoria, latencia y precisión de cuantización antes de invertir en despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no disponible en la ficha. Para un modelo multimodal. de 4.000 millones de parámetros. en cuantización Q4_0, la huella habitual del decodificador ronda los 2-3 GB más el codificador visual y el proyector; sin embargo, APLUX-Pandora no publica cifras oficiales.
- GPU recomendadas: la ficha no documenta rutas CUDA ni GPU de NVIDIA, AMD o Apple. El modelo se distribuye para NPU de Qualcomm.
- Hardware compatible confirmado: SoCs QCS8550, QCS8625, QCS8275 y QCS9075; backend PNPU para Hexagon v73+.
- Requisito de software: Aidlux LMS instalado y activo (`sudo lms check` devuelve `true`); no requiere instalación separada de QNN.
- Cabe en GPU de consumo: no disponible (orientado a NPU/edge, no a GPU de consumo).
- Opciones de despliegue: el SDK de Pandora (`pandora_qwen3_vl`), la demo web del repositorio GitHub y el formato AIDEM. Los formatos estándar vLLM, llama.cpp, Ollama o TGI no están documentados en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue edge NPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-VL-4B | ~4B | 8.192 | Sí (QNN248 / `.pnpu` para SoC Qualcomm) | other (adaptaciones Pandora); Apache-2.0 en ficheros originales | Hugging Face + repo demo GitHub |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | Multi-CL (equivalente) | No documentado para NPU Qualcomm | Apache-2.0 | Hugging Face |
| Otros VLMs de ~4B (p. ej. alternativas de la misma categoría) | — | — | No disponible en la información proporcionada | — | — |

La información proporcionada no detalla otros modelos comparables, por lo que la tabla se limita al modelo base.

## Limitaciones y advertencias

- La información pública sobre entrenamiento, datos y benchmarks es inexistente; no se puede verificar su calidad frente al modelo base.
- La licencia se etiqueta como "other" (`aplux-pandora-model-adaptations`), con ficheros originales bajo Apache-2.0 pero con una licencia adicional Pandora (ver `LICENSES/Pandora-Model-SDK.en.txt`). Es imprescindible revisarla antes de uso comercial: puede imponer condiciones sobre redistribución, uso en borde o modificación.
- Los archivos `.pnpu` están cifrados y el modelo requiere el SDK de Pandora para ejecutarse, lo que implica dependencia de un vendor y no permite un despliegue estándar con vLLM, llama.cpp u Ollama.
- El tamaño del repositorio es de 54,9 GB y ofrece múltiples targets por SoC y variantes de cuantización; no es necesario descargar todo, pero sí un subconjunto específico (`targets/<soc>_qnn248/*` o `targets/pnpu/*`).
- La ficha no documenta idiomas soportados; aunque el modelo base Es multilingüe, no hay confirmación para esta distribución.
- El uso en vídeo "live hardware-decoded" depende del SoC y del driver; la compatibilidad está limitada a los dispositivos listados.
- Riesgo de alucinación y sesgos no medidos: no se publican evaluaciones de seguridad, sesgo ni tasas de alucinación.
- No se especifica método de cuantización óptimo por caso de uso; Q4_0 es el valor por defecto y Q4_K_M la alternativa, pero no hay mediciones de impacto en precisión.
- El repo se actualizó por última vez el 21-12-2026 y cuenta con 0 descargas y 0 likes: se trata de una publicación muy reciente, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de la demo y SDK: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo
- Documentación de la API Python: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-vl-4b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-VL-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
