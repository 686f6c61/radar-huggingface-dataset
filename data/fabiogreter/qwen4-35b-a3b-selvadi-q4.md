# fabiogreter/Qwen4-35B-A3B-selvadi-q4

## Resumen

Qwen4-35B-A3B-selvadi-q4 es una cuantizacion a 4 bits del modelo Qwen4-35B-A3B original de Qwen, convertida por el desarrollador independiente fabiogreter al formato de checkpoint propietario `qwen4_exp-affine-v1` que consume selvadi, un servidor de inferencia Metal para Apple Silicon escrito en Rust. El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos (8 activos por token) y una ventana de contexto de hasta 1.048.576 posiciones en el modelo fuente, con soporte de vision y un head de prediccion multi-token para decodificacion especulativa.

El objetivo de esta ficha es que el modelo se ejecute integramente en un unico Mac con GPU Apple Silicon gama M5 o posterior, tanto texto como imagenes, sin depender de frameworks de inferencia portables. Ademas de reducir los pesos a 4 bits (salvo el tower de vision y un pequeno conjunto de modulos costosos en 8 bits), el checkpoint incluye las tablas de n-gram embeddings, el head de drafting y el tower de vision dentro de los propios safetensors, lo que permite levantar un endpoint compatible con la API de OpenAI en local. Es relevante para desarrolladores que quieran evaluar modelos MoE de ~35B parametros totales en hardware de consumo Apple con decodificacion especulativa y capacidades multimodales.

Aviso importante de portabilidad: estos pesos solo cargan en selvadi. Transformers, vLLM, SGLang, MLX y llama.cpp no pueden leerlos por el layout de tensores, la metadata de cuantizacion y las tablas n-gram empaquetadas que son especificas del loader de este servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe): 40 capas con atencion completa cada cuarta capa y gated delta net entre medias, 256 expertos con 8 activos por token, 16 query heads sobre 2 KV heads, hidden size 2048, vocabulario 248.320 |
| Parametros totales | No disponible de forma verificada; el tag del repo indica 35B-A3B, pero el conteo de parametros no esta verificado. El modelo tiene 3.338 tensores en total (78 del draft head y 333 del vision tower) |
| Parametros activos | No disponible de forma verificada (etiqueta del nombre: A3B) |
| Longitud de contexto | Modelo fuente: 1.048.576 posiciones. Kernels del servidor: 262.144 posiciones |
| Tipos de cuantizacion | Afina per-modulo: 4 bits grupo 64 (expertos, atencion, embeddings, draft head); 4 bits grupo 32 (tablas n-gram embedding); 8 bits grupo 64 (gates MoE, gate del experto compartido, hyper-connection input mixes, block inject, proyecciones key/value de n-gram, proyeccion del indexer de atencion); tower de vision en bf16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato propietario `qwen4_exp-affine-v1` (18 archivos, 31,8 GiB); solo legible por selvadi |
| Tamano en disco | 34,1 GB en el repo (31,8 GiB de pesos) |
| Memoria en GPU | 21,3 GB de pesos en GPU + 12,8 GB de tablas n-gram leidas mediante page cache |
| Revision del modelo fuente | `849378c8db0d4537b7c6731738147378729d8920` |

## Arquitectura y entrenamiento

Arquitectura sin cambios respecto al modelo fuente Qwen4-35B-A3B: 40 capas, atencion completa intercalada cada cuarta capa con gated delta net en las capas intermedias, dimension oculta de 2048, atencion agrupada con 16 cabezas de consulta y 2 de clave-valor, y un MoE de 256 expertos con 8 activos por token. El vocabulario es de 248.320 tokens. Las tablas de n-gram embeddings aprendidas ocupan 160.003.584 filas (11,9 GiB a 4 bits). El modelo fuente soporta hasta 1.048.576 posiciones de contexto.

La cuantizacion se aplica de forma afin per-modulo, no uniforme. Los expertos, la atencion, los embeddings y el head de drafting se guardan a 4 bits con grupo 64. Las tablas n-gram usan 4 bits con grupo 32 porque sus filas son cortas y se leen individualmente. Un conjunto pequeno en numero de parametros pero sensible en calidad (gates MoE, gate del experto compartido, hyper-connection input mixes, block inject, proyecciones key/value n-gram y proyeccion del indexer de atencion) se mantiene a 8 bits con grupo 64 para no alterar decisiones de routing y mezclas. El tower de vision se conserva en bf16 byte a byte del origen (0,9 GB), y el head de prediccion multi-token se mantiene cuantizado para decodificacion especulativa. No hay informacion sobre el dataset de entrenamiento, tokens vistos, RLHF/DPO o recetas de ajuste en la model card proporcionada; todo ello corresponde al modelo base Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno con ventana efectiva de hasta 262.144 posiciones en el servidor selvadi (1.048.576 en el modelo fuente).
- Razonamiento y control de esfuerzo por parametro `reasoning_effort` con valores `low`, `medium`, `high`, `xhigh` (en la plantilla Qwen4 no existe `medium`, se envia como `high`; `max` equivale a `xhigh`).
- Vision: acepta imagenes PNG y JPEG mediante data URI base64, escaladas a un maximo de 2 megapixeles, procesadas con el tower de vision conservado en bf16.
- Decodificacion especulativa con el head de prediccion multi-token incluido en el checkpoint (aceptacion de drafts del 69 % en texto de documentacion y codigo).
- Servidor con API compatible con OpenAI: endpoints `/v1/chat/completions` y completions.
- Soporte para procesamiento en lote de hasta 4 peticiones concurrentes (las peticiones en lote decodifican sin drafting; solo las peticiones individuales usan decodificacion especulativa).
- Capacidad de ejecutarse integramente en Apple Silicon via Metal 4, sin acceso a red ni descarga de pesos en tiempo de inferencia.
- No consta soporte explicito de tool calling ni de agentes en la informacion disponible, mas alla de su uso como endpoint compatible con OpenAI.

