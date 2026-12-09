# eliehabib/qwen3-1.7b-localscribe-q3

## Resumen

Qwen3-1.7B Local Scribe Compact Metal Bundle (denominado internamente `q3_strip`) es una distribucion cuantizada a 3 bits del modelo Qwen/Qwen3-1.7B de Alibaba Qwen, empaquetada por eliehabib para su uso en Local Scribe, una aplicacion opcional de reescritura con IA y resumen de reuniones que se ejecuta de forma local en Apple Silicon. El paquete no es un modelo nuevo: es una conversion de pesos orientada a inferencia nativa en Metal, sin dependencia de Python, pensada para cargarse mediante memory-mapping en macOS.

El objetivo es reducir el espacio en disco y la huella de memoria del Qwen3-1.7B original manteniendo la calidad perceptible en tareas de resumen y reescritura. Para ello emplea una cuantizacion mixta por franjas (`q3_strip_g128` y `q3_strip_g64`) con preservacion exacta en Q4-G32 de los nueve tensores de atencion mas sensibles, calibrada con la importance matrix de Unsloth para Qwen3-1.7B. El resultado es un `weights.bin` de 698,4 MB, un 35,2 % menor que la variante Q4-G32 de 1.077,1 MB.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue especifico para una aplicacion y una plataforma (Apple Silicon con Metal 3.1+), no de un modelo de proposito general publicable en pipelines estandar. Su interes radica en documentar una tecnica de cuantizacion agresiva con proteccion selectiva de tensores y su rendimiento declarado en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); pesos en formato Metal de un solo buffer con franjas contiguas de 1024 pesos |
| Parametros totales | 1.700 millones (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits por franjas: `q3_strip_g128` en `gu` y `embed` atado, `q3_strip_g64` en el resto de proyecciones; Q4-G32 exacto en 9 tensores de atencion (`l.7..13.o` y `l.25..26.qkv`) |
| Idiomas soportados | no disponible (la model card menciona pruebas cualitativas en ingles, arabe y code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (buffer contiguo memory-mappable para Metal), acompanado de `index.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Esta publicacion no entrena ni ajusta el modelo: unicamente recalibra y recuantiza los pesos originales. La innovacion tecnica esta en el esquema de compresion: los pesos se organizan en franjas contiguas de 1024 valores, con grupos de cuantizacion de 128 (`q3_strip_g128`) para las proyecciones de mayor impacto (`gu` y el embedding atado) y de 64 (`q3_strip_g64`) para el resto, mientras que los nueve tensores de atencion considerados mas sensibles (`l.7..13.o` y `l.25..26.qkv`) conservan cuantizacion Q4-G32 exacta.

La calibracion de importancia utiliza la importance matrix de Unsloth para Qwen3-1.7B, lo que permite asignar el presupuesto de bits en funcion de la sensibilidad de cada tensor. No se documentan en la informacion disponible datos sobre el corpus de entrenamiento original, el volumen de tokens, ni procesos de RLHF o DPO; esos detalles corresponden a la model card de Qwen/Qwen3-1.7B, no a este paquete.

## Capacidades

- Generacion de texto y reescritura: el caso de uso declarado es la funcion "AI Rewrite" de Local Scribe.
- Resumen de reuniones: la model card reporta ~242 ms para un resumen completo de reunion en un Apple M5 Max.
- Code-switching y multilingue: se mencionan pruebas cualitativas visibles en ingles, arabe y mezcla de idiomas (10/10) y 6/6 en un conjunto de validacion no visto.
- Razonamiento y generacion de codigo: heredados de Qwen3-1.7B, aunque no se aportan evaluaciones especificas para esta cuantizacion.
- Tool calling / function calling: no disponible en la informacion proporcionada para este paquete.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada para este paquete (Qwen3 incorpora etiquetas think en su version original, pero no se confirma su comportamiento tras la cuantizacion).
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Resumen de reuniones en local: Local Scribe carga el paquete desde `~/.cache/localscribe/qwen3-compact/` y genera resumenes sin enviar audio ni transcripciones a la nube; el tamano de 698,4 MB y la carga por memory-mapping lo hacen adecuado para equipos con RAM limitada.
- Reescritura de texto en aplicaciones de escritorio macOS: la funcion "AI Rewrite" puede reescribir parrafos o correos manteniendo el contenido en el dispositivo, lo que resulta relevante para entornos con requisitos de privacidad.
- Procesamiento por lotes de transcripciones: con ~395 tok/s de decodificacion en un M5 Max, es viable resumir lotes de actas o notas de voz en una sola sesion sin GPU dedicada.
- Prototipado de asistentes de texto en Apple Silicon: sirve como modelo de referencia para validar flujos de inferencia Metal antes de escalar a modelos mayores de la familia Qwen3.
- Escenarios multilingues ligeros: las pruebas declaradas en ingles, arabe y code-switching sugieren uso en entornos de reunion con hablantes mixtos, aunque sin garantias formales de calidad por idioma.
- Despliegue en equipos sin Python: al no requerir Python, encaja en aplicaciones nativas empaquetadas para macOS que necesiten un modelo de texto embebido de baja huella.

## Benchmarks y rendimiento

La model card unicamente aporta metricas de rendimiento en hardware Apple y resultados cualitativos internos, no benchmarks academicos estandar.

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de decodificacion | ~395 tok/s | Apple M5 Max, Metal 3.1+ |
| Resumen completo de reunion | ~242 ms | Apple M5 Max, Metal 3.1+ |
| Calidad visible EN/arabe/code-switching | 10/10 | Evaluacion cualitativa del autor |
| Conjunto de validacion no visto | 6/6 | Evaluacion cualitativa del autor |
| Reduccion de tamano vs Q4-G32 | -35,2 % | 698,4 MB frente a 1.077,1 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el `weights.bin` ocupa 698,4 MB; con overhead de runtime y cache KV, se puede ejecutar en equipos con varios GB de memoria unificada, aunque no se especifica el minimo exacto.
- GPU recomendadas: exclusivamente Apple Silicon con Metal 3.1 o superior; la model card cita un Apple M5 Max como referencia.
- Compatibilidad con GPU de consumo: no esta pensado para GPUs NVIDIA o AMD; el formato es especifico de Metal.
- Opciones de despliegue: Local Scribe (carga directa de `weights.bin`, `index.json` y `tokenizer.json`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~395 tok/s de decodificacion y ~242 ms por resumen de reunion en M5 Max, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Local Scribe q3 (este) | 1,7 B | no disponible | 3 bits mixto + Q4-G32 selectivo | Apache 2.0 | Solo Metal / Local Scribe |
| Qwen/Qwen3-1.7B (original) | 1,7 B | no disponible | BF16/FP16 | Apache 2.0 | Multiples runtimes (Transformers, vLLM, llama.cpp) |
| Qwen3-1.7B en GGUF (Q4_K_M tipico) | 1,7 B | no disponible | 4 bits | Apache 2.0 | llama.cpp, Ollama, LM Studio |
| Qwen3-1.7B en MLX (4 bits) | 1,7 B | no disponible | 4 bits | Apache 2.0 | Apple Silicon via MLX |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de este paquete frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Ambito de plataforma restringido: los pesos estan empaquetados para Metal y Local Scribe; no son portables a otros runtimes sin reconversion.
- Cuantizacion agresiva a 3 bits: aunque se protegen nueve tensores de atencion en Q4-G32, la perdida de calidad en tareas distintas al resumen y la reescritura no esta evaluada de forma independiente.
- Evaluacion cualitativa no reproducible: los resultados 10/10 y 6/6 provienen del autor y no se acompanan de conjuntos de prueba publicos ni metodologia detallada.
- Riesgo de alucinacion: inherente a los modelos de 1,7 B de parametros, especialmente en resumenes de reuniones largas o con terminologia especializada.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-1.7B.
- Idiomas: la model card solo menciona pruebas en ingles, arabe y code-switching; no hay listado oficial de idiomas soportados para este paquete.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la importance matrix de Unsloth empleada en la calibracion.
- Contexto: no se especifica la longitud de contexto efectiva tras la conversion, un dato critico para resumenes de reuniones largas.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eliehabib/qwen3-1.7b-localscribe-q3
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Proyecto Local Scribe: no disponible en la informacion proporcionada
- Importance matrix de Unsloth para Qwen3-1.7B: no disponible enlace directo en la informacion proporcionada
- Paper o blog tecnico del empaquetado: no disponible
