# ambitionmagician/qwen3vl-235b-primer

## Resumen

`ambitionmagician/qwen3vl-235b-primer` es una cuantizacion GGUF del modelo Qwen3-VL-235B-A22B-Instruct de Alibaba Cloud, publicada por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research) bajo el programa "Shrinking Giants". El objetivo declarado es comprimir un modelo vision-lenguaje de escala frontera (aproximadamente 471 GB en su formato original) hasta 96,4 GB, de modo que pueda ejecutarse en una unica estacion de trabajo con 256 GB de RAM y sin GPU de datacenter.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de cuantizacion mixta con calibracion por importancia (tensores de router en F16) que afirma mantener la calidad del modelo base con la mitad del tamano de un build Q6_K convencional. Por otro, conviene tratar las cifras con cautela: la model card solo aporta una prueba A/B cualitativa de cinco prompts, el repositorio tiene cero descargas y la metadata de parametros de Hugging Face (576 millones) no concuerda con el tamano real de los ficheros publicados.

El modelo base subyacente es un transformer multimodal con mezcla de expertos (MoE) de Qwen, disenado para instrucciones, razonamiento, codigo y comprension de imagenes. Esta ficha describe el artefacto cuantizado y, cuando la informacion lo permite, las caracteristicas heredadas del modelo base; los datos no verificables se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) heredada del modelo base Qwen3-VL-235B-A22B-Instruct; artefacto en formato GGUF |
| Parametros totales | 235 mil millones (modelo base, segun la model card); la metadata de Hugging Face indica 576.388.336, dato inconsistente con el tamano de los ficheros |
| Parametros activos | 22 mil millones (sufijo A22B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquema dinamico de precision mixta calibrado por importancia; tensores de router en F16; proyector de vision en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 96.439.917.824 bytes y sidecar de vision de 709.896.256 bytes) |

## Arquitectura y entrenamiento

El artefacto es una conversion y recuantizacion del modelo Qwen3-VL-235B-A22B-Instruct, por lo que hereda la arquitectura del modelo base: un transformer multimodal con mezcla de expertos y 22 mil millones de parametros activos por token. La innovacion del autor no esta en el entrenamiento, sino en la compresion: se aplica un esquema de cuantizacion dinamica de precision mixta calibrado por importancia, manteniendo los tensores de router en F16 para preservar el enrutamiento del MoE. El resultado son dos ficheros, un GGUF principal de 96,4 GB y un proyector de vision independiente de 710 MB en Q6_K para el CLI multimodal de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se incluyen en la informacion proporcionada. La model card del artefacto solo documenta la conversion GGUF, la recuantizacion y una comparacion A/B cualitativa frente a un build Q6_K de 193 GB, sin detallar la metodologia de calibracion mas alla de la mencion al esquema por importancia.

## Capacidades

- Generacion de texto y razonamiento: la prueba A/B del autor incluye un problema matematico verbal y un silogismo logico, resueltos correctamente.
- Generacion de codigo: el autor verifica la generacion de una funcion `fib` con resultado identico al build Q6_K.
- Comprension de imagenes: el proyector de vision permite describir fotografias y leer texto manuscrito dentro de la imagen, segun la prueba del autor.
- Resumen de texto: la prueba A/B reporta preservacion de todos los hechos en un resumen de una frase.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos con imagen en estacion de trabajo: el modelo puede ejecutarse en un equipo con 256 GB de RAM y leer texto manuscrito o impreso en imagenes, lo que permite digitalizar y resumir documentos escaneados sin enviar datos a la nube.
- Asistencia de codigo en local: con el build GGUF y llama.cpp, un equipo puede generar funciones y fragmentos de codigo en un entorno aislado, util para organizaciones con requisitos de confidencialidad estrictos.
- Razonamiento verbal y verificacion logica: la prueba del autor sugiere que el modelo mantiene la capacidad de resolver problemas matematicos y silogismos, adecuado para tareas de analisis y validacion de argumentos.
- Resumen de contenido multimodal: combinando el fichero principal y el proyector de vision, se pueden resumir presentaciones, capturas o fotografias con texto incrustado en un solo paso.
- Prototipado e investigacion sobre cuantizacion: el artefacto sirve como referencia para estudiar el impacto de la precision mixta en modelos MoE de gran escala, comparando su salida con builds Q6_K.
- Despliegue en infraestructura sin GPU de datacenter: al caber en 96,4 GB, puede ejecutarse en servidores con RAM abundante y CPU, lo que reduce el coste frente a servir el modelo original de 471 GB.
- Evaluacion comparativa de modelos frontera: util para equipos que quieran probar un modelo de 235 mil millones de parametros antes de comprometerse con el despliegue completo del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evidencia de rendimiento es la comparacion A/B cualitativa del autor, con cinco prompts y una sola ejecucion por build:

| Prueba | Primer (96,4 GB) | Q6_K (193,0 GB) |
|---|---|---|
| Problema matematico verbal | Correcto (100 km/h) | Correcto (100 km/h) |
| Silogismo logico | Correcto | Correcto |
| Generacion de codigo (`fib`) | Correcto | Correcto, codigo identico |
| Resumen en una frase | Todos los hechos preservados | Todos los hechos preservados |
| Vision (descripcion de foto y lectura de texto manuscrito) | Correcto | Correcto |

El resultado reportado es 5/5 frente a 5/5, sin perdida de calidad medible en este conjunto de prueba. Se trata de una muestra muy reducida y no sustituye a una evaluacion estandarizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto esta pensado para ejecucion en CPU con RAM abundante. El fichero principal ocupa 96,4 GB y el proyector de vision 710 MB, por lo que se necesita al menos esa cantidad de memoria mas el overhead del runtime.
- RAM recomendada: 256 GB, segun la maquina de prueba del autor (HP Z440, Xeon E5-1650 v3).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, no cabe en GPUs de consumo como la RTX 4090 (24 GB); requeriria offloading parcial o un conjunto de GPUs de datacenter (A100 80 GB, H100 80 GB) con reparto entre varias unidades.
- Cabe en GPU de consumo: no, salvo con offloading parcial a RAM y rendimiento muy degradado.
- Opciones de despliegue: llama.cpp, concretamente el CLI multimodal `llama-mtmd-cli` con el fichero principal y el proyector de vision como sidecar.
- Latencia y throughput estimados: no disponible; el autor no publica medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3vl-235b-primer (este artefacto) | 235B totales, 22B activos (segun model card) | no disponible | GGUF, 96,4 GB | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-VL-235B-A22B-Instruct (modelo base) | 235B totales, 22B activos | no disponible | safetensors, aproximadamente 471 GB | Apache 2.0 | Hugging Face (Qwen) |
| Build Q6_K de referencia (mencionado en la model card) | 235B totales, 22B activos | no disponible | GGUF, 193,0 GB | Apache 2.0 | No distribuido publicamente en la informacion disponible |

No se dispone de datos de rendimiento estandarizado para comparar con alternativas de la misma categoria; la unica comparacion disponible es la A/B cualitativa del propio autor.

## Limitaciones y advertencias

- Evidencia de calidad muy limitada: la prueba A/B se basa en cinco prompts y una sola ejecucion por build; no hay benchmarks estandarizados ni evaluacion estadistica.
- Metadata inconsistente: Hugging Face reporta 576.388.336 parametros, cifra incompatible con un fichero GGUF de 96,4 GB y con el modelo base de 235B. Conviene verificar el artefacto antes de confiar en el.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; la cuantizacion agresiva puede amplificarlo en tareas fuera del conjunto de prueba del autor.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base, que no se detallan.
- Limitaciones de contexto e idioma: no disponible; no se especifica la ventana de contexto efectiva ni los idiomas soportados tras la conversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto es una derivacion no oficial; conviene revisar los terminos del modelo base y citar correctamente a Alibaba Cloud.
- Requisitos de hardware elevados: 96,4 GB de memoria como minimo, lo que excluye GPUs de consumo y exige estaciones de trabajo o servidores con RAM abundante.
- Soporte de tool calling y agentes no verificado en este artefacto, aunque el modelo base pueda soportarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ambitionmagician/qwen3vl-235b-primer
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Instruct
- llama.cpp (runtime recomendado por el autor): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este artefacto.
