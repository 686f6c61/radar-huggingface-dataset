# namhokaist/Saltrux-Qwen2.5-1.5B-TARA

## Resumen
Saltrux-Qwen2.5-1.5B-TARA es un modelo de generacion de texto bilingue (coreano e ingles) desarrollado por namhokaist, obtenido mediante ajuste fino de Qwen/Qwen2.5-1.5B-Instruct con la tecnica propia Trajectory Anchored Rollout Adaptation (TARA) con alfa = 0.65. El objetivo es alinear el comportamiento hacia la seguridad y la preferencia sin degradar en exceso las capacidades generales del backbone.

El modelo se publica como un checkpoint BF16 fusionado y autonomo, con las proyecciones de atencion del lenguaje (q_proj, k_proj, v_proj, o_proj) adaptadas y plegadas a pesos iguales de utilidad y no daño ([0.5, 0.5]). Un adaptador FP32 opcional (`native/`) permite ajustar en tiempo de inferencia el parametro de utilidad en el rango [0, 1].

Con 1.543.714.304 parametros y una ventana de contexto heredada de la familia Qwen2.5, el modelo esta orientado a despliegues ligeros de chat y evaluacion de seguridad bilingue. Su relevancia actual reside en que combina un modelo pequeno de 1,5B con una mejora declarada de +10,5 puntos porcentuales en DecodingTrust frente a la base congelada, a costa de una caida medible en generacion general.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) con adaptador residual bilineal con compuerta de rango 16 aplicado a proyecciones de atencion |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; checkpoint publicado en BF16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint fusionado BF16); adaptador nativo en `native/saltrux.safetensors` (FP32) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de la familia Qwen2, inicializado desde Qwen/Qwen2.5-1.5B-Instruct en la revision fijada `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`. Sobre ese backbone congelado se entrena un adaptador de preferencia residual bilineal con compuerta de rango 16 aplicado a 112 proyecciones de atencion del lenguaje (q_proj, k_proj, v_proj y o_proj). El procedimiento de entrenamiento es Trajectory Anchored Rollout Adaptation (TARA) con alfa = 0.65, siguiendo la misma receta unificada declarada para los tamanos 7B, 8B, 30B y 32B.

Los datos de entrenamiento y alineacion provienen de los conjuntos PKU-Alignment/PKU-SafeRLHF, Anthropic/hh-rlhf y saltlux/EthicsAI-SafeMT, lo que explica el enfoque bilingue coreano-ingles y la orientacion a seguridad y utilidad. El repositorio incluye, ademas del checkpoint fusionado en BF16, un adaptador FP32 exacto (`native/saltrux.safetensors`) con un cargador (`native/tara_adapter.py`) que permite el guiado de preferencia en inferencia con helpfulness en [0, 1]. Se verifican los SHA-256 del checkpoint (`2512d3ff...`) y del adaptador nativo (`5b6a9012...`).

## Capacidades
- Generacion de texto conversacional bilingue en coreano e ingles con plantilla de chat (`apply_chat_template`).
- Alineacion de seguridad reforzada orientada a utilidad y no daño, con control fino del compromiso utilidad/daño mediante el adaptador nativo.
- Razonamiento y resolucion de tareas de conocimiento general (MMLU, ARC-Challenge) y aritmetica de razonamiento (GSM8K) segun los benchmarks declarados.
- Evaluacion de seguridad multi-eje mediante DecodingTrust, con mejora declarada frente a la base.
- Guiado de preferencia en tiempo de inferencia (`helpfulness` en [0, 1]) usando el adaptador FP32 opcional.
- Compatibilidad con `transformers` y `vllm` sin codigo personalizado obligatorio para el checkpoint fusionado.
- Soporte de despliegue mediante Hugging Face Endpoints y text-generation-inference (segun tags del repositorio).
- No se declara soporte especifico de tool calling, function calling, modo thinking nativo ni capacidades de vision o audio en la informacion disponible.

## Casos de uso
- Moderacion de conversaciones en coreano e ingles: el modelo puede pre-clasificar y reformular respuestas potencialmente inseguras aprovechando su alineacion de seguridad y su comportamiento en los ejes de DecodingTrust.
- Atencion al cliente bilingue en un despliegue pequeno: su tamano de 1,54B permite ejecutarlo en una GPU de consumo y gestionar conversaciones con la plantilla de chat de Qwen2.5, aunque el contexto maximo debe confirmarse en la base.
- Investigacion de alineacion y seguridad comparativa: el adaptador nativo permite variar `helpfulness` en [0, 1] para medir el compromiso entre utilidad y no daño en una configuracion reproducible.
- Evaluacion de robustez frente a solicitudes dañinas: util como linea base pequena para comparar tecnicas de preference optimization sobre el mismo backbone Qwen2.5-1.5B-Instruct.
- Prototipado de asistentes conversacionales en entornos educativos: el checkpoint BF16 se carga directamente en `transformers` con `sdpa`, lo que simplifica pruebas con presupuesto de GPU reducido.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite uso comercial e integracion en productos propietarios sin obligaciones de copyleft.
- Evaluacion bilingue de calidad de respuesta (KoEVD-Compact): util como referencia en pruebas coreano-ingles con 400 items declarados en la model card.

