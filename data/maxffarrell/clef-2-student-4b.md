# maxffarrell/clef-2-student-4b

## Resumen

Clef 2 student 4B es un modelo experimental de decisión (decision-model) publicado por el usuario maxffarrell en Hugging Face. No es un modelo generativo al uso: consiste en un backbone congelado Qwen3.5-4B (de Qwen Team) que procesa cada pregunta por separado y una cabeza lineal entrenada (float32, en safetensors) que proyecta el estado oculto final a probabilidades sobre un conjunto de opciones, sin generar texto. El entrenamiento es una destilación de conocimiento head-only desde un profesor local denominado Clef 2 LUT4 (conversión cuantizada de Cloudflare/clef-2), que proporciona objetivos suaves.

El paquete ocupa 9,3 GB e incluye el checkpoint BF16 original de Qwen más la cabeza de decisión separada. Su relevancia es acotada: sirve como banco de pruebas de destilación de cabezas de clasificación y de ejecución en Apple Silicon (PyTorch con MPS y un runner Core AI), no como modelo de propósito general. El autor advierte explícitamente de que el benchmark es de ingeniería, estrecho y sintético, y que no debe inferirse fiabilidad en dominio abierto ni preparación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer congelado (Qwen3.5-4B) + cabeza lineal de decisión (proyección de 16 vías inicializada desde embeddings de tokens de letra, con sesgo y temperatura) |
| Parametros totales | 4B en el backbone (aproximado, según nombre del modelo); tamaño de la cabeza no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada como ventana del modelo; el runner Core AI limita a 192 tokens codificados por pregunta (incluyendo estado, imagen y plantilla) |
| Tipos de cuantizacion | BF16 (backbone) y float32 (cabeza); existe una variante Core AI con pesos cuantizados (LUT4 en el profesor, cuantización del estudiante no detallada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); existe paquete alternativo Core AI |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3.5-4B congelado con una cabeza lineal entrenada que mapea el estado oculto final a probabilidades de opción. Cada pregunta se procesa en su propio contexto de forward, a diferencia de la inferencia conjunta de esquema de Clef 2. La cabeza es una proyección de 16 vías inicializada desde los embeddings de tokens de letra, más un sesgo y una temperatura ajustable.

El conjunto de entrenamiento son 24 registros generados localmente con 288 preguntas, cubriendo búsquedas en JSON, categorías de mensajes, comparaciones y formas de colores. La pérdida combina entropía cruzada de objetivos suaves (equivalente a KL) a temperatura 2 con entropía cruzada de etiqueta dorada. Cuatro registros seleccionan el punto de parada y después la cabeza se reajusta sobre los 24 durante 150 pasos de optimizador. Los ocho registros de evaluación quedan excluidos del ajuste. El profesor es la conversión cuantizada Clef 2 LUT4 de Cloudflare/clef-2 con enrutado de expertos MLX, distinta del modelo BF16 original.

## Capacidades

- Clasificación de opción múltiple sobre preguntas estructuradas: tipos `noul` (sí/no), `choice` (diccionario de descripciones de opción) y `score` (lista ordenada de descripciones).
- Procesamiento multimodal limitado: acepta una imagen PIL por pregunta (el runner Core AI admite hasta 256 parches de visión; se recomienda imagen pequeña, por ejemplo 256×256).
- Inferencia local en Apple Silicon mediante PyTorch con MPS (`PYTORCH_ENABLE_MPS_FALLBACK=1`) y mediante un runner Core AI con caché de pesos de bloque.
- Soporte de hasta 16 preguntas por lote en el runner Core AI, con 2 a 16 opciones cada una (entrenado con 2 a 5 opciones; más opciones no validadas).
- No soporta vídeo ni herramientas (tool calling). No es un modelo generativo: no produce texto libre.

## Casos de uso

- Clasificación de respuestas en bancos de preguntas sintéticos: el modelo puntúa opciones de preguntas tipo test generadas por plantilla, útil para evaluar pipelines de destilación de cabezas sobre un backbone congelado.
- Enrutado de decisiones estructuradas sobre estado JSON: dado un estado y una pregunta de búsqueda o categoría, devuelve probabilidades por opción sin generar texto, lo que simplifica la integración en sistemas deterministas.
- Selección entre categorías de mensajes: el tipo `choice` permite clasificar mensajes en un conjunto cerrado de etiquetas descritas en texto, con identificadores de opción devueltos en la salida.
- Puntuación ordenada de alternativas: el tipo `score` con lista ordenada sirve para rankings simples de descripciones en tareas de comparación.
- Clasificación de formas de colores en imágenes pequeñas: el modelo acierta las 24 preguntas de imagen del benchmark (formas de colores simples), por lo que es adecuado para pruebas de visión de baja complejidad.
- Benchmarking de cuantización en Apple Silicon: comparar el estudiante PyTorch BF16 con la variante Core AI cuantizada en el mismo Mac (mediana de 4,0 s frente a 3,20 s por registro de 12 preguntas) para estudiar el impacto de la cuantización en la calibración.
- Prototipado de destilación head-only: como receta reproducible (generador `data.py`, receta en `recipe/README.md`) para entrenar cabezas de decisión sobre otros backbones congelados.

