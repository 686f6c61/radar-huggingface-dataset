# karwin7664/VX-P6-Uncensored-FITQ-3.7bpw

## Resumen

VX-P6-Uncensored-FITQ-3.7bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Alibaba. La publica el usuario karwin7664 dentro del ecosistema VoltaXceed, un motor de inferencia propio orientado específicamente a GPUs NVIDIA Volta (V100). El modelo conserva la arquitectura MoE del original (176.943.899.520 parámetros totales según los safetensors del repo) y se distribuye en cinco shards que suman 90,8 GB de repositorio, con un núcleo GPU de 60,08 GB a 3,82 bits por peso.

La particularidad técnica es que la cuantización es "calibration-free": no utiliza matriz de importancia (imatrix) ni dataset de calibración, y emplea tipos de tensor GGUF nativos FITQ_T2..FITQ_T5 (identificadores 58..63) que solo decodifica VoltaXceed. Esto lo hace incompatible con llama.cpp estándar, para lo cual el autor ofrece una variante alternativa IQ4_XS/IQ4_NL. Incorpora además un drafter de decodificación especulativa (mtp.vxd, 1,89 GB) y soporte para MTP nativo, con velocidades verificadas de hasta 158,37 tok/s en configuraciones multi-V100.

Es relevante ahora porque demuestra que es posible servir un MoE de ~177.000 millones de parámetros en hardware Volta de segunda mano (4× V100-16GB) con una pérdida de calidad medida frente a Q8_0 de KL_mean = 0,01176 y un 96,7% de coincidencia en argmax sobre 307 posiciones, algo que las cuantizaciones estándar con imatrix solo logran a mayor tamaño de archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next, tag qwen4exp) |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la tabla del autor menciona "128K f16 KV" como referencia de VRAM para el tier 3.4bpw) |
| Tipos de cuantización | FITQ-128 Hadamard-trellis (FITQ_T3P5 en gate/up/down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL para PLE residente en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | Qwen Community License 1.0 (etiqueta "other"); motor VoltaXceed bajo MIT |
| Formato de pesos | GGUF (5 shards, tipos de tensor FITQ nativos 58..63) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen (familia Qwen3.8-Flash-Next), y esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. La receta aplicada es FITQ_T3P5 sobre las matrices gate, up y down de los expertos, Q8_0 sin pérdida en las proyecciones densas y BF16 en el router, con una relación señal-ruido de cuantización (SQNR) de 19,18 dB. La cuantización es zero-imatrix: no se usó dataset de calibración, lo que elimina la dependencia de un corpus representativo del dominio de uso.

El paquete incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa, y es compatible con drafters auxiliares del mismo autor (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3) mediante el soporte Q8_0 de embedding y head de VoltaXceed. La innovación principal es el formato de tensor FITQ-128 con transformada de Hadamard y trellis, decodificado de forma nativa por el motor, más el esquema MTP (multi-token prediction) con modos estricto (--no-relax) y relajado (--relax 0.30). No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no verificados de forma independiente en esta cuantización).
- Decodificación especulativa con drafter integrado (mtp.vxd) y con drafters auxiliares 4+1.
- Modo MTP estricto y relajado, con ganancia de throughput medida de 71,24 a 116,92 tok/s en modo estricto.
- Capacidades multilingües limitadas a inglés, coreano y chino según la model card.
- Variante "uncensored": el modelo base ha sido desalineado de las restricciones de rechazo del original, lo que cambia el comportamiento en prompts sensibles.
- Servidor HTTP compatible con OpenAI y Ollama mediante el comando `vx serve`.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Servicio de inferencia en clústeres de V100 de segunda mano: el modelo está diseñado para 4× V100-16GB o 2× V100-32GB, lo que permite desplegar un MoE de ~177.000 millones de parámetros en hardware con 64–80 GB de VRAM agregada, un escenario habitual en laboratorios con parques antiguos.
- Generación de texto a alta velocidad en producción: con MTP estricto alcanza 116,92 tok/s y con drafter auxiliar 123,46 tok/s en 4× V100-16GB NVLink, suficiente para chat interactivo y generación de documentos largos.
- Investigación sobre cuantización sin calibración: sirve como referencia reproducible para comparar FITQ-128 frente a imatrix (KL_mean 0,01176 frente a 0,02789 de NL3-CNY256 con 300K imatrix), útil para estudiar el impacto de prescindir de dataset de calibración.
- Experimentación con decodificación especulativa: el paquete incluye drafter y modos relax/no-relax, lo que permite medir el trade-off entre velocidad (hasta 158,37 tok/s con R=8) y fidelidad de la decodificación.
- Evaluación de modelos sin censura en entornos controlados: la variante uncensored permite estudiar comportamientos del modelo sin rechazos, útil para investigación de seguridad y alineamiento en laboratorio.
- Prototipado de asistentes en inglés, coreano y chino: los tres idiomas declarados cubren casos de atención al cliente o generación de contenido en esos mercados, siempre que el motor VoltaXceed esté disponible en el stack.
- Benchmarking de motores de inferencia: al ser exclusivo de VoltaXceed, permite comparar su rendimiento frente a llama.cpp con la variante IQ4_XS del mismo autor en el mismo hardware.

## Benchmarks y rendimiento

