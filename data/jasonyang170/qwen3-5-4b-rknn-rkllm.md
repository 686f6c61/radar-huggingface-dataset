# JasonYANG170/Qwen3.5-4B-RKNN-RKLLM

## Resumen

Qwen3.5-4B-RKNN-RKLLM es una conversión del modelo multimodal Qwen/Qwen3.5-4B de Alibaba Qwen para su ejecución en las NPU integradas RKNPU de los SoC Rockchip RK3576 y RK3588 (Linux ARM64). El paquete, publicado por el usuario JasonYANG170, incluye tres piezas separadas: un codificador visual convertido a formato RKNN, el modelo de lenguaje convertido a formato RKLLM y un programa de inferencia en Python (`run_rk.py`) que orquesta ambos.

El problema que resuelve es la brecha entre los pesos originales en safetensors y el formato que consumen las NPU de Rockchip: sin esta conversión, un modelo de 4B parámetros multimodal no puede ejecutarse en placas embebidas de gama media-alta como las Raspberry Pi alternativas basadas en RK3588. La conversión emplea cuantización de peso a 4 bits (W4A16_G128 en RK3576 y W4A8 en RK3588), con un total de entre 4,13 GB y 4,26 GB de ficheros por chip, lo que permite desplegar el modelo en memoria de placa sin GPU.