## Benchmarks y rendimiento

Resultados en el conjunto retenido de 8 registros sintéticos con 96 preguntas (registros agrupados; no son 96 ejemplos independientes). KL y log loss con logaritmos naturales.

| Modelo | Aciertos dorados | Acuerdo con profesor | KL medio respecto al profesor | Log loss dorado | Mediana s por registro de 12 preguntas |
|---|---:|---:|---:|---:|---:|
| Profesor (Clef 2 LUT4) | 95/96 | 96/96 | 0,0000 | 0,0507 | 18,7 |
| Backbone (Qwen sin cabeza) | 86/96 | 87/96 | 0,1341 | 0,1724 | — |
| Estudiante (PyTorch) | 91/96 | 92/96 | 0,0803 | 0,1080 | 4,0 |
| Core AI | 93/96 | 92/96 | 0,0856 | 0,1028 | 3,20 |

En las 24 preguntas de comparación y aritmética: backbone 15, estudiante PyTorch 20, estudiante Core AI 22. En las 24 preguntas de imagen ambos estudiantes acertaron todas. Estudiante original y Core AI coincidieron en 94/96 respuestas top; el mayor cambio absoluto de probabilidad en una opción fue 0,2364. El runner Core AI pasó de 35,84 s de mediana con el runner original a 3,20 s con caché de pesos de bloque; la primera petición tardó 14,17 s y el pico de memoria residente fue de 25,75 GB. El autor advierte de que estos datos no establecen una ventaja general de la cuantización.

## Requisitos de hardware

- El paquete PyTorch ocupa 9,34 GB en disco (repo de 9,3 GB); el paquete Core AI mide 3,72 GB en disco.
- Pico de memoria residente medido con el runner Core AI: 25,75 GB entre registros de texto e imagen.
- Probado en Apple M4 Max con 64 GB de RAM, macOS 27.3, Python 3.12 y Xcode 27.
- No se han publicado requisitos para GPU NVIDIA (A100, H100, RTX 4090); no disponible.
- Opciones de despliegue documentadas: runner PyTorch con MPS (Apple Silicon) y runner Core AI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en el Mac de prueba: mediana de 4,0 s (PyTorch) y 3,20 s (Core AI) por registro de 12 preguntas, incluyendo preprocesamiento y posible sobrecoste de primera llamada; no es una estimación de throughput independiente del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 student 4B (este) | 4B backbone + cabeza | 192 tokens por pregunta en runner Core AI | 91/96 (PyTorch), 93/96 (Core AI) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Profesor Clef 2 LUT4 | no disponible | no disponible | 95/96 | no disponible | Hugging Face (maxffarrell/clef-2-coreai-lut4) |
| Qwen3.5-4B (backbone sin cabeza) | 4B | no disponible | 86/96 | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |
| Cloudflare/clef-2 (upstream BF16) | no disponible | no disponible | no evaluado en este benchmark | no disponible | Hugging Face (Cloudflare/clef-2) |

No se dispone de comparativas con modelos de decisión de propósito general; no disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor indica que no hereda el comportamiento completo del profesor y puede cometer errores con alta confianza.
- El benchmark es sintético y estrecho (96 preguntas en 8 registros agrupados); no debe inferirse fiabilidad en dominio abierto, calibración ni preparación para producción.
- Entrenado con 2 a 5 opciones; más opciones no están validadas. El límite del runner Core AI es de 16 opciones por pregunta.
- No soporta vídeo ni herramientas; no genera texto libre.
- Cada pregunta se procesa con su propio contexto de forward, a diferencia de la inferencia conjunta de esquema de Clef 2.
- Idiomas soportados no disponibles; no hay garantía multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación desaconsejan su uso en producción sin evaluación propia.
- El autor pide revisar el código incluido antes de ejecutarlo.
- No hay datos publicados de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxffarrell/clef-2-student-4b
- Paquete Core AI: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai
- Profesor Clef 2 LUT4: https://huggingface.co/maxffarrell/clef-2-coreai-lut4
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cloudflare Clef 2: https://huggingface.co/Cloudflare/clef-2
- Script de verificación Core AI: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai/blob/main/benchmark.py
- Resultados de evaluación Core AI: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai/blob/60311210c7d0b03c3d0440436b4b982a75ed6cb4/evaluation/results.json
- Resultados del runner original: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai/blob/60311210c7d0b03c3d0440436b4b982a75ed6cb4/evaluation/results.json
- Referencia arXiv citada en tags (destilación de conocimiento): https://arxiv.org/abs/1503.02531
