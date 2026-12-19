# naiss-se/hemma-gemma-4-12b-v0.12-flow

## Resumen

Hemma Gemma-4-12B v0.12-flow es un modelo de lenguaje de 12.000 millones de parámetros desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) mediante un ajuste posterior al entrenamiento (*post-training*) sobre el checkpoint `naiss-se/hemma-gemma-4-12b-v0.8-flow`, que a su vez deriva de `google/gemma-4-12b-it`. El modelo está especializado en sueco y orientado a la generación de prosa natural en sueco cotidiano y cívico, así como a la reescritura de lenguaje administrativo (*kanslisvenska*) hacia lenguaje claro (*klarspråk*) y a la extracción controlada de JSON sin preámbulos.

La relevancia de esta versión radica en que aplica GRPO con verificación determinista (RLVR) sobre política (*on-policy*) con un anclaje KL fuerte (`beta = 0.12`, `flow_weight = 0.20`) respecto a `v0.8-flow`, sin SFT fuera de política. Con ello busca recuperar la voz sueca cálida y fundamentada de `v0.8-flow` —eliminando la deriva hacia clichés observada en `v0.10`— mientras conserva el control estricto de formato y de número de frases que introdujo la línea posterior. El entrenamiento posterior requirió 1,01 horas de GPU NVIDIA H200 en el supercomputador Berzelius (Linköping University).

Se trata de un modelo de la familia Gemma 4 con arquitectura multimodal de entrada imagen-texto (`gemma4_unified`) y pipeline declarado de `text-generation`. Sus idiomas soportados son sueco (`sv`) e inglés (`en`), y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (`gemma4_unified`), multimodal imagen-texto; detalles internos de capas y atención no disponibles |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servicio con vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (`sv`) e inglés (`en`) |
| Licencia | Gemma |
| Formato de pesos | `safetensors` (librería `transformers`); tamaño del repo 24,0 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` y de su derivado `naiss-se/hemma-gemma-4-12b-v0.8-flow`, sobre el que se aplica un ajuste posterior con **Task-Gated Flow GRPO** y verificación RLVR determinista, sin SFT fuera de política. El anclaje KL se fija en `beta = 0.12` y el peso del componente de flujo en `flow_weight = 0.20`, con una recompensa de flujo de prosa sueca cálida sin listas negras de regex. Esta configuración busca evitar tanto la rigidez de `v0.11` como la deriva hacia clichés de `v0.10`.

Los verificadores RLVR deterministas cubren: reescritura de *kanslisvenska* a *klarspråk* con control exacto o máximo de número de frases, ausencia de preámbulos y posámbulos meta, preservación factual, extracción de JSON en bruto, selección equilibrada en sueco y conocimiento cultural. Los datos de prosa de flujo proceden de prompts de sueco cotidiano y cívico (licencia `cc0-1.0`), mientras que los verificadores se publican bajo `apache-2.0`. El autor declara exclusiones explícitas: cero libros con copyright, cero sentencias judiciales no anonimizadas, cero resoluciones del Defensor del Pueblo sueco (JO), cero datos personales (PII), cero salidas de API propietarias y cero contaminación de benchmarks (EuroEval, AstridEval, MTEB).

## Capacidades

- Generación de texto en sueco e inglés, con énfasis en prosa sueca natural y matizada.
- Reescritura de lenguaje administrativo sueco (*kanslisvenska*) a lenguaje claro (*klarspråk*) con control estricto de número de frases.
- Extracción y emisión de JSON en bruto sin preámbulos ni texto meta.
- Preservación factual en tareas de reescritura verificada.
- Selección equilibrada y conocimiento cultural sueco (verificadores RLVR).
- Capacidad multimodal de entrada imagen-texto heredada de la familia Gemma 4 (`gemma4_unified`), aunque el pipeline declarado es `text-generation`.
- Conversación multi-turno (`conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM.
- No se documentan en la model card capacidades específicas de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Reescritura de textos administrativos suecos a lenguaje claro: el modelo aplica verificadores RLVR que controlan el número exacto o máximo de frases y conservan los hechos, por lo que encaja en flujos de simplificación de documentos públicos suecos.
- Extracción estructurada de datos: la emisión de JSON en bruto sin preámbulos permite integrarlo en pipelines que parsean salidas de forma determinista.
- Asistencia en redacción cívica y cotidiana en sueco: su entrenamiento con prompts de sueco cotidiano y cívico lo hace adecuado para borradores de comunicación ciudadana.
- Atención al cliente en sueco: el soporte conversacional multi-turno y el tono cálido permiten gestionar diálogos en sueco con formato controlado.
- Traducción y adaptación entre inglés y sueco: el soporte bilingüe `sv`/`en` cubre tareas de adaptación de contenido.
- Evaluación de calidad lingüística sueca: puede usarse como generador de referencia en pruebas internas de estilo y claridad (*klarspråk*), dado que el autor lo evalúa con una rúbrica específica.
- Procesamiento de documentos con imagen: la arquitectura `image-text-to-text` permite, en principio, tareas de comprensión de imágenes acompañadas de texto, aunque el pipeline declarado es de generación de texto.

