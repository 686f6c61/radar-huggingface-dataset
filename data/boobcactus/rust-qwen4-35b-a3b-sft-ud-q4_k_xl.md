# boobcactus/rust-qwen4-35b-a3b-sft-ud-q4_k_xl

## Resumen

`rust-qwen4-35b-a3b-sft-ud-q4_k_xl` es una cuantizacion GGUF de un ajuste fino completo del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario boobcactus en Hugging Face. El ajuste se ha orientado a instrucciones de programacion en Rust, entrenando la torre de texto completa de 35B mientras se mantenia congelada la tabla de n-gramas de 20B. El resultado se distribuye en dos ficheros GGUF con cuantizacion UD-Q4_K_XL de Unsloth, con matriz de importancia (imatrix) generada a partir de un corpus de ingenieria de software mitad en Rust.

El modelo se presenta como un fine-tune experimental para su uso en llama.cpp (build b12969 o superior), con soporte de decodificacion especulativa mediante la cabeza MTP. Incluye una plantilla de chat propia ("Qwen Sharp for Qwen4 v1.0.1") que gestiona el modo de razonamiento y las etiquetas think. No se ha publicado evaluacion alguna del modelo y la licencia no aparece especificada en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) basada en Qwen4-35B-A3B, con torre de texto de 35B y tabla de n-gramas de 20B |
| Parametros totales | 56.376.690.560 (metadatos del Hub; 35B en la torre de texto + 20B en la tabla de n-gramas) |
| Parametros activos | No disponible (la designacion A3B sugiere 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible (las filas de entrenamiento llegan a 16.384 tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL (per-tensor 4-bit sobre Q4_K_M con imatrix); tabla de n-gramas en IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (dos ficheros); compatible con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con una torre de texto de 35B de parametros y una tabla de n-gramas de 20B. En este ajuste se ha entrenado exclusivamente la torre de texto (35B) con un fine-tune completo; la tabla de n-gramas permanecio congelada. El entrenamiento se hizo con Halo 1.3.1, con paralelismo de expertos sobre 8 nodos, durante una epoca completa en 8 GPU B200, con tasa de aprendizaje 5e-6 en un esquema coseno con 32 pasos de warm-up, 32 filas empaquetadas por paso, filas de hasta 16.384 tokens y 456 pasos de optimizacion. La perdida final registrada fue 0,2927 (frente a 0,512 en el primer paso).

Los datos de entrenamiento provienen de una muestra aleatoria con semilla del 40 % de las filas de `boobcactus/rust-sft-metaset` (repositorio privado): 193.493 de 483.733 filas, por lo que no se ha utilizado el dataset completo. Las filas que superan `max_row_length_tokens` se descartan durante el entrenamiento. La plantilla de chat es "Qwen Sharp for Qwen4 v1.0.1" (`chat_template.jinja`), que introduce un system prompt de concision cuando no hay turno de sistema y genera un bloque de etiquetas think vacio al inicio de cada respuesta. La cuantizacion usa una matriz de importancia obtenida de un corpus de ingenieria de software mitad en Rust, con el esquema per-tensor de 4 bits de Unsloth sobre Q4_K_M.

## Capacidades

- Generacion de texto y de codigo, con orientacion especifica a programacion en Rust.
- Razonamiento en modo extendido mediante las etiquetas think gestionadas por la plantilla Qwen Sharp.
- Conversacion multi-turno con plantilla de chat propia.
- Decodificacion especulativa asistida por la cabeza MTP del modelo base (`--spec-type draft-mtp` en llama.cpp).
- Soporte de vision opcional mediante el `mmproj-BF16.gguf` de Unsloth para el modelo base (la torre de vision no fue entrenada en el ajuste).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No disponible: soporte de tool calling, function calling o agentes no se documenta en la informacion.

## Casos de uso

- Asistencia de programacion en Rust: el modelo puede generar y completar codigo en Rust en tareas de instruccion, gracias a que el ajuste se ha hecho sobre aproximadamente 193.000 filas de instrucciones de Rust y la imatrix esta dominada por codigo Rust.
- Revision de codigo en pipelines de integracion continua: en su formato GGUF puede desplegarse en un servidor llama.cpp para revisar diffs o sugerir correcciones en un repositorio Rust.
- Evaluacion de tecnicas de cuantizacion: la tabla de n-gramas intercambiable (IQ4_NL) permite experimentar con tablas mas precisas de Unsloth para estudiar el impacto en calidad.
- Despliegue en GPU de consumo: con `-ncmoe 20` cabe en GPUs de 24 GB y de 32 GB con offload activacion selectiva, util para desarrollo local de herramientas Rust.
- Investigacion sobre ajuste fino completo en MoE: el historial de entrenamiento (perdida, grad_norm, numero de tokens vistos) sirve como referencia reproducible para estudios de escalado.
- Analisis de ingenieria de software multilingue: la imatrix y los datos mixtos de Rust permiten probar el comportamiento del modelo en consultas tecnicas entre lenguajes.
- Prototipado en llama.cpp con decodificacion especulativa: el soporte de MTP por defecto permite medir latencias y throughput en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion UD-Q4_K_XL de un modelo de ~56B parametros con tabla de 20B en IQ4_NL ocupa en disco 36,6 GB, por lo que el peso en VRAM con todos los tensores en GPU se situa en torno a ese tamaño; el offload de la tabla de n-gramas a CPU (`-ot per_layer_token_embd=CPU`) reduce sustancialmente el requisito.
- GPU recomendadas: 8 x NVIDIA B200 para el entrenamiento del ajuste; para inferencia, se documenta funcionamiento en GPU de 32 GB y de 24 GB (con `-ncmoe 20`).
- GPU de consumo: cabe en tarjetas de 24 GB y 32 GB (por ejemplo, RTX 4090 de 24 GB) con configuracion de offload; el ejemplo de uso del autor usa `--load-mode mmap --lazy-mode on`.
- Opciones de despliegue: llama.cpp (b12969 o superior) mediante `llama-server` con `--jinja`, `--spec-type draft-mtp` y `--spec-draft-n-max 2`; compatibilidad con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rust-qwen4-35b-a3b-sft-ud-q4_k_xl (este) | 56,4B totales (35B texto + 20B n-gramas) | No disponible | No disponible | GGUF (UD-Q4_K_XL) | Fine-tune de Qwen4-35B-A3B en datos Rust; sin evaluacion |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | No disponible | Original | Modelo base sin ajuste Rust; torre de vision incluida |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | No disponible | GGUF | Cuantizaciones de Unsloth con tablas de n-gramas mas precisas en `engram/` |

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluacion de este modelo; no hay medidas de calidad, alucinacion ni rendimiento.
- El ajuste se ha hecho sobre el 40 % muestreado del dataset Rust SFT, no sobre el conjunto completo, lo que limita la cobertura de dominios.
- La licencia no esta declarada en los metadatos del Hub, por lo que el uso comercial es incierto y debe verificarse con el modelo base y el autor.
- La plantilla Qwen Sharp genera un prompt de sistema de concision cuando no hay system turn y un bloque de etiquetas think vacio al inicio de cada respuesta; debe servirse con el `chat_template.jinja` incluido para mantener el comportamiento esperado.
- La torre de vision no fue entrenada; el soporte de imagen depende del `mmproj-BF16.gguf` del modelo base.
- Desconocimiento documentado sobre tool calling, agentes y capacidades multilingues; no deben asumirse.
- El despliegue requiere llama.cpp b12969 o superior y los dos ficheros GGUF; con `--mmproj` y en GPU de 24 GB se necesita `-ncmoe 20`.
- No hay garantia de que la cuantizacion UD-Q4_K_XL preserve la precision del modelo en programacion Rust sin una evaluacion propia.

## Enlaces

- Modelo: https://huggingface.co/boobcactus/rust-qwen4-35b-a3b-sft-ud-q4_k_xl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth con tablas n-gramas alternativas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de entrenamiento (privado, referencia): boobcactus/rust-sft-metaset (sin enlace publico disponible)
