# ConjunctionCreature/Clef-GGUF

## Resumen

Clef es un modelo de decisión de 27.000 millones de parámetros desarrollado por Cloudflare sobre la base de Qwen/Qwen3.8-27B. A diferencia de un modelo generativo al uso, no produce texto: su cabeza de decisión devuelve probabilidades para cada respuesta posible a preguntas planteadas sobre un texto de entrada (el `state`), opcionalmente acompañado de imágenes. Soporta tres tipos de pregunta: `noul` (sí/no, con probabilidad de "sí"), `choice` (elección entre opciones con confianza y distribución) y `score` (puntuación en una escala con probabilidad por nivel).

Esta ficha describe la cuantización no oficial en GGUF publicada por ConjunctionCreature, que convierte los pesos BF16 originales a 8 bits (Q8_0) manteniendo la cabeza de decisión y la primera capa en BF16. El repositorio incluye además un fichero de proyección visual (`mmproj`) para entrada de imágenes. La relevancia práctica es que permite ejecutar localmente un modelo de clasificación y enrutamiento de alta precisión con salidas calibradas, sin necesidad de generar texto libre.

Es importante señalar que estos ficheros GGUF no funcionan con llama.cpp estándar: requieren el runtime `gufo` y la extensión Clef, ya que el modelo no escribe tokens sino que evalúa cabezas de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.8-27B) con cabeza de decisión; no disponible el detalle exacto de la arquitectura interna |
| Parametros totales | 27.024.054.788 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (capas), BF16 (cabeza de decisión `dec.*`/`decision.*` y primera capa `blk.0.*`); fichero de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (29,2 GB el modelo + 0,93 GB el `mmproj` de visión) |

## Arquitectura y entrenamiento

El modelo base es `Cloudflare/clef`, un modelo de 27B construido por Cloudflare sobre Qwen/Qwen3.8-27B. La arquitectura es de tipo transformer con una cabeza de decisión entrenada específicamente para emitir distribuciones de probabilidad sobre respuestas cerradas (sí/no, elección múltiple y escalas de puntuación), en lugar de generar texto autoregresivo. El modelo acepta un `state` textual y, opcionalmente, imágenes mediante el fichero `mmproj-Clef-BF16.gguf`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización GGUF se generó con el conversor de llama.cpp (build 13043) a partir de la revisión `171287b2571042abec9e7b99752aee58216b0ed0` de `Cloudflare/clef`, aplicando Q8_0 con `llama-quantize` y preservando en BF16 la cabeza de decisión y la primera capa. El fichero de visión es la salida BF16 del conversor sin modificar.

## Capacidades

- Clasificación y decisión sobre texto: responde preguntas sí/no (`noul`), elección entre opciones (`choice`) y puntuación en escalas (`score`), devolviendo probabilidades calibradas por respuesta.
- Entrada multimodal: soporta imágenes mediante el fichero `mmproj` (por ejemplo, capturas de pantalla o imágenes para preguntas de decisión).
- Múltiples preguntas por petición: admite plantear varias preguntas simultáneas sobre el mismo `state`.
- Salidas estructuradas: cada respuesta incluye tipo, elección, confianza y distribución de probabilidades por opción o nivel.
- Enrutamiento y triaje: apto para decidir entre categorías (equipos, prioridades, etiquetas) con confianza cuantificada.
- No genera texto libre: no es un modelo conversacional generativo, pese a la etiqueta `conversational` del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el uso es de decisión puntual por petición.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card muestra cómo clasificar un mensaje de cliente en `billing`/`support`/`sales` y estimar urgencia con `noul`. La salida incluye confianza (0,9958 en el ejemplo), lo que permite derivar a revisión humana cuando la confianza es baja.
- Triaje de incidencias en producción: evaluar si un log o alerta requiere intervención inmediata (`noul`) y asignar severidad (`score`), integrándolo en pipelines de monitorización con umbrales sobre la probabilidad devuelta.
- Moderación de contenido: clasificar textos o imágenes en categorías de riesgo mediante `choice`, aprovechando la distribución de probabilidades para aplicar políticas graduadas en lugar de un corte binario.
- Control de calidad y evaluación automática: puntuar respuestas o documentos en escalas (`score`) con probabilidad por nivel, útil para ranking o filtrado en pipelines de datos.
- Análisis de capturas de pantalla: con el fichero `mmproj`, evaluar imágenes (por ejemplo, pantallas de escritorio) para decidir estado o categoría; la model card advierte que en este caso las probabilidades pueden desviarse ~0,06.
- Clasificación documental a gran escala: procesar lotes de textos con preguntas cerradas y obtener etiquetas calibradas sin coste de generación de texto, adecuado para indexación o filtrado previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta una comparación de fidelidad frente a los pesos BF16 originales de Cloudflare, agrupada en 11 checks:

