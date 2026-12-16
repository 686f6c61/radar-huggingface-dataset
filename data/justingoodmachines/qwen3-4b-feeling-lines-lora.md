# JustinGoodMachines/qwen3-4b-feeling-lines-lora

## Resumen

`JustinGoodMachines/qwen3-4b-feeling-lines-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario JustinGoodMachines para la White Circle Halo Competition. No es un modelo independiente: es un ajuste fino ligero (rank 16, alpha 32) que modifica el comportamiento generativo del base en una tarea muy concreta, la redaccion de lineas breves de respuesta emocional ("feeling lines") ordenadas por intensidad, a partir de notas del usuario.

El adaptador se entrena con SFT sobre el dataset `JustinGoodMachines/feeling-lines-sft` (3885 filas) y se evalua con un juez externo (`google/gemma-4-12B-it`) mediante un protocolo de ordenacion por fuerza emocional. El resultado principal es una mejora sustancial en esa tarea: el score de ordenacion sube de 0.5072 en el modelo base a 0.7483 en el ajustado (600 pares), manteniendo practicamente intactas las capacidades generales del base (IFEval, GSM8K, MMLU-Pro, BFCL).

Su relevancia es metodologica mas que de producto: demuestra un flujo reproducible (determinismo bit a bit, 504 de 504 tensores identicos entre ejecuciones), con evaluacion estadistica rigurosa (intervalos de confianza al 95%) y control de regresiones en tareas generales, todo sobre un modelo de 4B parametros ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-4B-Instruct-2507 tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento); contexto del base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0.3 GB) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con `lora_r=16` y `lora_alpha=32` sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`). El entrenamiento es SFT supervisado con 3885 filas, batch por dispositivo de 1, acumulacion de gradiente de 2, 2 epocas, learning rate 1e-4 con scheduler coseno, 6 pasos de warmup, `max_length=4096`, packing activado y semillas fijas (42) con determinismo completo.

El pipeline de datos es notable: las lineas candidatas se generan con modelos externos (Beam-1.0 como "teacher" para secciones de banco y GLM-5.3 como "writer" de lineas), se filtran con DeepSeek-V4.1-Flash-1017 y se evaluan con Gemma-4-12B-it como juez. La reproducibilidad esta verificada: dos ejecuciones del mismo config producen 504 de 504 tensores bit a bit iguales y las 124 perdidas por paso coinciden, con tiempos de entrenamiento de 130.8 s y 127.7 s en una NVIDIA H100 80GB HBM3. El propio autor advierte que el juez no esta validado (0.762 frente al umbral de 0.8).

## Capacidades

- Generacion de texto en ingles orientada a lineas breves de respuesta emocional, ordenadas por intensidad ("strength-order").
- Razonamiento y matematicas heredados del base: GSM8K 0.9531 tras el ajuste (frente a 0.9297 del base).
- Seguimiento de instrucciones: IFEval 0.8, identico al base.
- Tool calling / function calling: BFCL 0.95 tras el ajuste (frente a 0.9583 del base).
- Conocimiento general: MMLU-Pro 0.4679 tras el ajuste (frente a 0.475 del base).
- Capacidades multilingues: solo ingles declarado.
- Estilo controlado: elimina guiones (de 66.9% a 0.0%), punto y coma (de 0.3% a 0.0%) y puntos suspensivos (de 0.4% a 0.0%) en las lineas generadas; reduce el uso de nombres ajenos y aumenta la longitud mediana de 13.0 a 18.0 palabras.
- No se declaran capacidades de vision, audio, modo thinking ni agentes multi-paso mas alla de lo que aporta el modelo base.

## Casos de uso

- Generacion de respuestas empaticas en aplicaciones de bienestar emocional: el adaptador produce lineas breves y calibradas en intensidad a partir de una nota del usuario, con estilo consistente (sin guiones ni muletillas) y longitud mediana de 18 palabras, adecuado para interfaces de chat o diarios.
- Sistemas de recomendacion de mensajes de apoyo: dado un conjunto de lineas candidatas, el modelo puede ordenarlas por fuerza emocional, tarea en la que el ajuste mejora el score de 0.5072 a 0.7483 sobre 600 pares.
- Investigacion en evaluacion de modelos: sirve como caso reproducible de SFT con LoRA, con determinismo bit a bit y protocolo estadistico documentado, util para replicar metodologias de evaluacion con juez LLM.
- Prototipado rapido de asistentes conversacionales en ingles: al ser un adaptador de 0.3 GB sobre un base de 4B, permite iterar estilos de respuesta sin reentrenar el modelo completo y manteniendo las capacidades generales del base (GSM8K, IFEval, BFCL).
- Filtrado y curaduria de datasets de texto emocional: las comprobaciones de estilo (deteccion de guiones, nombres, proverbios, apologias) pueden reutilizarse como criterios automaticos de calidad en pipelines de datos.
- Educacion y demos de fine-tuning eficiente: el repo documenta configuracion, hashes y tiempos de entrenamiento en H100, lo que lo convierte en material didactico para cursos de PEFT y evaluacion rigurosa.
- Integracion en pipelines de generacion de contenido editorial breve: el control de estilo (sin guiones, sin punto y coma, sin puntos suspensivos) reduce la necesidad de post-procesado en textos de una o dos frases.

