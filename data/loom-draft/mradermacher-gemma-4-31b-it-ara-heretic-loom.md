# loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom

## Resumen

`loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `gemma-4-31B-it-ARA-heretic.Q4_K_M.gguf`, derivado de `mradermacher/gemma-4-31B-it-ARA-heretic-GGUF`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`) contra el runtime ROCm/hrx-system (`4804a0259e`), sin intervencion de un LLM en el proceso de generacion.

El modelo subyacente es un Gemma de 31.000 millones de parametros en variante instruct (`it`), afinado posteriormente por mradermacher en la linea "heretic" y "ARA", y cuantizado a Q4_K_M para ejecucion en GPU AMD. El paquete esta orientado especificamente a hardware AMD Strix Halo (APU con memoria unificada) y al ecosistema de inferencia Loom/Lemonade, ofreciendo una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia actual es acotada pero tecnica: demuestra un runtime alternativo a llama.cpp sobre ROCm con mejoras medidas de prefill (hasta +40 % en documentos de 1k tokens) y decode (hasta +8 % en contexto de 2k) en runners Strix Halo a 85 W. No obstante, es un borrador de runtime con advertencias explicitas de compatibilidad y sin evidencia de validacion de correctitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun el identificador del modelo base; detalles no disponibles) |
| Parametros totales | 31.000 millones (segun el identificador `31B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF de llama.cpp se ejecuto con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); 0,1 GB de tamano de repo |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a la familia Gemma 4 en su variante de 31B e instruct. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (global/local, ventana deslizante), datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. La variante "heretic" y el sufijo "ARA" provienen del afinado de mradermacher, pero no se documenta en la informacion disponible en que consisten dichas modificaciones.

El componente diferencial de este repositorio no es el modelo sino el runtime: `loom-port` genera programas `.loom` (kernels y plan de ejecucion) a partir del GGUF sin modificar, dirigidos al backend ROCm/hrx-system. El paquete fija un preset con `max_tokens` de 4.096, una unica peticion concurrente y 40.960 tokens de contexto por peticion. Las mediciones de rendimiento usan espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`pool_backing=fixed`). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida maxima de 4.096 tokens por peticion (valor del preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Esfuerzo de razonamiento (reasoning effort): no aplicable en este runtime.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no determinado.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y un prefill medido de 206,7 tok/s en documentos de 32k, es viable resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Evaluacion de runtimes alternativos a llama.cpp sobre ROCm: el repositorio incluye una metodologia de benchmark reproducible (mismos prompts, mismo GGUF, mismo runner DevLab) util para comparar motores de inferencia en hardware AMD.
- Prototipado de pipelines de inferencia con cuantizacion Q4_K_M: el paquete fija un preset estable (contexto, `max_tokens`, pool fijo) que reduce la variabilidad en pruebas de integracion.
- Docencia e investigacion sobre despliegue de LLM en memoria unificada: el caso Strix Halo con limite de 85 W sirve para estudiar el equilibrio entre ancho de banda de memoria y throughput de decode (9,2-11,3 tok/s medidos).
- Integracion en flujos de trabajo con Lemonade: `lemonade pull` descarga el paquete directamente, lo que facilita su inclusion en entornos de desarrollo ya basados en ese servidor.
- Comparacion de rendimiento prefill vs decode: los datos publicados (prefill 370,5 tok/s en 1k frente a decode 11,3 tok/s) permiten dimensionar cargas de trabajo con muchos documentos cortos o con generacion larga.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,3 | +3 % |
| Decode tok/s, contexto 2k | 10,8 | +8 % |
| Decode tok/s, contexto 32k | 9,2 | +7 % |
| Prefill tok/s, documento 1k | 370,5 | +40 % |
| Prefill tok/s, documento 2k | 379,1 | +33 % |
| Prefill tok/s, documento 8k | 335,7 | +22 % |
| Prefill tok/s, documento 16k | 277,9 | +13 % |
| Prefill tok/s, documento 32k | 206,7 | +3 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: no se indica una cifra explicita; el checkpoint es Q4_K_M de un modelo de 31B, lo que en la practica exige del orden de 18-20 GB solo para pesos, mas la cache KV para 40.960 tokens de contexto. En Strix Halo se usa memoria unificada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners DevLab Dispatch (por ejemplo, X2-LA03-S03-D06) con limite de potencia de 85 W.
- Otras GPU AMD con ROCm: no se documenta compatibilidad fuera de Strix Halo.
- GPU NVIDIA: no soportado por este paquete (runtime ROCm/hrx-system).
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo discretas.
- Despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` y `loom-fetch`) o Lemonade (`lemonade pull`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Latencia y throughput: decode de 9,2 a 11,3 tok/s y prefill de 206,7 a 379,1 tok/s segun longitud, con espera activa en GPU y pool fijo.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom` (este) | 31B | 40.960 tokens (preset Loom) | Decode 9,2-11,3 tok/s; prefill 206,7-379,1 tok/s en Strix Halo | MIT | Paquete Loom, 72 descargas |
| `mradermacher/gemma-4-31B-it-ARA-heretic-GGUF` | 31B | 65.536 en la ejecucion de llama.cpp (`-c 65536`) | Base de comparacion en los benchmarks (llama.cpp ROCm) | MIT (segun este repo) | GGUF en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF | 31B | 65.536 | Hasta 40 % menos en prefill 1k y hasta 8 % menos en decode 2k respecto a Loom | MIT | Runtime generico para GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra hrx-system `4804a0259e`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia y requieren compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la model card; no hay validacion publicada frente a la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la soporta.
- Tool calling, razonamiento/thinking, audio y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- Concurrencia de 1 peticion simultanea y limite de 4.096 tokens de salida en el preset.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Rendimiento medido unicamente en Strix Halo a 85 W con espera activa en GPU (consume CPU mientras hay trabajo en vuelo) y pool fijo; los runners varian entre sesiones y el margen de ruido es de +-3 %.
- Contexto de 40.960 tokens en Loom frente a 65.536 configurados en la comparacion con llama.cpp: no son directamente equivalentes.
- La model card no documenta sesgos, riesgos de alucinacion ni comportamiento multilingue; al ser un afinado "heretic" y "ARA" de origen no detallado, conviene evaluar su comportamiento antes de uso comercial.
- Licencia MIT declarada en este repositorio, pero la licencia original del modelo Gemma subyacente no se detalla en la informacion disponible; verificar antes de desplegar.
- Tamano del repo de 0,1 GB, coherente con un paquete de programas y tarjeta, no con el GGUF completo: el checkpoint debe obtenerse aparte si se usa otro runtime.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50187045374
- `info.json` del paquete (referenciado en la model card): https://huggingface.co/loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom/blob/main/info.json
