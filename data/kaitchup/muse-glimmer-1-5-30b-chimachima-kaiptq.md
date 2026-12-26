# kaitchup/Muse-Glimmer-1.5-30B-chimachima-kaiPTQ

## Resumen

Muse-Glimmer-1.5-30B-chimachima-kaiPTQ es una cuantización de tipo GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kaitchup el 23 de diciembre de 2026. El checkpoint aplica la técnica proprietaria kaiPTQ (per-matrix trellis quantization, ITQ con V=2 y t=10) sobre 288 matrices de FFN y atención en las 52 capas del modelo, dejando el resto de proyecciones de atención en precisión mixta GGML y el embedding de tokens en BF16 en RAM del sistema.

El objetivo de esta versión es reducir el uso de VRAM a 11,5 GB (frente a los 28,2 GB de un Q8_0 o los 60 GB aproximados del BF16 completo) manteniendo una fidelidad alta respecto al modelo original: KL@10 de 0,1697 en el corpus `hc2` y un EAR@10 del 90,94%, además de un 91,4% en GPQA Diamond, prácticamente idéntico al 91,5% del BF16 oficial. El repositorio ocupa 28,3 GB y el archivo GGUF concreto son 14,2 GB en disco.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo consumo en VRAM para un modelo de 30.000 millones de parámetros, aunque con la restricción importante de que solo es compatible con el motor kaiLLM (no con llama.cpp), lo que limita su adopción fuera del ecosistema del autor. El modelo base está licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas segun la model card); detalles internos no disponibles |
| Parametros totales | 13.455.781.152 segun metadatos del Hub (el nombre indica 30B); discrepancia no resuelta en la informacion disponible |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (segun el flag `--max-model-len` de la model card) |
| Tipos de cuantizacion | kaiPTQ IQ2_M con trellis per-matrix (ITQ V=2, t=10) en 288 matrices FFN y atencion; precision mixta GGML en el resto de proyecciones de atencion; embedding de tokens en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico; 14,2 GB en disco; 11,5 GB en VRAM) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B pertenece a la familia Muse-Glimmer de meta-models. La model card de esta cuantizacion no detalla la arquitectura interna del modelo base, mas alla de indicar que dispone de 52 capas con 288 matrices susceptibles de cuantizacion en los bloques FFN y de atencion. Tampoco se especifican los datos de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Toda esa informacion debe consultarse en la ficha del modelo original.

La contribucion tecnica de este checkpoint es la cuantizacion kaiPTQ: una cuantizacion trellis por matriz con parametros ITQ V=2 y t=10 aplicada de forma selectiva a las 288 matrices FFN y de atencion. El autor mantiene el embedding de tokens en BF16 y lo fija en RAM del sistema en lugar de VRAM, lo que explica la diferencia entre los 14,2 GB en disco y los 11,5 GB consumidos en GPU. El motor kaiLLM soporta ademas decodificacion especulativa DFlash-2 mediante el modelo asistente meta-models/Muse-Glimmer-1.5-30B-assistant, con 15 tokens especulativos por paso.

## Capacidades

