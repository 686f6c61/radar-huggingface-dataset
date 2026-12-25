# lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF experimentales del modelo Inkling 2 Mini Unbound v3.1, publicadas por Lavender Computing. El modelo original es un derivado de Inkling 2 Mini de Thinking Machines Lab, cuantizado en el repositorio base por nokeepai. Esta variante aplica tecnicas de cuantizacion mixta de precision (GSQ-RCO) con el objetivo nominal de 2,75 bits por peso (BPW), lo que reduce el modelo a ficheros de entre 8,8 y 8,9 GB.

El caso de uso principal es la ejecucion local en llama.cpp de un modelo de alrededor de 26.070 millones de parametros con una huella de memoria inferior a 9 GB. El repositorio incluye dos builds: un seed GSQ40 (u658) y una revision posterior (u300) con correccion de los tensores Q2_0 y preservacion de los pesos expert-down NVFP4 nativos en las capas 7-19.

Es relevante para desarrolladores que quieren desplegar modelos MoE de gran tamano en hardware de consumo sin salir del ecosistema llama.cpp, aunque el propio autor la etiqueta como release experimental y advierte de que las evaluaciones sobre el corpus Bartowski completo no estan disponibles para la revision Q2Fix/NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion `inkling2_loop`; metadata de llama.cpp |
| Parametros totales | 26.070.386.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: Q2_0, Q1_0, Q4_1, Q5_1, NVFP4 y otros tipos GGML; per-expert `.scale` |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 26,7 GB con dos builds |
| Tamano de los ficheros | 8.832.618.880 bytes (u658 GSQ40, ~2,71 BPW whole-file); 8.909.879.072 bytes (Q2Fix-NVFP4-2.75, 2,73410 BPW) |
| Modelo base | nokeepai/Inkling-2-Mini-Unbound (v3.1), derivado de thinkingmachines/Inkling-2-Mini |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini Unbound v3.1, un modelo de arquitectura MoE. La cuantizacion aqui es de tipo mixto y no uniforme: se asignan distintos tipos GGML (`NVFP4`, `Q2_0`, `Q1_0`, `Q4_1`, `Q5_1`) a bloques diferentes de pesos. En la revision u300 con correccion Q2Fix, los tensores `Q2_0` (siete) se recalculan con las escalas de bloque y codigos ajustados a los pesos originales de Unbound usando una matriz de importancia fijada, y los pesos expert-down `NVFP4` de las capas 7-19 se conservan nativos, incluidas sus escalas por experto.

El proceso de cuantizacion GSQ-RCO (optimizador RCO) se detuvo en el update 300; la revision Q2Fix/NVFP4 es una post-exportacion, no un nuevo run RCO. El build u658 GSQ40 regenera 226 tensores desde la fuente v3.1 fijada y actua como semilla del run RCO posterior. No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO. Las evaluaciones incluidas miden prediccion del siguiente token frente a los logits del profesor Unbound v3.1 mediante KLD, perplejidad y acuerdo top-1, no exactitud en tareas downstream.

## Capacidades

- Generacion de texto en ingles; el repo se declara text-only y el pipeline es `text-generation`.
- Capacidades conversacionales (`conversational` en los tags del Hub).
- Inferencia local mediante llama.cpp; el cargador debe soportar `inkling2_loop`, los tipos GGML incluidos y las escalas por experto.
- Modelo base MoE, con rutado por expertos.
- No se documentan en la informacion disponible capacidades de vision, audio, codigo, matematicas, tool calling, function calling, razonamiento multi-paso o modo de etiquetas think. No confirmadas.
- Multilingue: los tags solo listan `en`; no hay evidencia de otros idiomas.

## Casos de uso

- Despliegue local en llama.cpp: el fichero se carga con llama.cpp (probado en CPU con KV en F32) y permite ejecutar un MoE de 26.000 millones de parametros con menos de 9 GB de pesos, util en equipos sin GPU de gran VRAM.
- Prototipado en portatiles y estaciones de trabajo sin GPU: al ser un GGUF de ~8,9 GB, cabe en RAM del sistema y en GPU consumer de 12-16 GB, ideal para pruebas de viabilidad de modelos MoE antes de usar el modelo original en produccion.
- Continuidad conversacional en ingles: el tag `conversational` y el pipeline indican que se puede usar en interfaces de chat en ingles; requiere el runtime llama.cpp con soporte de la arquitectura.
- Evaluacion de tecnicas de cuantizacion: los ficheros incluyen `SHA256SUMS`, `evaluation.json`, `u658-gsq40-evaluation.json` y datos de KLD/PPL frente al profesor, lo que permite reproducir comparativas de cuantizacion en investigacion.
- Backend de texto para aplicaciones con requisitos de memoria estrictos: se puede integrar en servidores `llama.cpp` o `llama-server` (endpoints compatibles con OpenAI, segun el tag `endpoints_compatible`) para tareas de generacion en ingles.
- Comparativa de builds: los dos ficheros (u658 GSQ40 y Q2Fix-NVFP4) permiten comparar en local el efecto de la correccion Q2_0 y de los expertos NVFP4 nativos sobre perplejidad y KLD.

## Benchmarks y rendimiento

Evaluacion frente a los logits del profesor Unbound v3.1 en prefijos retenidos:

