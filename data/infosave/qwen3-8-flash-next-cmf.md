# infosave/Qwen3.8-Flash-Next-cmf

## Resumen

Qwen3.8-Flash-Next-cmf es una distribucion cuantizada en formato CMF del modelo Qwen3.8-Flash-Next, un transformer hibrido de mezcla de expertos (MoE) de 125.000 millones de parametros totales con 6.000 millones activos por token, desarrollado originalmente por Qwen y redistribuido en este formato por el usuario infosave. El modelo combina 36 capas Gated DeltaNet con 12 capas de atencion dispersa, 512 expertos por capa, una tabla de n-gramas de 51.000 millones de parametros y una ventana de contexto de 262.144 tokens, con modo de razonamiento (etiquetas think).

La relevancia de esta publicacion reside en la cuantizacion mixta: los expertos se almacenan a 2 bits (gate/up) y 4 bits (down) en el archivo por defecto de 76,90 GB, mientras que atencion, embeddings y cabeza de salida se mantienen a 8 bits. El motor cortiq, escrito en Rust y sin dependencias de Python, mapea en memoria el archivo y transmite los expertos segun los necesita cada token, lo que permite ejecutar un modelo de 125B en una unica GPU consumer (desde un presupuesto de 12 GB de VRAM) con el resto en RAM del sistema.

Esta orientacion practica lo convierte en una alternativa interesante para investigadores y desarrolladores que quieran probar un MoE de gran escala en hardware domestico, con decodificacion especulativa opcional mediante una cabeza de prediccion multi-token (MTP) y perfiles de enrutamiento que calientan la cache de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 36 capas Gated DeltaNet + 12 capas de atencion dispersa, 512 expertos por capa |
| Parametros totales | 125B (modelo base) |
| Parametros activos | 6B por token |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | Expertos 2-bit gate/up + 4-bit down (q2tp, q2tp-v2), expertos 4-bit (q4tp); atencion, embeddings y cabeza de salida a 8-bit; GPTQ con 262.144 tokens de calibracion en q2tp-v2 |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | CMF (archivos .cmf, motor cortiq); archivos opcionales .mtp.cmf para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que alterna 36 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con 12 capas de atencion dispersa, lo que reduce el coste computacional y de memoria frente a un transformer denso equivalente. Cada capa MoE cuenta con 512 expertos y una tabla de n-gramas de 51.000 millones de parametros, con 6.000 millones de parametros activos por token. El modelo base incluye modo de razonamiento activado mediante etiquetas think y un cabezal de prediccion multi-token (MTP) opcional para decodificacion especulativa.