- Generacion de texto conversacional en un unico turno o multiturno (tag `conversational`).
- Razonamiento y resolucion de problemas complejos, con nivel de esfuerzo alto (`reasoning_effort="high"`) y soporte de parser de razonamiento en kaiLLM (etiquetas think).
- Generacion de codigo, incluido codigo 3D evaluado en el corpus `voxel-dev`.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice` y el parser `muse_glimmer`.
- Razonamiento multietapa y casos de uso agénticos gracias a una ventana de contexto de 262.144 tokens.
- Capacidades multilingues: no disponible (idiomas no especificados en la informacion proporcionada).
- Modo de razonamiento explicable con parser dedicado en kaiLLM (`--reasoning-parser muse_glimmer`).
- Compatibilidad con endpoints estandar de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno extensas aprovechando la ventana de 262.144 tokens y el soporte de tool calling para consultar bases de datos o sistemas de ticketing.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling y el parser de razonamiento permiten integrarlo en herramientas de revision de codigo o generacion de tests.
- Asistente de programacion 3D: la evaluacion en el corpus `voxel-dev` (EAR@10 del 96,27%) indica que el modelo mantiene calidad en generacion de codigo 3D, util en herramientas de modelado procedural.
- Razonamiento cientifico y tecnico: el 91,4% en GPQA Diamond lo hace adecuado para asistencia en preguntas de nivel posgrado en fisica, quimica y biologia.
- Despliegue en estaciones de trabajo con una sola GPU consumer o profesional de 16 GB: con 11,5 GB en VRAM y el embedding en RAM, cabe en tarjetas como RTX 4090 o RTX A6000 sin cuantizacion adicional.
- Servicio de chat con decodificacion especulativa: el uso del modelo asistente Muse-Glimmer-1.5-30B-assistant con DFlash-2 (15 tokens especulativos) reduce la latencia en generacion autoregresiva.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o codigo de gran extension en una sola pasada.

## Benchmarks y rendimiento

La model card incluye evaluaciones held-out frente al BF16 oficial (Muse-Glimmer-1.5-30B):

| Checkpoint | VRAM (GB) | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|---:|---:|
| chimachima IQ2_M | 11,5 | 0,1697 | 90,94% | 93,68% | 96,27% | 91,4% |
| dondon Q3_K_S | 13,3 | 0,1235 | 92,14% | 94,53% | 96,88% | 91,4% |
| unsloth UD-IQ2_XXS | 10,1 | 0,2925 | 85,76% | 90,26% | 94,16% | 88,4% |
| ISTA-DASLab GSQ-RCO IQ3_S | 10,7 | 0,2692 | 86,93% | 90,96% | 94,43% | 87,9% |
| unsloth UD-IQ2_M | 11,5 | 0,2432 | 87,89% | 92,06% | 95,41% | 88,9% |
| unsloth UD-Q3_K_XL | 13,3 | 0,1818 | 90,24% | 93,30% | 96,60% | 90,9% |
| ggml-org Q4_K_M | 17,8 | 0,1465 | 90,79% | 94,17% | 97,07% | 88,9% |
| unsloth UD-Q5_K_XL | 20,3 | 0,0467 | 95,87% | 97,03% | 98,75% | 89,4% |
| ggml-org Q8_0 | 28,2 | 0,0339 | 96,99% | 97,86% | 99,27% | 90,9% |
| Muse-Glimmer-1.5-30B (BF16 oficial) | — | — | — | — | — | 91,5% |

Diferencia emparejada de GPQA Diamond respecto al BF16 oficial (± 1 SE, 198 preguntas): chimachima IQ2_M −0,1 ± 1,2 puntos; dondon Q3_K_S −0,1 ± 1,5; ggml-org Q8_0 −0,6 ± 1,3; unsloth UD-Q5_K_XL −2,1 ± 1,3; ggml-org Q4_K_M −2,7 ± 1,7; unsloth UD-Q3_K_XL −0,6 ± 1,6; unsloth UD-IQ2_M −2,7 ± 1,4; ISTA-DASLab GSQ-RCO IQ3_S −3,7 ± 1,5; unsloth UD-IQ2_XXS −3,2 ± 1,6.

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,5 GB para los pesos (el embedding BF16 de 2,69 GB permanece en RAM del sistema).
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, RTX A6000, A100, H100).
- Cabe en GPU consumer: si, en modelos de 12 GB o mas; no cabe en tarjetas de 8 GB.
- Opciones de despliegue: exclusivamente kaiLLM (`kaillm serve`); no es compatible con llama.cpp. La model card menciona tambien vLLM como base del motor (`--extra-vllm-args`) y soporte de decodificacion especulativa DFlash-2 con Muse-Glimmer-1.5-30B-assistant.
- Latencia y throughput estimados: no disponibles numericamente en la informacion proporcionada; se recomienda la decodificacion especulativa con 15 tokens para reducir latencia.

Comando de servicio segun la model card:

```bash
kaillm serve ./Muse-Glimmer-1.5-30B-chimachima-IQ2_M.gguf \
  --tokenizer meta-models/Muse-Glimmer-1.5-30B \
  --served-model-name meta-models/Muse-Glimmer-1.5-30B \
  --max-model-len 262144 --kv-cache-dtype auto \
  --enable-auto-tool-choice --tool-call-parser muse_glimmer --reasoning-parser muse_glimmer \
  --speculative-config '{"method":"dflash","model":"meta-models/Muse-Glimmer-1.5-30B-assistant","num_speculative_tokens":15}' \
  --extra-vllm-args '["--language-model-only","--dtype","bfloat16","--trust-remote-code"]'
