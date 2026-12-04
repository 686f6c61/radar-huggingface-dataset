# Manprot/MP-02-500M-Chat-Preview

## Resumen

MP-02-500M-Chat-Preview es un modelo de lenguaje pequeno (497.875.456 parametros en BF16) desarrollado por Manprot, resultado del ajuste fino conversacional del checkpoint base MP-02-500M-Preview. Se trata de un research preview construido sobre una arquitectura denominada "Looped Menro", un transformer con bucles que reutiliza 16 bloques unicos para producir 28 capas efectivas, con una ventana de contexto de 4.096 tokens. Ademas del texto, incorpora entrada de imagen mediante un proyector sobre un codificador SigLIP2 descargado por separado.

El modelo se distribuye con la libreria propia `menro` y esta orientado a instrucciones, con soporte declarado de tool calling y capacidades multimodales imagen-texto. Su relevancia es fundamentalmente experimental: explora el paradigma de transformers con bucles en un tamano muy reducido y publica resultados de evaluacion detallados junto con el codigo de inferencia, lo que facilita su reproduccion y estudio.

La informacion disponible es limitada y el propio autor documenta fallos notables en tareas de razonamiento, vision y OCR. No se trata de un modelo listo para produccion, sino de una pieza de investigacion con licencia aun por decidir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Menro decoder (transformer con bucles), 16 bloques unicos, 28 capas efectivas |
| Parametros totales | 497.875.456 (incluye el proyector de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, pl, fr |
| Licencia | other / to-be-decided (pendiente de decision) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador "Looped Menro" en el que 16 bloques unicos se reutilizan para dar lugar a 28 capas efectivas, una variante de transformer con bucles que reduce el numero de parametros unicos manteniendo profundidad efectiva. La entrada de imagen se procesa mediante un codificador SigLIP2 (google/siglip2-base-patch16-384) descargado de forma independiente, cuyas salidas se alinean al espacio del modelo a traves de un proyector entrenado especificamente.

El entrenamiento parte del paso 8.290 de preentrenamiento del modelo base (4.34B tokens). El post-entrenamiento combino 854 pasos de SFT de texto, alineacion del proyector SigLIP2, 250 pasos de SFT de VQA con replay de texto y herramientas en la mitad de los lotes, y 50 grupos de GRPO para herramientas con siete actualizaciones de parametros. El autor publica los resultados de evaluacion con protocolo zero-shot de continuacion y normalizacion por longitud en bytes (acc_norm).

## Capacidades

- Generacion de texto e instrucciones en ingles, polaco y frances.
- Razonamiento basico y respuesta a preguntas de opcion multiple (rendimiento limitado, ver benchmarks).
- Tool calling: el modelo fue entrenado con GRPO sobre tareas de herramientas en un sandbox propio (inspeccion de workspace, creacion y reparacion de C, reparacion de Python, creacion de HTML, busqueda de documentos offline).
- Entrada multimodal imagen-texto mediante SigLIP2 y proyector dedicado.
- Modos de esfuerzo (`low`, `medium`, `off`) que modifican el prompt de generacion.
- No se documenta soporte de audio ni de agentes multi-paso fuera del harness de herramientas del autor.

## Casos de uso

- Investigacion sobre transformers con bucles: el modelo permite estudiar como la reutilizacion de bloques afecta al rendimiento en tareas estandar, con pesos y codigo de inferencia publicados.
- Reproduccion de experimentos de post-entrenamiento: el autor detalla pasos de SFT y GRPO, lo que facilita replicar el pipeline en un entorno controlado.
- Pruebas de tool calling en entornos aislados: el modelo puede integrarse en un harness propio para evaluar generacion y reparacion de codigo C, Python y HTML en sandboxes.
- Prototipado de asistentes multilingues de bajo coste en ingles, polaco y frances, siempre que se acepten las limitaciones de calidad documentadas.
- Experimentos de vision-lenguaje a pequena escala: clasificacion o descripcion de imagenes con SigLIP2 como codificador, util para validar pipelines multimodales.
- Docencia y evaluacion de modelos pequenos: sirve como caso de estudio de un modelo de ~500M parametros con contexto de 4.096 tokens y resultados de benchmark publicados.

## Benchmarks y rendimiento

Resultados publicados por el autor (500 ejemplos por tarea, seed 0, scoring zero-shot de continuacion, H100 con autocast BF16):

| Tarea | Metrica | Base Preview | Chat Preview |
|---|---|---:|---:|
| ARC-Challenge | acc_norm | 29,00% | 31,60% |
| ARC-Easy | acc | 47,80% | 45,60% |
| HellaSwag | acc_norm | 34,80% | 36,80% |
| OpenBookQA | acc_norm | 27,40% | 28,20% |
| PIQA | acc_norm | 61,60% | 61,60% |
| SciQ | acc_norm | 70,20% | 73,00% |
| WinoGrande | acc | 51,20% | 48,80% |
| Media de siete tareas | | 46,00% | 46,51% |

En el sandbox de herramientas del autor, el checkpoint chat obtuvo un 95,33% de recompensa media y credito completo en 28 de 30 tareas con semilla, frente al 93,00% y 27 tareas del checkpoint previo al GRPO. En una prueba diagnostica de chat y vision, el modelo obtuvo 1/6 en ejemplos de color y OCR (devolvio azul en los tres circulos y fallo los tres ejemplos de OCR).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (497,9M parametros), mas memoria adicional para el codificador SigLIP2 y el contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para texto; una GPU consumer reciente (RTX 3060 o superior) es suficiente. El autor evaluo en H100, pero el tamano no lo requiere.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con suficiente VRAM para el codificador de vision.
- Opciones de despliegue: implementacion PyTorch propia incluida en el repositorio (`run.py`), con `torch`, `safetensors`, `huggingface_hub` y `tokenizers>=0.23.2`; para imagen, `transformers>=4.51` y `pillow`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| MP-02-500M-Chat-Preview | 497,9M | 4.096 | to-be-decided | Transformer con bucles, multimodal, tool calling; media de 46,51% en siete tareas |
| MP-02-500M-Preview (base) | 497,9M | 4.096 | to-be-decided | Checkpoint base del mismo autor, media de 46,00% |
| Alternativas de ~500M | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se han publicado comparaciones con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Calidad de razonamiento baja: la media de siete tareas ronda el 46%, con WinoGrande y ARC-Easy por debajo del checkpoint base.
- Fallos documentados en generacion de pares pregunta-respuesta, errores aritmeticos y repeticion de exposicion en roleplay de tres turnos.
- Vision muy limitada: 1/6 en el diagnostico de color y OCR, con respuestas incorrectas sistematicas.
- El tool calling requiere un harness externo; el CLI solo genera una respuesta y no ejecuta herramientas.
- Cobertura linguistica reducida a ingles, polaco y frances; no se documenta espanol.
- Licencia pendiente de decision ("to-be-decided"), lo que impide confirmar el uso comercial.
- Riesgo de alucinacion y de respuestas inconsistentes segun el modo de esfuerzo (`low`, `medium`, `off`).
- Modelo de research preview con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa.
- No hay informacion sobre cuantizaciones ni sobre rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MP-02-500M-Chat-Preview
- Modelo base: https://huggingface.co/Manprot/MP-02-500M-Preview
- Codificador de vision SigLIP2: https://huggingface.co/google/siglip2-base-patch16-384
- Resultados de evaluacion: eval_results.json (incluido en el repositorio del modelo)
