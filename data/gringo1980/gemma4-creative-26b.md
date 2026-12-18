# gringo1980/gemma4-creative-26b

## Resumen
Gemma4 Creative 26B es una configuración para Ollama construida sobre el modelo abliterado derivado de `google/gemma-4-26B-A4B-it`, publicado por el usuario `gringo1980` el 7 de diciembre de 2026. No es un modelo entrenado ni un conjunto de pesos: el repositorio contiene únicamente un Modelfile verificado, un system prompt creativo persistente, documentación y ejemplos de prompts, y delega la descarga de los pesos reales en los publicadores originales (Google DeepMind para la base y Huihui para la variante abliterada).

Su propósito es especializar el modelo base en la generación y refinado de prompts para herramientas externas de generación de imagen y vídeo (ComfyUI, pipelines text-to-image, text-to-video, image-to-video), con reconocimiento automático de intención sin selección manual de modo. El modelo base es un MoE de 26B de parámetros totales con 4B activos según la nomenclatura `26B-A4B`, y la ficha del autor declara licencia Apache-2.0, idioma inglés y capacidad de visión para análisis de imagen de referencia.

La relevancia actual radica en que ofrece una capa de configuración reproducible y verificada campo a campo (template, system, renderer, parser, license) para un caso de uso muy concreto de prompt engineering, sin redistribuir pesos ni reclamar métricas de calidad propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: familia Gemma 4, nomenclatura MoE `26B-A4B`) |
| Parametros totales | 26B (según nombre del modelo base `gemma-4-26B-A4B-it`) |
| Parametros activos | 4B (según nomenclatura `A4B` del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos usan `num_ctx 8192` como override) |
| Tipos de cuantizacion | no disponible (el pack no incluye pesos ni cuantizaciones; depende de los pesos upstream) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica: el repositorio es configuration-only (Modelfile de Ollama, sin pesos); el repo ocupa 0.0 GB |

## Arquitectura y entrenamiento
El repositorio no entrena, afina ni cuantiza nada: es un paquete de configuración de tamaño KiB que define un Modelfile de Ollama con system prompt persistente, parámetros de muestreo (temperatura por defecto 1, con overrides de ejemplo `num_ctx 8192` y `temperature 0.85`, etiquetas think desactivadas) y documentación. La arquitectura subyacente corresponde al modelo base `google/gemma-4-26B-A4B-it` de Google DeepMind, sobre el que se aplicó una variante abliterada de Huihui (`huihui_ai/gemma-4-abliterated` en Ollama / colección huihui-ai en Hugging Face) antes de la capa de configuración.

La innovación destacable no es arquitectónica sino de reproducibilidad: el Modelfile empaquetado se reconstruyó en servidor y se resolvió campo a campo (template, system, renderer, parser, licencia) para verificar coincidencia exacta con la instalación de referencia. No se declaran métricas de calidad ni resultados de entrenamiento (el campo `metrics` está vacío).

## Capacidades
- Generación de prompts de imagen listos para pegar, de 200-350 palabras en tres párrafos (detalle del sujeto, entorno, luz y cámara).
- Generación de prompts cinematográficos de text-to-video e image-to-video con movimiento de cámara y ritmo de planos.
- Reconstrucción de prompts de referencia a partir de una imagen analizada (visión de fotograma único, no comprensión de movimiento).
- Refinado y edición de prompts existentes preservando los elementos visuales no modificados.
- Producción de bloques de etiquetas y prompts negativos específicos para ComfyUI.
- Reconocimiento automático de intención sin selección manual de modo.
- Preservación literal de todos los requisitos explícitos del usuario.
- Soporte multilingüe: limitado a inglés según la metadata.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: etiquetas think desactivadas en los ejemplos publicados.

