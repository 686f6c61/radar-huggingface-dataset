# Bobby99/Unlimited-SVG-MLX-BF16

## Resumen

Unlimited-SVG-MLX-BF16 es una conversión a MLX en precisión bfloat16 del modelo Unlimited-SVG de Baidu, un sistema de imagen a SVG (image-to-SVG) que transforma diagramas, fotografías y planos en gráficos vectoriales editables. El modelo original lo desarrolla Baidu y esta versión la publica el usuario Bobby99 con el objetivo de ejecutarlo de forma nativa en Apple Silicon mediante el framework MLX. Con 3.336 millones de parámetros y un checkpoint de 6,67 GB, está pensado para generar SVG a partir de una imagen de entrada y texto, manteniendo el texto de las etiquetas como elementos editables en lugar de píxeles rasterizados.

La aportación principal de esta ficha no es un modelo nuevo, sino un port fiel del checkpoint de Baidu: según el autor, todos los parámetros BF16 coinciden bit a bit con el original tras remapear los layouts de tensores, y el CLI incluido genera SVG idénticos byte a byte en las pruebas de referencia. Además, el repositorio incorpora una herramienta de reparación de texto (`repair.py`) que usa Apple Vision para verificar etiquetas pequeñas del SVG contra la imagen fuente y corregir errores de transcripción manteniendo el texto editable.

Es relevante para desarrolladores que trabajan en macOS con chips Apple Silicon y necesitan vectorizar diagramas técnicos, planos CAD o carteles sin depender de GPUs NVIDIA ni de servicios en la nube. La licencia MIT del modelo original facilita su uso comercial, aunque conviene revisar las condiciones de los componentes auxiliares (MLX-VLM y Apple Vision).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text convertido a MLX; el autor no detalla la arquitectura interna) |
| Parámetros totales | 3.336.106.240 (3,34 mil millones) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (BF16); no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del release original de Baidu) |
| Formato de pesos | safetensors (MLX), checkpoint repackado de 6,67 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo original más allá de su naturaleza multimodal image-text-to-text orientada a la generación de SVG. Se trata de un port del checkpoint de Baidu Unlimited-SVG a MLX, con los tensores remapeados para que el runner de MLX-VLM (commit c745aa7) pueda cargarlos. El autor verifica que cada parámetro BF16 coincide con el checkpoint fuente tras la conversión, y que el CLI genera SVG byte-idénticos a los producidos por el runner original en macOS.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La innovación destacable de esta release es de ingeniería de despliegue: la conversión a MLX para Apple Silicon y la capa de reparación de texto que combina la salida del modelo con lecturas de Apple Vision a dos escalas de imagen para corregir etiquetas pequeñas, aplicando correcciones de un dígito y swaps de caracteres en etiquetas cortas.

## Capacidades

- Generación de SVG a partir de imágenes y texto (pipeline image-text-to-text), con salida vectorial editable.
- Preservación de texto como elementos editables en el SVG, en lugar de rasterizarlo.
- Reparación de etiquetas pequeñas mediante verificación con Apple Vision y corrección de dígitos y swaps de caracteres.
- Modo de revisión (`--review`) que informa de otras diferencias de texto y sus cajas en píxeles sobre la imagen fuente.
- Generación offline tras la primera descarga de pesos.
- Decodificación greedy por defecto, con control de temperatura y semilla para imágenes fotográficas.
- Verificación de que el SVG generado está completo antes de escribir el fichero de salida.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Vectorización de diagramas técnicos y científicos: el modelo convierte figuras como el diagrama de regulación génica de los ejemplos en SVG con etiquetas editables, útil para publicaciones y documentación que necesitan reescalado sin pérdida.
- Digitalización de planos CAD y tolerancias: los ejemplos del repositorio restauran tolerancias como +0,015 y +0,010 como texto editable, lo que permite reutilizar planos en flujos de diseño.
- Señalética y carteles en fotografías: la galería incluye nombres de señales de tráfico transcritos y corregidos, aplicable a inventariado o accesibilidad de señalética.
- Post-procesado de texto en SVG generados: `repair.py` permite auditar y corregir etiquetas pequeñas de un SVG ya generado contra la imagen original, sin volver a ejecutar el modelo.
- Flujos locales en macOS: desarrolladores con Mac Apple Silicon pueden generar SVG sin conexión tras la primera descarga, útil en entornos con requisitos de privacidad.
- Integración en pipelines de documentación: el CLI `unlimited-svg` acepta una imagen y produce un SVG, lo que facilita automatizar la conversión por lotes en scripts de build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí reporta métricas de despliegue:

| Métrica | Valor |
|---|---|
| Tasa de decodificación mediana | 105,9 tokens/s |
| Memoria MLX máxima | 13,16 GiB |
| Entradas de galería con SVG renderizable | 9 de 9 |
| Etiquetas corregidas en el ejemplo de regulación génica | 7 de 9 → 9 de 9 |
| Píxeles modificados por la reparación | 207, todos dentro de las dos etiquetas corregidas |
| Hardware de referencia | Mac mini con M5 Pro y 64 GiB de memoria unificada |

## Requisitos de hardware

- Memoria unificada: el autor reporta un pico de 13,16 GiB en MLX durante la inferencia con el checkpoint BF16.
- Hardware de referencia: Mac mini con chip M5 Pro y 64 GiB; no se documentan pruebas en otros chips.
- Cabe en equipos Apple Silicon con memoria unificada suficiente (por encima de los 13-14 GiB de pico reportados); no se indica compatibilidad con GPUs NVIDIA ni CUDA.
- Despliegue mediante el CLI `unlimited-svg` incluido y el runner MLX-VLM; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 105,9 tokens/s en el hardware de referencia, con una ejecución por imagen en proceso independiente y pesos en caché.
- La herramienta `repair.py` no requiere pesos del modelo ni Xcode, solo macOS con `uv` y Apple Vision.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos image-to-SVG en la información proporcionada. Como referencia, el propio modelo original de Baidu (Unlimited-SVG BF16) es la alternativa directa: misma arquitectura y pesos, pero sin conversión a MLX, por lo que requiere el runner original y no está optimizado para Apple Silicon. No se conocen en la información disponible otras alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Es un port de ingeniería, no un modelo nuevo: las capacidades y limitaciones son las del checkpoint original de Baidu.
- La corrección de texto con Apple Vision solo aplica correcciones de un dígito y swaps de caracteres en etiquetas cortas; otras diferencias se reportan pero no se corrigen automáticamente.
- En imágenes fotográficas el autor recomienda ajustar temperatura y semilla porque la salida puede repetir formas.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- No hay datos publicados de sesgos, tasa de alucinación ni robustez fuera de los ejemplos de la galería.
- La licencia del modelo es MIT, pero el runner MLX-VLM y Apple Vision tienen sus propias condiciones que conviene revisar antes de uso comercial.
- El rendimiento reportado corresponde a un único hardware (M5 Pro, 64 GiB); no hay garantías de latencia o memoria en otros equipos.
- El repositorio tiene pocas descargas (49) y ningún like, por lo que la validación por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bobby99/Unlimited-SVG-MLX-BF16
- Modelo original de Baidu: https://huggingface.co/baidu/Unlimited-SVG
- Commit de referencia del checkpoint original: https://huggingface.co/baidu/Unlimited-SVG/tree/b75458ab68df9088cbb3ad64db7ea59ac6d062d6
- Proyecto complementario Unlimited SVG Text: https://github.com/DearBobby9/Unlimited-SVG-Text
- Runner MLX-VLM (commit c745aa7): https://github.com/Blaizzy/mlx-vlm/tree/c745aa70655fdac34307a6b7471787bd5038a376
- Blog del autor sobre la implementación: BLOG.md (incluido en el repositorio)
- Galería de casos de Unlimited-SVG: https://github.com/Unlimited-SVG/Unlimited-SVG.github.io
- Figura fuente (Li et al., 2022): https://doi.org/10.3390/ijms23147940
- Licencia CC BY 4.0 de la figura: https://creativecommons.org/licenses/by/4.0/
- Documentación de uv: https://docs.astral.sh/uv/getting-started/installation/
