# Convergent-ch/Hyperion-v1

## Resumen

Hyperion v1 es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por Convergent-ch, presentado como la segunda versión de su "Large Overview Model" (LOM). Su propósito no es la generación de texto genérica, sino la construcción automática de grafos de conocimiento a partir de documentos: recibe texto plano o Markdown, extrae entidades (personas, lugares, organizaciones, obras, fechas) y relaciones etiquetadas entre ellas, y produce un único archivo HTML autocontenido con la red de datos, un mapa mental, un resumen, búsqueda, edición y exportación a PNG.

El modelo es un ajuste fino (LoRA) de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura transformer de Qwen3-4B y su ventana de contexto. Se distribuye en formato GGUF (Q8_0) para su uso con Ollama, junto con el adaptador LoRA, un pequeño modelo auxiliar de gráficos de 3,3 millones de parámetros (sin cambios respecto a v0) y el código Python que orquesta el pipeline. La relevancia de esta versión radica en la incorporación del alemán, la mejora en la completitud de las redes extraídas (entrenamiento con Re-DocRED en lugar de DocRED) y la limpieza de enlaces redundantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-4B-Instruct-2507, ajuste fino LoRA) |
| Parametros totales | 4B (modelo base); adaptador LoRA con 66M pesos entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF distribuido); el adaptador se aplica sobre el modelo base en 4 bits durante el entrenamiento |
| Idiomas soportados | Ingles y aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (hyperion-v1.gguf), safetensors (chart/model.safetensors), adaptador LoRA |

## Arquitectura y entrenamiento

Hyperion v1 parte de Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA de rango 32, alpha 64, con 66 millones de pesos entrenables sobre el modelo base cuantizado a 4 bits. El entrenamiento consistió en una época sobre 6.515 ejemplos que suman 3,51 millones de tokens, con la función de pérdida calculada únicamente sobre la respuesta. La pérdida de validación descendió de 1,119 a 0,0995.

Los datos de entrenamiento provienen de tres fuentes: Re-DocRED (MIT), documentos de DocRED con las relaciones faltantes añadidas, usados como documentos completos y como fragmentos de 2 a 7 frases; RED-FM (CC BY-SA 4.0), textos de Wikipedia en inglés y alemán con relaciones verificadas por personas, solo el split de entrenamiento; y 350 resúmenes cortos de SmolTalk (Apache 2.0). Se excluyeron de los datos de entrenamiento los 150 documentos de test de v0 y cualquier texto con uno de sus títulos. El modelo aprende a emitir redes pequeñas en JSON con puntos tipificados, enlaces con relación y los números de frase que los respaldan.

## Capacidades

- Extracción de entidades y relaciones (relation extraction) sobre documentos en inglés y alemán.
- Construcción incremental de grafos de conocimiento ("Data-Net") a partir de documentos largos: el texto se divide en fragmentos de 12 frases, de modo que la longitud del documento no está limitada por la ventana de contexto.
- Fusión de entidades con el mismo nombre o alias conocidos y eliminación de enlaces duplicados.
- Sumarización jerárquica: se resume cada fragmento y luego los resúmenes entre sí.
- Generación de un visor HTML autocontenido con mapa mental, búsqueda, edición y exportación a PNG.
- Modelo auxiliar de gráficos (Hyperion v0 Chart, 3,3M parámetros, entrenado desde cero) que elige un gráfico adecuado para una tabla CSV.
- Salida en JSON válido de forma consistente (todas las respuestas de la evaluación fueron JSON válido).
- Soporte de conversación y tool calling heredado del modelo base Qwen3-4B-Instruct-2507 (no verificado específicamente para este ajuste).

## Casos de uso

- Construcción de grafos de conocimiento a partir de notas personales o documentación técnica: el script `hyperion.py net` procesa archivos `.txt` y `.md`, extrae puntos y enlaces con las frases de respaldo y genera un HTML navegable, lo que permite revisar y editar la red sin depender de un servicio externo.
- Análisis de artículos de Wikipedia en inglés o alemán: el modelo está entrenado específicamente con textos de Wikipedia en ambos idiomas; en la model card se muestra un ejemplo con tres artículos (Albert Einstein, ETH Zurich, Zurich) que produjo 145 puntos y 233 enlaces.
- Enriquecimiento incremental de una red existente: el comando `hyperion.py add` incorpora nuevos documentos a un HTML ya generado, fusionando entidades coincidentes y eliminando enlaces duplicados, útil para mantener una base de conocimiento viva.
- Resumen de informes largos: el pipeline divide el documento en fragmentos de 12 frases y resume jerárquicamente, por lo que puede resumir documentos que exceden la ventana de contexto del modelo.
- Visualización de datos tabulares: el modelo auxiliar de gráficos selecciona una representación adecuada para un CSV (por ejemplo, "trend over time") y genera un HTML con el gráfico, útil para informes rápidos.
- Extracción de relaciones para pipelines de datos: al devolver JSON con los números de frase que respaldan cada enlace, la salida puede validarse y auditarse automáticamente antes de alimentar una base de datos o un motor de búsqueda.
- Documentación de proyectos en alemán: al ser uno de los dos idiomas entrenados, permite generar mapas mentales de documentación técnica en alemán con la misma metodología.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando Hyperion v1 con Hyperion v0, ambos en Q8_0 con Ollama, temperatura 0 y salida JSON. Ninguno de los textos de test se usó en entrenamiento. Métricas F1.

