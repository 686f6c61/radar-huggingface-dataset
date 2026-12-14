# anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF

## Resumen

Qwen4-35B-A3B-16GB-DFlash-GGUF es una distribucion podada y cuantizada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario anik-jha en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, del que se han eliminado el 50% de los expertos de cada capa mediante la tecnica REAP (expert pruning) orientada a texto de codigo. El resultado es un archivo GGUF de 12,5 GB que cabe en una GPU de 16 GB manteniendo una ventana de contexto de 32K.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE de 35B en hardware de consumo: el podado reduce el archivo de 23,0 GB a 12,5 GB sin recuantizar (los pesos restantes son copia byte a byte del UD-Q4_K_XL de unsloth) y con una perdida medida en benchmarks de codigo de entre -5 y +2 puntos segun el test. Ademas incluye un modelo auxiliar DFlash2 de decodificacion especulativa que acelera la generacion aproximadamente 1,4 veces.

El paquete incluye tres artefactos: el modelo principal, una tabla n-gram requerida por la arquitectura Qwen4 (que permanece en disco via mmap y no consume VRAM) y el helper DFlash2 opcional de 0,75 GB. La licencia es Apache 2.0 y el formato es exclusivamente GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tabla n-gram (PLE) y decodificacion especulativa DFlash2 opcional |
| Parametros totales | 35B nominales del modelo base; 18.920.993.920 parametros segun metadatos del Hub para este build podado |
| Parametros activos | Aproximadamente 3B por token (8 de 128 expertos por capa tras el podado) |
| Longitud de contexto | 32K recomendado en 16 GB; hasta 128K con 14,7 GB (sin helper) o 16,0 GB (con helper, inviable en 16 GB) |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, pesos copiados sin recuantizar); tabla n-gram en IQ4_NL; helper en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa, de los que se activan 8 por token. Esta distribucion aplica REAP (expert pruning) conservando los 128 expertos por capa con mayor relevancia sobre un corpus de texto orientado a codigo; el criterio de seleccion y los expertos exactos conservados se documentan en el directorio `selections/` del repositorio. No hay reentrenamiento ni ajuste fino: los pesos supervivientes son copia literal del archivo UD-Q4_K_XL de unsloth, por lo que la calidad depende enteramente del modelo base y del sesgo del corpus de podado hacia codigo.

La innovacion tecnica principal es la combinacion de tres piezas: (1) el podado REAP que reduce el archivo de 23,0 GB a 12,5 GB sin tocar la precision de los pesos restantes; (2) la tabla n-gram (PLE) que el modelo consulta leyendo 16 filas por palabra mediante mmap, permaneciendo en disco y sin ocupar VRAM; y (3) el helper DFlash2 de RadixArk convertido a GGUF, que implementa decodificacion especulativa: un modelo pequeno propone los siguientes tokens y el modelo principal los verifica en un solo paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento: el modelo razona antes de responder por defecto (modo thinking), con etiquetas think en la plantilla de chat.
- Generacion de codigo: es el dominio objetivo del podado y el evaluado en la model card (LiveCodeBench, HumanEval+, MBPP+).
- Razonamiento multi-paso: soportado mediante el modo thinking y la plantilla Jinja (`--jinja`).
- Tool calling y function calling: disponible a traves de la plantilla de chat de Qwen4 en llama.cpp, aunque la model card no lo detalla explicitamente.
- Capacidades agenticas: la ventana de 32K y el modo thinking permiten flujos de varios pasos, aunque sin datos especificos de evaluacion agentica.
- Decodificacion especulativa integrada mediante el helper DFlash2 opcional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en estacion de trabajo local: con 13,1 GB de VRAM a 32K de contexto, el modelo cabe en una GPU de 16 GB y permite autocompletado, explicacion y refactorizacion de codigo sin conexion ni coste por token.
- Agente de programacion en IDE: la ventana de 32K y el modo thinking permiten mantener el contexto de varios archivos y razonar sobre cambios multi-archivo; la velocidad de 80,4 tokens/s con DFlash hace viable la interaccion en tiempo real.
- Generacion de tests y funciones en pipelines de CI: el modelo resuelve problemas tipo HumanEval+ y MBPP+, por lo que puede integrarse en tareas de sintesis de pruebas unitarias o funciones auxiliares con validacion posterior.
- Prototipado y evaluacion de modelos MoE en hardware de consumo: sirve como banco de pruebas para estudiar el impacto del podado de expertos y de la decodificacion especulativa sobre la calidad, con los scripts y datos de procedencia incluidos en `eval/`.
- Despliegue en servidores con una sola GPU de 16 GB: llama-server con `--parallel 1` ofrece un endpoint compatible con la API de OpenAI para un unico usuario o carga baja, con 0,9 GB de RAM de proceso mas la cache de fichero de la tabla n-gram.
- Investigacion sobre decodificacion especulativa: el helper DFlash2 y las mediciones de `eval/dflash.json` permiten reproducir el factor de aceleracion de 1,33 a 1,57 veces con intervalos de confianza al 95%.

