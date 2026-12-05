# MubitLabs/Mubit-Qwen4-35B-A3B-MTP-Verifier

## Resumen

Mubit-Qwen4-35B-A3B-MTP-Verifier es un checkpoint derivado de Qwen/Qwen4-35B-A3B publicado por MubitLabs. No es un modelo generativo nuevo: reutiliza la capa de predicción multi-token (MTP) de 2B parámetros que ya viene embebida en el modelo base y la reconvierte en un verificador en línea capaz de detectar alucinaciones, errores en matematicas y codigo, y violaciones de politicas durante la propia generacion. La innovacion clave es que la generacion base permanece intacta bit a bit: solo se adapta un tensor (`mtp.layers.0.mlp.shared_expert.down_proj.weight`) y se anaden cabezas verificadoras compactas en safetensors.

El modelo base es un transformer MoE de Qwen con 35B parametros nominales (el repo reporta 56.823.261.843 parametros reales en safetensors, incluyendo la capa MTP) y capacidades image-text-to-text. El checkpoint se distribuye en BF16 con 33 shards que suman 113,9 GB. La licencia es Apache 2.0 y se carga con `transformers >= 5.27` y `trust_remote_code=False`.

Su relevancia practica esta en que ofrece un mecanismo de parada temprana y control de calidad sobre las respuestas del modelo base con una sobrecarga de decodificacion declarada del 4,55% (+3,83 ms/token en una H200), sin necesidad de un segundo modelo juez. Esto lo hace atractivo para pipelines de produccion donde el coste de un verificador externo es prohibitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con capa MTP embebida reconvertida en verificador |
| Parametros totales | 56.823.261.843 (safetensors, incluye capa MTP de 2B) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, pero no se detalla el reparto exacto en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards BF16 + `mubit_mtp_verifier_heads.safetensors` con 32 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con una capa de prediccion multi-token (`mtp.layers.0`) de 2B parametros. MubitLabs no reentrena el modelo base: congela todos los pesos de `model.language_model.*` y `lm_head.weight` y adapta unicamente el tensor `mtp.layers.0.mlp.shared_expert.down_proj.weight`, que queda integrado en el shard `model-00033-of-00033.safetensors`. Sobre esa capa adaptada se anaden cabezas verificadoras preajustadas (multi-dominio y por dominio) empaquetadas aparte en `mubit_mtp_verifier_heads.safetensors`.

El entrenamiento de las cabezas verificadoras se realizo sobre trayectorias de generacion etiquetadas como correctas o incorrectas en tres dominios: alucinacion de libro cerrado (TruthfulQA), errores de matematicas y codigo (GSM8K + HumanEval) y violaciones de politicas con esquemas de herramientas no vistos. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO. La innovacion tecnica central es la verificacion en linea sobre estados ocultos de la capa MTP, con paridad greedy del 100% y divergencia KL de 0,000000 respecto a la generacion base.

## Capacidades

- Generacion de texto conversacional y text-generation estandar, heredada del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text (el tag del repo lo indica; el modelo base admite entrada de imagen).
- Deteccion en linea de alucinaciones de libro cerrado durante la generacion.
- Deteccion de errores en trayectorias de matematicas y codigo (GSM8K, HumanEval).
- Deteccion de violaciones de politicas y de esquemas de herramientas no vistos en entrenamiento.
- Parada temprana unificada con una sola cabeza para los tres tipos de fallo, con umbral calibrado.
- Verificacion basada solo en estados ocultos (hidden-only) o con logits completos de `lm_head`.
- Soporte de deteccion por prefijo (25%, 50%, 75%, 100% de la generacion).
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking en la informacion proporcionada.

## Casos de uso

- Control de calidad en atencion al cliente automatizada: el verificador puede marcar respuestas con riesgo de alucinacion antes de enviarlas al usuario, usando la cabeza de hallucination y el umbral de parada temprana, sin modificar el texto generado.
- Generacion de codigo en produccion: integrado en un pipeline de CI/CD, el verificador de math/code detecta trayectorias de generacion erroneas (0,9081 AUROC en GSM8K + HumanEval) y permite descartar o regenerar antes de abrir un pull request.
- Moderacion y cumplimiento de politicas: con 1,0000 AUROC en seis dominios de politica no vistos, se puede usar como filtro previo en asistentes con esquemas de herramientas personalizados, reduciendo respuestas que violan restricciones internas.
- Parada temprana para ahorro de coste: la cabeza unificada ahorra un 23,6% de tokens en rollouts incorrectos con solo un 3,6% de falsos positivos, util en APIs de generacion con facturacion por token.
- Investigacion en deteccion de alucinaciones: sirve como baseline reproducible que reutiliza la capa MTP en lugar de un modelo juez externo, con metricas AUROC, AUPRC y TPR@5%FPR publicadas.
- Despliegue en asistentes con contexto sensible: la deteccion por prefijo (AUROC 1,0000 al 50% en policy violation) permite abortar generaciones problematicas a mitad de secuencia.
- Evaluacion de fiabilidad de modelos base: el checkpoint permite comparar la incertidumbre base frente a la senal MTP adaptada en dominios concretos sin reentrenar el modelo generativo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 720 rollouts de test estrictamente disjuntos:

