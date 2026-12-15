# kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo Qwen3.5-4B-Post-Reasoning (publicado por richmondsin), preparada por el usuario kingjones777 para su ejecucion en el motor de inferencia local Super Roc sobre hardware Strix Halo (AMD Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es un Qwen3.5 de 4B parametros (4.205.751.296 parametros segun los metadatos del Hub) afinado en una variante "Post-Reasoning", y esta cuantizacion concreta esta optimizada para acelerar la inferencia en GPUs integradas AMD mediante el formato ROCm-FP4.

El archivo principal es un unico GGUF de aproximadamente 2,43 GB (`Qwen3.5-4B-Post-Reasoning-Q4_0-ROCmFP4-FAST-imatrix.gguf`), generado con cuantizacion imatrix en Q4_0 combinada con ROCm-FP4. Su relevancia practica radica en que permite ejecutar un modelo de 4B con una ventana de contexto de hasta 131.072 tokens en un equipo de consumo con memoria unificada (128 GB en el Ryzen AI Max+ 395), con un rendimiento medido de 3.218,7 tok/s en procesamiento de prompt y 67,37 tok/s en generacion.

La ficha se centra en la cuantizacion publicada; los detalles de arquitectura y entrenamiento del modelo base no se documentan en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; detalles de arquitectura no documentados en la informacion disponible) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion del autor; el comando de ejemplo usa `--context 131072`) |
| Tipos de cuantizacion | Q4_0 con ROCm-FP4 e imatrix (un unico archivo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un archivo: `Qwen3.5-4B-Post-Reasoning-Q4_0-ROCmFP4-FAST-imatrix.gguf`, 2.434.454.176 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO, etc.). Lo unico documentado es que se trata de una cuantizacion del modelo `richmondsin/Qwen3.5-4B-Post-Reasoning`, con relacion `quantized` respecto al base, y que el modelo base pertenece a la familia Qwen3.5 con 4B parametros.

La innovacion tecnica de esta publicacion es la cuantizacion en si: un GGUF Q4_0 con imatrix y formato ROCm-FP4, disenado para el motor Super Roc (release 0.20.3) sobre Strix Halo (gfx1151). El autor reporta una perplejidad de 9,51 sobre un documento tecnico en ingles de 11K tokens con contexto 4096, frente a 9,47 del Q4_K_M estandar del mismo modelo, es decir, una degradacion minima en calidad de cuantizacion. El modelo soporta modo de razonamiento (thinking) activable por peticion mediante `chat_template_kwargs.enable_thinking`, y el comando de ejemplo lo desactiva por defecto con `--think off`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking activable por peticion (`chat_template_kwargs.enable_thinking`); el autor lo desactiva por defecto en el comando de ejemplo.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo auto en sus mediciones.
- Generacion de codigo: rendimiento medido de 68,0 tok/s (media de dos prompts de codigo).
- Contexto largo: hasta 131.072 tokens cargados en la medicion.
- Cache de prompt: 6.961 tokens cacheados de 6.986 en el segundo turno, lo que acelera conversaciones multi-turno.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 68 tok/s en generacion de codigo y soporte de tool calling, el modelo puede integrarse en editores o agentes de programacion que ejecuten herramientas locales sin depender de la nube.
- Conversaciones multi-turno con contexto largo: la ventana de 131.072 tokens y la cache de prompt (6.961 de 6.986 tokens reutilizados en el segundo turno) lo hacen adecuado para analizar documentos extensos o mantener sesiones largas en local.
- Analisis de documentos tecnicos en ingles: el autor valida la calidad con una perplejidad de 9,51 sobre un documento tecnico de 11K tokens, lo que respalda su uso para resumen y preguntas sobre documentacion tecnica.
- Despliegue en hardware de consumo AMD: al estar empaquetado en ROCm-FP4 para Strix Halo, permite servir el modelo en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin GPU dedicada.
- Agentes con llamadas a herramientas: el ratio de 7/8 en tool calling (requerido y auto) permite construir flujos agenticos simples con herramientas locales, aceptando que aproximadamente una de cada ocho llamadas pueda fallar.
- Integracion via Lemonade: el modelo se puede descargar y conversar con `lemonade pull` y `lemonade chat`, lo que facilita su uso en entornos de escritorio con la configuracion previa de `llamacpp.rocm_bin`.
- Servidor local compatible con API de endpoints: el tag `endpoints_compatible` y el comando `superroc serve` permiten exponer el modelo en `127.0.0.1:8080` para aplicaciones cliente.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una peticion a la vez, 2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 3218,7 |
| Prompt tok/s (p8k) | 3289,3 |
| Generacion tok/s (p1k) | 67,37 |
| Generacion tok/s (p8k) | 59,3 |
| Generacion de codigo tok/s | 68,0 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt tokens) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 9,51 (Q4_K_M estandar del mismo modelo: 9,47) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 2,43 GB; con contexto de 131.072 tokens la memoria total necesaria es mayor por la cache KV, no cuantificada en la informacion disponible. En el hardware de referencia (Ryzen AI Max+ 395 con 128 GB de memoria unificada) se carga con normalidad.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo declarado y el unico hardware con mediciones publicadas. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el Ryzen AI Max+ 395 con 128 GB; no hay datos de otras GPUs de consumo.
- Opciones de despliegue: Super Roc (motor propio, `superroc serve`), Lemonade (con `llamacpp.rocm_bin=/opt/superroc/lemonade`) y, por ser GGUF, potencialmente llama.cpp/ggml, aunque la compatibilidad con ROCm-FP4 fuera de Super Roc no esta documentada.
- Latencia y throughput: 3.218,7 tok/s en procesamiento de prompt y 67,37 tok/s en generacion (p1k); 3.289,3 y 59,3 tok/s respectivamente con p8k; carga en 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF (esta ficha) | 4,2B | 131.072 tokens (cargado en medicion) | 67,37 tok/s gen, 3218,7 tok/s prompt en Ryzen AI Max+ 395 | apache-2.0 | Hugging Face, GGUF unico de 2,43 GB |
| richmondsin/Qwen3.5-4B-Post-Reasoning (modelo base) | 4,2B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Q4_K_M estandar del mismo modelo | 4,2B | no disponible | no disponible | no disponible | Referenciado por el autor; perplejidad 9,47 frente a 9,51 de esta cuantizacion |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 con ROCm-FP4 esta optimizada para Super Roc y Strix Halo; su uso en otros motores (llama.cpp estandar, vLLM, TGI) no esta documentado y puede no funcionar o rendir peor.
- La perplejidad es ligeramente superior a la del Q4_K_M estandar (9,51 frente a 9,47), lo que indica una pequena perdida de calidad por la cuantizacion.
- Tool calling con una tasa de exito de 7/8: aproximadamente una de cada ocho llamadas puede fallar, por lo que en produccion conviene validar y reintentar.
- No hay datos publicados de sesgos, riesgo de alucinacion ni idiomas soportados; el unico dato de evaluacion de calidad es la perplejidad en un documento tecnico en ingles.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en esta ficha, por lo que conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Las mediciones de rendimiento son de una sola peticion a la vez y sin drafter; el throughput en concurrencia no esta medido.
- El modelo tiene 4,2B parametros; no se debe esperar el rendimiento de modelos de mayor tamano en tareas complejas de razonamiento o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-4B-Post-Reasoning
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
