# mfrederico/bincode-bare-small

## Resumen

bincode-bare-small es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B desarrollado por el usuario mfrederico, orientado a una tarea muy concreta y poco convencional: arrancar una maquina RISC-V vacia y dibujar en ella escribiendo codigo maquina directamente en la memoria. No se trata de un modelo conversacional al uso, sino de un experimento de investigacion que demuestra como una capa intermedia de la red puede actuar como cabecera de escritura de instrucciones de 32 bits.

El modelo combina un adaptador LoRA de rango 32 sobre el modelo base con una cabecera de escritura y una MLP de lectura, que se entregan como ficheros separados. Su salida relevante no es texto, sino palabras de instruccion que un runner personalizado en C++ entrega a una maquina QEMU. Por ello, el modelo no produce resultados utiles en llama.cpp o transformers estandar.

Es relevante ahora como ejemplo de investigacion en el cruce entre modelos de lenguaje y generacion de codigo maquina de bajo nivel, asi como por su enfoque en el mundo demoscene. El modelo base Qwen3.5-0.8B aporta la arquitectura transformer subyacente, aunque los detalles de contexto y cuantizacion del ajuste no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con adaptador LoRA rango 32 y cabecera de escritura en la capa 12 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.000 tokens (configuracion de ejecucion indicada) |
| Tipos de cuantizacion | Q8_0 (8 bits) en GGUF; LoRA en precision completa para el adaptador |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA), GGUF (Q8_0), PyTorch (.pt para cabeceras) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer Qwen3.5-0.8B mediante un adaptador LoRA de rango 32. La innovacion principal reside en una cabecera de escritura situada en la capa 12 del decodificador que emite palabras de instruccion de 32 bits, junto con una MLP de lectura que realimenta el estado de la maquina. Esta arquitectura hibrida permite que el modelo escriba codigo maquina RV32IM directamente en la memoria de una maquina QEMU, en lugar de generar texto.

El entrenamiento se realizo desde cero con 1.500 pasos, en aproximadamente una hora sobre una GPU de 6 GB. Los datos consistieron en scripts generados automaticamente mediante `train/bare_gen.py --vary`, cada uno con un runtime de unas 115 instrucciones RV32IM escritas de forma distinta en cada ocasion (asignacion de registros, ordenacion, metodo de tabla de senos, tasa de fotogramas), seguidas de 3 a 5 efectos de pantalla completa. La precision de escritura en datos reservados (teacher-forced) alcanzo el 99,9%.

## Capacidades

- Generacion de codigo maquina RV32IM: emite palabras de instruccion de 32 bits a traves de la cabecera de escritura de la capa 12.
- Arranque de maquina RISC-V: es capaz de iniciar una maquina QEMU vacia y ejecutar codigo en ella.
- Generacion de efectos demoscene: produce secuencias de efectos de pantalla completa (escenas) sobre la maquina arrancada.
- Variabilidad en la generacion: los scripts de entrenamiento varian la asignacion de registros, el orden de instrucciones, el metodo de tabla de senos y la tasa de fotogramas.
- No soporta tool calling ni function calling en el sentido convencional.
- No soporta agentes ni razonamiento multi-paso basado en texto.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en generacion de codigo maquina: el modelo permite estudiar como una capa intermedia de un transformer puede mapear representaciones internas a instrucciones de bajo nivel, sirviendo como banco de pruebas para tecnicas de emision de codigo no textual.
- Demoscene y arte generativo de bajo nivel: se puede usar para generar efectos visuales directamente sobre una maquina RISC-V emulada, explorando la creatividad automatica en un entorno de recursos limitados.
- Ensenanza de arquitectura de computadores: el modelo y su runner permiten ilustrar el ciclo completo desde un modelo de lenguaje hasta la ejecucion de instrucciones en una maquina virtual, util en cursos de sistemas.
- Pruebas de concepto de arranque de sistemas: sirve para experimentar con la generacion automatica de secuencias de arranque (boot) en entornos emulados, aunque con las limitaciones de robustez documentadas.
- Benchmarking de tecnicas de adaptacion LoRA: al ser un caso extremo de especializacion, permite evaluar el comportamiento de LoRA de rango 32 en tareas de salida no textual.
- Prototipado rapido de demos en QEMU: con un throughput de unos 126 tokens/s en una RTX 3060, permite iterar sobre escenas generadas en tiempo casi real para fines de investigacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision de escritura en datos reservados (teacher-forced) | 99,9% |
| Throughput (RTX 3060 laptop, runner C++) | ~126 tokens/s |
| Tiempo de arranque (boot) | ~15 segundos |
| Escenas buenas (estado inicial vacio, arranque propio) | 1 de 4 (una escena posterior fallo) |
| Escenas buenas (maquina ya en marcha) | 6 de 8 |
| Escenas buenas (estado inicial vacio, arranque propio) | 5 de 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para el entrenamiento; para inferencia en Q8_0 el modelo ocupa unos 775 MB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 3060 (probada, ~126 tokens/s), cualquier GPU con al menos 6 GB de VRAM para el modelo cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas.
- Opciones de despliegue: runner C++ personalizado (`runner/bincode_run`) con soporte para QEMU; no es compatible con vLLM, llama.cpp estandar, Ollama o TGI para su funcion principal.
- Latencia y throughput estimados: ~126 tokens/s en RTX 3060 laptop; arranque en ~15 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bincode-bare-small | 752 M | 12.000 | Generacion de codigo maquina RISC-V | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~800 M | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Alternativas de generacion de codigo maquina | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables directos en la misma categoria de generacion de codigo maquina para demoscene.

## Limitaciones y advertencias

- No produce sonido.
- No termina sus demos por si mismo; la generacion se detiene al alcanzar el limite de tokens.
- Una escena que falla detiene todo lo posterior; no hay mecanismo de reparacion en esta version.
- La cabecera de escritura se desvia del texto mas alla de unas cinco escenas.
- Solo se ha probado a 8 bits.
- Los resultados se basan en un punado de ejecuciones; deben tratarse como anecdoticos.
- El modelo no hace nada util en llama.cpp o transformers estandar; requiere el runner personalizado.
- Riesgo de alucinacion en el sentido de generar instrucciones invalidas que provoquen fallos en la maquina.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las condiciones de la licencia, aunque el modelo no esta pensado para produccion.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/mfrederico/bincode-bare-small
- Repositorio de codigo, runner y scripts de entrenamiento: https://github.com/mfrederico/demoscene-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
