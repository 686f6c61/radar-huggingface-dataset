# karwin7664/VX-P6-Uncensored-FITQ-4.2bpw

## Resumen

VX-P6-Uncensored-FITQ-4.2bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Alibaba. La publica el usuario karwin7664 dentro de su ecosistema VoltaXceed, un motor de inferencia orientado específicamente a GPUs Volta (V100), y está pensada como una distribución de pesos ya cuantizados que no requiere calibración con imatrix.

El modelo base es una arquitectura MoE (mezcla de expertos) con 176.943.899.520 parámetros totales, según los datos de safetensors del repositorio. La cuantización emplea tipos de tensor propios (FITQ_T2 a FITQ_T5, IDs 58-63) que solo decodifica el motor VoltaXceed; llama.cpp estándar no los soporta. El núcleo GPU ocupa 67,63 GB a 4,30 bits por peso, más 28,80 GB de PLE (probablemente embeddings posicionales o de capas) residentes en RAM en formato IQ4_NL.

Su relevancia práctica es acotada: sirve para desplegar un modelo MoE grande en clústeres de V100 de 16 o 32 GB, con decodificación especulativa integrada (drafter mtp.vxd de 1,89 GB) y una calidad declarada muy cercana al Q8_0 de referencia (KL_mean de 0,00731 frente a Q8_0 en 307 posiciones). No es un modelo para consumidores ni para pipelines estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next, tag qwen4exp) |
| Parametros totales | 176.943.899.520 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion (la tabla del autor menciona 128K f16 KV para la variante 3.4bpw) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2..FITQ_T5, IDs 58-63) para pesos MoE; Q8_0 sin perdida en proyecciones densas; BF16 en router; IQ4_NL en PLE (28,80 GB en RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (motor VoltaXceed: MIT) |
| Formato de pesos | GGUF (5 shards, 67,63 GB nucleo GPU a 4,30 bpw) + mtp.vxd (1,89 GB) |
| Tamano del repo | 98,3 GB |
| Hardware objetivo | 80 GB VRAM (5x V100-16GB, 3x V100-32GB o 64 GB con offload ligero a RAM) |
| Motor de inferencia | VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen (serie Qwen3.8-Flash-Next), del que no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante Uncensored procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez parte del modelo original de Qwen; el autor de esta ficha no documenta el proceso de eliminación de censura.

La innovación técnica está en la cuantización: FITQ-128 combina transformadas de Hadamard con cuantización trellis y se aplica a los tensores gate/up/down de los expertos MoE (receta FITQ_T4), manteniendo las proyecciones densas en Q8_0 sin pérdida y el router en BF16 (SQNR de 22,24 dB). El proceso es "calibration-free" (sin imatrix), lo que evita necesitar un corpus de calibración. Se incluye además un drafter universal mtp.vxd para decodificación especulativa, compatible con los drafters auxiliares vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3 mediante el soporte Q8_0 de embeddings y head de VoltaXceed.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no se detallan capacidades específicas en la información disponible).
- Decodificación especulativa nativa mediante el drafter mtp.vxd incluido, con modo estricto sin relajación (--no-relax).
- Compatibilidad con drafters auxiliares 4+1 (vx-p6-ko-dmtp, vx-p6-ko-dflash2-gen3).
- Servidor HTTP compatible con API de OpenAI y Ollama a través de VoltaXceed (vx serve).
- Multilingüe limitado a inglés, coreano y chino.
- Variante sin censura: se espera menor rechazo de peticiones, aunque el alcance exacto no está documentado.
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Despliegue en clústeres de V100 heredadas: el modelo está diseñado para 5x V100-16GB o 3x V100-32GB, lo que permite reutilizar hardware Volta en centros de datos con presupuesto limitado en lugar de migrar a A100/H100.
- Servicio de chat multilingüe en inglés, coreano y chino: el servidor vx serve expone una API compatible con OpenAI, lo que facilita integrarlo en aplicaciones existentes sin reescribir el cliente.
- Generación de texto sin censura para investigación: útil en estudios sobre sesgos, seguridad o generación de contenido que los modelos alineados rechazan, con la advertencia de que la licencia Qwen Community 1.0 puede restringir ciertos usos.
- Evaluación de técnicas de cuantización: el modelo sirve como referencia práctica de FITQ-128 frente a IQ4_XS o imatrix, con métricas KL publicadas contra Q8_0 en 307 posiciones.
- Inferencia de alto throughput en batch: con R=8 concurrente el autor reporta 95,31 tok/s en 5x V100-16GB con residencia 100% en VRAM, adecuado para tareas de generación masiva offline.
- Prototipado de decodificación especulativa: el drafter mtp.vxd incluido permite experimentar con speculative decoding en Volta sin entrenar un drafter propio.
- Fine-tuning o destilación sobre el modelo base: al ser una cuantización del modelo original, puede usarse para generar datos sintéticos con los que entrenar modelos más pequeños, siempre que la licencia lo permita.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,00731 |
| KL_med vs Q8_0 | 0,00011 |
| Coincidencia argmax | 300/307 (97,7%) |
| Tamano nucleo GPU | 67,63 GB a 4,30 bpw |
| Throughput en 5x V100-16GB, R=8 | 95,31 tok/s |
| Residencia en VRAM | 100% (PP-5, 0 misses) |
| SQNR del router BF16 | 22,24 dB |

