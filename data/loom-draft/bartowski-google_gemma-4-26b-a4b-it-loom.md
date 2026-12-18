# loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom` es un paquete de inferencia en formato Loom (`.loom` y un fichero `model.json`) generado a partir del checkpoint GGUF `google_gemma-4-26B-A4B-it-Q4_K_M.gguf` de bartowski, que a su vez deriva del modelo `google/gemma-4-26B-A4B-it` de Google. El autor del repositorio es `loom-draft`, y la generacion se realizo con la herramienta `loom-port` (sin intervencion de un LLM en el proceso).

El modelo subyacente es un Gemma 4 de 26.000 millones de parametros totales con arquitectura MoE y 4.000 millones de parametros activos (de ahi el sufijo A4B), en su variante instruct. El paquete no contiene pesos nuevos: reempaqueta el GGUF cuantizado en Q4_K_M en programas Loom ejecutables por el runtime `hrx-loom` sobre GPUs AMD (en concreto, Strix Halo). Su relevancia es de nicho: permite servir este Gemma 4 en hardware AMD con un runtime alternativo a llama.cpp, con mediciones publicadas de rendimiento frente a llama.cpp ROCm.

Es un artefacto en estado de borrador (draft runtime): requiere una compilacion concreta de `loom-serve` y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin ese paso previo. El repositorio tiene 61 descargas y 0 likes, y un tamano declarado de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Gemma 4; empaquetado como programas Loom sobre GGUF |
| Parametros totales | 26B (segun el identificador del modelo base) |
| Parametros activos | 4B (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repositorio; el modelo base de Google tiene sus propios terminos, no disponibles en la informacion proporcionada) |
| Formato de pesos | Programas Loom (`.loom`) + `model.json`; el checkpoint de origen es GGUF |

Otros datos del repositorio: ID `loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom`, creado el 2026-12-15 y actualizado el 2026-12-17, pipeline no disponible, tamano del repo 0,0 GB, modelo base `bartowski/google_gemma-4-26B-A4B-it-GGUF`.

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con mezcla de expertos (MoE): 26B parametros totales de los que se activan 4B por token, lo que reduce el coste de computo por token frente a un modelo denso de 26B. La informacion disponible no detalla el numero de expertos, la dimension de la capa oculta, el numero de capas ni la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta en la informacion proporcionada ninguna innovacion concreta del modelo base (atencion lineal, decodificacion especulativa nativa, etc.).

Lo que si documenta el repositorio es el proceso de empaquetado: `loom-port` (commit `c78994a957`) genera programas Loom a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del runtime. El paquete incluye un preset de memoria con `--pool_backing=fixed` (reserva fija del pool en lugar de crecimiento elastico) y recomienda `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU. La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens segun el preset.
- Concurrencia de 1 peticion simultanea en la configuracion del paquete.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento multi-paso y uso como agente: no determinado; la ausencia de tool calling confirmado limita el uso agente.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo: no determinado.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o con Lemonade y expone un endpoint compatible con OpenAI, adecuado para prototipos y entornos de desarrollo en hardware AMD sin dependencia de CUDA.
- Evaluacion comparativa de runtimes: util para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones; el repositorio publica cifras de decode y prefill que permiten reproducir la comparacion.
- Procesamiento de documentos de hasta 32k tokens en una sola peticion: el prefill medido a 32k es de 776,6 tok/s, suficiente para resumir o extraer informacion de documentos largos en un flujo interactivo.
- Generacion de texto por lotes de baja concurrencia: con 1 peticion concurrente y 59,1 tok/s de decode en prompt corto, encaja en tareas de un solo usuario o pipelines secuenciales, no en servidores multiusuario.
- Banco de pruebas de cuantizacion Q4_K_M en MoE: permite comparar la calidad y el rendimiento del checkpoint de bartowski en un runtime distinto al habitual, siempre que se ejecuten las puertas de correccion (`golden`, `compare`, `kl`) que el repositorio marca como sin evidencia.
- Integracion en flujos de desarrollo con Lemonade: el comando `lemonade pull` facilita desplegar el paquete en entornos donde ya se usa ese servidor, aunque con la limitacion conocida de que las versiones publicadas aun no lo sirven.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1410` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,1 | +4 % |
| Decode tok/s, contexto 2k | 54,9 | +12 % |
| Decode tok/s, contexto 32k | 42,0 | +0 % |
| Prefill tok/s, documento 1k | 1318,5 | +5 % |
| Prefill tok/s, documento 2k | 1356,1 | +1 % |
| Prefill tok/s, documento 8k | 1226,6 | -10 % |
| Prefill tok/s, documento 16k | 1022,0 | -13 % |
| Prefill tok/s, documento 32k | 776,6 | -17 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia declarada: mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto), sin barrido de ajustes en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, y margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-17 en un runner X2-LA03-S02-D02 con Linux y `loom-serve` de loom-port `c78994a957`. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del repositorio (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 26B, lo que situa los pesos en torno a 15-16 GB, aunque la informacion proporcionada no da la cifra exacta.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners DevLab Dispatch a 85 W.
- GPU recomendadas: no se documentan modelos concretos como A100, H100 o RTX 4090; el paquete esta generado para el backend `amdgpu://` de Loom.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el unico hardware medido es Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit de loom-port indicado, con `--pool_backing=fixed` y `completion_spin_ns=4294967295`), `loom-fetch` para descargar el paquete y Lemonade (con la salvedad de que las versiones publicadas aun no sirven estos programas). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI de este paquete concreto.
- Latencia y throughput: 59,1 tok/s de decode en prompt corto, 54,9 tok/s a 2k, 42,0 tok/s a 32k; prefill entre 776,6 y 1356,1 tok/s segun longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom` | 26B totales / 4B activos | 40.960 tokens | 59,1 tok/s decode (Strix Halo, Q4_K_M) | MIT declarada | Paquete Loom en HF, runtime en borrador |
| `bartowski/google_gemma-4-26B-A4B-it-GGUF` | 26B totales / 4B activos | no disponible | no disponible | no disponible | GGUF en HF, sirve con llama.cpp y derivados |
| `google/gemma-4-26B-A4B-it` (upstream) | 26B totales / 4B activos | no disponible | no disponible | no disponible | Pesos originales de Google; incluye vision y audio |

La comparativa se limita a las tres variantes del mismo modelo base, porque la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Runtime en borrador: los programas requieren `loom-serve` compilado desde el commit `c78994a957` de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, modo thinking y muestreo no estan confirmados; no conviene asumirlos en produccion.
- Sin vision ni audio: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream si las tiene.
- Concurrencia de 1 peticion: no es adecuado para servidores multiusuario sin cambios en el runtime.
- Rendimiento inferior a llama.cpp en prefill de documentos largos: -10 % a 8k, -13 % a 16k y -17 % a 32k.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Licencia: el repositorio declara MIT, pero los terminos del modelo base de Google no se detallan en la informacion disponible; conviene revisarlos antes de uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingue del modelo base a partir de esta ficha.
- Sesgos y riesgo de alulcinacion: no documentados en la informacion proporcionada; aplican los riesgos habituales de un modelo de lenguaje generativo.
- Repositorio con 61 descargas y 0 likes, y tamano declarado de 0,0 GB; el proyecto tiene muy poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49987078594

Nota: los resultados de la busqueda web sobre "Loom" corresponden a la herramienta de grabacion de pantalla de Atlassian y a una marca de ropa francesa, sin relacion con este proyecto.