| Panel | Build | Mean KL (down) | Perplejidad (down) | Teacher top-1 (up) |
|---|---|---:|---:|---:|
| Held-out (16.376 posiciones) | u658 GSQ40 | 0,21062 | 5,50 | 87,64 % |
| Held-out (16.376 posiciones) | u300 original | 0,21763 | 6,03 | 87,77 % |
| Bartowski (766 posiciones) | u658 GSQ40 | 0,31963 | 9,68 | 82,25 % |
| Bartowski (766 posiciones) | u300 original | 0,30917 | 11,29 | 81,72 % |

Evaluacion de la revision Q2Fix + NVFP4 en ocho prefijos retenidos de 128 tokens (1.016 posiciones predichas):

| Build | KLD full-vocab (nats, down) | PPL (down) | Teacher top-1 (up) |
|---|---:|---:|---:|
| u300 original | 0,36516 | 17,77 | 82,28 % |
| u300 con Q2_0 corregido | 0,31462 | 16,41 | 82,68 % |
| u300 con Q2_0 corregido + NVFP4 nativo (este fichero) | 0,32497 | 15,95 | 83,27 % |

El propio autor indica que la revision Q2Fix/NVFP4 no se ha evaluado sobre el corpus Bartowski completo de 148 filas, los dos extractos Bartowski ni el panel held-out CUDA de longitud completa; por tanto, las cifras de benchmarking originales de u300 no son aplicables. No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: aproximadamente 8,9 GB para el fichero Q2Fix-NVFP4-2.75 y 8,83 GB para el u658 GSQ40, mas KV cache y overhead; la cuantizacion de KV en F32 era la usada en las pruebas en CPU.
- GPU consumer: cabe en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB) y, con margen, en 16 GB; no confirmado en el texto, deducido del tamano de fichero.
- GPU de datacenter: no se especifican recomendaciones; las pruebas de KLD se realizaron en panel CUDA, pero no se detalla el modelo de GPU.
- CPU: carga verificada en llama.cpp en CPU con KV en F32.
- Despliegue: exclusivamente llama.cpp (commit `dfdfca22` probado); el cargador requiere soporte de `inkling2_loop`, `NVFP4`, `Q2_0`, `Q1_0`, `Q4_1`, `Q5_1` y tensores `.scale` por experto. No hay indicios de soporte en vLLM, Ollama o TGI en la info disponible.
- Latencia y throughput: no disponibles.
- Descarga: `hf download lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF <fichero> SHA256SUMS` y verificacion con `sha256sum`. SHA-256 del fichero principal: `99309a0f00137c526e540d0ab4c1fc40d1813df245f6419cf605411cd3474e70`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL/KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Unbound v3.1 (base) | 26.070 M | no disponible | referencia profesor | no disponible | Hugging Face (nokeepai) |
| Inkling 2 Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-Unbound GSQ-RCO u658 GSQ40 | 26.070 M | no disponible | PPL 5,50 / KLD 0,21062 (held-out 16.376 pos.) | apache-2.0 | Hugging Face (Lavender Computing) |
| Inkling-2-Mini-Unbound GSQ-RCO u300 Q2Fix-NVFP4 | 26.070 M | no disponible | PPL 15,95 / KLD 0,32497 (panel 1.016 pos.) | apache-2.0 | Hugging Face (Lavender Computing) |

No hay datos en la informacion disponible para comparar con otros modelos de la misma categoria (por ejemplo, otros MoE cuantizados de tamano comparable), ni para evaluar el modelo base frente a alternativas.

## Limitaciones y advertencias

- Release explicitamente experimental: la revision Q2Fix/NVFP4 no se ha evaluado en el corpus Bartowski completo, los extractos Bartowski ni el panel held-out CUDA completo; los resultados de u300 original no aplican.
- Solo modelo de texto; no hay soporte declarado de vision, audio ni modalidades adicionales.
- Idioma: los tags solo declaran ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- Sin metricas de tareas downstream (benchmarks estandar) publicadas; las unicas cifras son KLD/PPL frente al profesor.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a modelos de generacion de texto.
- Sesgos: no se documenta analisis de sesgos.
- Restricciones de runtime: solo funciona en versiones de llama.cpp que soporten `inkling2_loop` y los tipos GGML usados; versiones antiguas o cargadores alternativos fallaran.
- Licencia Apache 2.0 en el repo de cuantizacion; conviene verificar la licencia del modelo base (nokeepai/Inkling-2-Mini-Unbound y Thinking Machines Lab Inkling 2 Mini) antes de uso comercial, ya que no esta detallada aqui.
- Las dos builds tienen numeros de update no cronologicos (u658 es semilla de u300), por lo que no deben interpretarse como evolucion temporal de calidad.
- No hay parametros activos ni longitud de contexto declarados, lo que complica dimensionar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/6966abffd2f447d3cf32d746a465a0fbdcb0de1e
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version v2-u575: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/tree/v2-u575
- llama.cpp (commit probado): https://github.com/ggml-org/llama.cpp/tree/dfdfca22bce36f66b4cfa3e6c96f0c4d92dac0fe
- Ficheros de evaluacion y checksums: `SHA256SUMS`, `evaluation.json`, `u658-gsq40-evaluation.json` en el propio repositorio.
