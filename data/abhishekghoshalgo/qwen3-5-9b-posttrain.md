# Abhishekghoshalgo/qwen3.5-9b-posttrain

## Resumen

`qwen3.5-9b-posttrain` es un checkpoint de razonamiento derivado de Qwen/Qwen3.5-9B (8.953.803.264 parametros) publicado por el usuario Abhishekghoshalgo. No es un modelo entrenado desde cero, sino el resultado de un pipeline de post-entrenamiento en cuatro etapas sobre el modelo base: un ajuste fino supervisado (SFT) de arranque en frio, dos adaptadores especialistas entrenados con SAPO (una variante de GRPO), una fusion en espacio de pesos mediante TIES ortogonalizado, y un pulido final con SAPO de dominio mixto. El objetivo declarado es mejorar el razonamiento matematico y logico del modelo base manteniendo la distribucion de salida proxima al original.

El autor reporta un 70,1% de pass@1 agregado sobre 964 prompts no vistos en nueve benchmarks de matematicas y logica, con 32.768 tokens maximos de salida, y un coste de computo declarado de aproximadamente 34,61 dolares en GPU Modal L40S/A100. Ademas, publica pesos ya fusionados en GGUF Q4_K_M (5,24 GiB) junto con un drafter de difusion por bloques (DFlash) alineado a vocabulario, con el que afirma alcanzar 132,06 tok/s en una T4 gratuita de Colab.

La relevancia practica del artefacto esta menos en el modelo en si que en el paquete completo: adaptadores PEFT por etapa, barridos de fusion reproducibles, comprobacion de divergencia KL frente al base y recetas de servicio con decodificacion especulativa en llama.cpp. Todo se distribuye bajo licencia Apache 2.0. El modelo esta etiquetado solo para ingles y su tamano lo situa en la franja de 9B, apta para GPU de consumo con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B); el autor no detalla variantes internas |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de evaluacion y de servicio reportada) |
| Tipos de cuantizacion | Q4_K_M publicada; adaptadores PEFT en precision de entrenamiento; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF (Q4_K_M del modelo fusionado y del drafter DFlash) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 7,6 GB |
| Drafter asociado | z-lab/Qwen3.5-9B-DFlash, block=16, GGUF 730,5 MiB |
| Rangos LoRA | r=96 (apilado final, 128 tensores); r=32, alpha=64 en adaptadores especialistas |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-9B y anade un pipeline de post-entrenamiento documentado etapa por etapa. La etapa 1 es un SFT de arranque en frio sobre DeepMath-103K (checkpoint-157) para alinear el formato de razonamiento. La etapa 2 entrena dos adaptadores especialistas con SAPO: uno de matematicas (70 pasos, r=32, alpha=64) y otro de logica (16 pasos, r=32, alpha=64), sobre datos que incluyen DAPO-Math-17k-Processed, SynLogic y Skywork-OR1-RL-Data. La etapa 3 fusiona ambos adaptadores en espacio de pesos con TIES ortogonalizado, con barrido de hiperparametros y ganador w=0,5/0,5 y d=0,6; el autor declara que esta fusion elevo la exactitud media de validacion de 41,67% a 66,67% sin pasos adicionales de GPU. La etapa 4 aplica un pulido SAPO de dominio mixto de 24 pasos (r=96) que da lugar al checkpoint final.

Como control de calidad se publica una comprobacion de divergencia KL de vocabulario completo frente al base sobre 32 secuencias: media de 2,5787 nats y maximo por secuencia de 4,0364 nats. El paquete incluye ademas un drafter DFlash de difusion por bloques alineado al vocabulario, pensado para decodificacion especulativa en llama.cpp (b12774 o superior) con `--spec-type draft-dflash` y `--draft-max 16`. No se especifica en la informacion disponible el volumen total de tokens de entrenamiento ni la composicion exacta de las mezclas por etapa.

## Capacidades

- Generacion de texto y razonamiento encadenado en modo "thinking" con hasta 32.768 tokens de salida, segun la configuracion de evaluacion del autor.
- Razonamiento matematico de competicion: aritmetica escolar, problemas tipo MATH, AIME y Putnam.
- Razonamiento logico con restricciones: problemas de satisfaccion de restricciones tipo ZebraLogic.
- Generacion de codigo: no se documenta de forma especifica ni se evalua en los benchmarks publicados.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el formato de razonamiento largo es compatible con flujos multi-paso, pero sin garantias declaradas.
- Capacidades multilingues: limitadas a ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales: decodificacion especulativa con drafter DFlash, pesos GGUF listos para llama.cpp y adaptadores PEFT por etapa reutilizables.

## Casos de uso

- Tutoria y resolucion de problemas matematicos: el modelo esta ajustado sobre DeepMath y datos tipo DAPO, por lo que es adecuado para generar soluciones paso a paso de problemas de secundaria y competicion, con la salvedad de verificar el resultado final.
- Verificacion de razonamiento logico en pipelines de datos: su rendimiento en ZebraLogic (70% pass@1 declarado) lo hace util para generar y filtrar problemas de restricciones en la construccion de datasets sinteticos.
- Servicio de bajo coste en GPU de consumo: el GGUF Q4_K_M de 5,24 GiB mas el drafter DFlash caben en 7.833 MiB de VRAM y permiten servir a 132 tok/s en una T4, lo que habilita prototipos y demos sin GPU de datacenter.
- Evaluacion comparativa de tecnicas de post-entrenamiento: los adaptadores por etapa, los barridos de fusion y el fichero de KL permiten reproducir el pipeline y medir el efecto de cada etapa de forma aislada.
- Generacion de cadenas de razonamiento para distillation: las completaciones largas con etiquetas think son material directo para destilar en modelos menores, siempre que se filtren por correccion.
- Experimentacion con decodificacion especulativa: el par modelo+drafter sirve como banco de pruebas para medir aceleraciones de decodificacion en llama.cpp con `draft-dflash`.
- Analisis de divergencia respecto al base: util para estudiar cuanto se desvia un post-entrenamiento agresivo del modelo original usando la metrica KL publicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (pass@1, 32.768 tokens maximos de salida, no verificados de forma independiente):