Datos de calidad de cuantización y throughput publicados por el autor (referencia Q8_0 sobre 307 posiciones):

| Métrica | Valor |
|---|---|
| KL_mean vs Q8_0 | 0,01176 |
| KL_med vs Q8_0 | 0,00021 |
| Coincidencia argmax | 297/307 (96,7%) |
| SQNR | 19,18 dB |
| Throughput sin MTP (4× V100-16GB NVLink) | 71,24 tok/s |
| Throughput MTP estricto (--no-relax) | 116,92 tok/s |
| Throughput MTP relajado (--relax 0,30) | 127,02 tok/s |
| Throughput drafter auxiliar estricto | 123,46 tok/s |
| Throughput drafter auxiliar relajado | 137,21 tok/s |
| Throughput R=8 | 158,37 tok/s |

Comparativa de tiers del mismo autor (calidad frente a tamaño):

| Tier | Tamaño núcleo (bpw) | KL_mean | KL_med | argmax | VRAM recomendada |
|---|---|---|---|---|---|
| FITQ-2.2bpw | 37,43 GB (2,38) | 0,03682 | 0,00261 | 293/307 (95,4%) | 48 GB |
| FITQ-2.8bpw | 47,50 GB (3,02) | 0,03070 | 0,00053 | 296/307 (96,4%) | 64 GB |
| FITQ-3.4bpw | 55,04 GB (3,50) | 0,01124 | 0,00029 | 303/307 (98,7%) | 64 GB |
| FITQ-3.7bpw (este) | 60,08 GB (3,82) | 0,01176 | 0,00021 | 297/307 (96,7%) | 64–80 GB |
| FITQ-4.2bpw | 67,63 GB (4,30) | 0,00731 | 0,00011 | 300/307 (97,7%) | 80 GB |
| FITQ-4.5bpw | 72,66 GB (4,62) | 0,00569 | 0,00008 | 301/307 (98,0%) | 80–96 GB |
| FITQ-5.1bpw | 82,73 GB (5,26) | 0,00623 | 0,00006 | 302/307 (98,4%) | 96 GB |
| Ref. T4-IQ4XS (GGUF estándar) | 70,6 GB (4,36) | 0,00743 | 0,00010 | 301/307 (98,0%) | 80 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 64–80 GB para carga completa (4× V100-16GB, 2× V100-32GB o 5× V100-16GB). El núcleo GPU ocupa 60,08 GB y el PLE IQ4_NL de 28,80 GB reside en RAM del sistema.
- GPU recomendadas: exclusivamente NVIDIA Volta (V100-16GB o V100-32GB) según el motor VoltaXceed; no se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (máximo 24 GB en RTX 4090) ni en configuraciones multi-GPU de consumo habituales.
- Despliegue: VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5), con comandos `vx chat` y `vx serve` (servidor compatible con OpenAI y Ollama). llama.cpp estándar no soporta los tipos FITQ; para ese caso existe la variante VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: 71,24 tok/s sin MTP, 116,92 tok/s con MTP estricto, 158,37 tok/s con R=8 en 4× V100-16GB NVLink con relojes de 877 MHz (GPU 2) y 1.053 MHz (GPUs 1, 3, 4 y 5).
- Nota del autor: para 4× V100-16GB (64 GB), el tier 3.4bpw (55,04 GB) deja más margen de KV y es más rápido con KL comparable (0,01124); el 3.7bpw se elige por mayor SQNR uniforme.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL_mean vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.7bpw | 176.943.899.520 | no disponible | 0,01176 | Qwen Community 1.0 | Solo VoltaXceed |
| VX-P6-Uncensored-FITQ-3.4bpw | mismo base | no disponible | 0,01124 | Qwen Community 1.0 | Solo VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | mismo base | no disponible | 0,00743 | Qwen Community 1.0 | llama.cpp estándar |
| NL3-CNY256 (referencia con imatrix 300K) | mismo base | no disponible | 0,02789 | no disponible | no disponible |

La comparación con modelos de otros autores no está disponible en la información proporcionada; las alternativas documentadas son variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estándar: los tipos de tensor FITQ (58..63) solo los decodifica VoltaXceed, lo que limita el despliegue a ese motor y a hardware Volta.
- Naturaleza "uncensored": el modelo base ha sido modificado para eliminar rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal; requiere filtros externos en cualquier uso en producción.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en la información disponible; la cuantización a 3,82 bpw añade una divergencia medible (KL_mean 0,01176, 3,3% de posiciones con argmax distinto).
- Idiomas limitados a inglés, coreano y chino; no se garantiza calidad en castellano.
- Licencia Qwen Community 1.0: conviene revisar las restricciones de uso comercial del modelo base antes de desplegarlo en productos.
- El PLE de 28,80 GB reside en RAM, por lo que el servidor necesita memoria del sistema suficiente además de la VRAM indicada.
- El tier 3.7bpw no es el de mejor relación calidad/tamaño según los propios datos del autor (el 3.4bpw logra menor KL con 5 GB menos); su elección se justifica por SQNR uniforme, no por calidad global.
- Sin datos publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan validar capacidades más allá de la fidelidad de cuantización.
- El repositorio tiene 0 likes y 339 descargas, con creación en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF del modelo base: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
