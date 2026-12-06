# karwin7664/VX-P6-Uncensored-FITQ-4.5bpw

## Resumen

VX-P6-Uncensored-FITQ-4.5bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, un derivado sin censura del Qwen/Qwen3.8-Flash-Next de arquitectura MoE. La publica el usuario karwin7664 dentro de su familia de tiers FITQ y está diseñada específicamente para el motor de inferencia VoltaXceed, un fork de llama.cpp orientado a GPUs Volta (V100). El artefacto pesa 103,4 GB en total, con 176.943.899.520 parámetros reales según los safetensors del modelo base.

La innovación principal es que la cuantización es *calibration-free* (sin imatrix ni dataset de calibración): aplica una receta FITQ_T4 para las proyecciones gate/up y FITQ_T5 para down, conserva las proyecciones densas en Q8_0 sin pérdida y mantiene el router en BF16. El resultado declarado es un núcleo de 72,66 GB a 4,62 bpw más 28,80 GB de PLE en IQ4_NL residente en RAM, con una divergencia frente a Q8_0 de KL_mean = 0,00569 y un 98,0 % de coincidencia de argmax sobre 307 posiciones de referencia.

Es relevante porque demuestra que se puede obtener calidad de 4,5 bits sin calibrar, algo poco habitual en el ecosistema GGUF, y porque incluye un drafter universal `mtp.vxd` para decodificación especulativa. La contrapartida es fuerte: los tipos de tensor FITQ_T2..FITQ_T5 (58..63) no los decodifica llama.cpp estándar, por lo que el modelo solo funciona con VoltaXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next, tag `qwen4exp`) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el tier 3.4bpw de la misma familia menciona 128K f16 KV) |
| Tipos de cuantizacion | FITQ_T4 (gate/up), FITQ_T5 (down), Q8_0 sin perdida en proyecciones densas, BF16 en router, IQ4_NL en PLE; 4,62 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, tipos nativos FITQ 58..63), drafter `mtp.vxd` |
| Tamano del repo | 103,4 GB (nucleo GPU 72,66 GB + PLE 28,80 GB + drafter 1,89 GB) |
| Motor de inferencia | VoltaXceed >= v0.1.8 (rama `feat/qfn-fitq-2p5-4p5`) |
| Hardware objetivo | 80-96 GB VRAM (5x V100-16GB, 6x V100-16GB, 3x V100-32GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen (tag `qwen4exp`) del que no se detallan en la informacion disponible el numero de expertos, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO). Lo que si se documenta es el pipeline de cuantizacion: se aplica una transformada de Hadamard seguida de trellis quantization de 128 estados (FITQ-128) sobre los pesos del MoE, con dos niveles de precision distintos segun el tipo de proyeccion (T4 para gate/up, T5 para down). Las proyecciones densas se mantienen en Q8_0, el router en BF16 con SQNR declarado de 22,24 / 27,95 dB, y el PLE (probablemente *parallel layer experts* o modulo equivalente) se descarga a RAM en IQ4_NL.

La innovacion tecnica destacable es doble. Por un lado, la cuantizacion es calibration-free: no usa imatrix ni dataset de calibracion, y aun asi declara KL_mean = 0,00569 frente a Q8_0, comparable a la referencia T4-IQ4XS estándar (KL_mean = 0,00743) que si usa calibracion. Por otro, el paquete incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificacion especulativa, compatible tambien con drafters auxiliares `4+1` (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3) mediante el soporte Q8_0 de embedding/head de VoltaXceed.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento multi-turno y modo conversacional (tag `conversational` en el repo).
- Variante sin censura: el modelo base es Qwen3.8-Flash-Next-Uncensored, por lo que se eliminan las restricciones de rechazo del modelo original.
- Decodificacion especulativa nativa mediante el drafter `mtp.vxd` incluido y drafters auxiliares `4+1`.
- Compatibilidad con endpoints estilo OpenAI/Ollama a traves de `vx serve`.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de vision, audio o thinking mode: no documentadas en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas explicitamente.

## Casos de uso

- Despliegue en clústeres legacy de V100: el modelo está pensado para 5 o 6 V100-16GB o 3 V100-32GB, lo que permite reutilizar hardware Volta que no soporta las cuantizaciones modernas de llama.cpp con buen rendimiento.
- Servicio de chat multi-turno en produccion: con `vx serve` se expone una API compatible con OpenAI/Ollama, y el drafter `mtp.vxd` acelera la generacion en escenarios conversacionales con batch concurrente (R=8 declarado a 93,87 tok/s en 5x V100-16GB).
- Investigacion sobre cuantizacion sin calibracion: sirve como referencia reproducible para comparar FITQ-128 frente a IQ4_XS, NL3 y otras familias, con metricas KL y argmax publicadas por tier.
- Evaluacion de modelos sin censura: para investigadores que necesitan medir el comportamiento de un modelo sin rechazos en dominios creativos o de analisis de contenido sensible, siempre con las advertencias legales correspondientes.
- Generacion de texto en coreano y chino: el modelo declara soporte para ko y zh, util para pipelines de contenido en esos idiomas que no requieran el resto del multilingüismo de Qwen.
- Benchmarking de decodificacion especulativa: el paquete incluye drafter universal y compatibilidad con drafters auxiliares, lo que permite medir el impacto de la decodificacion especulativa sobre un MoE de 177B en hardware Volta.
- Prototipado de asistentes conversacionales de alta calidad en entornos con VRAM limitada: el tier 4.5bpw ofrece un equilibrio entre calidad (KL_mean 0,00569) y huella (72,66 GB de nucleo GPU) que encaja en 80 GB.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de distorsion frente a Q8_0 y el throughput declarado, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,00569 |
| KL_med vs Q8_0 | 0,00008 |
| Coincidencia de argmax | 301/307 (98,0 %) |
| Throughput 5x V100-16GB, PP-5, R=8 | 93,87 tok/s |
| Residencia en VRAM | 100 % (0 misses) |

