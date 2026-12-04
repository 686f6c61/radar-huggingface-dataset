# MishraJi1204/signoff-120b-v1-lora

## Resumen

Signoff-120B-v1 es un adaptador LoRA de bajo rango para el modelo base `gpt-oss-120b`, especializado en el diagnostico y la reparacion de errores en codigo RTL escrito en Verilog-2001 sintetizable. Lo publica el usuario MishraJi1204 bajo licencia Apache 2.0 y esta pensado para integrarse en flujos de diseno de hardware y herramientas EDA, donde la correccion automatica de modulos RTL es una tarea repetitiva y costosa.

El adaptador se entrena sobre pares sinteticos de depuracion de Verilog, filtrados con `iverilog -Wall -g2001` para garantizar que las correcciones no introduzcan advertencias, no contengan SystemVerilog no soportado y no sean parches triviales o nulos. El resultado es un adaptador pequeno (r=4, alpha=8) que modifica unicamente las proyecciones `q_proj` y `v_proj` del modelo base, lo que reduce el coste de almacenamiento y de entrenamiento.

La relevancia actual del modelo reside en su nicho: la depuracion de RTL es una tarea donde los modelos generalistas fallan con frecuencia por mezclar dialectos de Verilog o generar fixes que no compilan. Signoff-120B-v1 se presenta como una alternativa especializada, con un benchmark propio (Signoff-Bench-60) y un pipeline de datos reproducible publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base `gpt-oss-120b`; rango r=4, alpha=8, modulos objetivo `q_proj` y `v_proj` |
| Parametros totales | no disponible (depende del modelo base `gpt-oss-120b`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento se centra en codigo Verilog-2001) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango `r=4` y `alpha=8`, aplicada exclusivamente a las proyecciones de atencion `q_proj` y `v_proj` del modelo base `gpt-oss-120b`. Esto implica que el adaptador es extremadamente ligero en terminos de parametros entrenables y que no altera el resto de pesos del modelo base. El entrenamiento se realizo durante 1 epoch con una tasa de aprendizaje de `3e-5`, usando la plataforma Adaption AutoScientist.

Los datos de entrenamiento son pares sinteticos de depuracion de Verilog-2001, filtrados con `iverilog -Wall -g2001` bajo criterios estrictos: cero advertencias, ausencia de construcciones SystemVerilog y ausencia de correcciones nulas o triviales. El autor reporta un Win Rate de 50.24% en la evaluacion AutoScientist a lo largo de 3 iteraciones y una perdida de evaluacion de 1.57. No se detalla el volumen total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Diagnostico de errores en modulos RTL escritos en Verilog-2001 sintetizable.
- Reparacion de codigo Verilog-2001 con correcciones que pasan `iverilog -Wall -g2001` sin advertencias.
- Generacion de parches que evitan la introduccion de construcciones SystemVerilog no soportadas.
- Razonamiento sobre codigo de hardware y estructuras de diseno digital (modulos, senales, temporizacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento se centra en codigo, no en lenguaje natural multilingue.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Depuracion automatica en CI de RTL: integrar el adaptador en un pipeline que, ante un fallo de `iverilog` o de sintesis, genere un parche candidato en Verilog-2001 y lo valide automaticamente antes de proponerlo al ingeniero.
- Asistente de revision de codigo de hardware: revisar pull requests de modulos RTL y senalar errores de sintaxis, advertencias de `iverilog` y usos accidentales de SystemVerilog en proyectos que exigen Verilog-2001 estricto.
- Migracion de codigo legacy: ayudar a corregir modulos antiguos que no compilan con herramientas modernas, manteniendo el dialecto Verilog-2001.
- Formacion de ingenieros de diseno: generar ejemplos de bugs y sus correcciones para materiales docentes o ejercicios de verificacion.
- Pre-sintesis en flujos EDA: detectar y corregir problemas antes de lanzar la sintesis, reduciendo iteraciones costosas en herramientas comerciales.
- Generacion de tests de regresion: a partir de un bug corregido, producir casos de prueba que verifiquen que la correccion no rompe el comportamiento del modulo.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| AutoScientist Win Rate | 50.24% (3/3 iteraciones) |
| Eval Loss | 1.57 |
| Benchmark propio | Signoff-Bench-60 (conjunto held-out) |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Tampoco se ofrecen resultados detallados por categoria en Signoff-Bench-60.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `gpt-oss-120b`, que por su tamano requiere despliegue en multiples GPU o cuantizacion agresiva.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base de 120B excede la capacidad de GPUs de consumo en precision completa.
- Cabe en consumer GPU: el adaptador en si es minimo, pero el modelo base de 120B no cabe en GPUs de consumo sin cuantizacion y offloading.
- Opciones de despliegue: el adaptador es compatible con PEFT; se puede cargar sobre el modelo base con la libreria `peft` y servir con frameworks que soporten PEFT (vLLM, TGI, etc.), aunque no se detallan configuraciones probadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables especializados en depuracion de Verilog-2001 con la misma formulacion (adaptador LoRA sobre `gpt-oss-120b`).

## Limitaciones y advertencias

- El adaptador solo modifica `q_proj` y `v_proj` con rango r=4, lo que limita su capacidad de adaptacion frente a ajustes completos o LoRA de mayor rango.
- El entrenamiento se realizo durante 1 sola epoch; no se reporta validacion sobre dominios distintos al sintetico.
- El Win Rate de 50.24% en AutoScientist sugiere una mejora modesta y cercana al azar en esa metrica, por lo que conviene validar en el benchmark propio antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir correcciones plausibles pero incorrectas; es imprescindible validar cada parche con `iverilog` u otra herramienta EDA.
- Limitado a Verilog-2001: no se debe esperar soporte fiable de SystemVerilog, VHDL ni otros dialectos.
- Idiomas: no se declaran idiomas soportados; el uso esta orientado a codigo, no a documentacion en lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `gpt-oss-120b` tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0.0 GB y 20 descargas, lo que indica un modelo reciente y con poca validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MishraJi1204/signoff-120b-v1-lora
- Codigo y pipeline: https://github.com/srajanbuilds/signoff
- Benchmark Signoff-Bench-60: https://huggingface.co/datasets/MishraJi1204/signoff-bench-60
