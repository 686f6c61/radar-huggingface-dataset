# Mihai-LeanZero/Ling-3.2-air-MLX-4bit-VL-LeanZero

## Resumen

Ling-3.2-air-MLX-4bit-VL-LeanZero es una cuantización de 4 bits en formato MLX del modelo multimodal Ling-3.2-air de inclusionAI, preparada por LeanZero para su ejecución en Apple Silicon. Se trata de un modelo de arquitectura híbrida denominada `bailing_hybrid`, con aproximadamente 124.850 millones de parámetros totales, que combina un modelo de lenguaje con un codificador visual de 27 bloques y un proyector de dos capas lineales, permitiendo entradas de imagen y texto (pipeline `image-text-to-text`).

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas builds cuantizadas a 4 bits de Ling-3.2-air orientadas a Mac, con un peso en disco de 80,27 GB (74,76 GiB); por otro, expone una advertencia crítica de interoperabilidad, ya que el autor indica que ninguna librería pública carga esta build en la actualidad. Ni mlx-lm ni mlx-vlm (0.8.2 y main, a 2 de diciembre de 2026) soportan los pesos de texto o la ruta de visión tal como están empaquetados.

El modelo conserva los pesos de texto de la build solo-texto de LeanZero (43 archivos idénticos byte a byte, mismo sha256) y añade el codificador visual y el proyector en BF16 tal como los distribuye inclusionAI. La licencia es MIT, lo que facilita su uso comercial, aunque las limitaciones prácticas de carga condicionan seriamente su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (modelo de lenguaje híbrido con codificador visual ViT de 27 bloques y proyector lineal) |
| Parametros totales | 124.848.460.496 (124,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (expertos enrutados en grupos de 32); visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 43 archivos de texto + `model-vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air emplea una arquitectura híbrida etiquetada como `bailing_hybrid`, con 42 capas en la parte de lenguaje y expertos enrutados (MoE) cuantizados a 4 bits en grupos de 32. La build de LeanZero no introduce fine-tuning, merging ni datos de calibración: los pesos son los de inclusionAI en la revisión `ff099487f6f57165e6fa9386ad61fddfafc78b76`, con la parte de texto almacenada con menos bits y el codificador visual exactamente como lo distribuye el autor original.

El codificador visual es un transformer de visión de 27 bloques con parches de 16 píxeles; cada grupo de 2 x 2 parches se convierte en un token de imagen para el modelo de lenguaje. El proyector son dos capas lineales que transforman la salida del codificador en la entrada del modelo de lenguaje. La build omite la capa de predicción multi-token que inclusionAI almacena como `model.layers.42`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Comprensión de imágenes y texto combinados (`image-text-to-text`): descripción de imágenes, comparación entre varias imágenes y respuesta a preguntas sobre su contenido.
- Procesamiento de imágenes con hasta 4.096 tokens de imagen por imagen con los ajustes por defecto de inclusionAI (`max_pixels` 4.194.304); una foto de 1280 x 1288 se convierte en 1.600 tokens, una pintura de 1280 x 1908 en 2.400 y una imagen de 640 x 360 en 220.
- Posicionamiento 3-D de tokens de imagen (tiempo, altura, anchura) mediante `get_rope_index`, con continuación del texto posterior a la imagen desde ese desplazamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en catálogos: el modelo puede generar descripciones de una frase para activos visuales, como demuestra el prompt "Describe this image in one sentence." probado por el autor con una tarjeta de texto y un recorte de 333 x 217.
- Comparación de pares de imágenes: útil para control de calidad visual o auditoría de contenidos, mediante prompts del tipo "Compare these two pictures.", probado con una foto de la Tierra y una tarjeta de texto.
- Extracción de información de documentos escaneados: la capacidad de procesar imágenes de hasta 4.096 tokens permite introducir tarjetas, formularios o capturas y formular preguntas concretas, como "What is the total due?".
- Asistentes locales en Mac para análisis de imágenes: al ejecutarse en un Mac de 128 GB con un pico de 77,3 GiB en el prompt de dos imágenes, encaja en flujos de trabajo de escritorio con privacidad de datos, sin depender de la nube.
- Prototipado de investigación multimodal en Apple Silicon: sirve para experimentar con la arquitectura `bailing_hybrid` y su ruta de visión en MLX, siempre que se disponga de un motor propio compatible.
- Evaluación de técnicas de cuantización: al conservar los pesos de texto idénticos a la build solo-texto, permite aislar el efecto del codificador visual (0,81 GiB adicionales en memoria) en experimentos comparativos.
- Procesamiento por lotes de imágenes de distinto tamaño: la tokenización adaptativa (220 a 2.400 tokens según resolución) permite ajustar el coste computacional a la complejidad de cada imagen.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí documenta métricas de fidelidad de la ruta de visión frente al código de inclusionAI, medidas el 2 de diciembre de 2026 en Mac Studios con M5 Max:

| Medición | Resultado |
|---|---|
| Diferencia máxima de píxeles en la preparación de imagen (8 imágenes) | 0 |
| Coincidencia de tokens de imagen y posiciones 3-D (9 prompts) | exacta frente al código de inclusionAI |
| Error relativo del proyector, código propio en float32 (CPU) | 4,0e-6 a 1,3e-5 |
| Error relativo del proyector, código de inclusionAI en BF16 | 0,026 a 0,057 |
| Error relativo del proyector, motor propio en BF16 servido | 0,036 a 0,061 |
| Pico de memoria en prompt de dos imágenes | 77,3 GiB |
| Peso en disco | 80,27 GB (74,76 GiB) |

En BF16, el motor del autor se mantuvo dentro de 1,4 veces el error BF16 del propio inclusionAI en todas las imágenes. No se han publicado resultados de benchmarks de calidad de texto en la información disponible; el autor remite a la model card de la build solo-texto para esos datos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta un pico de 77,3 GiB en un prompt de dos imágenes; el codificador visual añade 0,81 GiB en memoria respecto a la build solo-texto.
- GPU recomendadas: Apple Silicon; probado en un Mac de 128 GB (Mac Studios con M5 Max). No hay datos de ejecución en A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? No hay datos para GPU NVIDIA de consumo; en Apple Silicon requiere un equipo con memoria unificada holgada (el autor lo ejecutó en 128 GB).
- Opciones de despliegue: ninguna librería pública carga esta build según el autor; mlx-lm no lee imágenes y su modelo `bailing_moe_v3` no carga los pesos de texto; mlx-vlm (0.8.2 y main a 2 de diciembre de 2026) trata `bailing_hybrid` como solo-texto y espera nombres de proyección distintos. El autor solo lo ejecutó con su propio motor, no público. Ollama, vLLM y TGI no están documentados para esta build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-4bit-VL-LeanZero | 124,85 mil millones | no disponible | imagen-texto | MIT | MLX, sin librería pública compatible |
| Mihai-LeanZero/Ling-3.2-air-MLX-4bit-LeanZero | no disponible | no disponible | solo texto | MIT | MLX, build solo-texto del mismo autor |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | imagen-texto | no disponible | pesos originales en Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Interoperabilidad nula con librerías públicas: el autor afirma que ninguna librería pública carga esta build hoy; mlx-lm y mlx-vlm no son compatibles con los pesos de texto o la ruta de visión empaquetados.
- Dependencia de código no público: `preprocessor_config.json` referencia `image_processing_bailingmm2.py` y `processing_bailingmm2.py`, que no están en el repositorio sino en el de inclusionAI.
- Capa de predicción multi-token omitida (`model.layers.42`), lo que puede afectar a comportamientos que dependan de ella.
- No se han re-ejecutado las pruebas de velocidad ni de contexto largo de la build solo-texto sobre esta build multimodal.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de calidad en la información proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: licencia MIT, que permite uso comercial; sin embargo, la viabilidad práctica en producción está limitada por la falta de motores de inferencia públicos compatibles.
- Requisito de memoria elevado: el pico medido de 77,3 GiB exige equipos con memoria unificada amplia, lo que excluye la mayoría de configuraciones de consumo.

## Enlaces

- [Hugging Face: Mihai-LeanZero/Ling-3.2-air-MLX-4bit-VL-LeanZero](https://huggingface.co/Mihai-LeanZero/Ling-3.2-air-MLX-4bit-VL-LeanZero)
- [Modelo base: inclusionAI/Ling-3.2-air](https://huggingface.co/inclusionAI/Ling-3.2-air)
- [Build solo-texto: Mihai-LeanZero/Ling-3.2-air-MLX-4bit-LeanZero](https://huggingface.co/Mihai-LeanZero/Ling-3.2-air-MLX-4bit-LeanZero)
- [LeanZero](https://leanzero.net)
