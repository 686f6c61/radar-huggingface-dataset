# marinarosa/caipirinha-1.2

## Resumen

Caipirinha-1.2 es un adaptador LoRA (PEFT) publicado por el usuario marinarosa sobre el modelo base `openbmb/MiniCPM5-1B`. Su objetivo concreto es destilar salidas de herramientas de agentes de programación (tool outputs verbosas) en resúmenes JSON breves, anclados al contenido original y restringidos por un esquema (`json_schema`). No es un modelo independiente: requiere cargar el adaptador junto con el checkpoint de MiniCPM5-1B fijado en el commit `ac83f813ba7da263c51a9f3ec37c2072597e54af`.

El adaptador tiene rango `r=32`, `alpha=64` y 22,4 millones de parámetros entrenables. Se construye sobre la versión anterior `marinarosa/caipirinha-1B` mediante una época adicional de supervised fine-tuning con replay suave (`lr=5e-5`, 122 pasos, `precompact=True`), mezclando datos sintéticos de replay, registros internos de investigación depurados y ejemplos deterministas de estilo real.

Su relevancia práctica radica en que aborda un cuello de botella habitual en pipelines de agentes: el contexto se satura con salidas largas de herramientas (logs de compilación, trazas de test, diffs). Caipirinha-1.2 comprime esas salidas entre 5,8x y 6,3x con JSON válido en el 100 % de los casos del conjunto sintético y mejora la precisión de estado y el anclaje frente a la versión 1B en el conjunto real retenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MiniCPM5-1B |
| Parámetros totales | 22,4 M entrenables en el adaptador; parámetros del modelo base no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Versión GGUF `Q5_K_M` disponible en `marinarosa/caipirinha-1.2-GGUF`; otras no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en el repositorio hermano |
| Rango LoRA / alpha | `r=32`, `alpha=64` |
| Repositorio | 0,1 GB, librería `peft` |
| Modelo base | `openbmb/MiniCPM5-1B` (commit `ac83f813ba7da263c51a9f3ec37c2072597e54af`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango insertado sobre MiniCPM5-1B, un modelo transformer de 1B parámetros del proyecto MiniCPM de OpenBMB. La arquitectura interna del base (número de capas, atención, contexto máximo, datos de preentrenamiento) no se detalla en la información disponible; lo único confirmado es el commit exacto del checkpoint base usado para el entrenamiento.

El proceso de entrenamiento parte de `marinarosa/caipirinha-1B` y aplica una época de supervised fine-tuning con replay suave: tasa de aprendizaje `5e-5`, 122 pasos y opción `precompact=True`. La mezcla de datos combina ejemplos sintéticos de replay, registros de investigación internos depurados y ejemplos deterministas de estilo real. No se indica uso de RLHF ni DPO. El objetivo de entrenamiento es la generación de JSON estructurado y anclado; las etiquetas `tool-output`, `log-distillation` y `structured-output` del repositorio confirman ese enfoque.

## Capacidades

- Generación de JSON estrictamente válido conforme a un esquema (`json_schema`).
- Compresión de salidas largas de herramientas de agentes de código (logs, trazas, diffs) en resúmenes estructurados.
- Anclaje (grounding): el modelo cita hechos presentes en la entrada, con métricas de grounding reportadas.
- Clasificación de estado (`status`) dentro del JSON de salida.
- Salida determinista en formato, apta para pipelines que parsean el resultado.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni razonamiento extendido; el propósito del adaptador es consumir salidas de herramientas, no invocarlas.
- Soporte multilingüe limitado a inglés.

## Casos de uso

- Compresión de logs de compilación en agentes de código: el adaptador recibe la salida verbosa de un compilador o linter y devuelve un JSON con estado, errores críticos y referencias ancladas, reduciendo el tamaño del contexto entre 5,8x y 6,3x según las métricas publicadas.
- Resumen de trazas de tests en CI/CD: en un pipeline que ejecuta suites largas, el modelo transforma la salida de pytest o similar en un objeto JSON con `status` y hechos críticos, apto para decisiones automáticas de promoción o bloqueo.
- Precompactación de contexto en agentes conversacionales: antes de superar el límite de contexto, el pipeline pasa el historial de herramienta por el adaptador y guarda el resumen JSON anclado en lugar de la salida completa.
- Extracción estructurada de errores para monitorización: el JSON resultante se indexa en un sistema de observabilidad, permitiendo agregar fallos por tipo y estado con precisión del 97,9 % en el conjunto sintético.
- Generación de informes de incidentes: el modelo produce un resumen anclado de la salida de herramientas de diagnóstico, reduciendo riesgo de alucinación (0 % en el conjunto real retenido) frente a pedir el resumen a un modelo generalista.
- Normalización de salidas de herramientas heterogéneas: al forzar `json_schema`, los consumidores aguas abajo reciben siempre el mismo formato independientemente del comando ejecutado, lo que simplifica el parseo en producción.

## Benchmarks y rendimiento

Evaluación one-shot con `Q5_K_M`, `max_tokens=1280`, `repeat_penalty=1.05` y `json_schema`.

Conjunto sintético `locked_test` (n = 240, semilla única 42):

| Métrica | Caipirinha-1B | Caipirinha-1.2 |
|---|---|---|
| JSON estricto válido | 100,00 % | 100,00 % |
| Precisión de estado | 96,67 % | 97,92 % |
| Grounding estricto | 98,33 % | 99,58 % |
| Alucinaciones de unidades | 6 | 1 |
| Contaminación de artefactos | 1 | 0 |
| Recuerdo de hechos críticos | 77,25 % | 76,63 % |
| Compresión mediana | 6,12x | 6,29x |

Conjunto real retenido (n = 20, split local privado):

| Métrica | Caipirinha-1B | Caipirinha-1.2 |
|---|---|---|
| JSON estricto válido | 90,00 % | 95,00 % |
| Precisión de estado | 45,00 % | 65,00 % |
| Grounding estricto | 50,00 % | 80,00 % |
| Tasa de alucinación | 15,00 % | 0,00 % |
| Alucinaciones de unidades | 4 | 0 |
| Contradicciones de estado | 6 | 3 |
| Recuerdo de hechos críticos | 48,24 % | 51,48 % |
| Compresión mediana | 4,47x | 5,82x |

No hay comparativas con modelos externos al proyecto publicadas en la información disponible.

## Requisitos de hardware

- Modelo base de 1B parámetros: inferencia viable en GPU de consumo (8 GB VRAM o menos con cuantización de 4-5 bits) y también en CPU con la versión GGUF `Q5_K_M`.
- El adaptador LoRA añade 22,4 M de parámetros, lo que supone una carga despreciable en memoria frente al base.
- El repositorio hermano `marinarosa/caipirinha-1.2-GGUF` permite uso con `llama.cpp` en CPU o en GPU de consumo.
- Despliegue recomendado: `llama.cpp` u Ollama para entornos ligeros; vLLM o TGI no están documentados como soportados con adaptadores PEFT en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada; la referencia natural es la versión anterior del propio proyecto:

| Modelo | Base | Licencia | JSON válido (real) | Grounding (real) | Estado |
|---|---|---|---|---|---|
| Caipirinha-1B | MiniCPM5-1B | Apache-2.0 | 90,00 % | 50,00 % | Disponible |
| Caipirinha-1.2 | MiniCPM5-1B | Apache-2.0 | 95,00 % | 80,00 % | Disponible |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluación con una sola semilla (`seed=42`); los deltas pueden variar en otras ejecuciones.
- El conjunto real retenido es muy pequeño (n = 20); el propio autor advierte de tratarlo como dirección, no como garantía, y recomienda usar los intervalos de confianza bootstrap del repositorio de código.
- Los registros reales usados en entrenamiento son privados y no se incluyen, por lo que no hay reproducibilidad completa del conjunto de entrenamiento.
- Solo inglés: no hay evidencia de comportamiento en castellano ni otros idiomas.
- El recuerdo de hechos críticos es moderado (51,48 % en real), lo que limita su uso cuando la exhaustividad de la extracción es crítica.
- En el conjunto real, la precisión de estado es del 65 %, con 3 contradicciones de estado; no es fiable como clasificador de estado por sí solo.
- No es un modelo autónomo: requiere el base MiniCPM5-1B en el commit indicado; usar otra revisión puede degradar el comportamiento.
- La licencia Apache-2.0 del adaptador es permisiva, pero el uso comercial debe evaluarse junto con los términos del modelo base y de los datos subyacentes (algunos de los cuales son privados).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/marinarosa/caipirinha-1.2
- Versión GGUF: https://huggingface.co/marinarosa/caipirinha-1.2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Código, notebooks y scripts de evaluación: https://github.com/amphetamarina/caipirinha-1
