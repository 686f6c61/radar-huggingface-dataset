# karwin7664/VX-P6-Uncensored-FITQ-2.8bpw

## Resumen

VX-P6-Uncensored-FITQ-2.8bpw es una cuantizacion GGUF de alta eficiencia del modelo Qwen3.8-Flash-Next-Uncensored (arquitectura MoE, 176.943.899.520 parametros totales de pesos, segun los metadatos del Hub). La desarrolla el usuario karwin7664 dentro de su ecosistema VoltaXceed/CUDAXceed, y aplica un esquema propio de cuantizacion FITQ-128 (Hadamard-trellis, sin calibracion ni imatrix) que produce unos nucleos de 47,50 GB a 3,02 bpw mas 28,80 GB de PLE `IQ4_NL` residentes en RAM.

El modelo resuelve un problema concreto de ingenieria: ejecutar un MoE de ~177.000 millones de parametros totales sobre hardware Volta (V100) con 64 GB de VRAM, algo que las cuantizaciones estandar de llama.cpp no permiten porque no soportan los tipos de tensor FITQ-128 (58..63). Incluye ademas un drafter MTP universal (`mtp.vxd`, 1,89 GB) para decodificacion especulativa y es compatible con drafters auxiliares del mismo autor.

Su relevancia ahora es doble: por un lado, demuestra que es viable servir un MoE grande en 4x V100-16GB con NVLink en TP-4+EP-4 (163,06 tok/s con batch concurrente de 8 y 0 misses); por otro, es un ejemplo de cuantizacion "calibration-free" orientada a GPUs de datacenter antiguas que siguen siendo abundantes. La contrapartida es que depende de un motor de inferencia propio (VoltaXceed/CUDAXceed), no de llama.cpp estandar, y de una licencia comunitaria con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer, segun los tags `moe` y `qwen4exp`); backbone no detallado |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ_T2.5 (`gate`/`up`), FITQ_T3 (`down`), `Q8_0` sin perdidas en proyecciones densas, router en BF16, PLE en `IQ4_NL`; global 3,02 bpw (denominacion comercial 2.8bpw) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (campo `license: other` en el Hub) |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

La model card describe el artefacto como una cuantizacion GGUF-nativa FITQ-128 Hadamard-trellis aplicada sobre `orcarouter/Qwen3.8-Flash-Next-Uncensored`, a su vez derivado de `Qwen/Qwen3.8-Flash-Next`. La receta concreta es FITQ_T2.5 en las matrices `gate`/`up`, FITQ_T3 en `down`, `Q8_0` sin perdidas en las proyecciones densas y router en BF16, con un SQNR de 13,05 / 15,87 dB. El PLE (parameter-lookup embedding) se mantiene en `IQ4_NL` y reside en RAM (28,80 GB), mientras que los nucleos de GPU ocupan 47,50 GB a 3,02 bpw.

Un punto tecnico a resaltar es que la cuantizacion es "calibration-free (zero-imatrix)": no requiere dataset de calibracion, un proceso que suele ser costoso en MoE de gran tamano. El inversor matematico es una trellis de Hadamard, que el autor reporta como 8 GB mas pequena que una linea base con imatrix de 300K. Se incluye un drafter MTP universal (`mtp.vxd`, 1,89 GB) para decodificacion especulativa, y el modelo es compatible con drafters auxiliares `4+1`. No se proporciona informacion sobre el dataset de pre-entrenamiento, el numero de tokens, la composicion ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion disponible.
- Function calling / tool calling: no disponible como dato especifico.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato especifico.
- Decodificacion especulativa nativa mediante drafter MTP (`mtp.vxd`) y drafters auxiliares `4+1`.
- Capacidades multilingues limitadas a en, ko y zh segun los metadatos.
- Modo sin censura (`uncensored`), heredado de la mezcla `orcarouter/Qwen3.8-Flash-Next-Uncensored`.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- **Servicio de chat multi-usuario sobre V100**: el modelo cabe en 4x V100-16GB (64 GB) o 2x V100-32GB, con mas de 15 GB de headroom de VRAM para cache KV; el autor reporta 163,06 tok/s con `R=8` peticiones concurrentes en TP-4+EP-4, lo que permite atender varias conversaciones simultaneas en un nodo heredado.
- **Inferencia economica de un MoE grande**: al mantener los 176.943.899.520 parametros totales (aunque solo se active una fraccion por token) y reducir el peso en GPU a 47,50 GB, permite desplegar un modelo de escala frontier en clusters con V100 ya amortizadas en lugar de invertir en H100/H200.
- **Deploy de un modelo sin censura para investigacion**: variantes `uncensored` de Qwen3.8-Flash-Next permiten estudiar comportamiento, jailbreaks y robustez sin las restricciones de alineamiento del modelo original, algo relevante en laboratorios de seguridad de IA.
- **Generacion de texto en coreano y chino**: los idiomas soportados (en, ko, zh) permiten aplicaciones de traduccion o redaccion asistida en esos mercados.
- **Experimentos de decodificacion especulativa**: al incluir el drafter MTP (`mtp.vxd`) y soportar drafters `4+1` como `karwin7664/vx-p6-ko-dmtp`, es un banco de pruebas para medir aceleracion de decodificacion especulativa en Volta.
- **Integracion en pipelines con `endpoints_compatible`**: el tag indica compatibilidad con endpoints, por lo que puede servirse detras de una API compatible con el esquema de chat completions (sujeto al motor VoltaXceed).

