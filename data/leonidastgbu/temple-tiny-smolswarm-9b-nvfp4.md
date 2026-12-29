# LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-NVFP4

## Resumen
Temple-Tiny-SmolSwarm-9B-NVFP4 es una variante cuantizada en NVFP4 (formato NVFP4A16) del checkpoint Temple-Tiny-SmolSwarm-9B, derivado a su vez de HuggingFaceSwarms/SmolSwarm-9B. Lo publica el usuario LeonidasTGBU dentro de su coleccion de "temple-models" y el modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors y soporte de transformers.

El modelo resuelve un problema practico: reducir el checkpoint original en BF16 (17,908 GB) hasta 10,287 GB (1,74x menor) mediante cuantizacion de 128 capas lineales empaquetadas, con una similitud coseno media de 0,99552 y verificacion de ida y vuelta bit-exacta. Incluye artefactos adicionales (sidecars) de decodificacion especulativa DFlash-2, WS-Loop y KV-QAT, y mantiene el rendimiento del checkpoint padre en las pruebas reportadas.

Es relevante ahora porque combina un modelo reciente de arquitectura qwen3_5_text (según las etiquetas del repo) con una cuantizacion agresiva que facilita el despliegue en entornos con VRAM limitada, sin degradar metricas clave como ARC-Challenge, PIQA o WinoGrande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5_text (tipo exacto: no disponible) |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (NVFP4A16), 8-bit, compressed-tensors; existe una variante SuperTern-v3.5 (vq4d_256) en el mismo linaje |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repo: tamano 10,3 GB, pipeline text-generation, libreria transformers, modelo base HuggingFaceSwarms/SmolSwarm-9B.

## Arquitectura y entrenamiento
El modelo pertenece a la familia qwen3_5_text y se construye encadenado sobre el checkpoint canonico LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete (`p3_wsp_dual_3r`). No se entrena desde cero: el padre se obtiene mediante un ajuste LoRA en BF16 (rango r=16, `kl_beta=0.15`, mejor paso 15) sobre el dataset Riemann-8K-SFT con anclaje KL, seguido de una mezcla FP32 (soup merge) con alpha optimo de 0,55. Sobre esa base se aplica la cuantizacion NVFP4A16, que empaqueta 128 capas lineales y reduce el peso de 17,908 GB a 10,287 GB.

Entre las innovaciones tecnicas declaradas en la model card figuran: verificacion bit-exact de ida y vuelta de la cuantizacion, un drafter de decodificacion especulativa DFlash-2 sobre estados ocultos (`dflash_drafter.pt`, con MSE reducido de 3,48103 a 0,06055), una puerta causal Engram-v2 (`on`/`off`/`shuf` con 446 aciertos y orden `on < shuf < off`), un sidecar WS-Loop `k=3` calibrado con inicializacion a cero (NLL de 0,45779 a 0,37187) y un sidecar KV-QAT bundeled de 13,15 MB (71 tensores, r18 verificado). El conjunto de datos de entrenamiento se limita al dataset Riemann-8K-SFT referenciado; la composicion detallada y el numero total de tokens no estan disponibles.

## Capacidades
- Generacion de texto conversacional en un modelo base de 9B.
- Razonamiento de sentido comun y comprension del lenguaje: respaldado por resultados en ARC-Challenge (59,13%), PIQA (80,30%) y WinoGrande (71,98%).
- Matematicas: 84,00% en una prueba de humo de GSM8K (limit=50, flex); el padre reporta 81,65% en GSM8K completo.
- Seguimiento de instrucciones: heredado del padre (IFEval 46,77% reportado para el checkpoint canonico).
- Decodificacion especulativa mediante el drafter DFlash-2 incluido, pensada para acelerar la inferencia.
- Soporte de razonamiento causal con Engram-v2 y sidecar KV-QAT para gestion de cache.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Prototipado conversacional en GPU de consumo: la cuantizacion NVFP4 reduce el modelo a 10,287 GB, por lo que puede cargarse en GPUs con 12-16 GB de VRAM para chats y demos interactivas.
- Evaluacion de cuantizacion: util como referencia para estudiar el impacto de NVFP4A16 frente al checkpoint BF16, dado que la card reporta mean_cos=0,99552 y pruebas de fidelidad bit-exact.
- Razonamiento de sentido comun en pipelines de clasificacion: los resultados de ARC-Challenge, PIQA y WinoGrande lo hacen adecuado para tareas de QA de multiple opcion con latencia moderada.
- Generacion de soluciones matematicas: con 84% en GSM8K (subconjunto) puede integrarse en tutores o asistentes que resuelvan problemas aritmeticos paso a paso.
- Servicio de texto dentro de estructuras de agentes "smolswarm": el nombre y los sidecars (WS-Loop, DFlash-2) apuntan a despliegues donde varios modelos pequenos cooperan y el drafter acelera la generacion.
- Experimentacion en Runa-OS o entornos "temple-models": como componente de texto para aplicaciones personalizadas del autor, con licencia Apache 2.0.
- Investigacion sobre decodificacion especulativa: el drafter DFlash-2 empaquetado permite reproducir la aceleracion sobre este checkpoint concreto.