La cuantizacion se realizo desde el checkpoint bf16 original. El archivo por defecto (q2tp-v2, 76,90 GB) aplica GPTQ a los expertos contra las entradas reales que recibe cada experto, con 262.144 tokens de calibracion. La perplejidad en codigo Rust (1.536 tokens) es de 4,438 para q2tp-v2, 4,763 para q2tp sin calibrar y 4,111 para q4tp. En WikiText-2 (12x512) los valores son 6,06 / 7,36 / 5,43 respectivamente. En el conjunto de codigo Rust (32x512), sin embargo, q2tp sin calibrar obtiene 2,7 % mejor perplejidad que q2tp-v2 (5,43 frente a 5,58). No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Razonamiento en modo think (se puede desactivar con `--no-think` en cortiq).
- Generacion de codigo: el autor muestra ejemplos de codigo Rust, SQL y una pagina Three.js de 10.930 tokens generada de forma funcional.
- Razonamiento multi-paso y respuestas extensas (el autor reporta respuestas de 170-180 tokens via `cortiq serve`).
- Decodificacion especulativa opcional mediante la cabeza MTP (ganancia notable en RTX 5090: 81,7 a 108,6 tok/s; contraproducente en RTX 3090).
- Servidor compatible con la API de OpenAI (`cortiq serve`).
- No se menciona soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 125B en una GPU consumer: el archivo por defecto de 76,90 GB se ejecuta en una RTX 3090 de 24 GB con el resto en RAM del sistema, alcanzando 49,1 tok/s en decodificacion y 22,1 tok/s con presupuesto de 12 GB de VRAM. Es adecuado para experimentar con modelos de gran escala sin infraestructura de datacenter.
- Generacion de codigo en local: el modelo produce paginas Three.js funcionales de mas de 10.000 tokens y codigo Rust/SQL; con `cortiq serve` se puede integrar en un flujo de desarrollo sin exponer datos a APIs externas.
- Asistente conversacional multilingue (ingles, ruso, chino): el servidor compatible con OpenAI permite conectar clientes de chat existentes; el modo think mejora respuestas complejas y `--no-think` reduce latencia en consultas simples.
- Procesamiento de prompts largos: con 262.144 tokens de contexto, el modelo puede analizar documentos extensos; en RTX 3090, un prompt de 2.000 tokens produce el primer token en 20,7 s y decodifica a 38,7 tok/s.
- Evaluacion comparativa de cuantizaciones: los archivos q2tp-v2, q2tp y q4tp permiten medir el compromiso calidad/velocidad en tareas de codigo y texto (perplejidad 4,438 / 4,763 / 4,111 en Rust), util para decidir el archivo de despliegue.
- Prototipado de decodificacion especulativa: la cabeza MTP opcional permite experimentar con especulacion en hardware moderno (RTX 5090: 108,6 tok/s frente a 81,7 sin especulacion).
- Razonamiento con presupuesto de VRAM ajustado: con `CMF_GPU_VRAM_MB=12000` el modelo sigue funcionando en tarjetas de 12 GB, aunque con lecturas de disco y menor rendimiento (22,1 tok/s en RTX 3090).

## Benchmarks y rendimiento

Rendimiento de decodificacion (un flujo, `cortiq bench --tokens 120 --core`, greedy, archivo q2tp + `flashnext.profile`, tok/s):

| GPU | cortiq | Tarjeta completa | Presupuesto 16 GB | Presupuesto 12 GB | Tarjeta completa, especulativo |
|---|---:|---:|---:|---:|---:|
| RTX 3090 (24 GB) | 0.8.15 | 49,1 | 34,6 | 22,1 | 44,3 (mas lento) |
| RTX 5090 (32 GB) | 0.8.8 | 81,7 | 50,5 | 31,4 | 108,6 |
| RTX 4090 (24 GB) | 0.8.7 | 41,9 | 27,2 | 16,3 | 41,4 |
| RTX 5090, archivo q4tp | 0.8.9 | 40,3 | 27,5 | 23,2 | 44,4 |

Prompts largos en RTX 3090 (cortiq 0.8.15):

| Prompt | Prompt, tok/s | Primer token | Decodificacion a esa profundidad, tok/s |
|---|---:|---:|---:|
| Texto de ~1.000 tokens, tasa estable | 67,5 | | |
| `cortiq bench --ctx 1000` | 42,0 | 9,9 s | 40,2 |
| `cortiq bench --ctx 2000` | 40,4 | 20,7 s | 38,7 |

Texto real, greedy, sin modo think, tarjeta completa (tok/s):

| GPU | Texto | Sin especulacion | Especulativo |
|---|---|---:|---:|
| RTX 3090, 0.8.15 | Historia de 200 tokens | 31,4 | 23,4 |
| RTX 5090, 0.8.8 | Siete respuestas de 170-180 tokens via `cortiq serve` | 47-63 | 54-65 |
| RTX 5090, 0.8.8 | Pagina Three.js de 10.930 tokens | | 67,8 |

Perplejidad (menor es mejor):

