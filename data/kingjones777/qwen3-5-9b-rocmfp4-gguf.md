# kingjones777/Qwen3.5-9B-ROCmFP4-GGUF

## Resumen

Qwen3.5-9B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen3.5-9B, publicada por el usuario kingjones777 y orientada especificamente a hardware AMD con arquitectura RDNA3.5 (Strix Halo, gfx1151). El paquete emplea tipos de tensor FP4 y FP8 propios del fork ROCmFPX de llama.cpp, que no existen en la distribucion principal de llama.cpp, e incluye un proyector multimodal `mmproj-BF16.gguf` para entrada de imagen y texto.

El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 8,95 mil millones), licencia Apache 2.0 y una ventana de contexto configurada a 131.072 tokens en las pruebas del autor. Su relevancia actual reside en que ofrece una via de despliegue local de un modelo multimodal de 9B en equipos con Ryzen AI Max+ 395 y 128 GB de memoria unificada, con velocidades de generacion en torno a 40 tok/s y procesamiento de prompt superior a 1.200 tok/s segun las mediciones publicadas.

El repositorio ocupa 33,7 GB e incluye cuatro variantes GGUF con distintos niveles de cuantizacion (Q4_0, Q6_0 y Q8_0) mas el proyector de vision. La ficha se centra en el paquete cuantizado; los datos de entrenamiento y arquitectura interna del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (configurado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0, ftype 102), ROCmFPX (Q6_0 ftype 114, Q8_0 ftype 111 y 115); head y embedding en q6_K en la variante 4-bit (4,97 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

El paquete es una cuantizacion del modelo base Qwen/Qwen3.5-9B, no un entrenamiento nuevo. La arquitectura subyacente corresponde a un transformer multimodal con capacidad de entrada imagen-texto (`pipeline_tag: image-text-to-text`), con `tie_word_embeddings: false`, lo que implica que `output.weight` existe de forma independiente y permite aplicar `--output-tensor-type` de forma efectiva. Tanto la cabeza de salida como el embedding se mantienen en q6_K en la variante de 4 bits, lo que eleva el peso medio a 4,97 BPW en lugar de ~4,7.

La innovacion tecnica principal es el uso de tipos de tensor FP4 y FP8 del fork ROCmFPX de llama.cpp, disenados para RDNA3.5 y gfx1151. Estos tipos no estan presentes en llama.cpp mainline, por lo que se requiere una build compatible con ROCmFPX (Super Roc 0.20.0 o superior). El autor no publica datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se incluye cabeza MTP/draft, por lo que no se reportan cifras de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento con modo thinking opcional, activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Comprension de imagenes: vision verificada 4/4 sobre una imagen de cuatro cuadrantes de color (rojo, azul, amarillo y verde) con el `mmproj-BF16.gguf` incluido.
- Tool calling / function calling: 7/8 en modo required y 7/8 en modo auto segun las mediciones del autor.
- Generacion de codigo: 40,4 tok/s de media en dos prompts de codigo.
- Cache de prompt: 6.962 de 6.986 tokens reutilizados en el segundo turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contexto largo: 131.072 tokens cargados en las pruebas.

## Casos de uso

- Asistente conversacional local en estacion de trabajo Strix Halo: el modelo puede atender conversaciones multi-turno con cache de prompt (6.962/6.986 tokens reutilizados en el turno 2) y un contexto de 131.072 tokens, lo que reduce el coste de reprocesado en dialogos largos.
- Analisis de imagenes en local: al incluir `mmproj-BF16.gguf` y haber sido verificado con vision 4/4, permite describir, clasificar o extraer informacion de imagenes sin salida a la nube, siempre que se desactive `-fa` (flash attention) segun la advertencia del autor.
- Generacion de codigo en pipelines de desarrollo: con 40,4 tok/s en prompts de codigo y soporte de tool calling (7/8 en required y auto), puede integrarse en asistentes de IDE o scripts de CI/CD que invoquen herramientas externas.
- Agentes de un solo paso con herramientas: la variante `Q6_0_ROCMFPX_AGENT` (ftype 114) y `Q8_0_ROCMFPX_AGENT` (ftype 115) estan etiquetadas como orientadas a agentes, con un spread de 1.0004, lo que indica baja varianza en decodificacion para flujos automatizados.
- Razonamiento con modo thinking bajo demanda: activando `enable_thinking` por peticion se obtienen respuestas con razonamiento explicito para tareas de matematicas o analisis, manteniendo el modo off por defecto para latencia baja.
- Despliegue via Lemonade: el autor documenta integracion con Lemonade (`lemonade pull Qwen3.5-9B-ROCmFP4`) para equipos con Ryzen AI Max+ 395, util en entornos de desarrollo donde se quiere un endpoint local compatible con OpenAI.
- Servidor local con Super Roc: `superroc serve` expone el modelo en `127.0.0.1:8080` con nombre servido `qwen3.5-9b` y contexto 131.072, adecuado para prototipos y pruebas de integracion.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Ryzen AI Max+ 395 (128 GB, ROCm 7.2.4, Super Roc 0.20.0, una peticion a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 1214,6 |
| Prompt tok/s (p8k) | 1244,4 |
| Generacion tok/s (p1k) | 40,13 |
| Generacion tok/s (p8k) | 37,18 |
| Generacion de codigo tok/s | 40,4 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6962 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |

Rendimiento por variante (Ryzen AI Max+ 395 en reposo, `-ngl 999 -c 4096 -fa on -fit off -np 1`, generaciones de 300 tokens, 12 muestras con dos calentamientos):

| Fichero | ftype | Tamano | Decode | Spread |
|---|---|---|---|---|
| `Qwen3.5-9B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 5,19 GiB | 39,34 t/s | 1,0036 |
| `Qwen3.5-9B-Q6_0_ROCMFPX_AGENT.gguf` | 114 | 7,90 GiB | 26,23 t/s | 1,0004 |
| `Qwen3.5-9B-Q8_0_ROCMFPX.gguf` | 111 | 8,67 GiB | 23,92 t/s | 1,0013 |
| `Qwen3.5-9B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 8,77 GiB | 23,78 t/s | 1,0004 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entre 5,19 GiB (Q4_0 ROCmFP4) y 8,77 GiB (Q8_0 ROCmFPX AGENT) para los pesos, mas el proyector `mmproj-BF16.gguf` y la cache KV para 131.072 tokens.
- GPU objetivo: AMD RDNA3.5 / Strix Halo (gfx1151), en particular Ryzen AI Max+ 395 con 128 GB de memoria unificada, que es el hardware donde se han hecho todas las mediciones.
- No cabe en GPUs consumer NVIDIA en su forma actual: los tipos ROCmFP4/ROCmFPX no existen en llama.cpp mainline y requieren una build especifica del fork ROCmFPX o Super Roc.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull Qwen3.5-9B-ROCmFP4`), y cualquier build de llama.cpp con soporte ROCmFPX. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: 40,13 tok/s de generacion y 1.214,6 tok/s de prompt en p1k con la variante Q4_0; 23,78-26,23 tok/s en las variantes Q6_0/Q8_0.
- Requisito critico de vision: el autor indica que la vision necesita `-fa off` (flash attention desactivado).
- Nota de medicion: el autor advierte que un job co-residente en la GPU puede reducir las cifras un 20 % con spreads superiores al 20 %, por lo que las mediciones deben hacerse en un equipo en reposo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-ROCmFP4-GGUF (este) | ~8,95B | 131.072 tokens (configurado) | 40,13 tok/s gen, 1.214,6 tok/s prompt en Strix Halo | Apache 2.0 | Hugging Face, 919 descargas |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-9B | ~8,95B | Depende de la build | No disponible | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una build de llama.cpp con soporte ROCmFPX (o Super Roc); los tipos FP4/FP8 de este paquete no cargan en llama.cpp mainline.
- La vision falla si se mantiene `-fa on`; el autor indica explicitamente que necesita `-fa off`.
- Las mediciones de rendimiento son muy sensibles a la carga concurrente de la GPU: un job co-residente puede reducir las cifras un 20 % con spreads superiores al 20 %.
- No se incluye cabeza MTP/draft, por lo que no hay decodificacion especulativa disponible.
- `tie_word_embeddings: false` implica que la cabeza de salida ocupa memoria adicional; en la variante 4-bit el peso medio sube a 4,97 BPW.
- Tool calling con tasa de exito 7/8 en required y auto: no es perfecto, conviene validar en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las dependencias (ROCmFPX, llama.cpp) deben cumplir sus propias licencias.
- El repositorio ocupa 33,7 GB, lo que exige espacio en disco considerable aunque solo se use una variante.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (fork de llama.cpp con tipos FP4/FP8): https://github.com/charlie12345/ROCmFPX