## Benchmarks y rendimiento

Resultados publicados en la model card (una respuesta por problema, configuracion indicada en "Run it"; comparacion contra el UD-Q4_K_XL sin podar de unsloth):

| Benchmark | Este build (podado) | Sin podar (4 bits) | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas) | 108 | 114 | -5 puntos (IC 95%: -12 a +2) |
| HumanEval+ (164 problemas) | 146 | 150 | -2 puntos (IC 95%: -7 a +2) |
| MBPP+ (378 problemas) | 278 | 271 | +2 puntos (IC 95%: -2 a +6) |

Rendimiento medido en una NVIDIA DGX Spark, una peticion, 30 problemas de codigo:

| Metrica | Sin helper | Con DFlash2 |
|---|---|---|
| Velocidad de generacion (temp 0) | 56,1 tokens/s | 92,7 tokens/s |
| Velocidad de generacion (settings de "Run it") | 56,9 tokens/s | 80,4 tokens/s |
| VRAM a 32K | 13,1 GB | 14,4 GB |
| VRAM a 128K | 14,7 GB | 16,0 GB |

En temp 0 el helper mantiene 3,0 tokens por paso de verificacion; con los ajustes de muestreo recomendados, 2,6. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,1 GB a 32K de contexto sin helper; 14,4 GB con DFlash2; 14,7 GB a 128K sin helper. Con cache de contexto en 16 bits sube a 13,4 GB a 32K.
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, RTX 5070 Ti, A4000, L4). En A100 y H100 sobra VRAM y se puede ampliar contexto o usar cache de mas precision.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; en tarjetas de 12 GB no cabe el modelo completo y parte se ejecutaria desde memoria del sistema con la consiguiente penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli) con soporte Qwen4 (PR #33626, commit verificado `a274a3948`). No se menciona soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Memoria del sistema: 0,9 GB de RAM para el proceso del servidor mas la cache de fichero de la tabla n-gram (10,7 GB en disco, liberable por el sistema operativo).
- Latencia y throughput: 56,9 tokens/s sin helper y 80,4 tokens/s con DFlash2 en DGX Spark con una peticion; en una GPU de 16 GB las cifras variaran y no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench | Licencia | Formato |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B podado) | 35B totales / ~3B activos | 32K (16 GB) / 128K | 108/130 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B UD-Q4_K_XL (unsloth) | 35B totales / ~3B activos | 128K | 114/130 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B base (Qwen) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | safetensors |

El modelo sin podar ofrece mayor calidad en LiveCodeBench pero requiere 23,1 GB de VRAM a 32K, lo que lo excluye de tarjetas de 16 GB sin descarga a memoria del sistema. El modelo base en precision completa no esta cuantificado y no se han publicado sus resultados en los benchmarks citados dentro de la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad medible: -5 puntos en LiveCodeBench y -2 en HumanEval+ respecto al modelo sin podar; el intervalo de confianza de LiveCodeBench incluye el cero pero el de HumanEval+ no descarta degradacion leve.
- Sesgo de dominio: el podado se hizo sobre texto orientado a codigo, por lo que el rendimiento en otros dominios (redaccion, matematicas, multilingue) no esta evaluado y podria degradarse mas que en codigo.
- Dependencia obligatoria de la tabla n-gram: sin el archivo `Qwen4-35B-A3B-ngram-table-IQ4_NL.gguf_file` y el flag `--ple` el modelo no arranca.
- Requiere una version reciente de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no cargaran el modelo.
- Con DFlash2 a 128K de contexto se alcanzan 16,0 GB de VRAM, inviable en tarjetas de 16 GB; hay que reducir contexto o prescindir del helper.
- Riesgo de alucinacion: no evaluado en la model card; el modo thinking por defecto puede aumentar la latencia en respuestas simples.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la tabla n-gram provienen de terceros (Qwen y unsloth) y el helper DFlash2 de RadixArk; conviene verificar sus terminos.
- El autor advierte que las mediciones de velocidad se hicieron en una DGX Spark y que en una GPU de 16 GB los numeros diferiran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin podar de unsloth (referencia UD-Q4_K_XL): no disponible en la informacion proporcionada
- llama.cpp (soporte Qwen4, PR #33626): https://github.com/ggml-org/llama.cpp
- Paper REAP (expert pruning): no disponible en la informacion proporcionada
- Helper DFlash2 de RadixArk: no disponible en la informacion proporcionada