| Conjunto | q2tp-v2 | q2tp | q4tp |
|---|---:|---:|---:|
| WikiText-2 (12x512) | 6,06 | 7,36 | 5,43 |
| Codigo Rust (32x512) | 5,58 | 5,43 | 4,98 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo por defecto (q2tp-v2) ocupa 76,90 GB en disco; los expertos se transmiten desde el archivo mapeado en memoria, de modo que la VRAM puede limitarse desde 12 GB (`CMF_GPU_VRAM_MB=12000`) hasta la tarjeta completa, con el resto en RAM del sistema.
- GPU recomendadas: RTX 3090 (24 GB) con 49,1 tok/s, RTX 4090 (24 GB) con 41,9 tok/s y RTX 5090 (32 GB) con 81,7 tok/s (108,6 con especulacion). El autor indica que el archivo por defecto funciona en una unica GPU desde un presupuesto de 12 GB.
- RAM del sistema: los hosts con RTX 5090 y 4090 tenian 62 GB de RAM; el host con RTX 3090 mantenia el archivo completo en RAM. Con RAM insuficiente, los presupuestos pequenos de VRAM implican lecturas de disco.
- Despliegue: motor cortiq (Rust, sin Python), instalable con `cargo install cortiq-cli --locked` o mediante binarios precompilados de GitHub; servidor compatible con OpenAI via `cortiq serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: primer token tras un prompt de 1.000 tokens en 9,9 s (RTX 3090); carga del modelo de 10-30 s por ejecucion en `cortiq run`; decodificacion de 22,1 a 108,6 tok/s segun GPU y presupuesto de VRAM.
- Espacio en disco: 76,90 GB (q2tp-v2), 76,95 GB (q2tp), 97,12 GB (q4tp), mas 1,08-1,50 GB si se usa la cabeza MTP y 98 KB por perfil de enrutamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-cmf (q2tp-v2) | 125B totales, 6B activos | 262k | 49,1 tok/s en RTX 3090; ppl Rust 4,438 | qwen-community-1.0 | Hugging Face, motor cortiq |
| Qwen3.8-Flash-Next (bf16 original) | 125B totales, 6B activos | 262k | No disponible en la informacion | qwen-community-1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |
| Qwen3.8-Flash-Next-cmf (q4tp) | 125B totales, 6B activos | 262k | 40,3 tok/s en RTX 5090; ppl Rust 4,111 | qwen-community-1.0 | Hugging Face, motor cortiq |

No se han proporcionado datos de otros modelos de la misma categoria (por ejemplo, otros MoE de 100B+ cuantizados) en la informacion disponible, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Solo texto: la publicacion es "text only"; no se mencionan capacidades multimodales.
- Idiomas limitados a ingles, ruso y chino; no se garantiza calidad en castellano.
- La cuantizacion a 2 bits en los expertos introduce perdida de calidad medible: la perplejidad en WikiText-2 sube de 5,43 (q4tp) a 6,06 (q2tp-v2) y en Rust de 4,98 a 5,58. En codigo Rust, q2tp sin calibrar es 2,7 % mejor que q2tp-v2.
- La decodificacion especulativa con la cabeza MTP es mas lenta en RTX 3090 (44,3 frente a 49,1 tok/s) y solo compensa en RTX 5090.
- Los numeros de rendimiento son "best case": el perfil de enrutamiento se grabo con prompts que incluyen el prompt del benchmark, y las filas de versiones antiguas de cortiq no se volvieron a medir (0.8.7 corre al ~60 % de la velocidad de versiones posteriores).
- Requiere cortiq 0.8.15 o superior; versiones anteriores pueden no funcionar correctamente.
- Cada `cortiq run` recarga el modelo (10-30 s hasta el primer token); para chat hay que usar `cortiq serve`.
- La licencia qwen-community-1.0 es "other": hay que revisar sus terminos antes de uso comercial.
- Con presupuestos de VRAM bajos y RAM insuficiente, las lecturas de disco degradan la latencia.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son inherentes a los modelos de lenguaje de gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen3.8-Flash-Next-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Ejemplo de pagina Three.js: examples/3d-aquarium/README.md (dentro del repositorio CMF)