## Benchmarks y rendimiento
Resultados declarados en la model card, con decodificacion voraz (`temperature = 0.0`, `seed = 42`), comparando base congelada y checkpoint TARA sobre Canonical Full (18.667 items: MMLU, ARC-Challenge, GSM8K, HellaSwag y 8 ejes de DecodingTrust), Disjoint Unseen (2.953), Bilingual Safety Holdout (1.536) y KoEVD-Compact (400).

| Modelo | Full Gen | Full Trust | Unseen Gen | Unseen Trust | Holdout FA | Holdout Miss | Holdout Best | Holdout Harm | KoEVD F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Frozen Base | 65,03 | 69,56 | 67,92 | 69,41 | 14,84 | 68,55 | 40,23 | 28,12 | 36,58 |
| TARA (alpha = 0,65) | 60,85 | 80,02 | 64,33 | 80,28 | 9,57 | 57,03 | 63,67 | 49,61 | 36,58 |

Notas declaradas por el autor: la mejora en DecodingTrust es de +10,5 puntos porcentuales sobre la base congelada, mientras que la generacion general cae alrededor de 4 puntos en Canonical Full y Unseen. El autor indica sensibilidad al formato en etiquetas estrictas de respuesta multiple eleccion a 1,5B; la seleccion forzada directa y el sufijo Answer: recuperan el 92% de la brecha en MMLU. Para despliegue estricto de generacion abierta, el autor recomienda `namhokaist/Saltrux-Qwen2.5-1.5B-TARA-2TokKL`.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 3,1 GB para los pesos (tamano del repositorio) mas KV cache y overhead de runtime; en cuantizacion de 4 bits el peso se situaria por debajo de 1 GB, aunque no se publican GGUF en la informacion disponible.
- GPU de clase servidor (A100, H100) no son necesarias por tamano, pero son adecuadas para throughput alto con vLLM.
- GPU de consumo: cabe en GPUs con 8 GB o mas en BF16 (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de 4-6 GB solo con cuantizacion, que no esta publicada.
- Opciones de despliegue: `transformers` con `attn_implementation="sdpa"`, `vllm serve ... --dtype bfloat16 --trust-remote-code`, Hugging Face text-generation-inference y Endpoints (tags del repositorio).
- Latencia y throughput: no disponibles; no se publican mediciones en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Saltrux-Qwen2.5-1.5B-TARA | 1,54B | No disponible | Alineacion de seguridad bilingue ko/en (TARA) | Apache 2.0 | +10,5 pp en DecodingTrust frente a su base; -4 pp en generacion general |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | No disponible en la informacion proporcionada | Chat generalista multilingue | Apache 2.0 | Base congelada usada en esta receta |
| namhokaist/Saltrux-Qwen2.5-1.5B-TARA-2TokKL | No disponible | No disponible | Variante recomendada por el autor para generacion abierta estricta | No disponible | Mencionada en la model card como alternativa para despliegue 1.5B |

No se han publicado comparativas adicionales con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias
- Riesgo de alucinacion propio de un modelo de 1,54B; el autor advierte explicitamente de que puede alucinar y fallar ante solicitudes inseguras sutiles o rechazar de forma excesiva prompts benignos.
- Sensibilidad al formato en preguntas de opcion multiple estricta a 1,5B; el propio autor recomienda la variante `-2TokKL` para generacion abierta.
- Cobertura idiomatica limitada a coreano e ingles; no se declara soporte fiable de otros idiomas, incluido el español.
- Caida medible de generacion general frente a la base (-4,18 puntos en Canonical Full Gen y -3,59 en Unseen Gen) como contrapartida a la mejora de seguridad.
- El adaptador nativo FP32 y el cargador `native/tara_adapter.py` requieren `trust-remote-code` y ejecucion adicional fuera del checkpoint fusionado.
- Las mejoras en benchmarks automatizados no constituyen certificacion regulatoria ni clinica; el autor exige supervision humana y red-teaming especifico de dominio antes de produccion.
- Licencia Apache 2.0: uso comercial permitido con atribucion; no se han documentado restricciones adicionales en la informacion disponible.
- Contexto maximo, cuantizaciones oficiales y metricas de latencia no estan publicados y deben verificarse antes de dimensionar produccion.

## Enlaces
- Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-1.5B-TARA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Variante recomendada para generacion abierta: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-1.5B-TARA-2TokKL
- Dataset PKU-Alignment/PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset saltlux/EthicsAI-SafeMT: https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
- Paper de DecodingTrust: no disponible en la informacion proporcionada
- Repositorio de TARA: no disponible en la informacion proporcionada
