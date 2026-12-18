# mfrederico/demoscene-asm-small

## Resumen

`demoscene-asm-small` es un adaptador LoRA (junto con tres cabezales auxiliares) desarrollado por el usuario `mfrederico` sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito no es generar texto, sino emitir lineas de ensamblador RISC-V para una maquina "bare metal" que ejecuta intros de demoscene. El adaptador se dispara desde una capa intermedia del transformer (capa 12 de 24) y produce, por cada linea, un registro estructurado con una operacion, tres registros, un numero de 8 digitos y una etiqueta.

La relevancia de este modelo es experimental y muy especifica: demuestra que un modelo de lenguaje pequeno (0.8B parametros) puede actuar como generador de codigo ensamblador estructurado mediante cabezales de clasificacion sobre estados ocultos intermedios, en lugar de decodificacion autoregresiva de tokens de texto. No produce texto en transformers ni en llama.cpp estandar, por lo que su uso requiere el repositorio de codigo asociado (`demoscene-machine`), un ensamblador RISC-V (clang) y QEMU.

El checkpoint ocupa 0.1 GB en el repositorio (42 MB de LoRA rank 32 y 8.5 MB de cabezales en `heads.pt`), se distribuye bajo licencia Apache-2.0 y fue entrenado con unas 11.000 actualizaciones en seis ejecuciones sobre una GPU de 6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer Qwen/Qwen3.5-0.8B, con cabezales de escritura y MLP de lectura sobre la capa 12 del decodificador |
| Parametros totales | No disponible (adaptador LoRA de 42 MB; modelo base 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se usa en precision de PyTorch; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (el modelo no genera texto libre; emite registros de ensamblador) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA) y PyTorch state dict (`heads.pt`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer de 24 capas de decodificador. En lugar de ejecutar el modelo completo y decodificar tokens, el sistema solo ejecuta las 13 capas inferiores y lee el estado oculto de la capa 12. Sobre ese estado, un cabezal de escritura emite trece numeros pequenos por linea: un codigo de operacion, tres registros, un numero de 8 digitos y una etiqueta. Dos MLP de lectura devuelven al modelo informacion sobre lo que se acaba de escribir (la letra, el par de notas, el nombre y numero de instruccion), de modo que el modelo puede condicionar la linea siguiente. Un ensamblador en CPU valida cada linea y la maquina responde por cada rutina.

El entrenamiento consistio en aproximadamente 11.000 actualizaciones repartidas en seis ejecuciones (cuatro ejemplos por actualizacion) sobre demos generadas, en una GPU de 6 GB. Tras cada linea aceptada, se mostraba al modelo unas pocas palabras en lenguaje natural describiendo lo escrito, con la misma redaccion que emplea la peticion; sin ese mecanismo de realimentacion el modelo no copiaba nada de la peticion. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de lineas de ensamblador RISC-V para intros de demoscene, una linea por registro emitido desde la capa 12.
- Interpretacion de peticiones en el formato exacto del generador (`asm/asm_gen.py`): frame rate, tabla de seno, watchdog, scroller, sintetizador, mensaje deletreado letra a letra, patron de 32 pasos con notas de lead y bass numeradas, y de dos a cuatro escenas con formula de pixel.
- Generacion de formulas de pixel por escena, por ejemplo `Scene 2: 8 beats, ember, time x2: (sin(((r2 >> 6) - t*2)) - t)`.
- Realimentacion de lectura: el modelo recibe descripcion textual de las lineas ya aceptadas para mantener coherencia entre lineas.
- No soporta generacion de texto libre, tool calling, function calling, agentes, razonamiento multi-paso general ni capacidades multilingues en el sentido habitual.
- No soporta vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Generacion automatica de intros de demoscene para RISC-V bare metal: el modelo escribe el listado completo de ensamblador (unas 430 lineas por demo) a partir de una peticion en el formato del generador; es adecuado porque el bucle de validacion con ensamblador y QEMU garantiza que cada linea se ensambla y ejecuta.
- Investigacion sobre generacion de codigo estructurado sin decodificacion de texto: sirve para estudiar cabezales de clasificacion sobre estados ocultos intermedios como alternativa a la decodificacion autoregresiva de tokens.
- Prototipado de maquinas virtuales y emuladores: las demos generadas se ejecutan sobre QEMU (`qemu-system-riscv32`) y permiten probar rutinas de runtime, scroller, sintetizador y watchdog en un entorno controlado.
- Evaluacion de tecnicas de realimentacion en modelos pequenos: el mecanismo de "unas pocas palabras de lo escrito" tras cada linea aceptada es un caso de estudio replicable para entrenar modelos que dependen de contexto estructurado.
- Docencia y divulgacion de ensamblador RISC-V: el modelo produce listados legibles y verificables por un ensamblador (clang con soporte RISC-V), utiles como ejemplos de rutinas de bajo nivel.
- Generacion de patrones de musica y escenas graficas por formula: la peticion admite un patron de 32 pasos con notas de lead y bass y formulas de pixel por escena, lo que permite generar variaciones de una intro sin escribir el ensamblador a mano.

## Benchmarks y rendimiento

Resultados publicados por el autor en demos no vistas durante el entrenamiento:

| Metrica | Resultado |
|---|---|
| Demos completas identicas al listado de referencia (linea a linea) | 23 de 24 (unas 430 lineas cada una) |
| Demos con una linea danada antes de llegar al ensamblador | 23 de 24 identicas |
| Demos escritas sobre QEMU en vivo | 2 demos, unas 500 lineas cada una en aproximadamente un minuto, ninguna linea rechazada, "running fine" tras el runtime y tras cada una de las cuatro escenas |
| Verificacion con ensamblador de clang | Las rutinas se ensamblan a las mismas palabras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.5 GiB de memoria de GPU para ejecutar el adaptador y los cabezales junto con las 13 capas inferiores del modelo base.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta pruebas en una GPU de portatil RTX 3060 y entrenamiento en una GPU de 6 GB.
- Cabe en GPU de consumo: si, en RTX 3060 de portatil y superiores.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma estandar; requiere el repositorio `demoscene-machine`, PyTorch, transformers, peft, clang con soporte RISC-V y `qemu-system-riscv32`. El arranque se hace con `chipset/bare/build.sh` y `.venv/bin/python asm/boot.py`.
- Latencia y throughput: aproximadamente 15 lineas por segundo en RTX 3060 de portatil; una demo completa en torno a un minuto.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA que emiten ensamblador RISC-V estructurado desde capas intermedias de un transformer pequeno).