| Benchmark | Categoria | pass@1 |
|---|---|---|
| MATH-500 | Matematicas de competicion | 96,0 |
| GSM8K | Matematicas escolares | 95,0 |
| AIME 2025 | Matematicas de competicion | 66,7 |
| ZebraLogic | Satisfaccion de restricciones logicas | 70,0 |
| Putnam-AXIOM | Matematicas de investigacion | 55,0 |
| Putnam-AXIOM Variations | Matematicas de investigacion | 60,0 |
| BBEH | Big-Bench Extra Hard | 52,2 |

Agregado reportado por el autor: 70,1% pass@1 sobre 964 prompts no vistos en nueve benchmarks. Rendimiento de servicio declarado: 132,06 tok/s en Colab T4 con Q4_K_M mas DFlash, 4,4x sobre la linea base fusionada y 5,5x sobre el modo `--lora` en tiempo de ejecucion.

## Requisitos de hardware

- VRAM para el GGUF Q4_K_M: aproximadamente 5,24 GiB de pesos mas overhead de contexto; el autor reporta 7.833 MiB en uso total con contexto de 32.768 y drafter activo.
- VRAM para PEFT en transformers: los adaptadores pesan 222 MiB cada uno, pero requieren cargar el base de 9B en precision completa o semiprecision; en bf16 se estima en torno a 18 GB, por lo que no cabe en GPU de consumo de 8-16 GB sin cuantizar.
- GPU recomendadas: T4 (validada por el autor para el GGUF), L40S y A100 (usadas en el entrenamiento y la evaluacion), RTX 4090 y RTX 3090 para el GGUF con margen amplio.
- Cabe en GPU de consumo: si, en formato Q4_K_M; en precision completa o bf16 no.
- Opciones de despliegue: llama.cpp b12774 o superior con `llama-server`, `-ngl 99 -fa on -c 32768`; transformers mas peft para cargar los adaptadores apilados; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: 132,06 tok/s medidos en T4 con Q4_K_M y decodificacion especulativa; sin drafter, el autor cita una linea base de aproximadamente 30 tok/s (24 tok/s con problemas de OOM en el articulo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-posttrain | 8,95B | 32.768 | MATH-500 96,0 (declarado) | Apache 2.0 | HF, GGUF |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible en la informacion | Referencia de KL; sin cifras publicadas aqui | Apache 2.0 | HF |
| z-lab/Qwen3.5-9B-DFlash | drafter derivado | no disponible | Drafter de decodificacion especulativa | no disponible | HF |

No se dispone en la informacion proporcionada de cifras de benchmarks de los modelos comparables ni de otras alternativas de 9B, por lo que la comparacion cuantitativa queda limitada a la referencia del modelo base.

## Limitaciones y advertencias

- Resultados no verificados: todos los benchmarks proceden del model-index del autor y estan marcados como no verificados; no hay evaluacion independiente.
- Especializacion estrecha: el ajuste se centra en matematicas y logica; el rendimiento en codigo, redaccion general o dialogo no esta evaluado y puede degradarse respecto al base.
- Solo ingles: la etiqueta de idioma es `en`; no hay evidencia de calidad en castellano ni en otros idiomas.
- Divergencia respecto al base: la KL media de 2,5787 nats sobre 32 secuencias indica un desplazamiento apreciable de la distribucion, con riesgo de sobreajuste al formato de razonamiento y de repeticiones o derivas en tareas fuera de dominio.
- Riesgo de alucinacion: inherente a los modelos de razonamiento largo; las cadenas de 32K tokens pueden contener pasos plausibles pero incorrectos aunque el resultado final parezca correcto.
- Sesgos: no documentados por el autor; al ser un derivado de Qwen3.5-9B hereda los sesgos del base, sin analisis especifico publicado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento, algunos de ellos con terminos propios.
- Dependencia de herramientas: el rendimiento de 132 tok/s exige llama.cpp b12774 o superior y el drafter DFlash; otras pilas de inferencia no estan validadas.
- Madurez: 28 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo con soporte de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhishekghoshalgo/qwen3.5-9b-posttrain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Codigo de entrenamiento y verificadores: https://github.com/Codenuclei/post-train-qwen3.5-9b
- Articulo parte 1 (entrenamiento y fusion): https://bitslice.art/blog/post-training-qwen35-9b-mixrl
- Articulo parte 2 (servicio a 132 tok/s): https://bitslice.art/blog/dflash-colab-t4-132-tok-s
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset DAPO-Math-17k-Processed: https://huggingface.co/datasets/open-r1/DAPO-Math-17k-Processed
- Dataset SynLogic: https://huggingface.co/datasets/MiniMaxAI/SynLogic
- Dataset Skywork-OR1-RL-Data: https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data