| Test | Métrica | Hyperion v1 | Hyperion v0 |
|---|---|---:|---:|
| Re-DocRED (60 documentos en inglés, etiquetas completas) | Puntos | 0,833 | 0,824 |
| | Enlaces | 0,558 | 0,493 |
| | Hechos | 0,472 | 0,390 |
| RED-FM alemán (100 textos de Wikipedia en alemán) | Puntos | 0,726 | 0,570 |
| | Enlaces | 0,530 | 0,327 |
| | Hechos | 0,449 | 0,239 |
| DocRED (los mismos 60 documentos, etiquetas originales) | Puntos | 0,709 | 0,740 |
| | Enlaces | 0,377 | 0,438 |
| | Hechos | 0,334 | 0,412 |
| JSON válido | | Todas las respuestas | Todas las respuestas |
| Segundos por documento en inglés (RTX 3060 Ti) | | 7,1 | 5,9 |

v1 encuentra más enlaces (1.000 frente a 684 en los 60 documentos en inglés). Muchos de los enlaces extra son verdaderos pero faltan en las etiquetas originales de DocRED, lo que explica la puntuación menor en DocRED y mayor en Re-DocRED. En Re-DocRED un enlace cuenta como correcto si es cualquier relación verdadera, y la exhaustividad se mide contra las etiquetas limpiadas (sin duplicados inversos ni transitivos). v1 es aproximadamente un 20 % más lento por documento. El modelo de gráficos es el mismo que en v0 y sus resultados están en la model card de v0.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 de un modelo de 4B ocupa del orden de 4-5 GB; el tamaño total del repositorio es de 4,6 GB. No se proporciona una estimación explícita de VRAM en la información disponible.
- GPU recomendadas: la model card reporta 7,1 segundos por documento en inglés sobre una RTX 3060 Ti, lo que indica que el modelo cabe y funciona en GPU de gama media de consumo. No se publican mediciones en A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: sí, según la medición en RTX 3060 Ti (8 GB de VRAM).
- Opciones de despliegue: Ollama (se incluye un `Modelfile`), GGUF compatible con llama.cpp; el adaptador LoRA se distribuye para su uso con el modelo base Qwen3-4B-Instruct-2507. Los gráficos requieren `torch` y `safetensors`.
- Latencia y throughput: 7,1 segundos por documento en inglés (60 documentos de Re-DocRED) en RTX 3060 Ti con Q8_0 y temperatura 0; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Re-DocRED, enlaces F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hyperion v1 | 4B (base Qwen3-4B) | No disponible | 0,558 | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Hyperion v0 | 4B (base Qwen3-4B) | No disponible | 0,493 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de extracción de relaciones en la información proporcionada, por lo que la comparativa se limita a las versiones de la propia familia y al modelo base.

## Limitaciones y advertencias

- Omite hechos y a veces inventa enlaces; la model card recomienda comprobar la frase de origen de un enlace antes de confiar en él.
- El entrenamiento se realizó con textos de Wikipedia en inglés y alemán; no se han medido otros tipos de texto ni otros idiomas.
- Los textos muy cortos pueden producir resultados incompletos (la model card se corta en ese punto: "Very short texts can give an emp...").
- En DocRED con etiquetas originales, v1 obtiene puntuaciones inferiores a v0 (enlaces 0,377 frente a 0,438); el propio autor señala que, según su regla previa de sustitución, v1 no habría reemplazado a v0, y lo eligió por la mayor completitud de etiquetas y el soporte de alemán.
- En esta versión los documentos de entrada deben ser archivos `.txt` y `.md`.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento incluyen RED-FM bajo CC BY-SA 4.0, lo que conviene revisar si se redistribuye el modelo o sus derivados.
- El modelo auxiliar de gráficos es idéntico al de v0 y no se ha reentrenado en v1.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Hyperion-v1
- Hyperion v0: https://huggingface.co/Convergent-ch/Hyperion-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset Re-DocRED: https://github.com/tonytan48/Re-DocRED
- Dataset RED-FM: https://huggingface.co/datasets/Babelscape/REDFM
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
