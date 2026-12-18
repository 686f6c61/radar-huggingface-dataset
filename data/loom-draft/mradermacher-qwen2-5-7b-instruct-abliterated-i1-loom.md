# loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF `Qwen2.5-7B-Instruct-abliterated.i1-Q4_K_M.gguf`, publicado por mradermacher. El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parámetros de Alibaba Qwen, en su variante "abliterated" (una modificación de los pesos que elimina la direccion de rechazo en las capas de atencion/MLP para reducir las negativas del modelo) y cuantizado en Q4_K_M.

La relevancia de este paquete es de infraestructura, no de modelado: Loom es un runtime de inferencia para GPUs AMD (ROCm/hrx-system) orientado a APUs Strix Halo, y este repositorio publica los binarios precompilados y las mediciones comparativas frente a llama.cpp ROCm. Segun la model card, Loom obtiene entre un 3 % y un 29 % mas de velocidad de decodificacion y entre un 18 % y un 25 % mas de prefill que la mejor configuracion de llama.cpp en el mismo hardware.

Se trata de un paquete en estado de borrador ("draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde el commit concreto de `loom-port` indicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con RoPE, SwiGLU y GQA; el paquete Loom no modifica el checkpoint |
| Parametros totales | 7,61 mil millones (Qwen2.5-7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (limite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este paquete); el repositorio base de mradermacher ofrece otras cuantizaciones GGUF |
| Idiomas soportados | no disponible en la informacion del repositorio (Qwen2.5-Instruct cubre oficialmente 29 idiomas, entre ellos espanol, ingles, chino, frances, aleman, portugues, italiano, arabe, ruso, japones y coreano) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` mas `model.json`; el GGUF original no se modifica |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer causal denso de 7,61 mil millones de parametros con 28 capas, atencion con query/key/value agrupadas (GQA, 4 cabezas KV por cada 28 cabezas de query), embeddings de 3.584 dimensiones y ventana de contexto nativa de 32.768 tokens. El entrenamiento de Qwen2.5-Instruct parte de un preentrenamiento de 18 billones de tokens y se completa con ajuste supervisado y optimizacion por preferencias; no se dispone de detalle sobre la mezcla exacta de datos en la informacion proporcionada.

La variante "abliterated" de mradermacher (heredera del metodo huihui-ai) aplica una ablacion ortogonal sobre los pesos para suprimir la direccion de rechazo, de modo que el modelo responde a peticiones que la version instruct original rechazaria. Esta modificacion no se ha reentrenado ni validado con evaluaciones publicadas en la informacion disponible, por lo que su impacto en calidad y seguridad es incierto.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: Loom genera kernels especificos para la GPU AMD objetivo a partir del GGUF, con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`), lo que explica las ganancias de rendimiento frente a llama.cpp ROCm. No hay decodificacion especulativa: el GGUF no incluye cabecera MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento, matematicas y generacion de codigo heredados de Qwen2.5-7B-Instruct (sin evaluaciones propias en este repositorio).
- Capacidad multilingue del modelo base (29 idiomas oficiales de Qwen2.5), aunque el repositorio no declara lista de idiomas.
- Tool calling / function calling: estado "no determinado" en la tabla de caracteristicas de la model card.
- Modo de razonamiento extenso (etiquetas think): no aplica en este paquete.
- Entrada de imagen y entrada/salida de audio: estado "no determinado".
- Decodificacion especulativa: no aplica (sin drafter ni cabecera MTP).
- Concurrencia: 1 peticion simultanea configurada en el preset; maximo de 4.096 tokens de salida.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el paquete sirve un endpoint compatible con OpenAI en `127.0.0.1:8080`, util para prototipos de chat en un equipo sin GPU NVIDIA y con hasta 32k tokens de contexto por peticion.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y un prefill medido de 1.098 tok/s a 32k, es viable resumir o extraer informacion de contratos, informes o expedientes de decenas de paginas en una sola pasada.
- Generacion de codigo en entornos aislados: el modelo base rinde bien en tareas de programacion y el despliegue local evita enviar codigo propietario a servicios en la nube; util en estaciones de trabajo de desarrollo con GPU AMD.
- Evaluacion de runtimes de inferencia AMD: el repositorio incluye metodologia y cifras frente a llama.cpp ROCm, por lo que sirve como referencia reproducible para comparar motores en Strix Halo.
- Chat sin filtros de rechazo para investigacion sobre seguridad: la variante abliterated permite estudiar el comportamiento del modelo ante peticiones sensibles, siempre que se respete la licencia MIT y se asuman los riesgos.
- Automatizacion de tareas de texto por lotes (clasificacion, extraccion, reescritura) en un servidor pequeno: con 47,7 tok/s de decodificacion en prompt corto y una sola peticion concurrente, es adecuado para cargas secuenciales mas que para alto trafico.
- Base para fine-tuning o destilacion: al estar en GGUF Q4_K_M y con licencia MIT, puede servir como punto de partida para adaptaciones locales, aunque para entrenar conviene partir del checkpoint en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en AMD Strix Halo (limite de 85 W, runner DevLab Dispatch X2-LA03-S03-D07, medido el 2026-12-18):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 47,7 | +3 % |
| Decodificacion tok/s, contexto 2k | 45,5 | +4 % |
| Decodificacion tok/s, contexto 32k | 28,1 | +29 % |
| Prefill tok/s, documento 1k | 1.767,8 | +25 % |
| Prefill tok/s, documento 2k | 1.757,4 | +25 % |
| Prefill tok/s, documento 8k | 1.542,5 | +19 % |
| Prefill tok/s, documento 16k | 1.371,9 | +19 % |
| Prefill tok/s, documento 32k | 1.097,0 | +18 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts; Loom con espera activa; mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 7,6B ocupa aproximadamente 4,7 GB de pesos; con overhead de contexto y pool fijo de Loom, se recomienda reservar entre 6 y 8 GB de memoria unificada o dedicada.
- GPU objetivo: APUs AMD Strix Halo (Ryzen AI Max) con ROCm/hrx-system; las mediciones se hicieron en runners DevLab Dispatch con limite de 85 W.
- GPU consumer: cabe en GPUs AMD con 8 GB o mas de VRAM bajo ROCm; en GPUs NVIDIA no es el camino soportado por este paquete (Loom es especifico de AMD), aunque el GGUF original puede ejecutarse con llama.cpp u Ollama.
- Opciones de despliegue: `lemonade pull` (con la advertencia de que Lemonade 0.3.0 aun no sirve estos programas), `loom-fetch` + `loom-serve` desde `hrx-loom[hf]==0.3.0`, o compilando `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel; alternativamente, llama.cpp ROCm con el GGUF original.
- Latencia y throughput: 47,7 tok/s de decodificacion en prompt corto, 28,1 tok/s a 32k de contexto y 1.098 tok/s de prefill a 32k en Strix Halo a 85 W; una sola peticion concurrente.
- Almacenamiento: el paquete incluye programas `.loom` generados para la GPU objetivo, por lo que no es portable entre arquitecturas sin regenerarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated (este paquete, Q4_K_M en Loom) | 7,6B denso | 32.768 | 47,7 tok/s decod. en Strix Halo; sin benchmarks de calidad publicados | MIT | GGUF + paquete Loom para AMD |
| Qwen2.5-7B-Instruct (original) | 7,6B denso | 32.768 (hasta 128k con RoPE scaling) | Sin mediciones en esta informacion; referencia de calidad del modelo base | Apache 2.0 (Qwen2.5) | GGUF, safetensors, amplio soporte |
| Llama 3.1 8B Instruct | 8,0B denso | 131.072 | Sin mediciones en esta informacion | Llama 3.1 Community License | GGUF, safetensors, amplio soporte |
| Mistral 7B Instruct v0.3 | 7,2B denso | 32.768 | Sin mediciones en esta informacion | Apache 2.0 | GGUF, safetensors |

La comparativa de rendimiento solo es valida frente a llama.cpp ROCm ejecutando el mismo GGUF; no hay datos que permitan comparar calidad con los modelos alternativos. La diferencia principal frente a Qwen2.5-7B-Instruct original es la ablacion de rechazo y la licencia MIT del paquete (el modelo base de Qwen se distribuye bajo Apache 2.0).

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin aviso; no es apta para productos expuestos a usuarios sin moderacion adicional.
- No hay evidencia de validacion de kernels ni de comparacion token a token contra llama.cpp (`kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia"), por lo que la correccion numerica del runtime no esta demostrada.
- Estado de borrador: hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto, lo que implica riesgo de incompatibilidad futura.
- Especifica de AMD Strix Halo: los programas `.loom` se generan para esa GPU; no hay portabilidad a NVIDIA ni a otras arquitecturas AMD sin regenerar.
- Concurrencia limitada a 1 peticion simultanea en el preset; el rendimiento con 4 flujos no se midio.
- Sin decodificacion especulativa (no hay drafter ni cabecera MTP), lo que limita el techo de decodificacion.
- Riesgo de alucinacion propio de un modelo de 7B cuantizado en Q4_K_M; la cuantizacion puede degradar tareas de razonamiento y codigo.
- Tool calling, vision y audio no estan determinados: no deben asumirse en produccion.
- La licencia MIT del paquete no exime de cumplir las condiciones del modelo base Qwen2.5 (Apache 2.0) ni de las obligaciones de atribucion.
- Los datos de rendimiento provienen de un unico tipo de runner y limite de potencia (85 W); los resultados pueden variar en otro hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom
- GGUF base: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50200760201
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
