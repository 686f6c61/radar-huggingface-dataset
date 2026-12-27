# feedseawave/WeDLM-7B-Instruct-GGUF

## Resumen

WeDLM-7B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo tencent/WeDLM-7B-Instruct, publicada por el usuario feedseawave. Se trata de un modelo de 7.000 millones de parametros con una arquitectura propia denominada `wedlm`, orientada a la generacion de texto mediante decodificacion paralela de tipo difusion (diffusion LLM), con soporte adicional de modo autorregresivo clasico. Su relevancia radica en que permite ejecutar un modelo de difusion para lenguaje en hardware de consumo mediante llama.cpp, algo poco habitual en el ecosistema open source.

El modelo esta pensado para tareas de razonamiento, matematicas y generacion de codigo en ingles y chino, y su principal atractivo tecnico es la decodificacion paralela: en lugar de generar un token por paso, produce varios tokens por paso (hasta 1,5-2,15 tok/step en los benchmarks publicados), lo que se traduce en aceleraciones de entre 1,11x y 1,42x frente al modo autorregresivo segun la cuantizacion.

El repositorio incluye cinco variantes de cuantizacion (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16) con benchmarks end-to-end ejecutados en una NVIDIA L4, lo que facilita la eleccion segun el equilibrio calidad/velocidad requerido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `wedlm` (diffusion LLM con decodificacion paralela y modo autorregresivo) |
| Parametros totales | 7B (segun el nombre del modelo; no se detalla el recuento exacto en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks usan `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | en, zh |
| Licencia | `wedlm-7b-instruct` (campo `license: other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `wedlm`, un transformer con atencion causal (`wedlm.attention.causal = true`) que soporta dos modos de inferencia: autorregresivo clasico (`llama-cli` / `llama-completion`) y difusion paralela en streaming (`llama-diffusion-cli`). El tokenizador incluye un token de mascara (`tokenizer.ggml.mask_token_id = 151665`), propio de los esquemas de difusion para texto, y el metadato `diffusion.shift_logits = false`. La decodificacion paralela se controla con parametros como el tamano de ventana (`W=16`), un umbral de entropia (`entropy_threshold=0.4` o `0.6`) y una penalizacion de posicion (`pos_penalty=0.02`).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta una verificacion de paridad entre la implementacion en PyTorch FP16 (SDPA) y la conversion a GGUF F16 en llama.cpp: 288 de 288 tokens y 103 de 103 pasos de difusion coinciden exactamente en tres tareas de prueba (matematicas, codigo y logica), lo que respalda la fidelidad de la conversion.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento matematico: 87,64 % en GSM8K con Q4_K_M en modo WeDLM.
- Generacion de codigo: hasta 72,56 % Pass@1 en HumanEval en modo WeDLM y 80,49 % en modo autorregresivo con Q5_K_M.
- Decodificacion paralela de tipo difusion, con varios tokens generados por paso (1,5-2,15 tok/step en los benchmarks).
- Doble modo de ejecucion: autorregresivo y difusion paralela causal en streaming.
- Soporte de decodificacion greedy para resultados deterministas (`--temp 0`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (4,36 GiB) y Q5_K_M (5,07 GiB) permiten ejecutar el modelo en tarjetas de 6-8 GB de VRAM con llama.cpp, algo inviable con el checkpoint F16 de 14,19 GiB.
- Razonamiento matematico en local: con Q4_K_M en modo WeDLM se obtiene un 87,64 % en GSM8K a 56,40 tok/s en una NVIDIA L4, lo que lo hace adecuado para asistentes de resolucion de problemas matematicos con baja latencia.
- Generacion de codigo asistida: el modo autorregresivo con Q5_K_M alcanza un 80,49 % en HumanEval, por lo que puede integrarse en editores o pipelines de autocompletado donde la precision prima sobre la velocidad.
- Prototipado de investigacion sobre diffusion LLMs: el repositorio permite experimentar con decodificacion paralela (ventana W, umbral de entropia) sin necesidad de infraestructura de entrenamiento, comparando directamente ambos modos de generacion.
- Servicio de texto multilingue ingles-chino: el soporte declarado de ambos idiomas permite desplegar un unico modelo para aplicaciones que requieran alternar entre ingles y chino.
- Evaluacion comparativa de cuantizaciones: los benchmarks publicados por cuantizacion (GSM8K y HumanEval con tiempos y tok/s en L4) sirven como referencia para elegir el nivel de compresion segun el presupuesto de VRAM y el requisito de calidad.
- Despliegue en entornos sin GPU dedicada: al ser GGUF compatible con llama.cpp, puede ejecutarse en CPU, aunque no se han publicado mediciones de rendimiento en CPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados en una NVIDIA L4 (22 GB VRAM), greedy, `-ngl 99 -c 4096`, HumanEval 4-shot (164 problemas) y GSM8K 3-shot (1.319 problemas). Referencia FP16 de tencent/WeDLM: HumanEval 75,00 %, GSM8K 87,57 %.

| Cuantizacion | Modo | GSM8K | HumanEval Pass@1 | tok/s (GSM8K) | Aceleracion vs AR |
|---|---|---:|---:|---:|---:|
| Q4_K_M | AR | 89,01 % | 73,78 % | 48,70 | 1,00x |
| Q4_K_M | WeDLM e0.4 | 87,64 % | 64,63 % | 56,40 | 1,16x |
| Q4_K_M | WeDLM e0.6 | 85,60 % | 62,80 % | 63,76 | 1,31x |
| Q5_K_M | AR | no disponible | 80,49 % | no disponible | 1,00x |
| Q5_K_M | WeDLM e0.4 | 87,49 % | 72,56 % | 52,20 | ~1,25x |
| Q6_K | AR | no disponible | 78,66 % | no disponible | 1,00x |
| Q6_K | WeDLM e0.4 | 85,97 % | 72,56 % | 46,01 | ~1,24x |
| Q8_0 | AR | no disponible | 79,88 % | no disponible | 1,00x |
| Q8_0 | WeDLM e0.4 | 86,88 % | 69,51 % | 41,11 | ~1,38x |
| F16 | AR | no disponible | 77,44 % | no disponible | 1,00x |
| F16 | WeDLM e0.4 | 87,19 % | 70,73 % | 24,53 | ~1,42x |

Nota: en modo WeDLM el modelo genera entre 1,48 y 2,15 tokens por paso segun cuantizacion y umbral de entropia. En HumanEval, el modo WeDLM obtiene de forma consistente menor Pass@1 que el modo autorregresivo (por ejemplo, 72,56 % frente a 80,49 % con Q5_K_M), mientras que en GSM8K las diferencias son menores.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 4,36 GiB, Q5_K_M 5,07 GiB, Q6_K 5,82 GiB, Q8_0 7,54 GiB, F16 14,19 GiB (tamanos de archivo; la VRAM real requiere margen adicional para la cache KV, adicionalmente cuantizable a Q8).
- GPU de referencia en los benchmarks: NVIDIA L4 (22 GB VRAM), con `-ngl 99`, es decir, todas las capas descargadas en GPU.
- Cabe en GPU de consumo: Q4_K_M y Q5_K_M caben en tarjetas de 6-8 GB; Q8_0 requiere 8-10 GB; F16 requiere al menos 16-24 GB.
- Opciones de despliegue: llama.cpp (binarios `llama-cli`, `llama-completion` y `llama-diffusion-cli`), requiere la implementacion `wedlm` de la rama `feat/wedlm-parallel-diffusion` del fork feedseawave/llama.cpp. Puede ejecutarse en CPU, aunque no hay datos de rendimiento en CPU.
- Throughput medido en L4: entre 17,29 tok/s (F16 AR) y 63,76 tok/s (Q4_K_M WeDLM e0.6 en GSM8K).
- Latencia: no se han publicado mediciones de latencia por peticion; los tiempos totales de las ejecuciones completas de benchmark oscilan entre 231,9 s (HumanEval Q4_K_M WeDLM e0.6) y 10.907,5 s (GSM8K F16 WeDLM).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencias parciales dentro del propio ecosistema:

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WeDLM-7B-Instruct-GGUF (Q5_K_M, WeDLM) | 7B | no disponible | 87,49 % | 72,56 % | wedlm-7b-instruct | GGUF en Hugging Face |
| tencent/WeDLM-7B-Instruct (FP16, referencia) | 7B | no disponible | 87,57 % | 75,00 % | wedlm-7b-instruct | pesos originales en Hugging Face |
| feedseawave/WeDLM-8B-Instruct-GGUF | 8B | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- En modo WeDLM (difusion paralela) la calidad en codigo cae respecto al modo autorregresivo: 72,56 % frente a 80,49 % en HumanEval con Q5_K_M, y 64,63 % frente a 73,78 % con Q4_K_M.
- El umbral de entropia mas agresivo (e0.6) acelera la generacion (63,76 tok/s en GSM8K con Q4_K_M) pero degrada la precision (85,60 % frente a 87,64 % con e0.4).
- Solo se declaran ingles y chino; no hay informacion sobre otros idiomas.
- La licencia es `other` con nombre `wedlm-7b-instruct`; las condiciones de uso comercial deben consultarse en el archivo LICENSE.txt del repositorio, no detallado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y un tamano declarado de 0,0 GB en el momento de la consulta, lo que puede indicar que los archivos no estaban subidos o indexados correctamente.
- El soporte de decodificacion paralela depende de un fork especifico de llama.cpp (`feat/wedlm-parallel-diffusion`), no de la version principal, lo que incrementa el riesgo de mantenimiento y de compatibilidad futura.
- No se dispone de informacion sobre sesgos, datos de entrenamiento, alineacion (RLHF/DPO) ni tasas de alucinacion.
- La longitud de contexto no esta declarada; los benchmarks se ejecutaron con ventana de 4096 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/feedseawave/WeDLM-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/tencent/WeDLM-7B-Instruct
- Licencia: https://huggingface.co/feedseawave/WeDLM-7B-Instruct-GGUF/blob/main/LICENSE.txt
- Fork de llama.cpp con soporte `wedlm`: https://github.com/feedseawave/llama.cpp/tree/feat/wedlm-parallel-diffusion
- Repositorio relacionado: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF
- Scripts de evaluacion de referencia: repositorio `tencent/WeDLM` (URL exacta no disponible en la informacion proporcionada)
