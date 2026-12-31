# MATLOWAI/platoear-moss-to-qwen4-35b

## Resumen
PlatoEar v5 (Prefix-Conditioned) es un puente neuronal directo de audio publicado por MATLOWAI que conecta un codificador de audio continuo congelado (MOSS-Audio-8B-Instruct, rama de 0,6B a 12,5 Hz) con el modelo de lenguaje congelado Qwen4-35B-A3B, que carece de codificador de audio nativo. El problema que resuelve es dar percepcion directa de habla y prosodia vocal al LLM sin pasar por una etapa de transcripcion speech-to-text, que eliminaria tono, ritmo y afecto ademas de anadir latencia de pipeline.

La solucion tecnica es un adaptador de 39,97M de parametros (76,25 MB en BF16, sin parametros adicionales respecto a v5 base) con licencia Apache-2.0 que inyecta embeddings continuos de audio en Qwen4-35B-A3B a traves de `audio_embeds_spans` sobre `VisionFeatureState.arena` (placeholder 248044), con 0 actualizaciones de pesos en Qwen4 y 0 MiB extra de VRAM. Es relevante porque demuestra una via de coste minimo para anadir percepcion auditiva a LLM congelados, con compresion adaptativa de tasa de frames entre 3,34 y 10,76 Hz y condicionamiento de prefijo multi-organo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente/adapter neuronal directo de audio sobre Qwen4-35B-A3B (sin MoE propia; hereda la MoE del modelo base) + codificador continuo MOSS-Audio-8B-Instruct (0,6B, 12,5 Hz) |
| Parametros totales | 39,97M (bridge) + 0,6B codificador + 35B modelo base |
| Parametros activos | no disponible (Qwen4-35B-A3B es MoE, pero no se detalla el numero de activos) |
| Longitud de contexto | no disponible (se mencionan bloques comprimidos `.kvb` de 4k/8k) |
| Tipos de cuantizacion | BF16 (safetensors) para el bridge; esquemas de cuantizacion del base E8P-18b `.kvb` mencionados en la card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo 0,2 GB; bridge 76,25 MB BF16) |

## Arquitectura y entrenamiento
PlatoEar v5 es un adaptador ("chimera bridge") que toma el codificador continuo de MOSS-Audio-8B-Instruct (12,5 Hz), extrae bloques crudos en profundidades [8, 16, 24, 31] con RMSNorm por profundidad (4 x 1280-d) y los combina con DSP alineado de 8x10 ms relativo al hablante (F0, pendiente, sonoridad, energia). Esa senal pasa por un compresor adaptativo de tasa bimodal (3,34-10,76 Hz, con delta de pesos bloqueado a 0,00000000 durante el prefix-conditioning) y por un flujo multi-horizonte de turno y prosodia que emite 8 tokens de prefijo (4 `prosody_tokens` y 4 `jelar_tokens`), mas `content` comprimido.

La inyeccion se realiza a traves de `hyperflare-inference` (commit bac220a1) mediante `audio_embeds_spans`, reutilizando `VisionFeatureState.arena` con placeholder_token_id 248044, de modo que el modelo de texto puro permanece bit-exacto (KL Base-KV de 0,00000000). No se especifican en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades
- Percepcion directa de habla y prosodia vocal sin etapa de speech-to-text.
- Extraccion de rasgos prosodicos: tono (pitch), ritmo (pace), pendiente, sonoridad y energia relativa al hablante.
- Reconocimiento de contenido de habla (evaluado por WER/CER) en hablantes no vistos.
- Preguntas y respuestas habladas (spoken QA, evaluado por exact match).
- Clasificacion perceptual binaria: deteccion de tono y ritmo en habla infantil (AUROC 1,0000 y 0,9647 en el runtime compilado segun la card).
- Convivencia con capacidad de vision y con bricks comprimidos `.kvb` de 4k/8k.
- Preserva intactas las capacidades de texto, codigo y razonamiento del modelo base (KL 0,00000000).
- Condicionamiento de prefijo multi-organo.

## Casos de uso
- Analisis de llamadas de atencion al cliente: extraer prosodia (pitch, pace, afecto) en tiempo real para detectar frustracion o urgencia sin transcribir primero, apoyandose en la ventana comprimida 4k/8k.
- Vigilancia de habla infantil en aplicaciones educativas o sanitarias: la AUROC 1,0000 en pitch permite señalar cambios de tono y ritmo en ninos sin paso de transcripcion.
- Asistentes de voz con matiz afectivo: alimentar al LLM con vectores continuos para que responda de forma empatica ajustando el tono segun la prosodia percibida.
- Sistemas de QA hablado (spoken QA): responder preguntas sobre contenido dicho, con 93,75% de exact match en evaluacion interna.
- Post-procesado de dictado y grabaciones: usar la percepcion de ritmo y energia para segmentar turnos de habla y anotar prosodia en pipelines de analisis.
- Evaluacion de accesibilidad o cribado de trastornos del habla: registrar variaciones de F0, pendiente y voicing para indicadores clinicos o de calidad vocal.
- Integraciones de investigacion en LLM multimodal: como prototipo para anadir percepcion auditiva a modelos sin codificador de audio sabiendo que el texto y el codigo quedan inalterados.