## Casos de uso

- Asistente local en Mac de gama alta: el servidor selvadi expone un endpoint compatible con OpenAI, por lo que se puede conectar a clientes tipo chat o pipelines internos y ejecutar Qwen4-35B-A3B sin depender de la nube. Encaja en entornos con requisitos de privacidad donde la ventana de 262.144 posiciones permite adjuntar documentacion extensa o repositorios completos.
- Analisis de capturas y documentos visuales: gracias al tower de vision en bf16 y la aceptacion de data URI base64 en peticiones de chat, es adecuado para transcribir pantallazos, revisar diagramas tecnicos o extraer informacion de imagenes de documentacion (hasta 2 MP por imagen), combinado con contexto textual largo.
- Razonamiento sobre codigo con prompts extensos: la ventana de 262.144 posiciones permite pegar modulos, logs y ficheros de configuracion en una sola conversacion. El servidor esta disenado para ejecutarse en local sobre codigo y documentacion real, con prefill medido de ~4.100 a 4.900 tokens/s en un M5 Max.
- Sustitucion local de API OpenAI en entornos de desarrollo: al hablar el mismo protocolo, se puede apuntar cualquier cliente compatible a `http://127.0.0.1:8000/v1/chat/completions` para prototipar aplicaciones conversacionales sin costes por token y sin salida de datos.
- Generacion de codigo interactiva: con decodificacion especulativa activada por defecto en peticiones individuales (168 tok/s a 4K de contexto en M5 Max), es viable como autocompletado o copiloto local en editores, siempre que la sesion no comparta lote con otras peticiones.
- Analisis multimodal de soporte tecnico: combinando imagen y texto en una misma peticion se pueden describir capturas de errores, tickets con imagenes o esquemas y utilizar el contexto largo para incluir manuales y versiones del producto.
- Evaluacion e investigacion de cuantizacion MoE: por su mezcla de 4 bits y 8 bits por modulo, resulta un banco de pruebas concreto para medir impacto de cuantizacion per-modulo en routing de expertos e indexer de atencion.
- Ejecucion offline en despliegue edge: al no requerir descargas ni servicios externos y poder lanzarse con `--max-seq 131072`, encaja en estaciones de trabajo Mac aisladas con 34 GB de disco libre y sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de velocidad del servidor selvadi medidas sobre un M5 Max de 40 nucleos de GPU y 128 GB de memoria, a traves de la API HTTP, con prompts de documentacion y codigo reales, 256 tokens greedy por ejecucion y medianas de tres repeticiones (fecha 2026-12-28; la columna "sin drafts" de 2026-12-07). Se indica entre parentesis el valor de la variante XL (atencion, experto compartido, LM head y embedding a 8 bits).

| Contexto | Prefill (tok/s) | Decode con 1 draft (tok/s) | Decode sin drafts (tok/s) |
|---:|---:|---:|---:|
| 4K | 4.188 (4.174) | 168 (154) | 164 (145) |
| 16K | 4.859 (4.828) | 166 (151) | 161 (142) |
| 32K | 4.936 (4.951) | 159 (150) | 156 (138) |
| 64K | 4.853 (4.834) | 154 (148) | 151 (135) |

Tasa de aceptacion de drafts: 69 % sobre ese texto. Las peticiones en lote decodifican sin drafts. Este checkpoint es un 4-10 % mas rapido que la variante XL. Para Qwen3.8-Flash-Next se observo que XL mejora la fiabilidad en turnos agenticos largos; para Qwen4-35B-A3B esto no esta medido.

## Requisitos de hardware