## Benchmarks y rendimiento

Datos verificados de calidad y rendimiento en V100 tomados de la model card (referencia `Q8_0` con 307 posiciones):

| Metrica | Resultado |
|---|---|
| KL teacher-forced frente a `Q8_0` (media) | 0,03070 |
| KL teacher-forced frente a `Q8_0` (mediana) | 0,00053 |
| Coinincidencia argmax con `Q8_0` | 296/307 (96,4 %) |
| Throughput `4x V100-16GB NVLink`, TP-4+EP-4 | 163,06 tok/s con `R=8` en batch concurrente, 0 misses |
| VRAM headroom para cache KV | >15 GB |
| Tamano del artefacto | 47,50 GB en GPU + 28,80 GB PLE en RAM |
| SQNR del router y cabezales | 13,05 / 15,87 dB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: objetivo de 64 GB de VRAM (`4x V100-16GB` con NVLink, o `2x V100-32GB`); existe un perfil ligero con offload de 48 GB (no se detalla el reparto).
- GPU recomendadas: V100 (sm_70) como plataforma primaria; el ecosistema CUDAXceed indica compatibilidad con Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a) mediante forks por arquitectura.
- En consumer GPU: el articulo esta disenado para V100; no se indica soporte en tarjetas de consumo como RTX 4090 o RTX 5090. Con 48 GB de offload podria encajar en una RTX 4090 de 24 GB solo combinando offload masivo, algo no documentado.
- Motores de despliegue: VoltaXceed (`feat/qfn-fitq-2p5-4p5` o `>= v0.1.8`), CUDAXceed (hub unificado), AmpereXceed, TuringXceed, HopperXceed; no compatible con `llama.cpp` upstream para tipos FITQ-128 (el autor remite a `VX-P6-Uncensored-T4-IQ4XS-IQ4NL` para esa ruta).
- Latencia y throughput: 163,06 tok/s globales en batch `R=8` con TP-4+EP-4 en 4x V100-16GB; no se reportan latencia por token ni throughput single-stream.

## Comparativa con modelos similares

| Modelo | Parametros totales | Cuantizacion | Motor | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.8bpw | 176.943.899.520 | FITQ-128 (3,02 bpw), PLE IQ4_NL | VoltaXceed / CUDAXceed | qwen-community-1.0 | Requiere 64 GB VRAM; no soportado en llama.cpp estandar |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | `IQ4_XS` + `IQ4_NL` | llama.cpp compatible | qwen-community-1.0 | Alternativa standard del mismo autor; tamano no disponible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | GGUF estandar | llama.cpp | segun el modelo base | Version cuantizada del modelo sin censura |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | BF16 original | Transformers / vLLM | qwen-community-1.0 | Requiere VRAM mucho mayor para inferencia completa |

## Limitaciones y advertencias

- La cuantizacion FITQ-128 solo es decodificable nativamente por VoltaXceed y sus forks; `llama.cpp` upstream no soporta los tipos de tensor `FITQ_T2..FITQ_T5`. Esto supone dependencia de un motor de terceros mantenido por un solo autor.
- Calidad de cuantizacion: la KL media frente a `Q8_0` es 0,03070 (mediana 0,00053) y la tasa de coincidencia argmax es 96,4 %, lo que implica ~3,6 % de divergencias de token; en tareas de codigo o matematicas de precision, el impacto debe medirse con benchmarks propios.
- Al ser un modelo `uncensored`, no tiene las salvaguardas de alineamiento del modelo original: no es recomendable en atencion al cliente o aplicaciones expuestas a usuarios sin moderacion externa.
- Sesgos e idiomas: solo en, ko y zh; no hay datos sobre sesgos, y los idiomas no cubiertos pueden degradar la calidad.
- Requisitos de VRAM: 64 GB en GPU mas 28,80 GB de RAM para el PLE, por lo que un nodo unico con 24 GB no puede ejecutarlo sin tecnicas de offload no documentadas.
- Licencia qwen-community-1.0: impone condiciones (uso comercial y restricciones) que deben revisarse en el archivo `LICENSE` antes de produccion; el repositorio aparece con `license: other`, no MIT ni Apache.
- Riesgo de alucinacion: inherente al modelo base; no hay datos de evaluacion de fidelidad en la informacion disponible.
- El articulo esta en estado de desarrollo activo (actualizado el 2026-12-28, creado el 2026-12-06) y ha recibido 1811 descargas y 0 likes, lo que no permite evaluar adopcion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Variante GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