## Benchmarks y rendimiento

Evaluacion en split 100% speaker-disjoint (`eval_unseen_spk`, n=32, 10 hablantes no vistos, 0 solapamiento) sobre `flare-h7` compilado (MTP-0, C8, max_tokens 262144, cutoff 0):

| Sistema / runtime | Tamano bridge | WER corpus | CER | Word F1 | Spoken QA EM | Pitch AUROC | Pace AUROC | KL texto code2k | Refusals |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PlatoEar v5 compilado flare-h7 MTP-0 (C8) | 76,25 MB | 8,46% | 6,15% | 0,9104 | 93,75% | 0,9941 | 0,9647 | 0,00000000 | 0 |
| PlatoEar v5 PyTorch (3,34-10,76 Hz adaptativo) | 76,25 MB | 10,66% | no disponible | no disponible | 90,62% | 1,0000 | 0,9745 | 0,00000000 | 0 |
| PlatoEar v4 compilado (archivado) | 51,89 MB | 13,48% | 7,81% | 0,8622 | 87,50% | 0,8980 | 0,9451 | 0,00000000 | 0 |
| PlatoEar v3 compilado (archivado) | 52,41 MB | 17,55% | 11,00% | 0,8435 | 87,50% | 0,9140 | 0,9120 | 0,00000000 | 0 |
| MOSS-Audio-8B-Instruct standalone (9B ref) | full 8B+0,6B | 2,82% | 0,61% | 0,9667 | 53,12% | 0,9060 | 0,7020 | nativo 8B | 0 |

Datos adicionales de la card: throughput compilado C8 de 760,19 tok/s en `flare-h7`, y deltas v5 vs v4 de -5,02 puntos en WER, +6,25 puntos en spoken QA EM y Pitch AUROC en 0,9941. No se dispone de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware
- El bridge ocupa 76,25 MB BF16; la VRAM extra declarada sobre el modelo base es de 0 MiB (reutiliza el arena de vision).
- Depende del modelo base Qwen4-35B-A3B completo: no hay estimacion oficial de VRAM en la informacion disponible, pero 35B en BF16 exige multiples GPU de datacenter (A100/H100) o cuantizacion agresiva en configuraciones mayores de consumo.
- No se especifican GPU concretas recomendadas en la card; el runtime de referencia es `hyperflare-inference` compilado (flare-h7, MTP-0, C8).
- No cabe en consumer GPU en BF16 por el tamano del base 35B; el bridge por si solo es trivial (76 MB) pero inutil sin el base.
- Opciones de despliegue mencionadas: `matlowai/hyperflare-inference` (commit bac220a1) y PyTorch (sin cuantizacion, 3,34-10,76 Hz adaptativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 760,19 tok/s en C8 compilado `flare-h7`. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (WER / QA EM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoEar v5 (compilado) | 76,25 MB bridge + 35B base | no disponible | 8,46% / 93,75% | Apache-2.0 | Hugging Face (repo) |
| PlatoEar v4 (archivado) | 51,89 MB bridge | no disponible | 13,48% / 87,50% | Apache-2.0 (heredada) | carpeta `deprecated/` |
| MOSS-Audio-8B-Instruct standalone | 8B+0,6B | no disponible | 2,82% / 53,12% | Apache-2.0 (segun repo) | Hugging Face |

La comparativa no incluye otros modelos de audio-LLM porque la informacion proporcionada no los aporta; la cabecera de la card solo compara versiones del propio proyecto y el modelo MOSS standalone. PlatoEar v5 mejora en QA hablado y prosodia respecto a MOSS standalone (93,75% vs 53,12% EM; AUROC pitch 0,9941 vs 0,9060) pero empeora en WER (8,46% vs 2,82%).

## Limitaciones y advertencias
- El WER de v5 (8,46%) sigue siendo notablemente peor que MOSS standalone (2,82%); el sistema prioriza prosodia y QA hablado sobre transcripcion literal.
- El repo tiene 0 likes y 61 descargas a fecha de la informacion; es un modelo muy reciente y de autor unico, con escasa validacion externa.
- Los resultados provienen de un split interno de 32 muestras y 10 hablantes; el tamano muestral es pequeno y no se reportan intervalos de confianza.
- Depende fuertemente de un runtime especifico (hyperflare-inference commit bac220a1) y de tags propietarios (kvdeck, chimera, direct-neural-audio, hyperflare); no hay soporte documentado en vLLM/llama.cpp.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- No hay datos de entrenamiento, dataset ni proceso de alineacion; riesgo de alucinacion no cuantificado.
- Uso comercial permitido por Apache-2.0, pero la card advierte dependencia de bricks `.kvb` comprimidos 4k/8k y de vision; el comportamiento fuera de esa configuracion no esta documentado.
- La informacion disponible no permite validar throughput fuera del runtime compilado ni en otras GPU.

## Enlaces
- Hugging Face: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Modelo base audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Modelo base LLM: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime inference: https://github.com/matlowai/hyperflare-inference
- Proyecto KVDeck: https://github.com/matlowai/KVDeck
- Carpeta archivada (referencia en card): ./deprecated/README.md (dentro del repo)
