# mfrederico/demoscene-asm-small

## Resumen

demoscene-asm-small es un adaptador LoRA de rango 32, acompañado de tres cabezas auxiliares, desarrollado por el usuario mfrederico sobre el modelo base Qwen/Qwen3.5-0.8B. No es un modelo conversacional ni de generación de texto: su proposito es emitir, linea a linea, instrucciones de ensamblador RISC-V de 32 bits que componen una intro de demoscene para una maquina desnuda. Cada linea se produce como un registro estructurado de trece numeros (codigo de operacion, tres registros, un numero de ocho digitos y una etiqueta) emitido desde una cabeza situada en la capa 12 del decodificador.

El diseno es inusual: solo se ejecutan las 13 capas inferiores de las 24 del modelo base, y la salida no pasa por el vocabulario de texto sino por una cabeza de escritura entrenada especificamente. Por tanto, el adaptador no produce nada util en transformers estandar ni en llama.cpp, tal y como advierte el propio autor. El interes tecnico reside en el enfoque: usar un modelo de lenguaje pequeno como planificador de bajo nivel para generar codigo de maquina verificable por un ensamblador externo (clang con soporte RISC-V) y ejecutable en QEMU.

La relevancia actual es limitada pero singular: demuestra que un modelo de 0,8 mil millones de parametros, ajustado con LoRA en una GPU de 6 GB, puede reproducir listados completos de ensamblador de unas 430 lineas con alta fidelidad cuando la peticion sigue una gramatica estricta. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA rango 32 y cabezas MLP auxiliares |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de 42 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cabezas en PyTorch state dict) |
| Idiomas soportados | no disponible (la entrada es una gramatica de generador, no lenguaje natural libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA) y PyTorch state dict (heads.pt) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 0,8 mil millones de parametros y 24 capas. El adaptador LoRA (rango 32) se aplica sobre las capas inferiores, y solo se ejecutan las 13 primeras capas del decodificador. Sobre la capa 12 se situa una cabeza de escritura que emite trece numeros por linea, mas dos MLP de lectura que devuelven al modelo un resumen en palabras llanas de lo que acaba de escribir (la letra, el par de notas, el nombre y numero de la instruccion), expresado con la misma terminologia que la peticion.

El entrenamiento consistio en aproximadamente 11.000 actualizaciones repartidas en seis ejecuciones, con cuatro ejemplos por paso, sobre demos generadas, en una GPU de 6 GB. No se documentan el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de que son demos sinteticas. La innovacion tecnica destacable es el bucle de realimentacion: tras cada linea aceptada, el modelo recibe una descripcion textual de su propia salida; sin ese mecanismo, segun el autor, el modelo no copiaba nada de la peticion. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de listados de ensamblador RISC-V de 32 bits linea a linea, en formato de registro estructurado de trece campos.
- Comprension de la gramatica concreta del generador de peticiones: frecuencia de refresco, tabla de senos, watchdog, scroller, sintetizador, mensaje deletreado letra a letra, patron de 32 pasos con notas principales y de bajo, y entre dos y cuatro escenas con formula de pixeles.
- Interpretacion de formulas de pixeles por escena, por ejemplo `(sin(((r2 >> 6) - t*2)) - t)`.
- Autocorreccion parcial: con una linea danada en su camino al ensamblador, mantiene 23 de 24 demos identicas al listado de referencia.
- Ejecucion verificada sobre QEMU: dos demos escritas en una maquina viva, de unas 500 lineas cada una en aproximadamente un minuto, sin lineas rechazadas y con estado "running fine" tras el arranque y tras cada una de las cuatro escenas.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento en el sentido habitual; la etiqueta think no aparece en la model card.

## Casos de uso

