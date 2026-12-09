# mfrederico/bincode-bare-small

## Resumen

bincode-bare-small es un fine-tune mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario mfrederico dentro del proyecto demoscene-machine. Su particularidad es que no esta disenado para generar texto: incorpora una cabeza de escritura en la capa 12 del decodificador que emite palabras de instruccion de 32 bits, las cuales son entregadas por un runner personalizado a una maquina RISC-V virtual gestionada con QEMU. El modelo arranca una maquina vacia y dibuja en ella escribiendo codigo maquina directamente en memoria.

El modelo forma parte de una familia de tres piezas: un constructor de aplicaciones (demoscene-app-small), esta maquina demoscene que emite palabras de maquina de 32 bits, y una maquina de ensamblador (demoscene-asm-small) que valida lineas de ensamblador. La version publicada aqui es la primera del proyecto; existe una variante mas reciente (bincode-bare-scroll) que anade sonido, fuente y scroller.

Es relevante como ejemplo de uso no convencional de modelos de lenguaje pequenos: emplea un transformer de aproximadamente 752 millones de parametros como generador de codigo maquina para demos graficas en tiempo real, con un adaptador LoRA de rango 32 entrenado en unos 1.500 pasos en una GPU de 6 GB durante aproximadamente una hora. No obstante, el modelo no produce resultados utiles en llama.cpp o transformers estandar: requiere el runner propio del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con cabeza de escritura de palabras de 32 bits en la capa 12 y MLP de lectura; adaptador LoRA de rango 32 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 12.000 tokens en la configuracion de ejecucion del runner (--ctx 12000) |
| Tipos de cuantizacion | Q8_0 (GGUF, 8 bits); adaptador LoRA en PyTorch (port_adapter.pt) |
| Idiomas soportados | no disponible (la salida relevante no es texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF Q8_0 (modelo fusionado), PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de unos 752 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 32 entrenado sobre el modelo en precision completa. La innovacion principal es la cabeza de escritura situada en la capa 12 del decodificador: en lugar de generar tokens de texto, emite palabras de instruccion de 32 bits que el runner entrega a una maquina RISC-V virtual en QEMU. Se anade ademas un MLP de lectura (read.bin) y metadatos de forma (head.json) junto con un prompt de arranque.

El entrenamiento del primer modelo consistio en 1.500 pasos desde cero sobre scripts generados (train/bare_gen.py --vary), en aproximadamente una hora sobre una GPU de 6 GB. El modelo mas reciente (bincode-bare-scroll) se fine-tuno a partir de este en incrementos con tasa de aprendizaje baja, anadiendo primero el sintetizador y la melodia y despues la fuente y el scroller. No se documenta el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los scripts generados.

## Capacidades

- Generacion de codigo maquina RISC-V de 32 bits para arrancar una maquina vacia y dibujar en ella.
- Emision de secuencias de instrucciones que el runner interpreta como demos graficas (runtime y efectos en esta version).
- Escritura directa en memoria de la maquina virtual mediante la cabeza de la capa 12.
- Generacion de demos de multiples escenas (hasta aproximadamente cinco antes de que la cabeza derive).
- Ejecucion en QEMU mediante runner propio (runner/bincode_run) con soporte de GPU (-ngl 99).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido convencional.
- No dispone de capacidades multilingues, vision ni audio.
- No produce texto util en llama.cpp o transformers estandar.

## Casos de uso

- Generacion de demos en tiempo real sobre RISC-V virtual: el modelo arranca una maquina vacia y escribe codigo maquina que produce efectos visuales, ejecutado en QEMU con el runner del proyecto.
- Investigacion en generacion de codigo maquina: sirve como banco de pruebas para estudiar como un transformer pequeno puede emitir instrucciones validas de 32 bits desde una capa intermedia.
- Experimentos de demoscene retro: permite generar efectos graficos de estilo demoscene sin escribir el codigo a mano, a partir de un prompt de arranque.
- Estudio de cabezas de escritura alternativas: el diseno de una cabeza que emite palabras de maquina en lugar de tokens de texto es un caso de analisis para arquitecturas de salida no textual.
- Prototipado de pipelines de validacion con QEMU: el modelo y su runner permiten probar flujos de ejecucion de codigo generado en un entorno aislado y reproducible.
- Docencia sobre fine-tuning con LoRA: el proyecto documenta un entrenamiento reproducible de rango 32 en una GPU de 6 GB en aproximadamente una hora, util como ejemplo practico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card ofrece resultados cualitativos de ejecucion sobre QEMU:

| Prueba | Resultado |
|---|---|
| Primer modelo, arranque desde estado vacio | arranco; 1 de 4 escenas correctas (una escena posterior fallo) |
| Primer modelo, maquina ya en marcha | 6 de 8 escenas correctas |
| Primer modelo, arranque desde estado vacio | arranco; 5 de 5 escenas correctas |
| Modelo mas reciente, 8 arranques en QEMU en vivo | 8 arrancaron, 8 reprodujeron su melodia, 8 seguian ejecutando en el limite de tokens sin traps |
| Rendimiento del modelo mas reciente | aproximadamente 125 tokens/s en una RTX 3060 de portatil; unos 25 s hasta el primer sonido y 45 s hasta el primer efecto |

El autor advierte que las cifras se basan en un punado de ejecuciones y deben tratarse como anecdoticas.

## Requisitos de hardware

- VRAM estimada: el modelo fusionado en Q8_0 ocupa 775 MB; con contexto de 12.000 tokens y cabezas adicionales (4 MB) el consumo es reducido, apto para GPUs de 6 GB o menos.
- GPU recomendadas: RTX 3060 de portatil (probada por el autor, aproximadamente 125 tokens/s); cualquier GPU consumer con 6 GB o mas es suficiente.
- Cabe en GPU consumer: si, incluida la RTX 3060 de portatil y tarjetas de gama media con 6 GB.
- Opciones de despliegue: runner propio del repositorio (runner/bincode_run) sobre llama.cpp con soporte de QEMU; no es compatible con vLLM, TGI ni Ollama en su forma actual.
- Latencia y throughput: aproximadamente 125 tokens/s en RTX 3060 de portatil; unos 25 s hasta el primer sonido y 45 s hasta el primer efecto en el modelo mas reciente.
- Entrenamiento: el adaptador LoRA original se entreno en una GPU de 6 GB en aproximadamente una hora.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion disponible. Se puede comparar con su modelo base y con las otras piezas del proyecto:

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| bincode-bare-small | 752 M | hasta 12.000 tokens en ejecucion | Palabras de maquina de 32 bits (runtime y efectos) | Apache-2.0 |
| bincode-bare-scroll | no disponible (derivado del anterior) | hasta 12.000 tokens en ejecucion | Palabras de maquina con sonido, fuente y scroller | Apache-2.0 |
| demoscene-asm-small | no disponible | no disponible | Lineas de ensamblador validadas por ensamblador | no disponible |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | Generacion de texto general | Apache-2.0 |

## Limitaciones y advertencias

- El texto del scroller deriva en el modelo mas reciente: el mensaje empieza como se anuncia y luego se rompe en fragmentos; solo 1 de 8 coincidio exactamente.
- Ninguno de los dos modelos termina sus demos de forma fiable; la generacion se detiene en el limite de tokens.
- A partir de aproximadamente cinco escenas la cabeza de escritura deriva y las escenas posteriores no se ejecutan.
- Una escena que falla detiene todo lo que viene despues, incluida la musica.
- El primer modelo (este repositorio) no tiene sonido.
- Solo se ha probado a 8 bits.
- Evaluado en un numero reducido de ejecuciones; las cifras deben tratarse como anecdoticas.
- No produce resultados utiles en llama.cpp o transformers estandar; requiere el runner propio y QEMU.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- Riesgo de alucinacion en el sentido de instrucciones de maquina invalidas que provocan traps o fallos de escena.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mfrederico/bincode-bare-small
- Repositorio del proyecto: https://github.com/mfrederico/demoscene-machine
- Modelo constructor de aplicaciones: https://huggingface.co/mfrederico/demoscene-app-small
- Modelo de maquina de ensamblador: https://huggingface.co/mfrederico/demoscene-asm-small
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
