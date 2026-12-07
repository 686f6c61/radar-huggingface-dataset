# biggestlocal/hycean12B

## Resumen

Hycean 12B (V33) es un modelo de lenguaje de 11.907.350.576 parametros (~11,9 mil millones) especializado en razonamiento, desarrollado por el usuario biggestlocal y publicado bajo licencia Apache 2.0. Se construye sobre el modelo base Gemma 4 12B en su variante instruct (`unsloth/gemma-4-12b-it`) y se distribuye en formato transformers y GGUF, con una cuantizacion Q4_K_M como version de referencia para ejecucion local.

El modelo esta orientado a tres capacidades concretas: razonamiento paso a paso mediante etiquetas think, un bucle de verificacion de codigo a traves de la herramienta `execute_code` para tareas matematicas y logicas, y un mecanismo anti-alucinacion basado en etiquetas verify que le lleva a declarar desconocimiento en lugar de inventar datos. Su entrenamiento combina tecnicas de reinforcement learning (GRPO) con RS-LoRA sobre la arquitectura del modelo base.

Su relevancia practica radica en el enfoque: en lugar de competir por tamano o contexto, apuesta por reducir alucinaciones y forzar verificacion ejecutable en dominios sensibles (calculo, logica, codigo). Los idiomas declarados son turco (tr) e ingles (en), lo que limita su uso directo en castellano sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B instruct) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version principal publicada); pesos originales en safetensors |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12b-it`, un transformer denso de aproximadamente 12 mil millones de parametros. Sobre esa base, el autor aplica un ajuste fino con RS-LoRA y entrenamiento por refuerzo con GRPO (Group Relative Policy Optimization), tecnicas orientadas a mejorar el razonamiento y a moldear el comportamiento del modelo hacia la verificacion y la honestidad epistémica. El tag `imatrix` sugiere que la cuantizacion GGUF se genero con una matriz de importancia para preservar calidad en precision reducida.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo fue entrenado para emitir etiquetas think (planificacion previa a la respuesta), invocar la herramienta `execute_code` para validar calculos generando Python, y emitir etiquetas verify como bloque de comprobacion. El formato de chat es ChatML (`<|im_start|>` / `<|im_end|>`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la mezcla exacta de datos.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento paso a paso mediante etiquetas think antes de responder.
- Verificacion ejecutable de codigo: genera Python via `execute_code` para comprobar resultados matematicos y logicos.
- Mecanismo anti-alucinacion con etiquetas verify: declara desconocimiento en lugar de fabricar datos cuando no dispone de la informacion.
- Tareas matematicas y logicas con comprobacion intermedia.
- Soporte de tool calling limitado a la herramienta de ejecucion de codigo descrita; no se documenta un esquema general de function calling.
- Capacidades agenticas acotadas al bucle de verificacion de codigo; no se documentan flujos multi-agente.
- No se declaran capacidades de vision, audio ni modo thinking alternativo mas alla de las etiquetas think.

## Casos de uso

- Resolucion de problemas matematicos con verificacion: el modelo genera codigo Python para comprobar cada paso, lo que lo hace adecuado para tutoria o generacion de ejercicios resueltos donde la exactitud es critica.
- Asistencia en calculo financiero o de precios: el ejemplo de la model card (margen, descuentos, beneficio neto) ilustra el uso para calculos encadenados donde un error aritmetico seria costoso.
- Generacion de codigo con validacion: el bucle `execute_code` permite producir fragmentos de Python y comprobar su salida antes de entregarlos, util en pipelines de generacion asistida con tests automaticos.
- Atencion al cliente en turco o ingles: el mecanismo anti-alucinacion reduce el riesgo de respuestas inventadas sobre productos o politicas cuando el contexto no cubre la pregunta.
- Sistemas de preguntas y respuestas con contexto documental: las etiquetas verify permiten al modelo marcar explicitamente cuando la respuesta no esta respaldada por el contexto, lo que facilita filtrado posterior.
- Prototipado local en hardware de consumo: la version GGUF Q4_K_M permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter para pruebas de razonamiento y validacion.
- Educacion y evaluacion automatica: la combinacion de razonamiento explicito y verificacion ejecutable facilita auditar como llega el modelo a una respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para pesos, mas overhead de contexto (del orden de 26-30 GB en la practica).
- VRAM estimada en GGUF Q4_K_M: aproximadamente 7-8 GB para pesos, con margen adicional para contexto (tipicamente 9-12 GB en total).
- GPU de datacenter recomendadas para precision completa: A100 40 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: la version Q4_K_M cabe en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y, con contexto reducido, en GPUs de 12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en precision completa; transformers como via de referencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hycean 12B (V33) | ~11,9 B | no disponible | tr, en | Apache 2.0 | safetensors, GGUF |
| Gemma 4 12B IT (base) | ~12 B | no disponible | multilingue | Gemma terms | safetensors, GGUF |
| Qwen2.5 14B Instruct | ~14,7 B | 32k (tipico) | multilingue | Apache 2.0 | safetensors, GGUF |
| Mistral NeMo 12B | ~12 B | 128k | multilingue | Apache 2.0 | safetensors, GGUF |

La comparacion con Gemma 4 12B IT es la mas directa, ya que Hycean se construye sobre ella y anade comportamiento de razonamiento y verificacion. Frente a Qwen2.5 14B y Mistral NeMo 12B, Hycean no compite en cobertura multilingue (solo tr/en) ni en contexto documentado, sino en el sesgo hacia verificacion y anti-alucinacion. No hay datos de rendimiento publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Cobertura linguistica restringida a turco e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con documentos largos.
- El mecanismo anti-alucinacion y las etiquetas verify dependen de que el prompt respete el formato ChatML exacto; fuera de ese formato el comportamiento puede degradarse.
- El bucle `execute_code` requiere infraestructura de ejecucion de codigo aislada; sin ella, el modelo puede emitir llamadas a herramientas que no se resuelven.
- Riesgo de alucinacion persistente en dominios fuera de matematicas y logica, pese al entrenamiento anti-alucinacion.
- Sesgos del modelo base Gemma 4 12B IT no caracterizados en la informacion disponible.
- Modelo con pocas descargas (1541) y sin evaluacion independiente publicada; conviene validarlo en el caso de uso concreto antes de produccion.
- Aunque la licencia es Apache 2.0, el modelo base Gemma puede arrastrar condiciones adicionales de uso; conviene revisar los terminos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/biggestlocal/hycean12B
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