- Generacion de intros de demoscene para RISC-V: el modelo produce el listado completo de ensamblador a partir de una peticion con la gramatica del generador, y un ensamblador externo lo convierte en binario ejecutable en QEMU. Es adecuado porque la salida es verificable mecanicamente.
- Investigacion en generacion de codigo de bajo nivel: sirve como banco de pruebas para estudiar como un modelo pequeno planifica instrucciones de maquina cuando la salida se restringe a un esquema fijo de trece numeros.
- Estudio de cabezas de salida no textuales: el par cabeza de escritura y MLP de lectura permite investigar realimentacion estructurada en modelos de lenguaje sin pasar por el vocabulario.
- Validacion de pipelines de ensamblado: al integrarse con clang y QEMU, el modelo encaja en flujos de CI que compilan y ejecutan la salida para comprobar que el listado es ensamblable y arranca.
- Docencia sobre demoscene y sistemas de bajo nivel: la peticion en lenguaje casi natural y el listado resultante permiten mostrar la relacion entre una formula de pixeles y las instrucciones que la implementan.
- Pruebas de robustez ante corrupcion de entrada: el autor documenta el comportamiento con una linea danada, lo que lo hace util para experimentos sobre tolerancia a fallos en generacion estructurada.
- Prototipado de sintesis y efectos en hardware minimo: la peticion incluye sintetizador, scroller y patrones de notas, de modo que el modelo puede emplearse para generar demos con esos componentes sobre una maquina desnuda.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Demos completas identicas al listado de referencia (24 demos no vistas) | 23 de 24, linea por linea (unas 430 lineas cada una) |
| Demos identicas con una linea danada camino del ensamblador | 23 de 24 |
| Demos escritas sobre QEMU en vivo | 2, de unas 500 lineas cada una en aproximadamente un minuto, sin lineas rechazadas |
| Estado tras arranque y tras cada una de cuatro escenas | "running fine" |
| Verificacion con el ensamblador de clang | Las rutinas se construyen a las mismas palabras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GiB de memoria de GPU para inferencia, segun el autor.
- GPU recomendadas: el autor cita una RTX 3060 de portatil; cualquier GPU consumer con 2 GB o mas de VRAM deberia bastar.
- Cabe en GPU consumer: si, con margen amplio; el entrenamiento se realizo en una GPU de 6 GB.
- Opciones de despliegue: no se usa vLLM, llama.cpp, Ollama ni TGI; el autor advierte que el adaptador no hace nada util en transformers estandar ni en llama.cpp. El despliegue requiere el repositorio de codigo, `qemu-system-riscv32`, clang con soporte RISC-V, PyTorch, transformers y peft, colocando los ficheros en `asm/ckpt_asm7/`.
- Latencia y throughput: aproximadamente 15 lineas por segundo en una RTX 3060 de portatil, lo que equivale a una demo completa en torno a un minuto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| demoscene-asm-small | 0,8 mil millones (base) + LoRA rango 32 | no disponible | Generacion de ensamblador RISC-V estructurado | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B | 0,8 mil millones | no disponible | Modelo de lenguaje general | no disponible en la informacion | Hugging Face |
| Alternativas de generacion de codigo de bajo nivel | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Solo entiende la redaccion exacta del generador (`asm/asm_gen.py`); las peticiones libres no se han probado.
- No produce texto en transformers estandar ni en llama.cpp; sin las cabezas y el bucle de ejecucion no genera nada util.
- No detecta escenas que se ejecutan pero dibujan una imagen incorrecta: la maquina informa de fallos y de pantalla congelada, no de si la imagen coincide con la formula.
- La muestra de evaluacion es de 24 demos, por lo que las cifras deben tratarse como indicativas.
- El modelo base tiene 0,8 mil millones de parametros; no se documentan sesgos especificos, pero hereda los del modelo base, no disponibles en la informacion.
- Riesgo de alucinacion en el sentido de lineas sintacticamente validas pero semanticamente incorrectas respecto a la peticion; el ensamblador las acepta y el fallo solo se manifiesta en la imagen.
- Licencia Apache-2.0, que permite uso comercial con las condiciones habituales de atribucion y aviso; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 me gusta, y fue actualizado por ultima vez el 8 de diciembre de 2026; no hay senales de mantenimiento comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mfrederico/demoscene-asm-small
- Repositorio de codigo, ensamblador, maquina y scripts de entrenamiento: https://github.com/mfrederico/demoscene-machine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
