# HPAI-BSC/IRIS-14B

## Resumen

IRIS-14B es un modelo de lenguaje especializado en el dominio de compiladores, desarrollado por HPAI-BSC (grupo de investigación en High Performance Artificial Intelligence del Barcelona Supercomputing Center). Se trata de un fine-tuning del modelo base Qwen3-14B-Base orientado a trabajar con representaciones intermedias de compilador (IR), en concreto LLVM IR y GIMPLE, las dos IR principales de las toolchains LLVM y GCC respectivamente. El modelo aborda la brecha existente entre los modelos generalistas de código y las tareas especificas de ingenieria de compiladores, donde la sintaxis y la semantica de las IR difieren sustancialmente del codigo fuente convencional.

El modelo tiene 14.768.307.200 parametros (aproximadamente 14,8 mil millones) en formato safetensors, con un tamano de repositorio de 59,1 GB. Hereda la arquitectura transformer de Qwen3-14B-Base y esta disenado para generacion de texto y uso conversacional. Su relevancia actual radica en que las IR son el sustrato sobre el que operan optimizaciones, analisis estatico y verificacion de compiladores, y disponer de un modelo afinado especificamente para ellas abre la puerta a automatizar tareas que hasta ahora requerian ingenieria manual o heuristicas fragiles.

