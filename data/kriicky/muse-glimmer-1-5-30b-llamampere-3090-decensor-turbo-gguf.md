# Kriicky/Muse-Glimmer-1.5-30B-LlamAmpere-3090-Decensor-Turbo-GGUF

## Resumen

Muse-Glimmer-1.5-30B-LlamAmpere-3090-Decensor-Turbo-GGUF es un paquete de despliegue publicado por Kriicky que empaqueta los pesos INT4 Q4_K del modelo Muse-Glimmer 1.5 30B de Meta, junto con el drafter DFlash-2 y el proyector de vision, en formato GGUF para su uso con llamAmpere, un fork de llama.cpp orientado a GPUs Ampere. No se modifican los pesos del modelo base: los tres ficheros de modelo son byte a byte identicos a los de Meta (verificables por sha256). Lo que anade el autor es un mapa de decensor en tiempo de ejecucion, una configuracion de lanzamiento ajustada para una RTX 3090 de 24 GB y las mediciones asociadas.

El problema que resuelve es de ingenieria de despliegue: conseguir decodificacion especulativa con 256k de contexto en una unica RTX 3090, algo que segun el autor es un 23% a un 32% mas rapido en decodificacion que el mismo motor con su configuracion por defecto. Es relevante para desarrolladores que quieren ejecutar localmente un modelo de 30B en cuantizacion INT4 con contexto muy largo sin recurrir a hardware de datacenter.