Es relevante ahora porque el ecosistema RKLLM ha madurado hasta la versión 2.0.0 y RKNN-Toolkit2 2.5.0, permitiendo conversiones de modelos multimodales recientes a NPU. No obstante, el autor advierte explícitamente de que los ficheros se han generado pero no se han probado con inferencia de extremo a extremo en placa física, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B, transformer multimodal imagen-texto; detalles no especificados en la model card) |
| Parametros totales | No disponible (el nombre del modelo base indica 4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (maximo configurado en la inferencia; contexto del modelo base no disponible) |
| Tipos de cuantizacion | W4A16_G128 (RK3576, 2 nucleos NPU) y W4A8 (RK3588, 3 nucleos NPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN (codificador visual) y RKLLM (modelo de lenguaje); libreria rkllm; tamano total del repo 8,4 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Qwen/Qwen3.5-4B ni sus datos de entrenamiento. Lo que sí describe es el pipeline de conversión para Rockchip: el codificador visual se exporta a formato RKNN y el modelo de lenguaje a RKLLM, con cuantización W4A16_G128 (pesos de 4 bits con activaciones de 16 bits y grupo de cuantización de 128) en RK3576 y W4A8 (pesos de 4 bits y activaciones de 8 bits) en RK3588. El número de núcleos NPU asignados es 2 en RK3576 y 3 en RK3588.

El procedimiento de inferencia documentado hace preprocesamiento de una sola imagen, redimensionada manteniendo proporción y rellenada (padding) hasta 448 × 448 píxeles. La generación por defecto está limitada a 256 tokens y el contexto máximo a 2048. Las herramientas de conversión empleadas son RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0, y el paquete incluye las bibliotecas puente para Linux ARM64 con su código fuente, además de las dependencias `libstdc++6` y `libgomp1` en la placa.

## Capacidades

- Generación de texto y conversación de múltiples turnos en texto (se puede omitir la imagen para hacer diálogo solo de texto).
- Comprensión de imagen junto con texto (pipeline image-text-to-text): descripción de imágenes y respuesta a preguntas sobre el contenido visual.
- Multimodalidad basada en un codificador visual RKNN separado y el modelo de lenguaje RKLLM.
- Ejecución en NPU de Rockchip RK3576 y RK3588 con Linux ARM64.
- No se documentan capacidades de razonamiento explícito, tool calling, agentes, matemáticas ni visión adicional (por ejemplo, vídeo o audio) en la información disponible.
- Idiomas soportados no documentados; el ejemplo de prompt de la model card está en chino.

## Casos de uso

- Asistente visual en placa embebida: el modelo procesa una imagen de cámara y un prompt de texto para describir escenas en placas RK3588/RK3576 con NPU, sin GPU externa ni conexión a la nube, lo que es adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Preguntas y respuestas sobre documentos visuales en campo: captura de una etiqueta, panel o cartel y pregunta sobre su contenido en un dispositivo portátil alimentado por RK3588, usando el modo image-text-to-text.
- Chat de texto sin conexión en placa: el mismo binario permite omitir la imagen y hacer conversaciones de texto con hasta 2048 tokens de contexto, útil para asistentes locales en terminales de bajo consumo.
- Automatización de inspección industrial ligera: con una imagen fija de la cámara, generar descripciones y etiquetas en español/chino sobre piezas o defectos como paso preliminar de un pipeline de control.
- Prototipado de asistentes de accesibilidad: descripción de escenas para usuarios con discapacidad visual en un dispositivo ARM64 con NPU, con latencia y memoria controladas por la cuantización W4A8 o W4A16_G128.
- Educación e investigación sobre despliegue de modelos multimodales en NPU: el repositorio sirve como referencia de flujo de conversión RKNN + RKLLM (codificador visual + LLM) con el ejemplo `run_rk.py` para experimentar con prompts y preprocesamiento 448 × 448.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria NPU/placa: los ficheros de modelo suman 4,13 GB (RK3588, W4A8) y 4,26 GB (RK3576, W4A16_G128). El autor indica que el tamaño de los ficheros no equivale al uso real de memoria, ya que hay que añadir sistema operativo, caché KV y bibliotecas de ejecución.
- Chip objetivo: Rockchip RK3588 (3 núcleos NPU) o RK3576 (2 núcleos NPU). No mezclar ficheros de conversión entre placas.
- SO y dependencias: Linux ARM64, `libstdc++6`, `libgomp1`, y `Pillow>=9.1` y `numpy` en el entorno Python. El paquete incluye la biblioteca puente ARM64.
- GPU: no aplica; la inferencia se ejecuta en RKNPU. No se puede usar en GPU consumer tipo RTX 4090 ni en A100/H100.
- Opciones de despliegue: script `run_rk.py` con `--platform rk3588` o `--platform rk3576`, `--prompt` para instrucción personalizada y argumento opcional de imagen. Lanzamiento mediante `python3 -m pip install 'Pillow>=9.1' numpy` y `python3 run_rk.py --platform rk3588 input.png --prompt "..."`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Advertencia del autor: la conversión está generada pero no se ha probado con inferencia de extremo a extremo en placa física.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RKNN-RKLLM (esta ficha) | 4B (base) | 2048 en inferencia | RKNN + RKLLM (W4A16_G128 / W4A8) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B | 4B | No disponible | safetensors (modelo base) | Apache-2.0 | Hugging Face (base de esta conversión) |
| Conversiones RKLLM de LangChain/Llama en repositorios Rockchip | No disponible | No disponible | RKLLM | Según modelo | airockchip/rknn-llm (github, commit fb810a5) |

La única comparación directa disponible es con el modelo base Qwen/Qwen3.5-4B: el modelo base conserva los pesos completos en safetensors y puede ejecutarse en GPU; esta conversión sacrifica precisión mediante cuantización W4 para ejecutarse en NPU integrada de Rockchip. No hay datos publicados de rendimiento comparativo entre ambas versiones.

## Limitaciones y advertencias

- Estado experimental: la model card confirma que los ficheros convertidos no se han validado con inferencia de extremo a extremo en placa física; no se debe asumir que funcionan en producción.
- Contexto limitado: la inferencia configurada usa 2048 tokens como máximo y 256 tokens de generación por defecto; el contexto original del modelo base no está documentado.
- Restricción de plataforma: solo RK3576 y RK3588 con Linux ARM64; los ficheros de conversión de un chip no son intercambiables entre placas.
- Preprocesamiento restrictivo: la imagen se rellena a 448 × 448, lo que puede degradar la resolución efectiva de imágenes grandes o de relación de aspecto extrema.
- Idiomas no documentados: no hay lista explícita de idiomas soportados; los ejemplos de la model card están en chino.
- Riesgo de alucinación: no hay evaluación publicada de precisión o alucinación en tareas visuales; los resultados deben verificarse manualmente.
- Licencia Apache-2.0 permite uso comercial, pero las bibliotecas de Rockchip incluidas mantienen sus propios avisos de copyright y terceros (`LICENSE.rockchip`), que deben respetarse al redistribuir.
- Uso de memoria: el tamaño de ficheros (≈4,2 GB) no es la memoria total requerida; el sistema operativo, la caché KV y las bibliotecas necesitan espacio adicional, por lo que deben comprobarse las especificaciones de RAM de la placa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKNN-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Rockchip rknn-llm (commit fb810a5): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