- GPU: Apple Silicon M5 o posterior, familia GPU 10 o superior. El servidor rechaza arrancar en M1 a M4.
- Sistema operativo: macOS 26 o posterior (objetivo Metal 4). No compila en versiones anteriores.
- Memoria: el servidor carga 21,3 GB de pesos en memoria de GPU y lee 12,8 GB de tablas n-gram mediante page cache. Solo se ha probado en un M5 Max de 128 GB; por tamano, un Mac M5 con 64 GB deberia ser suficiente.
- Disco: 34 GB libres, mas espacio adicional si se activa el tier a disco de la cache de sesion.
- No cabe en GPU de consumo NVIDIA (RTX 4090, etc.) ni en GPUs de centro de datos (A100, H100) en este formato: los pesos solo los carga selvadi sobre Metal, y ademas el layout es propietario.
- Despliegue: exclusivamente mediante selvadi, compilado con Cargo (`cargo build --release --locked --manifest-path selvadi/Cargo.toml`) y ejecutado con `--model`, `--bind` y `--max-seq` (por ejemplo 131.072). La model card indica explicitamente que no es compatible con Transformers, vLLM, SGLang, MLX ni llama.cpp; no hay disponibilidad de Ollama ni TGI para este formato.
- Latencia y rendimiento esperados segun la tabla anterior: prefill ~4.100-4.900 tok/s y decode ~150-170 tok/s en M5 Max a contextos de 4K a 64K con drafting activado.
- Consumo de batching: hasta 4 peticiones en paralelo, sin drafts en modo lote.
- Memoria adicional para cache de sesion no cuantificada en la informacion disponible; la model card indica que la cache de sesion vive en el working set recomendado y puede tener tier a disco.

## Comparativa con modelos similares

La model card menciona la variante `fabiogreter/Qwen4-35B-A3B-selvadi-q4-xl` del mismo modelo base, además del propio modelo fuente. No se dispone de datos de terceros para comparar con otros MoE de ~35B activos ~3B porque esos números no están en la información proporcionada.

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Compatibilidad | Velocidad (M5 Max, 4K decode con draft) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-selvadi-q4 | 35B totales / A3B (no verificados), 3.338 tensores | 1.048.576 en fuente; 262.144 en servidor | safetensors `qwen4_exp-affine-v1`, 4 bits y seleccion en 8 bits, tower de vision bf16 | Apache 2.0 | Solo selvadi | 168 tok/s (154 XL) |
| Qwen4-35B-A3B-selvadi-q4-xl | mismo base; atencion, experto compartido, LM head y embedding a 8 bits | igual que la variante q4 | safetensors `qwen4_exp-affine-v1`, 8 bits en modulo citado | Apache 2.0 | Solo selvadi | 154 tok/s (4-10 % mas lento) |
| Qwen/Qwen4-35B-A3B (modelo fuente) | 35B-A3B segun tags del repo | 1.048.576 | safetensors portables | Apache 2.0 | Transformers, vLLM, SGLang, MLX, llama.cpp (segun practicas del ecosistema) | No disponible |

## Limitaciones y advertencias

- Portabilidad nula: los pesos no cargan fuera de selvadi. Transformers, vLLM, SGLang, MLX y llama.cpp no pueden leerlos por el layout de tensores, la metadata de cuantizacion y las tablas n-gram empaquetadas del formato propietario. Si se necesita formato portable, hay que partir del repo base Qwen/Qwen4-35B-A3B.
- Dependencia de hardware y sistema: no arranca en M1 a M4, requiere M5 o posterior con GPU family 10 y macOS 26 o mas reciente.
- Cuantizacion: la salida no es bit a bit identica a la referencia en bf16; los empates cercanos en el argmax pueden resolverse de forma distinta.
- Imagen: se aceptan solo imagenes PNG o JPEG como data URI base64, escaladas a un maximo de 2 megapixeles; no hay soporte de video ni de descarga por URL.
- Concurrencia: solo hasta 4 peticiones decodifican en paralelo, y las peticiones en lote pierden la decodificacion especulativa.
- Controles de razonamiento: los controles de thinking del servidor (presupuestos, nudges) se construyeron para Qwen3.8-Flash-Next y no actuan sobre los prompts de este modelo.
- Idiomas soportados no disponibles en la informacion proporcionada, por lo que no se puede garantizar calidad en castellano u otras lenguas sin evaluacion propia.
- Riesgo de alucinacion estandar en modelos conversacionales de este tamano; el contexto largo no elimina el riesgo, solo reduce la necesidad de truncar fuentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero exige conservar avisos de copyright y licencia y no impone garantias.
- La variante XL se recomienda solo si se valora fiabilidad en turnos agenticos largos: para Qwen4-35B-A3B este beneficio no esta medido, mientras que cuesta 4-10 % de velocidad.
- Rendimiento medido exclusivamente en un M5 Max de 40 nucleos y 128 GB; extrapolar a otros modelos M5 con 64 GB o con menos nucleos de GPU no esta validado mas alla de la estimacion de que deberia caber en memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabiogreter/Qwen4-35B-A3B-selvadi-q4
- Variante XL: https://huggingface.co/fabiogreter/Qwen4-35B-A3B-selvadi-q4-xl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del servidor selvadi: https://github.com/fabiogreter/selvadi
- Documento de rendimiento del servidor: https://github.com/fabiogreter/selvadi/blob/main/docs/performance.md