```

## Comparativa con modelos similares

| Modelo | VRAM (GB) | Contexto | `hc2` EAR@10 | GPQA Diamond | Licencia | Motor |
|---|---:|---:|---:|---:|---|---|
| chimachima IQ2_M (esta ficha) | 11,5 | 262.144 | 90,94% | 91,4% | Apache-2.0 | kaiLLM (no llama.cpp) |
| dondon Q3_K_S | 13,3 | 262.144 (heredado) | 92,14% | 91,4% | Apache-2.0 | llama.cpp compatible |
| unsloth UD-IQ2_M | 11,5 | 262.144 (heredado) | 87,89% | 88,9% | Apache-2.0 | llama.cpp compatible |
| ggml-org Q8_0 | 28,2 | 262.144 (heredado) | 96,99% | 90,9% | Apache-2.0 | llama.cpp compatible |
| Muse-Glimmer-1.5-30B (BF16) | ~60 (estimado) | 262.144 | referencia | 91,5% | Apache-2.0 | kaiLLM / vLLM |

Frente a cuantizaciones de llama.cpp como unsloth UD-IQ2_M (mismo consumo de 11,5 GB), chimachima obtiene un EAR@10 3 puntos superior y una puntuacion GPQA Diamond 2,5 puntos mayor, a cambio de quedar restringido a kaiLLM. Frente a dondon Q3_K_S (2 GB mas de VRAM pero compatible con llama.cpp), la diferencia de calidad es de 1,2 puntos en `hc2` y similar en GPQA.

## Limitaciones y advertencias

- Compatibilidad limitada: el checkpoint solo funciona en kaiLLM y no es compatible con llama.cpp; los usuarios de llama.cpp, Ollama o LM Studio deben usar otra cuantizacion como dondon Q3_K_S.
- Naturaleza experimental del formato kaiPTQ: la cuantizacion trellis per-matrix con ITQ V=2, t=10 es una tecnica no estandar y requiere `--trust-remote-code` en el motor, lo que implica ejecutar codigo de terceros.
- Discrepancia en el numero de parametros: los metadatos del Hub indican 13.455.781.152 parametros, mientras que el nombre del modelo y el del base indican 30B; conviene verificar esta cifra en la ficha del modelo original.
- Fidelidad inferior a cuantizaciones de mayor precision: KL@10 de 0,1697 frente a 0,0339 del Q8_0, con degradaciones esperables en tareas muy sensibles a la precision numerica.
- Necesidad de criterio propio: el autor recomienda explicitamente probar el modelo antes de confiar en sus cifras (`As usual, try the model yourself before trusting my numbers`).
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de esta escala; la cuantizacion agresiva puede acentuar degradaciones en razonamiento largo.
- Idiomas soportados no documentados: no se pueden garantizar prestaciones uniformes fuera del ingles sin validacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, permitiendo uso comercial, pero el embedding BF16 permanece en RAM del sistema, con impacto en requisitos de memoria del host.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Cuantizacion alternativa compatible con llama.cpp (dondon): https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-dondon-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Repositorio SLQ (metrica EAR): https://github.com/IST-DASLab/SLQ
- Paper SLQ (arXiv:2605.02404): https://arxiv.org/abs/2605.02404
- Paper YAQA (arXiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper QTIP (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