## Casos de uso
- Generación de prompts para text-to-image: el modelo convierte un concepto corto (por ejemplo, "a dog driving a red convertible in space") en un prompt de 200-350 palabras con sujeto, entorno y cámara, listo para pegar en el generador externo.
- Producción de prompts de texto a vídeo: a partir de una idea breve devuelve un prompt cinematográfico con movimiento de cámara y ritmo de planos, adecuado para workflows de vídeo generativo.
- Image-to-video: genera prompts que describen movimiento y encuadre a partir de una imagen de referencia, útil para animar stills en pipelines de vídeo.
- Reconstrucción de prompts desde imagen (visión): analiza una imagen adjunta y devuelve un prompt de generación que reproduce su composición, iluminación y materiales, útil para ingeniería inversa de estilos.
- Edición y refinado de prompts: reescribe un prompt existente cambiando solo los elementos solicitados y conservando el resto, útil en iteraciones de diseño.
- Optimización para ComfyUI: produce bloques de etiquetas y prompts negativos ajustados a un modelo de generación concreto, reduciendo el trabajo manual de ajuste de workflows.
- Prototipado de conceptos creativos: convierte ideas de una línea en especificaciones visuales detalladas para equipos de arte o previsualización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no reclama métricas de calidad (`metrics: []`). Los únicos datos de rendimiento publicados son tiempos de generación de los ejemplos: 8,2 s en la primera ejecución tras la carga del modelo y entre 2,0 y 2,9 s en las once restantes, con `num_ctx 8192`, `temperature 0.85` y etiquetas think desactivadas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de la cuantización de los pesos upstream del modelo base de 26B totales / 4B activos).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; al ser un MoE con 4B activos es plausible en GPUs de consumo con cuantización adecuada, pero no hay datos confirmados en la ficha.
- Opciones de despliegue: Ollama (librería declarada `ollama` y Modelfile incluido). Otras opciones (vLLM, llama.cpp, TGI) no están documentadas en la información disponible.
- Latencia y throughput: tiempos de generación de 2,0-2,9 s por prompt de 200-300 palabras en las ejecuciones instrumentadas del showcase (primera ejecución 8,2 s incluyendo carga). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4 Creative 26B (este) | 26B totales / 4B activos (base) | no disponible | Configuración de prompt engineering para imagen/vídeo sobre base abliterada | Apache-2.0 | Hugging Face (config only) + Ollama |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | Modelo base instruction-tuned multimodal | Apache-2.0 | Hugging Face |
| `huihui_ai/gemma-4-abliterated` | 26B totales / 4B activos (base) | no disponible | Variante abliterada sin capa creativa | no disponible | Ollama / Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias
- El repositorio no contiene pesos: su uso requiere descargar los pesos upstream desde sus publicadores originales.
- No se ha entrenado ni afinado nada; las capacidades creativas provienen del system prompt y los parámetros, no de un ajuste de pesos.
- El modelo escribe prompts para herramientas externas; no genera imágenes ni vídeos por sí mismo.
- La "comprensión de vídeo" se limita a análisis de imagen de referencia de fotograma único, no a comprensión de movimiento.
- El modelo base es una variante abliterada, lo que puede degradar la calidad y aumentar la probabilidad de respuestas inapropiadas o inconsistentes; conviene evaluarlo antes de uso en producción.
- Idioma limitado a inglés según la metadata; el rendimiento en castellano no está documentado.
- Riesgo de alucinación en la reconstrucción de prompts desde imagen: el modelo describe lo que infiere, no necesariamente lo que hay.
- No hay métricas de calidad publicadas ni evidencia de que prompts más largos produzcan mejores imágenes generadas.
- La licencia Apache-2.0 se declara para el pack de configuración; las condiciones de los pesos upstream deben verificarse en sus repositorios originales.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces
- Hugging Face: https://huggingface.co/gringo1980/gemma4-creative-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante abliterada (Ollama): `huihui_ai/gemma-4-abliterated`
- Showcase de prompts: `showcase-prompts/SHOWCASE.md` dentro del repositorio de Hugging Face
