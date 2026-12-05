# MishraJi1204/signoff-4b-dpo

## Resumen

Signoff-4B-DPO es un modelo de lenguaje de 4.000 millones de parametros especializado en generacion y depuracion de codigo RTL (SystemVerilog y Verilog) para flujos de trabajo VLSI. Lo desarrolla el usuario MishraJi1204 y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se aplica un proceso de ajuste fino supervisado (SFT) seguido de optimizacion por preferencias (DPO). Su proposito es actuar como copiloto de signoff en entornos aislados (air-gapped), donde no es posible enviar codigo de diseno a APIs en la nube por motivos de confidencialidad.

El modelo esta disenado para ejecutarse en una GPU de consumo de 8 GB, ocupando aproximadamente 5,1 GB de VRAM con una ventana de contexto de 65K tokens a traves de Ollama. El autor reporta mejoras sustanciales frente al modelo base en tareas de generacion RTL verificado por ejecucion: reduce un 51,2% los errores de compilacion con `iverilog -g2012` y multiplica por 2,25 el Pass@1 en el benchmark NVIDIA CVDP (302 problemas).

Es relevante porque aborda un nicho poco cubierto por los modelos generalistas: la sintaxis y semantica de Verilog/SystemVerilog, las restricciones de sintetizabilidad y las convenciones de herramientas EDA. Al publicarse bajo licencia Apache 2.0 y con soporte para Ollama y GGUF, permite integracion local sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.000 millones (aproximado, segun nombre y modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 65K tokens (via Ollama, segun model card) |
| Tipos de cuantizacion | GGUF (soporte Ollama); otros no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del base Qwen3.5-4B. El autor no detalla en la model card la composicion del dataset de SFT ni el volumen de tokens empleado, pero si especifica el pipeline de entrenamiento: ajuste fino supervisado seguido de DPO (Direct Preference Optimization) sobre pares de preferencias orientados a calidad de codigo RTL. La especializacion se centra en SystemVerilog y Verilog, con enfasis en tareas de completado, especificacion-a-RTL, modificacion, lint/QoR y depuracion.

Una innovacion destacable es el control de fuga de datos (zero-leakage verification): cada objetivo de entrenamiento pasa por un filtro (`verify_rtl_dataset.py`) que compila con `iverilog -g2012 -tnull`, opcionalmente valida con `Verilator -Wall` y aplica una lista de bloqueo de modulos y prompts del benchmark CVDP. El autor afirma que esto garantiza un 0% de contaminacion de benchmarks, lo que refuerza la validez de los resultados reportados.

## Capacidades

- Generacion de codigo SystemVerilog y Verilog sintetizable (FIFOs, maquinas de estado, modulos parametrizados).
- Completado de codigo RTL a partir de especificaciones en lenguaje natural (Spec-to-RTL).
- Modificacion y refactorizacion de modulos RTL existentes.
- Depuracion de errores de compilacion y simulacion (analisis de mensajes de `iverilog` y Verilator).
- Tareas de lint y quality-of-results (QoR).
- Razonamiento multi-paso orientado a flujos de signoff.
- Ejecucion local air-gapped mediante Ollama y GGUF, sin llamadas a servicios externos.
- Interfaz CLI (`signoff_cli.py`) con integracion en contenedores Docker de simulacion (por ejemplo `nvidia/cvdp-sim`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de RTL en entornos air-gapped: el modelo se ejecuta en local sobre una GPU de 8 GB y evita enviar propiedad intelectual de diseno a APIs externas, algo critico en empresas de semiconductores con politicas estrictas de confidencialidad.
- Completado de modulos parametrizados: a partir de un prompt como "Write a parameterized sync FIFO", el modelo produce un `.sv` compilable mediante el CLI incluido, reduciendo el tiempo de arranque de bloques comunes.
- Correccion de errores de compilacion: dado un log de `iverilog -g2012`, el modelo propone parches que reducen un 51,2% los fallos de compilacion segun el autor, util en bucles de desarrollo rapido.
- Especificacion-a-RTL en flujos de diseno: convierte descripciones de comportamiento en modulos SystemVerilog, con un Pass@1 del 23,08% en la categoria cid003 de CVDP, el doble que el base.
- Integracion en CI/CD de verificacion: el CLI puede invocar contenedores Docker de simulacion para validar automaticamente el RTL generado antes de fusionar cambios.
- Asistencia en tareas de lint y QoR: el modelo aborda la categoria cid007 de CVDP (12,50% frente al 7,50% del base), ayudando a detectar problemas de estilo y calidad.
- Formacion y prototipado docente: al caber en GPUs de consumo y ser Apache 2.0, sirve para laboratorios de diseno digital donde se quiere un asistente local sin coste de API.

## Benchmarks y rendimiento

Resultados reportados por el autor (verificados por ejecucion):

| Benchmark | Base qwen3.5:4b | signoff-4b-dpo | Ganancia |
|---|---:|---:|---:|
| Signoff-Bench-60 (n=60) | 35,00% | 93,33% | +58,33 pp (2,67x) |
| VerilogEval-v2 (n=156) | 27,56% | 48,72% | +21,16 pp (1,77x) |
| NVIDIA CVDP Pass@1 (n=302) | 7,95% | 17,88% | +9,93 pp (2,25x) |
| NVIDIA CVDP Medium (n=140) | 2,14% | 9,29% | +7,15 pp (4,33x) |

Desglose por categoria en NVIDIA CVDP:

| Categoria | Base | signoff-4b-dpo | Delta |
|---|---:|---:|---:|
| cid002 Completion (n=94) | 4,26% | 18,09% | +13,83 pp (4,25x) |
| cid003 Spec-to-RTL (n=78) | 7,69% | 23,08% | +15,39 pp (3,00x) |
| cid004 Modification (n=55) | 9,09% | 14,55% | +5,46 pp (1,60x) |
| cid007 Lint/QoR (n=40) | 7,50% | 12,50% | +5,00 pp (1,67x) |
| cid016 Debugging (n=35) | 17,14% | 17,14% | 0,00 pp |

Errores de compilacion (`iverilog -g2012`): el base registra 213 fallos sobre 342 ejecuciones; signoff-4b-dpo registra 104, una reduccion del 51,2%. La relacion victorias/regresiones en simulacion RTL es de 48 a 8 (6:1).

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,1 GB con la cuantizacion usada por el autor en Ollama.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor cita explicitamente una GPU de 8 GB. Para mayor throughput, A100 o H100 no son necesarias pero acelerarian la inferencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: Ollama (via `ollama create` con el Modelfile incluido), llama.cpp por el formato GGUF, y transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto: 65K tokens en la configuracion Ollama documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signoff-4b-dpo | 4B | 65K (Ollama) | RTL SystemVerilog/Verilog | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Generico | Apache 2.0 | Hugging Face |
| Modelos RTL especializados de mayor tamano | no disponible | no disponible | RTL | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos RTL especializados en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base Qwen3.5-4B, frente al que signoff-4b-dpo mejora entre 1,6x y 4,3x segun la categoria de CVDP.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El rendimiento absoluto en benchmarks es modesto: 17,88% de Pass@1 en CVDP y 48,72% en VerilogEval-v2, por lo que no sustituye a un ingeniero de verificacion.
- La categoria de depuracion (cid016) no mejora respecto al base (17,14% en ambos), lo que indica una limitacion concreta en tareas de debugging.
- Riesgo de alucinacion en APIs de SystemVerilog poco comunes y en restricciones de sintetizabilidad especificas de cada herramienta EDA.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad; los benchmarks son autoinformados por el autor.
- El repositorio aparece con tamano de 0,0 GB, lo que sugiere que los pesos podrian no estar subidos o que la medicion es preliminar; conviene verificar antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre correccion del RTL generado; todo codigo debe pasar verificacion formal y simulacion antes de sintetizar.
- El contexto de 65K depende de la configuracion de Ollama; en transformers el limite efectivo puede diferir.
- No se documentan sesgos especificos mas alla de los heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/MishraJi1204/signoff-4b-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- NVIDIA CVDP (benchmark citado): no disponible en la informacion proporcionada
- VerilogEval-v2 (benchmark citado): no disponible en la informacion proporcionada
- Repositorio del CLI `signoff_cli.py`: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