## Benchmarks y rendimiento

El autor advierte que todas las cifras son internas, medidas en Berzelius (NVIDIA H200) con vLLM, y que el checkpoint no ha sido evaluado de forma independiente en leaderboards públicos.

| Benchmark / Metrica | `v0.8-flow` | `v0.12-flow` |
|---|---:|---:|
| Juicio por pares con orden intercambiado (`gemma-4-31B-it`, n = 18 prompts × 2 órdenes) | 47,2% (5W / 6L / 7T) | 52,8% (6W / 5L / 7T; media 221,9 vs 220,1 palabras; 0 CJK) |
| Sonda retenida de sueco burocrático estricto y JSON en bruto | — | 4 / 4 (100%, sin preámbulo ni charla) |
| Rúbrica *klarspråk* de 60 prompts (juez `gemma-4-31B-it`) | 96,1 / 100 (42 fallos) | 96,1 / 100 (42 fallos; *Klarspråk* 4,97, *Grammatik* 4,88, *Trohet* 4,88) |
| Rúbrica *klarspråk* de 18 prompts (juez `gemma-4-31B-it`) | 4,86 / 5 (97,1 / 100, 11 fallos) | 4,81 / 5 (96,2 / 100, 14 fallos; *Klarspråk* 5,00, *Grammatik* 4,94, *Trohet* 4,89) |
| `sv-open-data` (60 ítems verificados RLVR de Kolada y SCB) | 86,67% (52 / 60) | 86,67% (52 / 60) |
| Puerta de clichés suecos *Meningen med livet* (0 = mejor) | 0 clichés | 0 clichés (fundamentación 0,990; 0 CJK) |

El autor señala que el intervalo de confianza de Wilson al 95% para el 52,8% del juicio por pares es [31,0%, 73,6%], lo que estadísticamente supone un empate con `v0.8-flow` en prosa global. Se registran retrocesos leves en *Koncishet & flöde* (4,67 → 4,50) y *Språkkänsla* (4,83 → 4,72) en el conjunto de 18 prompts, incluida una conclusión truncada y una cita de sección incorrecta en un prompt sobre *jäv*.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el repo pesa 24,0 GB en `safetensors`, lo que orienta a un consumo en precisión nativa superior a 24 GB; el ejemplo de vLLM usa `--gpu-memory-utilization 0.90` con `--max-model-len 16384`.
- GPU recomendadas: el autor ha medido con NVIDIA H200. No se indican otras GPU probadas.
- Cabe en GPU de consumo: no disponible; no se documenta despliegue en GPU de consumo ni cuantizaciones GGUF.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card); compatible con `transformers` y con endpoints (`endpoints_compatible`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/hemma-gemma-4-12b-v0.12-flow` | ~12B | No disponible (ejemplo vLLM a 16.384) | Juicio por pares 52,8%; *klarspråk* 96,1/100 (60 prompts); 4/4 en sonda JSON | Gemma | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `naiss-se/hemma-gemma-4-12b-v0.8-flow` | ~12B | No disponible | Juicio por pares 47,2%; *klarspråk* 96,1/100 (60 prompts); 86,67% en `sv-open-data` | Gemma | Hugging Face (modelo base) |
| `google/gemma-4-12b-it` | ~12B | No disponible | No disponible en la información proporcionada | Gemma | Hugging Face (modelo base original) |

No se dispone de datos comparativos con otros modelos suecos (por ejemplo, modelos de la familia GPT-SW3) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el autor declara exclusiones de datos (libros con copyright, sentencias no anonimizadas, resoluciones del JO, PII, salidas de API propietarias), lo que reduce ciertos sesgos pero no los elimina.
- Riesgo de alucinación: no cuantificado; en la evaluación de 18 prompts se detectó una cita de sección incorrecta en un prompt sobre *jäv* y una conclusión truncada.
- Limitaciones de contexto e idioma: longitud de contexto no especificada en la model card; el ejemplo de vLLM limita a 16.384 tokens. El modelo está orientado a sueco e inglés; no se documenta soporte de otros idiomas.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso asociadas a dicha licencia; deben revisarse antes de uso comercial.
- Caveats para producción: las métricas son internas y no han sido verificadas por terceros; el intervalo de confianza del juicio por pares indica empate estadístico con `v0.8-flow`; los retrocesos en *Koncishet & flöde* y *Språkkänsla* deben considerarse en tareas que prioricen concisión y naturalidad.
- El modelo es un ajuste posterior de 1,01 horas de H200 sobre `v0.8-flow`; no es un modelo preentrenado desde cero y hereda las limitaciones de la familia Gemma 4.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos con menos VRAM.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa en leaderboards públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.12-flow
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8-flow
- Modelo original de Google: https://huggingface.co/google/gemma-4-12b-it
- NAISS: https://www.naiss.se
- Supercomputador Berzelius (Linköping University): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