| Resultado | Significado |
|---|---|
| pass (6 checks) | Mismas respuestas y rechazos; todos los números a menos de 0,02 de Cloudflare |
| pass con confianza cambiada (3 checks) | Mismas respuestas; algún número entre 0,02 y 0,05 de diferencia |
| fail (2 checks) | Respuesta o rechazo distinto, o número a más de 0,05 de diferencia |

Sobre 548 números comparados (valores sí/no, probabilidades y confianzas), la diferencia media es de 0,0075, la máxima de 0,061 y 68 superan 0,02. Los dos checks fallidos ("varias preguntas en una petición" con 64-65 preguntas y "imágenes" con una captura de escritorio) también fallan con los pesos BF16 sin cuantizar, por lo que la cuantización no es la causa.

## Requisitos de hardware

- VRAM estimada: ~32,8 GB en GPU integrada AMD Ryzen AI Max+ 395 (Strix Halo) para texto y ~33,9 GB con imagen, según la model card. El fichero principal ocupa 29,2 GB y el `mmproj` 0,93 GB.
- GPU recomendadas: no se indican modelos concretos; por tamaño, requiere GPUs con al menos ~34 GB de memoria (por ejemplo, A100 40/80 GB, H100, o configuraciones con memoria unificada como Strix Halo). No cabe en GPUs de consumo de 24 GB (RTX 4090) en Q8_0.
- Opciones de despliegue: únicamente `gufo` (versión 0.43.0, API de extensión 0.3.111) con la extensión Clef; llama.cpp estándar no ejecuta estos ficheros. El servidor se lanza con `gufo serve decision --model ...` y expone un endpoint HTTP (`/v1/systemone`).
- Latencia y throughput: una petición con una pregunta sobre ~2.000 tokens de texto tarda ~3,5 s con el servidor ya arrancado en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-GGUF (esta ficha) | 27B | no disponible | Decisión (probabilidades) + visión | Apache 2.0 | GGUF para gufo |
| Cloudflare/clef (original) | 27B | no disponible | Decisión + visión | Apache 2.0 | Pesos BF16 en HF |
| Clef-Flash-GGUF | no disponible | no disponible | Decisión + visión (versión menor y más rápida) | no disponible | GGUF para gufo |

No se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas de clasificación de propósito general.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas cerradas con probabilidades.
- Requiere un runtime específico (`gufo` + extensión Clef); no es compatible con llama.cpp estándar ni con servidores habituales (vLLM, TGI, Ollama).
- Cuantización no oficial: no está hecha ni respaldada por Cloudflare; los pesos originales BF16 siguen siendo la referencia.
- Desviaciones numéricas: hasta 0,061 respecto a BF16 en los tests; con muchas preguntas por petición (64-65) o en imágenes pueden aparecer diferencias de ~0,06.
- La model card de Cloudflare, incluidas sus limitaciones, sigue aplicando; no se detallan aquí sesgos conocidos ni riesgos de alucinación específicos.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Consumo de memoria alto (~33-34 GB) para ejecución local; no cabe en GPUs de consumo de 24 GB en Q8_0.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` del repositorio sobre origen y cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ConjunctionCreature/Clef-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef
- Versión Flash: https://huggingface.co/ConjunctionCreature/Clef-Flash-GGUF
- Runtime gufo: https://github.com/gufo-org/gufo
- Extensión Clef para gufo: https://github.com/ConjunctionCreature/clef-gufo-extension
- Guía de uso de la extensión: https://github.com/ConjunctionCreature/clef-gufo-extension/blob/main/docs/how-to.md
- Informe de calidad: https://github.com/ConjunctionCreature/clef-gufo-extension/blob/main/docs/QUALITY.md
- Conversor llama.cpp: https://github.com/ggml-org/llama.cpp