## Limitaciones y advertencias

- El adaptador no hace nada util en transformers ni en llama.cpp estandar: no produce texto y solo funciona con el bucle de ejecucion del repositorio `demoscene-machine` y las 13 capas inferiores del modelo base.
- Solo entiende peticiones en la redaccion exacta del generador (`asm/asm_gen.py`); las peticiones libres no se han probado.
- No detecta escenas que se ejecutan pero dibujan una imagen incorrecta: la maquina reporta fallos y pantalla congelada, pero no si la imagen coincide con la formula.
- La evaluacion se basa en 24 demos, una muestra pequena; los resultados deben tratarse como indicativos.
- Riesgo de alucinacion en el sentido de lineas de ensamblador sintacticamente validas pero semanticamente incorrectas: el ensamblador filtra errores de sintaxis, no de logica.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0, la misma que el modelo base Qwen/Qwen3.5-0.8B; permite uso comercial con atribucion y sin garantias.
- Caveat para produccion: el modelo depende de un modelo base concreto (Qwen/Qwen3.5-0.8B) y de la capa 12 exacta; cambios en el modelo base o en el numero de capas invalidan el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/mfrederico/demoscene-asm-small
- Repositorio de codigo (ensamblador, maquina y scripts de entrenamiento): https://github.com/mfrederico/demoscene-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