El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia no esta declarada en la informacion disponible, lo que supone una limitacion relevante para su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-14B-Base) |
| Parametros totales | 14.768.307.200 (aprox. 14,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-14B-Base |
| Tamano del repositorio | 59,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

IRIS-14B parte de Qwen3-14B-Base, un transformer decoder-only denso de aproximadamente 14,8 mil millones de parametros. Sobre esa base se ha realizado un fine-tuning orientado a tareas de compiladores, con enfasis en LLVM IR y GIMPLE (la representacion intermedia de GCC). El modelo esta etiquetado con los terminos llvm, gimple, gcc, clang, compiler e intermediate-representation, lo que confirma su especializacion en este dominio.

El entrenamiento se apoya en varios datasets publicados por el propio grupo HPAI-BSC: GNU-IRIS, CodeForces-IRIS, ExeBench-IRIS y TheStack-IRIS. Estos nombres sugieren una composicion que combina codigo de proyectos GNU, problemas competitivos de CodeForces, pares de codigo fuente y ejecucion de ExeBench, y codigo de TheStack, todos ellos procesados para producir pares alineados con representaciones intermedias de compilador. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla si se introdujeron innovaciones arquitectonicas adicionales mas alla del fine-tuning; la informacion apunta a una adaptacion del modelo base mas que a un cambio estructural.

## Capacidades

- Generacion y transformacion de LLVM IR: produccion, traduccion y manipulacion de codigo en la representacion intermedia de LLVM.
- Trabajo con GIMPLE: generacion y analisis de la IR de GCC, lo que permite abordar tareas sobre la toolchain de GNU.
- Traduccion entre codigo fuente e IR: mapeo de construcciones de lenguajes como C o C++ a sus representaciones intermedias y viceversa.
- Razonamiento sobre optimizaciones: capacidad de proponer o evaluar transformaciones sobre IR orientadas a optimizacion de compiladores.
- Generacion de texto conversacional: el pipeline declarado es text-generation con uso conversacional.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis estatico de IR en pipelines de CI: el modelo puede inspeccionar fragmentos de LLVM IR generados por clang y senalar patrones problematicos o transformaciones candidatas antes de que el binario llegue a produccion, aprovechando su especializacion en la sintaxis de la IR.
- Asistencia en desarrollo de pases de optimizacion: un ingeniero de compiladores puede describir en lenguaje natural la transformacion deseada y obtener un esbozo de pase LLVM o de patron GIMPLE que sirva como punto de partida, reduciendo el tiempo de prototipado.
- Traduccion de codigo fuente a IR para docencia e investigacion: dado un fragmento de C, el modelo puede generar la IR equivalente para ilustrar como el compilador materializa determinadas construcciones, util en cursos de compiladores y en laboratorios de analisis.
- Migracion y comparacion entre toolchains: traduccion de fragmentos entre LLVM IR y GIMPLE para estudiar diferencias semanticas entre GCC y LLVM, o para portar analisis de una toolchain a otra.
- Generacion de tests de compilador: produccion de casos de prueba en IR que ejerciten rutas concretas del compilador, utiles para validacion de pases y para deteccion de regresiones.
- Explicacion de IR en entornos de depuracion: dado un volcado de IR, el modelo puede describir que hace cada bloque basico y que estructuras de control representa, facilitando la lectura de codigo generado por el compilador.
- Soporte a investigacion en verificacion formal: generacion de anotaciones o invariantes sobre IR que alimenten herramientas de verificacion, partiendo de descripciones en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 29-30 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 32-40 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 15-16 GB para los pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 8-9 GB para los pesos, con margen adicional para contexto.
- GPU recomendadas para precision completa: A100 40/80 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en cuantizacion de 8 bits o 4 bits; en RTX 3090 (24 GB) de forma similar. En BF16 no cabe en GPU de consumo de 24 GB.
- Opciones de despliegue: vLLM y TGI para servicio en precision completa o FP8; llama.cpp y Ollama para cuantizaciones GGUF en hardware mas modesto. La disponibilidad de pesos GGUF oficiales no esta confirmada en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| IRIS-14B | 14,8 B | no disponible | LLVM IR y GIMPLE | no disponible | gated |
| Qwen3-14B-Base | 14,8 B | no disponible | proposito general | no disponible | abierto |
| Qwen3-14B (instruct) | 14,8 B | no disponible | proposito general, conversacional | no disponible | abierto |
| Modelos generalistas de codigo de ~14 B | ~14 B | no disponible | codigo fuente convencional | variable | variable |

La comparacion directa con alternativas especializadas en IR de compilador no esta disponible en la informacion proporcionada. Frente a Qwen3-14B-Base, del que deriva, IRIS-14B anade especializacion en representaciones intermedias a costa de un acceso restringido y de una licencia no declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide determinar si el uso comercial esta permitido. Es un bloqueante para produccion hasta que se aclare.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y al despliegue automatizado.
- Idiomas no disponibles: no se documenta que idiomas soporta el modelo, mas alla del ingles tecnico previsible en el dominio de compiladores.
- Longitud de contexto no documentada: se desconoce la ventana efectiva, lo que limita la planificacion de tareas sobre ficheros de IR grandes.
- Riesgo de alucinacion en IR: como todo modelo generativo, puede producir LLVM IR o GIMPLE sintacticamente plausible pero semanticamente incorrecto; cualquier salida debe validarse con las herramientas oficiales (llvm-as, opt, gcc) antes de su uso.
- Sesgos de dominio: el entrenamiento se apoya en datasets especificos (GNU, CodeForces, ExeBench, TheStack), lo que puede infrarepresentar dialectos de IR, versiones antiguas de LLVM o extensiones propias de compiladores no cubiertos.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento que permita comparar con alternativas; la evaluacion requiere pruebas propias.
- Capacidades de tool calling y agente no confirmadas: no se documenta soporte, por lo que no debe asumirse en disenos de sistemas agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HPAI-BSC/IRIS-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Dataset GNU-IRIS: https://huggingface.co/datasets/HPAI-BSC/GNU-IRIS
- Dataset CodeForces-IRIS: https://huggingface.co/datasets/HPAI-BSC/CodeForces-IRIS
- Dataset ExeBench-IRIS: https://huggingface.co/datasets/HPAI-BSC/ExeBench-IRIS
- Dataset TheStack-IRIS: https://huggingface.co/datasets/HPAI-BSC/TheStack-IRIS
- Paper (referencia arXiv en la model card): arXiv:2605.08247