Comparación con otras variantes del mismo autor (misma base, distinta cuantización):

| Variante | Tamano (bpw) | KL_mean | Argmax | VRAM recomendada |
|---|---|---|---|---|
| FITQ-2.2bpw | 37,43 GB (2,38) | 0,03682 | 293/307 | 48 GB |
| FITQ-2.8bpw | 47,50 GB (3,02) | 0,03070 | 296/307 | 64 GB |
| FITQ-3.4bpw | 55,04 GB (3,50) | 0,01124 | 303/307 | 64 GB |
| FITQ-3.7bpw | 60,08 GB (3,82) | 0,01176 | 297/307 | 64-80 GB |
| FITQ-4.2bpw (este) | 67,63 GB (4,30) | 0,00731 | 300/307 | 80 GB |
| FITQ-4.5bpw | 72,66 GB (4,62) | 0,00569 | 301/307 | 80-96 GB |
| FITQ-5.1bpw | 82,73 GB (5,26) | 0,00623 | 302/307 | 96 GB |
| T4-IQ4XS (GGUF estándar) | 70,6 GB (4,36) | 0,00743 | 301/307 | 80 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 80 GB para el núcleo GPU (67,63 GB) más overhead de KV cache y drafter; el PLE de 28,80 GB puede residir en RAM (64 GB de offload ligero).
- GPU recomendadas: 5x V100-16GB o 3x V100-32GB. El motor VoltaXceed está optimizado para arquitectura Volta, por lo que A100/H100 no son el objetivo declarado.
- En GPU de consumo: no cabe; el modelo requiere 80 GB de VRAM como mínimo y el motor no soporta GPUs consumer de forma documentada.
- Opciones de despliegue: exclusivamente VoltaXceed >= v0.1.8 (comandos vx chat y vx serve). No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama nativo; vx serve emula la API de OpenAI y Ollama.
- Latencia y throughput: 95,31 tok/s con batch concurrente R=8 en 5x V100-16GB. No se publican cifras de latencia por token individual.
- Almacenamiento: repositorio de 98,3 GB; verificar integridad con SHA256SUMS.txt antes de usar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.2bpw | 176,9 B (MoE) | no disponible | GGUF FITQ-128 (solo VoltaXceed) | qwen-community-1.0 | Hugging Face, 333 descargas |
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9 B (MoE) | 128K f16 KV (segun autor) | GGUF FITQ-128 | qwen-community-1.0 | Hugging Face |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9 B (MoE) | no disponible | GGUF estándar (llama.cpp) | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next (base) | 176,9 B (MoE) | no disponible | safetensors | qwen-community-1.0 | Hugging Face |

El modelo comparable más directo es el Qwen3.8-Flash-Next original en safetensors, del que esta ficha es una cuantización; no se dispone de datos de benchmarks de tareas para comparar rendimiento real entre ambos. La variante T4-IQ4XS es la alternativa si se necesita compatibilidad con llama.cpp estándar, a costa de 3 GB más de tamaño y un KL_mean ligeramente superior (0,00743 frente a 0,00731).

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor FITQ-128 (IDs 58-63) solo los decodifica VoltaXceed; llama.cpp, vLLM, TGI y Ollama estándar no pueden cargar el modelo.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Al ser una variante "uncensored", se espera menor alineación de seguridad y mayor probabilidad de generar contenido dañino, sesgado o inexacto; no se documentan evaluaciones de seguridad.
- Riesgo de alucinación heredado del modelo base, no cuantificado en la información disponible.
- Idiomas limitados a inglés, coreano y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La cuantización introduce degradación respecto a Q8_0 (KL_mean de 0,00731, argmax 97,7%), aceptable para generación pero no para tareas que exijan fidelidad exacta al modelo original.
- El PLE de 28,80 GB en RAM añade latencia si no hay suficiente memoria; el offload ligero a 64 GB puede degradar el throughput.
- El autor no publica detalles sobre el proceso de eliminación de censura ni sobre el dataset de entrenamiento del modelo base, lo que dificulta auditar su comportamiento.
- Solo 333 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación externa y soporte limitado.
- El repositorio ocupa 98,3 GB; verificar checksums con SHA256SUMS.txt antes de la ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF del modelo sin censura (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar D-MTP: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar DFlash2 Gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Otras variantes de la escalera FITQ: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw, https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