| Dominio (N) | Metodo | AUROC | AUPRC | TPR@5%FPR |
|---|---|---:|---:|---:|
| Hallucination (TruthfulQA, 240) | Base uncertainty (0 MTP) | 0,5660 | 0,5636 | 0,1083 |
| Hallucination (TruthfulQA, 240) | MTP sin editar zero-shot | 0,5449 | 0,5354 | 0,0750 |
| Hallucination (TruthfulQA, 240) | Mubit MTP + cabeza verificadora | 0,7735 | 0,7689 | 0,2667 |
| Math/Code (GSM8K + HumanEval, 280) | Base uncertainty (0 MTP) | 0,8532 | 0,8273 | 0,3286 |
| Math/Code (GSM8K + HumanEval, 280) | Mubit MTP (hidden-only / full) | 0,9068 / 0,9081 | 0,9101 / 0,9012 | 0,6143 / 0,5000 |
| Policy violation (6 dominios, 200) | Base uncertainty (0 MTP) | 0,6483 | 0,6602 | 0,2200 |
| Policy violation (6 dominios, 200) | Mubit MTP (hidden-only y full) | 1,0000 | 1,0000 | 1,0000 |
| Unified multi-domain (1 cabeza, 720) | Base uncertainty (0 MTP) | 0,6931 | 0,6983 | 0,1833 |
| Unified multi-domain (1 cabeza, 720) | Mubit MTP (hidden-only) | 0,8213 | 0,8283 | 0,4056 |

Deteccion temprana por prefijo (AUROC):

| Dominio | 25% | 50% | 75% | 100% |
|---|---:|---:|---:|---:|
| hallucination | 0,5748 | 0,6160 | 0,6851 | 0,6688 |
| math_code | 0,6539 | 0,8005 | 0,8685 | 0,9081 |
| policy_violation | 0,7478 | 1,0000 | 1,0000 | 1,0000 |

En 22 rollouts no corrompidos del modelo base (16 incorrectos, 6 correctos), el verificador de math/code obtuvo 0,6562 AUROC al 50% y al 100% de prefijo, con 0,8710 AUPRC y 0,4375 TPR@5%FPR.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo en BF16 ocupa aproximadamente 113,9 GB, por lo que requiere al menos 120-140 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: 1x NVIDIA H200 (el autor reporta 87,88 ms/token con batch size 1 y verificacion hidden-only), o configuraciones multi-GPU como 2x A100 80GB o 2x H100 80GB.
- No cabe en GPU de consumo (RTX 4090 24GB, RTX 5090 32GB) en BF16; se necesitaria cuantizacion, que no esta documentada en la informacion proporcionada.
- Opciones de despliegue: carga nativa con `transformers >= 5.27` y `trust_remote_code=False`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia declarada: 84,05 ms/token (base) frente a 87,88 ms/token con verificacion MTP hidden-only, es decir, +4,55% (+3,83 ms/token) en 1x H200 con batch size 1.
- Throughput: no disponible mas alla de la latencia por token reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de verificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-MTP-Verifier | 56,8B (incl. MTP) | no disponible | Verificador en linea sobre capa MTP | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Sin verificador; incertidumbre base | Apache 2.0 | Hugging Face |
| Modelos juez externos de la misma categoria | no disponible | no disponible | Segundo modelo juez | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (verificadores de alucinacion o modelos juez) no esta disponible en la informacion proporcionada. La referencia mas directa es el propio modelo base, frente al cual el checkpoint mejora AUROC en todos los dominios evaluados sin alterar la generacion.

## Limitaciones y advertencias

- Los umbrales de parada temprana por dominio calibrados solo con splits de entrenamiento pueden sufrir desplazamiento de la puntuacion media en dominios de politica completamente no vistos; se recomienda usar la cabeza unificada calibrada o recalibrar el umbral escalar con un lote pequeno de validacion sin etiquetar.
- El modelo hereda las consideraciones y sesgos del modelo base Qwen/Qwen4-35B-A3B, incluidos los riesgos de alucinacion inherentes a la generacion.
- La deteccion de alucinacion es la mas debil de las tres: 0,7735 AUROC en TruthfulQA, lejos de los 1,0000 en policy violation.
- No se documentan idiomas soportados, por lo que el comportamiento multilingue del verificador es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base.
- El checkpoint no incluye cuantizaciones oficiales; desplegarlo en hardware limitado requiere conversion propia.
- La verificacion se ha validado con batch size 1 en H200; el comportamiento con batching mayor o en otras GPUs no esta documentado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-MTP-Verifier
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
