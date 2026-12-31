# LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete

## Resumen

Temple-Tiny-Qwen35-4B-Neo-Complete (v2) es un ajuste fino derivado de Jackrong/Qwen3.5-4B-Neo, publicado por el usuario LeonidasTGBU bajo la coleccion Temple Models y la etiqueta runa-os. Se trata de un modelo de generacion de texto de arquitectura qwen3_5_text con 4.205.751.296 parametros y un repositorio de 20,9 GB, distribuido en Apache 2.0 y compatible con el pipeline text-generation de transformers.

Su relevancia tecnica radica en que no es solo un LoRA superficial: el autor documenta una correccion de causa raiz sobre la plantilla de chat y el configuracion del EOS. La plantilla original ignoraba `enable_thinking=False` e inyectaba siempre una apertura de etiqueta think, lo que producia fugas de etiquetas de cierre y consumia presupuesto de generacion; v2 anade una rama explicita para el modo sin reasoning, fija `eos_token_id: [248046, 248044]` y `use_cache: true`. El resultado declarado es pasar de 2/8 fallos a 8/8 aciertos en su Coherency Gate con 0 fugas.

El modelo se apoya en la variante parent p3_wsp_dual_3r (con 71,72 % en IFEval y 82,26 % en GSM8K flex segun la model card) y anade sidecars propios: drafters de estados ocultos DFlash-2, sidecar Engram-v2, WS-Loop k=3 y KV-QAT, ademas de empaquetados NVFP4 y SuperTern-v3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`), ajuste fino sobre Jackrong/Qwen3.5-4B-Neo |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (8,412 GB); NVFP4A16 (4,734 GB); SuperTern-v3.5 `vq4d_256` Neutrino (2,229 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a la familia Qwen3.5 en su variante de texto (`qwen3_5_text`), en concreto el checkpoint Jackrong/Qwen3.5-4B-Neo, que el autor describe como "Neo". El ajuste v2 no parte de cero ("Zero From-Scratch"): se apila sobre el checkpoint parent `LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete` (linea `p3_wsp_dual_3r`), que a su vez rendia 71,72 % en IFEval y 82,26 % en GSM8K flex. Sobre el se aplica un LoRA BF16 de rango 16 entrenado con `Riemann-8K-SFT` anclado por KL (`kl_beta=0.12`, mejor paso 20 con guardia KL) y una mezcla de pesos FP32 "Soup" conservadora con `alpha=0.50`.

Los datos de entrenamiento no se detallan en la informacion disponible: no hay cifras de tokens totales ni composicion del dataset. Si se documenta la innovacion tecnica: correccion de plantilla de chat para desactivar el bloque de reasoning mediante `enable_thinking=false`, normalizacion de `eos_token_id` y `pad_token_id`, y la inclusion de sidecars vinculados al modelo. Destacan el drafter DFlash-2 (`dflash_drafter.pt`, que reduce el MSE de 8,88961 a 0,02974 sobre estados ocultos fusionados), el sidecar Engram-v2 con gate causal medido (L2 de 0,12473 en estado on frente a 0,46163 off y 0,28248 aleatorizado, con 446 hits), el sidecar WS-Loop k=3 (NLL de 0,46362 a 0,41099) y el sidecar KV-QAT (KL de 0,269 a 0,178, con `expected_accept_len = 2,073` en r18). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en modo conversacional (tag `conversational`).
- Control del modo de razonamiento: la plantilla corregida permite desactivar el bloque think con `enable_thinking=false`, evitando fugas de etiquetas y consumo innecesario de tokens.
- Razonamiento y matematicas de nivel escolar, medidos por la model card en 82,26 % de GSM8K flex (dato del parent) y ARC-Challenge 55,55 %.
- Comprension lectora y sentido comun evaluados con PIQA y WinoGrande.
- Decodificacion acelerada mediante el drafter DFlash-2 sobre estados ocultos.
- Soporte de cuantizacion de cabeceras KV (sidecar KV-QAT) para reducir el coste de decodificacion especulativa.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y vision: no se documentan en la model card.

## Casos de uso

- Asistentes conversacionales en produccion: la correccion de plantilla elimina las fugas de etiquetas de cierre en cada turno (de 5-7 fugas a 0 en el gate del autor), lo que evita respuestas truncadas en dialogos largos y facilita integrar el modelo en un backend de chat sin postprocesado.
- Generacion de texto en dispositivos con poca VRAM: la variante SuperTern-v3.5 ocupa 2,229 GB, un 3,77x menos que el BF16 de 8,412 GB, lo que permite desplegar el modelo en GPUs de consumo o en portatiles.
- Evaluacion de pipelines de cuantizacion: el repo incluye tres formatos con metricas de fidelidad documentadas (BF16, NVFP4 con `mean_cos = 0,99732` y SuperTern con `mean_cos = 0,94707`), util para comparar perdida de calidad por cuantizacion en un mismo modelo.
- Investigacion sobre decodificacion especulativa: el drafter DFlash-2 y el sidecar KV-QAT con `expected_accept_len = 2,073` permiten medir aceptacion de tokens especulativos y ahorro de latencia en entornos de servidor.
- Punto de partida para ajustes finos adicionales: al depender de un checkpoint base Qwen3.5-4B y de un LoRA SFT reproducible con `kl_beta` documentado, sirve como semilla para SFT propio con anclaje KL en dominios especificos.
- Benchmarking academico de 4B en tareas ARC/PIQA/WinoGrande: el autor publica resultados comparables frente a su base, lo que facilita replicar la evaluacion de sentido comun y razonamiento en modelos de 4B.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (comparativa Base vs. Parent `p3_wsp_dual_3r` vs. v2):

| Metrica | Base (`Jackrong/Qwen3.5-4B-Neo`) | Parent (`v1`) | After (`v2`) | Delta v2 vs Base |
|---|---:|---:|---:|---:|
| Coherency Gate (`check_p2_coherency.py`) | 2/8 FAIL (5 fugas) | 1/8 FAIL (7 fugas) | 8/8 PASS (0 fugas) | +6/8 probes |
| ARC-Challenge (`acc_norm`) | 54,95 % | 55,55 % | 55,55 % | +0,60 pp |
| ARC-Challenge (`acc`) | 51,88 % | 52,90 % | 52,82 % | +0,94 pp |
| PIQA (`acc_norm`) | 78,94 % | 78,56 % | 78,45 % | -0,49 pp |
| WinoGrande (`acc`) | 70,40 % | 70,17 % | 69,85 % | -0,55 pp |
| Macro de 3 benchmarks | 68,10 % | 68,09 % | 67,95 % | -0,15 pp |
| NLL de test `Riemann-8K-SFT` | no disponible | 1,87543 | 1,77025 | -0,10518 NLL (`true_test_kl = 0,09216`) |
| Engram-v2 L2 causal (on / shuf / off) | no disponible | no disponible | 0,12473 / 0,28248 / 0,46163 | causal estricto, 446 hits |
| DFlash-2 drafter (MSE) | no disponible | no disponible | 8,88961 -> 0,02974 | convergido |
| WS-Loop k=3 CLR (NLL) | no disponible | no disponible | 0,46362 -> 0,41099 | calibrado con init cero |
| KV-QAT sidecar (KL) | no disponible | no disponible | 0,269 -> 0,178 | `expected_accept_len = 2,073` |
| Tamaño NVFP4A16 | 8,412 GB (BF16) | no disponible | 4,734 GB | 1,78x menor (128 linears) |
| Tamaño SuperTern-v3.5 | 8,412 GB (BF16) | no disponible | 2,229 GB | 3,77x menor (200 linears) |

No aparecen resultados de MMLU, HumanEval ni otras pruebas estandar en la informacion disponible; los datos son los que el autor publica con sus propios scripts de evaluacion.

## Requisitos de hardware

- VRAM en BF16: ~8,412 GB solo de pesos; en inferencia real hay que sumar memoria de activaciones y KV-cache, cifra no disponible en la documentacion.
- VRAM en NVFP4A16: ~4,734 GB de pesos.
- VRAM en SuperTern-v3.5: ~2,229 GB de pesos, lo que permite ajustarlo en GPUs de consumo de 8 GB o incluso 6 GB segun margen.
- GPUs recomendadas: no se especifican en la model card; por tamaño, encaja en A100, H100, RTX 4090 y RTX 3090 sin problema, y la variante cuantizada cabe en gamas inferiores Hasta RTX 3060 8 GB/12 GB o GPUs integradas con memoria compartida, pero el autor no da recomendaciones explicitas.
- Opciones de despliegue: el repo esta en formato transformers/safetensors y es `endpoints_compatible`; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada, aunque transformers es la via documentada.
- Latencia y throughput estimados: no disponibles; el unico dato relacionado es `expected_accept_len = 2,073` del sidecar KV-QAT, que sugiere aceptacion media de ~2 tokens por paso de decodificacion especulativa con el drafter DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Qwen35-4B-Neo-Complete v2 | 4.205 M | no disponible | ARC 55,55 %; PIQA 78,45 %; WinoGrande 69,85 % (macro 67,95 %) | Apache 2.0 | Hugging Face, 336 descargas |
| `Jackrong/Qwen3.5-4B-Neo` (base) | ~4B | no disponible | ARC 54,95 %; PIQA 78,94 %; WinoGrande 70,40 % (macro 68,10 %); Gate 2/8 FAIL | no disponible | Hugging Face |
| `LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete` v1 (parent) | ~4B | no disponible | ARC 55,55 %; macro 68,09 %; IFEval 71,72 %; GSM8K flex 82,26 % | Apache 2.0 | Hugging Face |
| Otros 4B alternativos (p. ej. Llama 3.2 3B, Qwen2.5 3B) | no disponible en esta busqueda | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos ajenos a la familia no puede cerrarse con datos: la busqueda disponible solo cubre el propio modelo, su base y su version parent.

## Limitaciones y advertencias

- La model card no documenta sesgos; al derivar de un checkpoint base sin ficha de idiomas, se desconoce su comportamiento fuera del ingles o de los datos de entrenamiento del upstream.
- Riesgo de alucinacion no evaluado: no hay benchmarks de fidelidad (factualidad) en la informacion disponible.
- Longitud de contexto no especificada: no se puede garantizar el rendimiento en ventanas largas.
- La evaluacion de coherencia es propia del autor (script `bench/check_p2_coherency.py`) y no sustituye una evaluacion independiente; los benchmarks de sentido comun son de opcion multiple y con variaciones de +/-0,5 pp, cerca del ruido.
- Uso de los sidecars (DFlash-2, Engram-v2, WS-Loop, KV-QAT) requiere codigo de soporte; la model card no detalla como se integran en produccion, por lo que el comportamiento fuera del stack del autor no esta verificado.
- La licencia Apache 2.0 aplica al repo publicado, pero las condiciones del checkpoint upstream `Jackrong/Qwen3.5-4B-Neo` no aparecen en la informacion disponible y conviene verificarlas antes de uso comercial.
- El repo pesa 20,9 GB en total, con sidecars y pesos en varios formatos; conviene descargar solo la variante necesaria para evitar consumo de disco y ancho de banda innecesario.

## Enlaces

- [Hugging Face: LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete](https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete)
- [Modelo base: Jackrong/Qwen3.5-4B-Neo](https://huggingface.co/Jackrong/Qwen3.5-4B-Neo)
- [Checkpoint parent: LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete](https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
