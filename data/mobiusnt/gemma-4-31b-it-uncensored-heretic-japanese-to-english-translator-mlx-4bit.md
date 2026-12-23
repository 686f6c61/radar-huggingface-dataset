# mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-4bit

## Resumen

`mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-4bit` es una conversión cuantizada a 4 bits en formato MLX del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator`, que a su vez es un ajuste fino de `google/gemma-4-31B-it` orientado a la traducción japonés-inglés y sin censura ("uncensored/heretic"). Lo publica el usuario `mobiusNT` con licencia Apache 2.0 y pipeline `image-text-to-text`, lo que indica que conserva el codificador visual del modelo original.

La relevancia práctica es acotada: se trata de una cuantización de conveniencia para ejecutar el modelo en Apple Silicon mediante MLX, no de un modelo nuevo. El repositorio ocupa 20,4 GB y la model card únicamente documenta el proceso de conversión (MLX 4-bit con group size 32 y codificador visual en BF16) y un comando de ejemplo con `mlx-vlm`. No hay información sobre datos de entrenamiento, benchmarks ni evaluación de la calidad de traducción.

Conviene tomarlo como un artefacto experimental (0 descargas, 1 like en el momento de la consulta) y verificar el comportamiento antes de usarlo en producción, especialmente por la etiqueta "uncensored", que implica que los mecanismos de seguridad del modelo base han sido probablemente atenuados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de gemma-4-31B-it; detalles internos no disponibles |
| Parametros totales | 31B segun el nombre del modelo (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con group size 32 (encoder de vision en BF16) |
| Idiomas soportados | no disponible (orientado a japones-ingles segun el nombre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-31B-it`, un transformer multimodal de 31B parámetros con codificador de visión, aunque la información proporcionada no detalla la configuración de capas, atención ni mecanismos internos. El pipeline declarado (`image-text-to-text`) confirma que el modelo acepta tanto texto como imágenes como entrada.

El ajuste fino original lo realizó el usuario `llmfan46` sobre `google/gemma-4-31B-it`, aparentemente para traducción japonés-inglés y con un proceso de "uncensoring" (eliminación o atenuación de rechazos). No se dispone de datos sobre el dataset de ajuste, número de tokens, uso de RLHF/DPO ni metodología de desbloqueo. La conversión de `mobiusNT` es puramente de cuantización: aplica MLX 4-bit con group size 32 mediante `mlx-vlm`, manteniendo el codificador visual en BF16 para preservar calidad en la parte multimodal.

## Capacidades

- Generación de texto conversacional en formato chat (`conversational`).
- Traducción japonés-inglés, presumiblemente el objetivo principal del ajuste fino.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), posiblemente para traducción de texto presente en imágenes.
- Ejecución local en Apple Silicon mediante la librería MLX.
- No hay evidencia de soporte de tool calling, function calling ni modo agente en la información disponible.
- No hay evidencia de modo "thinking" ni capacidades de audio.
- Multilingüismo más allá de japonés e inglés: no disponible.

## Casos de uso

- Traducción local de documentos japonés-inglés en Mac con Apple Silicon: el formato MLX 4-bit permite ejecutar un modelo de 31B en memoria unificada de equipos con 32 GB o más, sin depender de GPU NVIDIA ni de servicios en la nube.
- Traducción de texto en imágenes (OCR + traducción): el pipeline `image-text-to-text` y el codificador visual en BF16 permiten pasar capturas, carteles o páginas escaneadas y obtener la traducción al inglés en una sola llamada.
- Prototipado de pipelines de traducción con `mlx-vlm`: el comando de ejemplo de la model card (`python -m mlx_vlm.generate --temperature 0.3`) sirve como punto de partida para integrar el modelo en scripts de procesamiento por lotes.
- Evaluación de modelos "uncensored" en investigación: útil para estudiar el efecto de la atenuación de rechazos en tareas de traducción de contenido sensible (literatura, prensa, foros), donde los filtros del modelo base suelen degradar la fidelidad.
- Traducción de contenido de videojuegos o manga en local: el modelo puede procesar diálogos y texto en viñetas manteniendo los datos en el dispositivo, lo que evita enviar material con derechos de autor a APIs externas.
- Base para ajustes finos posteriores: al estar en formato MLX y con licencia Apache 2.0, puede servir como punto de partida para LoRA o cuantizaciones alternativas en el ecosistema Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 20,4 GB en disco; en ejecución se necesita aproximadamente esa cantidad más overhead de contexto y del codificador visual en BF16, por lo que se recomienda un mínimo de 24-32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 Pro, Max o Ultra) con al menos 32 GB de memoria unificada. No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no en GPUs consumer NVIDIA sin reconvertir los pesos.
- Opciones de despliegue: `mlx-vlm` (documentado en la model card); no hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | 31B (no verificado) | no disponible | MLX safetensors | Apache 2.0 | Cuantización 4-bit gs32 de un fine-tune japonés-inglés uncensored |
| llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator | 31B (no verificado) | no disponible | safetensors (BF16 presumiblemente) | Apache 2.0 | Modelo base del que deriva esta cuantización; mayor precisión, mayor huella de memoria |
| google/gemma-4-31B-it | 31B (no verificado) | no disponible | safetensors | Gemma license (no Apache) | Modelo original de Google, con filtros de seguridad activos y licencia distinta |
| Otros traductores JP-EN cuantizados en MLX | no disponible | no disponible | MLX | variable | No hay datos suficientes para una comparación numérica |

## Limitaciones y advertencias

- Etiqueta "uncensored/heretic": el ajuste fino ha atenuado presumiblemente los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o de baja calidad en dominios sensibles; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de 31B cuantizados a 4 bits; la cuantización puede degradar la fidelidad en traducciones largas o con terminología especializada.
- Sin benchmarks: no hay evaluación publicada de la calidad de traducción ni de la degradación introducida por la cuantización 4-bit gs32.
- Licencia: aunque el repo declara Apache 2.0, el modelo base `google/gemma-4-31B-it` está sujeto a la licencia Gemma de Google, cuyos términos pueden imponer restricciones adicionales al uso comercial; conviene revisar la cadena de licencias antes de desplegar.
- Idiomas: solo se menciona japonés-inglés; el rendimiento en otros idiomas no está documentado.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria ni soporte del autor; el mantenimiento no está garantizado.
- Formato MLX: no es portable a GPUs NVIDIA sin reconversión; limita el despliegue a hardware Apple.
- Contexto: no se especifica la longitud máxima de contexto, lo que impide planificar casos de uso con documentos largos.
- El nombre del modelo en la model card (`Gemma-4-31B-JP-EN-Translator-MLX-4bit-gs32`) difiere del ID del repositorio; usar el ID exacto en los scripts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-4bit
- Modelo base (fine-tune): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Librería MLX-VLM: https://github.com/Blaizzy/mlx-vlm
