# kotl1nML/Muse-Glimmer-1.5-30B-Uncensored-D2MoE

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-D2MoE es una conversion dinamica densa-a-MoE (D2MoE) del modelo Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario kotl1nML. Parte de meta-models/Muse-Glimmer-1.5-30B y del fine-tune sin censura de AtomicChat (una LoRA de rango 1 sobre la base), y aplica el metodo `upfirst` de enrutamiento dinamico de neuronas con routers de rango 64: las neuronas activas de la FFN se guardan en INT8 y el relleno residual inactivo se empaqueta en INT4.

El problema que resuelve es de despliegue: mantiene el nivel de calidad descrito como FP8/Q8 activando solo en torno al 50 % de las neuronas FFN (51,4 % medido en la variante `upfirst-50`), lo que permite ejecutar un modelo de 30B en GPUs de gama de consumo, incluso con 8 GB de VRAM si se combina streaming O_DIRECT desde NVMe y cache en RAM. El pack ocupa unos 30 GB e incluye 52 capas (H = 6656, N = 19968), routers calibrados, pesos de atencion en INT8 por canal y pesos FFN en INT8/INT4.

Su relevancia es experimental: no es un modelo nativo de llama.cpp ni de Ollama, sino un formato especializado que requiere un runtime propio (Strata o D2MoE, ambos de kotl1n). El repo de Hugging Face pesa 0,2 GB, por lo que el pack de ~30 GB no esta completo en la publicacion; conviene tenerlo en cuenta antes de descargarlo. El modelo publicado tiene 0 descargas y 0 likes en el momento del analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con conversion D2MoE (sparse-FFN dinamico, enrutamiento `upfirst` con routers de rango 64); nombre de arquitectura `muse-glimmer` |
| Parametros totales | 30B (según nombre del modelo base); numero exacto no disponible |
| Parametros activos | ~50 % de las neuronas FFN activas por defecto (51,4 % medido en `upfirst-50`); numero absoluto de parametros activos no disponible |
| Longitud de contexto | 8000 tokens en el ejemplo de servido de la model card; maxima soportada no disponible |
| Tipos de cuantizacion | INT8 (atencion por canal, embed_tokens, lm_head, FFN activa), INT4 empaquetado (relleno FFN inactiva), routers en `routers_r64.pt`, normas en FP32 |
| Idiomas soportados | Ingles y ruso (en, ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack D2MoE propio (`pack_index.json`, `routers_r64.pt`, `non_ffn/`, `ffn/L00..L51/`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Muse-Glimmer con H = 6656 y N = 19968 en las capas FFN, distribuidas en 52 capas. Sobre esa base, AtomicChat publico una variante "Uncensored" mediante una LoRA de rango 1. kotl1nML realiza despues la conversion D2MoE: sustituye las FFN densas por un esquema disperso en el que routers entrenados de rango 64 (`routers_r64.pt`, 176 MB para las 52 capas) seleccionan que neuronas se activan en cada token, con un ratio objetivo configurable (`--active 0.50` para la variante `upfirst-50`, `upfirst-26` para 26,1 % de activacion). Las neuronas activas se almacenan en INT8 (`up.i8`, `gate.i8`, `down_t.i8`) y las inactivas en INT4 empaquetado (`down_t.i4`) con escalas por fila.

El pack separa los pesos en dos bloques: `non_ffn/` (~6,7 GB) con embeddings, lm_head, los 52 bloques de atencion (q/k/v/o/gate_proj) y normas en FP32; y `ffn/L00..L51/` (~23 GB) con los pesos FFN. El entrenamiento del modelo base (tokens, composicion del dataset, si hubo RLHF o DPO) no esta documentado en la informacion disponible. La innovacion tecnica relevante es el propio esquema D2MoE y su runtime: no hay atencion lineal ni decodificacion especulativa mencionadas; el ahorro de memoria se obtiene por la esparsidad selectiva de la FFN y por la cuantizacion mixta INT8/INT4.

## Capacidades

- Generacion de texto en ingles y ruso.
- Razonamiento, matematicas y codigo: la model card reporta resultados en MMLU (82,5 %), GSM8K (100,0 %), ARC (95,0 %) y LiveCodeBench v6 (63,3 %, 38/60 tareas).
- Variante "uncensored": la LoRA de rango 1 sobre la base reduce la censura del modelo original; no hay documentacion del alcance exacto de la modificacion.
- Modo thinking: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Servidor compatible con OpenAI en streaming mediante Strata (`d2moe serve`) o el modulo `d2moe.serve_streaming`.

## Casos de uso

- Inferencia de un modelo de 30B en GPU de consumo: con 8 GB de VRAM (RTX 4060 o 3070), 16 GB de RAM y un NVMe PCIe 4.0, las 52 capas de atencion en INT8, lm_head, routers y la cache KV de 8K ocupan unos 6,8 GB; la FFN se transmite por O_DIRECT desde disco con cache en RAM. Uso realista para experimentar con modelos de 30B en equipos modestos.
- Evaluacion comparativa de tecnicas de esparsidad: el pack permite probar `upfirst-50` frente a `upfirst-26` y medir el compromiso entre neuronas activas (51,4 % vs 26,1 %), KL frente a BF16 (0,0065-0,0106 vs 0,0331) y rendimiento en benchmarks, ideal para investigacion sobre routing dinamico.
- Codigo offline en maquinas sin GPU grande: con la licencia Apache-2.0 y un servidor OpenAI-compatible local, se puede generar codigo y resolver tareas de programacion (LiveCodeBench v6) en un portatil con NVMe suficiente.
- Asistente de generacion de codigo y matematicas en entornos con requisitos de contenido permisivo: la variante uncensored evita rechazos en tareas de seguridad, pentesting o ficcion, donde los guards estandar estorban.
- Prototipos multilingues en ingles y ruso: atencion en los dos idiomas soportados, con el limite de que no hay datos de calidad fuera de ese par.
- Servidor local multiusuario ligero: el servido en streaming por HTTP con `--ctx 8000` permite exponer el modelo a una estacion de trabajo con 24-48 GB de VRAM o 32 GB de RAM, usando `--ram-cache-gb 24` para mantener las capas FFN calientes.
- Banco de pruebas de runtime: al no ser nativo de llama.cpp, sirve para validar el fork Strata o el modulo D2MoE frente a futuras versiones GGUF nativas en desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card para Muse-Glimmer-1.5-30B sobre una RTX PRO 6000:

| Modelo | Neuronas FFN activas | KL vs BF16 | MMLU | GSM8K | ARC | LiveCodeBench v6 (60 tareas, FP8) |
|---|---:|---:|---:|---:|---:|---:|
| Denso BF16 / FP8 baseline | 100,0 % | 0,0000 / 0,0026 | 82,6 % | 100,0 % | 94,7 % | 56,7 % (34/60) |
| D2MoE `upfirst-50` (este formato) | 51,4 % | 0,0065 - 0,0106 | 82,5 % | 100,0 % | 95,0 % | 63,3 % (38/60) |
| D2MoE `upfirst-26` (ultra-sparse) | 26,1 % | 0,0331 | 80,4 % | 100,0 % | 96,0 % | no disponible |

No hay tablas comparativas con otros modelos publicados en la informacion disponible. Las cifras de LiveCodeBench no son directamente comparables entre filas si la baseline se midio en otra precision; la model card las presenta en la misma tabla.

## Requisitos de hardware

- VRAM minima: 8 GB (RTX 4060, RTX 3070) con 16 GB de RAM y NVMe PCIe 4.0. Unos 6,8 GB de VRAM para las 52 capas de atencion INT8, lm_head, routers y cache KV de 8K; la FFN se transmite alrededor de la VRAM.
- Configuracion optima: 24-48 GB de VRAM, o 32 GB o mas de RAM. Con `--ram-cache-gb 24` se mantienen en RAM las capas FFN calientes, lo que aumenta el throughput.
- GPUs recomendadas: RTX 4060 / 3070 como minimo; RTX 4090, A100 u H100 para ejecucion completa sin streaming. La model card cita una RTX PRO 6000 para las mediciones.
- Despliegue: Strata (`python3 terminal/strata.py d2moe serve ... --active 0.50 --ctx 8000 --port 8080`) o D2MoE (`python3 -m d2moe.serve_streaming`). No hay soporte GGUF nativo todavia; la version `AfmoeForCausalLM` compatible con llama.cpp, LM Studio y Ollama esta en desarrollo segun la model card.
- Latencia y throughput: no disponibles. Dependen fuertemente del streaming NVMe y del tamano de cache en RAM; sin datos medidos publicados.
- Espacio en disco: el pack completo ocupa unos 30 GB; el repo de Hugging Face publicado ahora mismo tiene 0,2 GB, por lo que la descarga completa no esta verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Muse-Glimmer-1.5-30B-Uncensored-D2MoE | 30B (51,4 % FFN activa) | 8000 en ejemplo | MMLU 82,5 %, GSM8K 100 %, ARC 95,0 %, LCB v6 63,3 % | Apache-2.0 | Pack D2MoE, runtime Strata/D2MoE |
| meta-models/Muse-Glimmer-1.5-30B (base denso) | 30B denso | no disponible | MMLU 82,6 %, GSM8K 100 %, ARC 94,7 %, LCB v6 56,7 % (FP8) | Apache-2.0 (segun este pack) | Original |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | no disponible | Apache-2.0 | GGUF, compatible con llama.cpp y derivados |
| Modelos MoE comerciales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repo incompleto: la publicacion en Hugging Face pesa 0,2 GB frente a los ~30 GB del pack, asi que probablemente no contiene todos los pesos; hay que verificar antes de intentar ejecutarlo.
- Dependencia de runtime propio: no funciona en llama.cpp, Ollama ni LM Studio sin una version GGUF nativa que esta anunciada pero no publicada. El codigo de inferencia es de un tercero (konl1n/Strata y kotl1n/D2MoE); audita la seguridad antes de produccion.
- Reputacion nula: 0 descargas y 0 likes, publicado en la misma fecha que la ficha; el autor no tiene historial verificable en la informacion disponible.
- Variante "uncensored": al eliminar guards del modelo base, no hay garantia de que rechace solicitudes daninas; en productos con usuarios publicos hay que aplicar filtros internos.
- Idiomas limitados a ingles y ruso; no se documenta castellano.
- Contexto verificado solo en 8000 tokens en los ejemplos; el modelo base podria soportar mas, pero no hay dato.
- Latencia sujeta a disco: en 8 GB de VRAM el rendimiento depende de la velocidad del NVMe y del cache en RAM; sin cifras medidas, no es apto para casos de muy baja latencia.
- Riesgo de alucinacion no cuantificado: no hay evaluacion de factualidad en la informacion.
- Verificar que la licencia Apache-2.0 se aplica tambien a la LoRA "Uncensored" de AtomicChat; la model card la declara a nivel de pack, pero no detalla el linaje.

## Enlaces

- Hugging Face: https://huggingface.co/kotl1nML/Muse-Glimmer-1.5-30B-Uncensored-D2MoE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referencia de la model card)
- Fine-tune GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repositorio Strata: https://github.com/kotl1n/Strata
- Repositorio D2MoE: https://github.com/kotl1n/D2MoE
- Strata original: https://github.com/Niko1221/Strata