## Benchmarks y rendimiento

Evaluacion de ordenacion por fuerza ("strength-order eval"), juez `google/gemma-4-12B-it`:

| Conjunto | Pares | Base [IC 95%] | Fine-tuned [IC 95%] |
|---|---|---|---|
| all | 600 | 0.5072 [0.4903, 0.5247] | 0.7483 [0.7297, 0.7661] |
| eval | 300 | 0.5044 [0.4806, 0.5278] | 0.7439 [0.7172, 0.7717] |
| fresh | 300 | 0.51 [0.485, 0.5328] | 0.7528 [0.7267, 0.7772] |

Comprobacion general (capacidades del base):

| Conjunto | Items | Base | Fine-tuned | Diferencia | IC 95% |
|---|---|---|---|---|---|
| ifeval | 120 | 0.8 | 0.8 | 0.0 | [-0.0333, 0.0417] |
| gsm8k | 128 | 0.9297 | 0.9531 | 0.0234 | [0.0, 0.0547] |
| mmlu_pro | 280 | 0.475 | 0.4679 | -0.0071 | [-0.0393, 0.025] |
| bfcl | 120 | 0.9583 | 0.95 | -0.0083 | [-0.025, 0.0] |

Comprobaciones de estilo en lineas de desarrollo (1800 lineas, solo informe): guiones 66.9% base frente a 0.0% fine-tuned; punto y coma 0.3% frente a 0.0%; puntos suspensivos 0.4% frente a 0.0%; dos o mas frases 7.4% frente a 19.6%; apologias 2.1% frente a 5.7%; palabras medianas 13.0 frente a 18.0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0.3 GB; la inferencia requiere cargar el base Qwen3-4B-Instruct-2507, que en fp16 ronda los 8 GB y en cuantizacion de 4 bits puede caber en GPUs de 6-8 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100 80GB HBM3 (130.8 s y 127.7 s por ejecucion). Para inferencia no se especifican GPU concretas.
- GPU de consumo: no confirmado; por tamano del base (4B) es plausible en RTX 3090/4090 con cuantizacion, pero no hay datos en la informacion disponible.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el base; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles para inferencia; solo se documentan tiempos de entrenamiento en H100.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros adaptadores LoRA o modelos de la misma categoria. Los unicos puntos de referencia son el modelo base (`Qwen/Qwen3-4B-Instruct-2507`) y el juez (`google/gemma-4-12B-it`), cuyos resultados aparecen en las tablas de benchmarks.

| Modelo | Parametros | Contexto | Score strength-order | Licencia |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | ~4B | 4096 (entrenamiento) | 0.5072 | Apache 2.0 |
| qwen3-4b-feeling-lines-lora | Adaptador LoRA r=16 | 4096 (entrenamiento) | 0.7483 | Apache 2.0 |
| Alternativas de la misma tarea | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El juez de evaluacion no esta validado: frente a las etiquetas del lead del equipo puntuo 48 de 63 (0.762) en pares decididos, por debajo del umbral de 0.8, por lo que los scores de mejora deben interpretarse con cautela.
- El adaptador es especifico de una tarea muy concreta (lineas de respuesta emocional en ingles) y no debe esperarse que mejore otras tareas; de hecho, MMLU-Pro y BFCL muestran ligeras caidas no significativas.
- Solo soporta ingles declarado; el uso en otros idiomas no esta evaluado.
- Riesgo de alucinacion heredado del modelo base Qwen3-4B-Instruct-2507; no se han publicado evaluaciones de factualidad especificas.
- Sesgos: no se documentan analisis de sesgo en la model card; el dataset de entrenamiento proviene de modelos generadores externos (Beam-1.0, GLM-5.3) y puede heredar sus sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los modelos generadores de datos tienen sus propias licencias (GLM-5.3 con licencia propia, no Apache), lo que puede afectar a la redistribucion del dataset.
- Caveat de produccion: al ser un adaptador PEFT, requiere cargar el base Qwen3-4B-Instruct-2507 en la revision exacta `cdbee75f17c01a7cc42f958dc650907174af0554` para reproducir el comportamiento evaluado.
- El repo tiene 17 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/JustinGoodMachines/qwen3-4b-feeling-lines-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/JustinGoodMachines/feeling-lines-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
- Juez de evaluacion: https://huggingface.co/google/gemma-4-12B-it