Comparativa interna de la escalera FITQ-128 del mismo autor (referencia, no benchmarks de tarea):

| Tier | Nucleo (bpw) | KL_mean | KL_med | argmax | VRAM recomendada |
|---|---:|---:|---:|---:|---|
| FITQ-2.2bpw | 37,43 GB (2,38) | 0,03682 | 0,00261 | 293/307 (95,4 %) | 48 GB |
| FITQ-2.8bpw | 47,50 GB (3,02) | 0,03070 | 0,00053 | 296/307 (96,4 %) | 64 GB |
| FITQ-3.4bpw | 55,04 GB (3,50) | 0,01124 | 0,00029 | 303/307 (98,7 %) | 64 GB |
| FITQ-3.7bpw | 60,08 GB (3,82) | 0,01176 | 0,00021 | 297/307 (96,7 %) | 64-80 GB |
| FITQ-4.2bpw | 67,63 GB (4,30) | 0,00731 | 0,00011 | 300/307 (97,7 %) | 80 GB |
| **FITQ-4.5bpw** | **72,66 GB (4,62)** | **0,00569** | **0,00008** | **301/307 (98,0 %)** | **80-96 GB** |
| FITQ-5.1bpw | 82,73 GB (5,26) | 0,00623 | 0,00006 | 302/307 (98,4 %) | 96 GB |
| Ref. NL3-XXS (300K imatrix) | 46,5 GB (2,97) | 0,05716 | 0,00166 | 292/307 (95,1 %) | 48 GB |
| Ref. NL3-CNY256 (300K imatrix) | 55,5 GB (3,53) | 0,02789 | 0,00114 | 298/307 (97,1 %) | 64 GB |
| Ref. T4-IQ4XS (GGUF estándar) | 70,6 GB (4,36) | 0,00743 | 0,00010 | 301/307 (98,0 %) | 80 GB |

## Requisitos de hardware

- VRAM estimada: 80-96 GB para el nucleo GPU (72,66 GB) mas overhead de contexto y KV cache; el PLE de 28,80 GB se mantiene en RAM del sistema.
- GPUs recomendadas: 5x V100-16GB, 6x V100-16GB o 3x V100-32GB. El autor no documenta soporte para Ampere, Hopper o Ada en la informacion disponible.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) por el tamano del nucleo.
- Opciones de despliegue: exclusivamente VoltaXceed >= v0.1.8 (`vx chat`, `vx serve`). llama.cpp estándar no decodifica los tipos FITQ_T2..FITQ_T5; para ese caso el autor remite a VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Throughput declarado: 93,87 tok/s con batch concurrente R=8 en 5x V100-16GB con pipeline paralelo PP-5 y 0 misses de VRAM.
- Latencia individual: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.5bpw | 176,9 B (MoE) | no disponible | FITQ-128 4,62 bpw | Apache-2.0 | VoltaXceed | Calibration-free, drafter `mtp.vxd` incluido |
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9 B (MoE) | no disponible | FITQ-128 3,50 bpw | Apache-2.0 | VoltaXceed | Mejor KL_mean del tier 3.4 (0,01124) y menor huella (55 GB) |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9 B (MoE) | no disponible | IQ4_XS / IQ4_NL | Apache-2.0 | llama.cpp estándar | Compatible con el ecosistema GGUF general, KL_mean 0,00743 |
| Qwen/Qwen3.8-Flash-Next (base) | 176,9 B (MoE) | no disponible | BF16 / safetensors | Apache-2.0 | varios | Modelo original con censura y sin cuantizar |

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos FITQ_T2..FITQ_T5 (58..63) solo los decodifica VoltaXceed; llama.cpp, Ollama, vLLM y TGI no pueden cargar estos pesos.
- Hardware limitado a Volta: el motor esta optimizado para V100 y no se documenta soporte para arquitecturas posteriores en la informacion disponible.
- Modelo sin censura: al derivar de Qwen3.8-Flash-Next-Uncensored, se eliminan los rechazos del modelo original; esto implica riesgo de generar contenido danino, ilegal o sesgado y exige filtros y moderacion externos en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se publican evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas limitados a en, ko y zh: no se declara soporte para castellano, lo que limita su uso en produccion en espanol.
- Sesgos: no se documenta ninguna evaluacion de sesgo en la informacion disponible; al ser un derivado sin censura, los sesgos del modelo base pueden amplificarse.
- Contexto: la longitud de contexto del tier 4.5bpw no se especifica; el tier 3.4bpw de la misma familia menciona 128K con KV en f16, pero no se puede asumir para este tier.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el derivado sin censura pueden tener obligaciones adicionales no detalladas; conviene revisar la licencia del modelo original Qwen.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y el motor VoltaXceed es un proyecto personal; no hay evidencia de uso en produccion.
- Integridad: el autor publica SHA256SUMS.txt; se recomienda verificar los shards antes de desplegar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF del modelo base sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier compatible con llama.cpp estándar: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier 3.4bpw (flagship de 64 GB): https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