## Benchmarks y rendimiento

| Benchmark / Metrica | Gen-0 Base (SmolSwarm-9B) | Parent (v1) | After (v2) | Delta |
|---|---:|---:|---:|---:|
| ARC-Challenge (acc_norm) | 56,66% | 59,04% | 59,13% | +0,09 pp |
| ARC-Challenge (acc) | 54,86% | 58,36% | 57,51% | -0,85 pp |
| PIQA (acc_norm) | — | 80,20% | 80,30% | +0,10 pp |
| WinoGrande (acc) | — | 71,90% | 71,98% | +0,08 pp |
| Macro de 3 benchmarks | — | 70,38% | 70,47% | +0,09 pp |
| GSM8K Smoke (limit=50, flex) | — | 84,00% | 84,00% | +0,00 pp |
| Held-Out Riemann-8K-SFT Test NLL | — | 1,90525 | 1,81638 | -0,08887 |
| Engram-v2 L2 (on/off/shuf) | — | — | 0,12902 / 0,45790 / 0,39961 | causalidad estricta |
| DFlash-2 drafter MSE | — | — | 3,48103 -> 0,06055 | convergido |
| WS-Loop k=3 CLR NLL | — | — | 0,45779 -> 0,37187 | calibrado |
| Tamano NVFP4 vs BF16 | 17,908 GB | — | 10,287 GB | 1,74x menor |

Notas del padre canonico (`p3_wsp_dual_3r`) reportadas en la card: ARC-C 59,39%, GPQA-D 43,94%, GSM8K flex 81,65%, IFEval 46,77%. Las cifras corresponden a evaluaciones del autor; no estan replicadas por terceros.

## Requisitos de hardware
- VRAM inferencia: ~10,3 GB para los pesos NVFP4 en BF16 de activaciones; con overhead de runtime se recomienda 12-16 GB.
- GPUs recomendadas: NVIDIA Blackwell (B200, RTX 50xx) para NVFP4 nativo; A100/H100 como alternativa si el framework soporta compressed-tensors/8-bit.
- GPU de consumo: encaje posible en RTX 3090, 4080, 4090 y 5080 (16-24 GB); probablemente no en RTX 4060 Ti de 8 GB.
- Opciones de despliegue: transformers con compressed-tensors; vLLM, llama.cpp, Ollama o TGI no estan confirmados para el formato NVFP4A16 en la informacion disponible.
- Latencia y throughput: no disponibles; el drafter DFlash-2 podria acelerar la decodificacion, pero no se publican cifras.
- Almacenamiento: ~10,3 GB en disco mas sidecars adicionales (p.ej. KV-QAT de 13,15 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Temple-Tiny-SmolSwarm-9B-NVFP4 | 9B (sin verificar) | no disponible | ARC-C 59,13%, GSM8K 84% subset | apache-2.0 | Hugging Face |
| SmolSwarm-9B (base) | 9B | no disponible | ARC-C 56,66% | no disponible | Hugging Face |
| Temple-Tiny-SmolSwarm-9B-Complete | 9B | no disponible | ARC-C 59,39%, GSM8K 81,65%, IFEval 46,77% | apache-2.0 (derivada) | Hugging Face |
| SuperTern-v3.5 / Neutrino | 9B | no disponible | mean_cos 0,94736 | apache-2.0 | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables fuera de la propia familia SmolSwarm.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; hereda los del modelo base SmolSwarm-9B y del preentrenamiento de qwen3_5_text.
- Riesgo de alucinacion: propio de un modelo de 9B; la cuantizacion NVFP4 reduce semantica de pesos y podria incrementar errores en generaciones largas.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados, por lo que no conviene asumir soporte multilinguente completo ni ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero las restricciones del modelo base (SmolSwarm-9B) deberian revisarse por si imponen condiciones adicionales.
- Produccion: el modelo se ha creado en diciembre de 2026, tiene 0 descargas y 0 likes; la verificacion procede unicamente del autor. Los sidecars (WS-Loop, KV-QAT, DFlash-2, Engram-v2) son artefactos propietarios del autor y requieren codigo adicional no publicado para funcionar.
- NVFP4A16 es un formato poco extendido; el soporte en vLLM, llama.cpp, Ollama y TGI no esta confirmado, lo que limita despliegues estandar.
- El recuento de parametros (9B) no esta verificado y no debe usarse para inferir VRAM ni tamano de pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-NVFP4
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Checkpoint canonico citado: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete
- Recibos incluidos en el repo: `smolswarm_9b_v2_complete_receipt.json`, `coherency_v2_merged.json`, `coherency_v2_merged.md`, `h2h_eval_summary.json`