La ficha debe leerse teniendo en cuenta que el repositorio es no oficial, tiene 0 descargas y 0 likes en el momento de la consulta, y que su licencia apache-2.0 corresponde a la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer; el paquete no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256k), configurado en los ajustes de lanzamiento |
| Tipos de cuantizacion | INT4 Q4_K (unico formato distribuido en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que si se detalla es el esquema de inferencia: se usa un modelo objetivo de 30B en INT4 Q4_K acompanado de un drafter DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) para decodificacion especulativa, con `--spec-type draft-dflash` y un maximo de 7 tokens especulados por ronda. Existe tambien un proyector de vision (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`) que, segun el autor, todavia no carga correctamente.

Las innovaciones tecnicas destacadas son de runtime, no de entrenamiento: el mapa de decensor (587.296 bytes, unico binario nuevo del repo) aplicado con `--decensor`, y dos variables de entorno que controlan que kernel int8 de filas reducidas se usa en el paso de verificacion. `GGML_CUDA_MMQ_EXACT=1` mantiene el kernel exacto y es identico en salida; `GGML_CUDA_MMQ_FEW=1` (modo rapido) usa el kernel no exacto en el modelo objetivo y reduce la verificacion de 30,5 ms a 24,8 ms por ronda, a costa de no ser bit a bit identico. El modo exacto (`GGML_CUDA_MMQ_FEW=draft`) solo aplica el kernel no exacto al drafter y produce salida bit a bit identica a los ajustes de stock (52 de 52 ejecuciones fijas, segun el autor). El modelo expone un parametro de esfuerzo de razonamiento (`reasoning_effort`) con valores low, medium, high y xhigh; `enable_thinking` se ignora.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable por peticion (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Decodificacion especulativa con drafter DFlash-2 para acelerar la generacion.
- Contexto de 256k tokens, adecuado para documentos largos y conversaciones extensas.
- Servidor compatible con la API de OpenAI (endpoint `/v1/chat/completions`).
- Soporte de mapa de decensor en tiempo de ejecucion para eliminar rechazos del modelo (etiqueta `uncensored`).
- Vision: el repo incluye proyector multimodal (`mmproj`), pero segun el autor no carga todavia en esta configuracion.
- Soporte de plantillas de chat via `--jinja`.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en una RTX 3090 con 256k de contexto y modo de razonamiento ajustable por peticion, lo que permite mantener repositorios o ficheros largos en el contexto y bajar el esfuerzo de razonamiento a `low` para tareas simples.
- Procesamiento de documentos extensos en local: con 256.000 tokens de ventana se pueden analizar manuales, contratos o bases de codigo completas sin trocear, siempre que el documento este en ingles.
- Chat de atencion al cliente autoalojado: el servidor expone la API de OpenAI, por lo que se puede conectar directamente a clientes y orquestadores existentes sin adaptadores propios.
- Generacion de texto sin filtros en entornos internos: el mapa de decensor permite desactivar los rechazos del modelo en un entorno controlado, util para investigacion sobre seguridad o evaluacion de sesgos.
- Prototipado de inferencia especulativa: el paquete incluye configuracion de llama-swap y benchmarks, lo que sirve como base reproducible para medir el impacto de la decodificacion especulativa en GPUs Ampere.
- Evaluacion comparativa de kernels: las variables `GGML_CUDA_MMQ_FEW` y `GGML_CUDA_MMQ_EXACT` permiten alternar entre modo rapido y modo exacto para medir la perdida de fidelidad frente a la ganancia de velocidad.
- Despliegue en estacion de trabajo unica: al caber en 24 GB de VRAM con pico de unos 22,5 GiB, es viable en un equipo personal con una sola GPU, sin infraestructura de servidor.

## Benchmarks y rendimiento

El autor reporta mediciones de rendimiento de inferencia, no de benchmarks de calidad del modelo:

| Metrica | Valor |
|---|---|
| VRAM tras carga | ~20,9 GiB |
| VRAM pico a 256k con drafter y decensor | ~22,5 GiB (23.049 de 24.576 MiB) |
| Mejora de decodificacion vs. ajustes por defecto | 23% a 32% |
| Verificacion por ronda, modo rapido | 24,8 ms (frente a 30,5 ms) |
| Penalizacion del modo exacto frente al rapido | 13% a 21% mas lento en decodificacion |
| Coste de quitar `GGML_CUDA_MMQ_EXACT=1` | ~5% de decodificacion |
| Consistencia del modo exacto | 52 de 52 ejecuciones identicas a stock |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: unos 20,9 GiB tras la carga y un pico de unos 22,5 GiB a 256k de contexto con drafter y mapa de decensor. El autor advierte de no ejecutar nada mas en la GPU.
- GPU recomendada: RTX 3090 de 24 GB. El autor indica que solo ha probado esa tarjeta y que los ajustes estan calibrados para ella.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; no se documenta compatibilidad con otras tarjetas.
- Disco: unos 19 GB (el repositorio ocupa 19,2 GB).
- Motor de despliegue: llamAmpere v0.9.2.1 o superior (fork de llama.cpp); segun el autor no carga en llama.cpp estandar. Se incluye configuracion de llama-swap.
- Ajustes de lanzamiento relevantes: `-ngl 999`, `-fa on`, `-t 6`, `--cache-reuse 256`, `-c 262144`, `--temp 1.0 --top-p 0.95 --top-k 64` (recomendacion de Meta).
- Latencia y throughput: no se publican tokens por segundo absolutos; solo las comparativas relativas de la tabla de benchmarks.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo ni de comparativas con alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer 1.5 30B (este paquete, GGUF INT4) | 30B | 256k | apache-2.0 | GGUF para llamAmpere, RTX 3090 |
| Muse-Glimmer 1.5 30B (repo original de Meta, GGUF) | 30B | no disponible en esta informacion | apache-2.0 | GGUF en `meta-models/Muse-Glimmer-1.5-30B-GGUF` |
| Muse-Glimmer 1.5 30B (modelo base) | 30B | no disponible en esta informacion | apache-2.0 | `meta-models/Muse-Glimmer-1.5-30B` |

## Limitaciones y advertencias

- Repositorio no oficial: no esta afiliado, respaldado ni soportado por Meta. Solo los pesos son de Meta; el mapa de decensor, los ajustes y los benchmarks son del autor.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Dependencia de un fork concreto: requiere llamAmpere v0.9.2.1 o superior y no carga en llama.cpp estandar, lo que ata el despliegue a un proyecto de terceros.
- Hardware muy especifico: ajustes calibrados exclusivamente para RTX 3090 de 24 GB; no hay datos para otras GPU.
- Modo rapido no determinista: `GGML_CUDA_MMQ_FEW=1` no produce salida bit a bit identica a los ajustes de stock, lo que puede ser inaceptable en entornos que exigen reproducibilidad.
- Vision no operativa: el proyector multimodal incluido no carga todavia segun el autor.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Mapa de decensor: elimina los rechazos del modelo, lo que incrementa el riesgo de generar contenido inapropiado o danino; debe usarse solo en entornos controlados y con evaluacion de seguridad propia.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; el modo de razonamiento por defecto es `xhigh`, lo que puede aumentar coste y latencia si no se ajusta por peticion.
- Licencia: apache-2.0 segun la ficha, pero conviene verificar las condiciones del modelo base de Meta antes de uso comercial.
- Consumo de VRAM muy ajustado: el pico de 22,5 GiB sobre 24 GB deja poco margen y obliga a dedicar la GPU en exclusiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kriicky/Muse-Glimmer-1.5-30B-LlamAmpere-3090-Decensor-Turbo-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llamAmpere (fork de llama.cpp): https://github.com/JakeATX/llamAmpere
- Release de llamAmpere v0.9.2.1: https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.2.1
