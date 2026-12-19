# MATLOWAI/chimera-duplex-jepa-80ms-reflex

## Resumen

Chimera Duplex-JEPA v4b es un modulo de reflexion acustica y semantica de bajisimo coste (437,68 KB, unos 315k parametros) desarrollado por MATLOWAI, disenado para predecir la toma de turno y las interrupciones (barge-in) en conversaciones de voz full-duplex. Se situa aguas arriba de cualquier LLM de texto: consume representaciones neuronales de audio en bruto (sin transcripcion ASR intermedia) y clasifica cada trama de 80 ms en cinco estados de turno (`<IDLE>`, `<WAIT>`, `<YIELD_SPEAK>`, `<BACKCHANNEL>`, `<BARGE_IN>`).

El modelo parte de `OpenMOSS-Team/MOSS-Audio-8B-Instruct` como base y combina dos ramas: una acustica (bloques continuos de MOSS-0.6B en las capas B8, B16, B24 y B31, mas 4 dimensiones de DSP relativo al hablante en ventanas de 10 ms) y otra semantica (capas L2, L7, L15 y L35 de MOSS-Audio-8B). Ambas se fusionan mediante compuertas acustico-semanticas aprendidas por clase, lo que permite resolver el compromiso clasico entre deteccion por volumen (VAD) y comprension semantica del turno.

Su relevancia radica en la latencia y el tamano: 0,77 ms p50 por trama en una RTX 5090, con una ventaja declarada de 1.415 ms de antelacion en la deteccion de `<BARGE_IN>` frente a un VAD de 500 ms y 0/16 falsos disparos de `<IDLE>`. Es un componente de infraestructura para agentes de voz, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal hibrido duplex-JEPA sobre representaciones de MOSS-0.6B (acustico) y MOSS-Audio-8B-Instruct (semantico), con compuertas aprendidas por clase |
| Parametros totales | 315k (437,68 KB, 55 tensores); metadatos del Hub: 331.841 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera por trama de 80 ms; no hay ventana de contexto textual) |
| Tipos de cuantizacion | F32, BF16, I8 (segun la model card) |
| Idiomas soportados | No disponible (modelo acustico independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`duplex_jepa_v4b_hybrid_5way.safetensors`; legado `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un cabezal de clasificacion de 5 clases que fusiona dos flujos de caracteristicas extraidas de modelos MOSS congelados. La rama acustica toma los bloques continuos `[B8, B16, B24, B31]` de MOSS-0.6B normalizados con RMSNorm y los concatena con 4 dimensiones de DSP relativo al hablante calculadas en ventanas de 8x10 ms. La rama semantica toma las capas `[L2, L7, L15, L35]` de MOSS-Audio-8B-Instruct, tambien con RMSNorm. Sobre ambas se aplica una compuerta acustico-semantica aprendida por clase: `IDLE` (0,89, liderada por acustica), `BACKCHANNEL` (0,70), `BARGE_IN` (0,55), `WAIT` (0,25) y `YIELD_SPEAK` (0,24, liderada por semantica). No modifica los pesos de ningun LLM.

La model card reporta evaluacion con 3 semillas y generalizacion cruzada entre dominios, con AUROC Wait/Yield zero-shot de 0,8932 (media de 3 semillas) y 89,6% (43/48) de precision en 5 clases sobre hablantes humanos no vistos (Suite A), con p de permutacion 0,00010. No se detalla el volumen ni la composicion del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica a un clasificador de este tipo). Se incluye tambien una version legada `v2` (`model.safetensors`, 1,27 MiB, GRU Reverse-REAP con alpha=0, 0,15 ms p50, proyeccion PCA-64) por compatibilidad hacia atras.

## Capacidades

- Clasificacion de estado de turno en 5 clases por trama de 80 ms: `<IDLE>`, `<WAIT>`, `<YIELD_SPEAK>`, `<BACKCHANNEL>`, `<BARGE_IN>`.
- Prediccion temprana de interrupciones (barge-in) con 1.415 ms de antelacion declarada frente a un VAD de 500 ms.
- Deteccion de pausas a mitad de frase y de continuidad del turno (`WAIT`/`YIELD_SPEAK`) con sesgo semantico.
- Reconocimiento de backchannels ("mm-hm", asentimientos) para evitar cortes prematuros.
- Procesamiento de audio neuronal directo sin transcripcion ASR intermedia.
- Funcionamiento aguas arriba de cualquier LLM, sin modificar sus pesos.
- Integracion con cancelacion de eco acustica (PBFDAF causal, <1 ms en CPU) y diarizacion opcional (`nvidia/Nemotron-3-Diarization`).
- No dispone de generacion de texto, tool calling, vision ni capacidades de agente propiamente dichas.

## Casos de uso

- Agentes de voz full-duplex en atencion al cliente: el modulo decide en 0,77 ms si el usuario ha terminado, ha hecho una pausa o ha interrumpido, permitiendo que el LLM de texto responda sin silencios incomodos ni cortes prematuros.
- Deteccion de barge-in en asistentes de voz: al predecir la interrupcion 1.415 ms antes, el sistema puede detener la sintesis TTS en curso antes de que el usuario termine de hablar, reduciendo la sensacion de solapamiento.
- Sistemas de transcripcion y toma de notas en reuniones: la clasificacion `BACKCHANNEL` frente a `YIELD_SPEAK` permite segmentar turnos reales y no confundir asentimientos con intervenciones.
- Telefonia y call centers con cancelacion de eco: combinado con PBFDAF causal y diarizacion, gestiona solapamiento de hablantes y eco del altavoz en tiempo real.
- Interfaces de voz para agentes multi-paso: al separar `WAIT` de `YIELD_SPEAK`, el orquestador puede mantener el turno abierto mientras el usuario reflexiona y cerrarlo solo cuando corresponde.
- Evaluacion y filtrado de datos de dialogo: el cabezal puede etiquetar automaticamente turnos en corpus de audio conversacional para entrenar o auditar sistemas de dialogo.
- Prototipado en CPU: al ser un cabezal de 437 KB con inferencia en sub-milisegundo, se puede ejecutar en el borde (edge) junto a un VAD clasico como capa de refinamiento.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia comparada |
|---|---|---|
| AUROC Wait/Yield zero-shot (3 semillas) | 0,8932 | Acustico solo: 0,5860 (+30,7 pp); semantico solo: 0,8021 (+9,1 pp) |
| Precision 5 clases Suite A (hablantes no vistos) | 89,6% (43/48); 88,9% media 3 semillas | p de permutacion = 0,00010 |
| Antelacion de `<BARGE_IN>` | 1.415 ms (7/8 hablantes no vistos) | VAD de 500 ms (6,4x antes) |
| Falsos disparos de `<IDLE>` | 0/16 (0,0%) | No disponible |
| Latencia por trama | 0,77 ms p50 / 0,7912 ms p95 (2.000 iteraciones, RTX 5090 SM120) | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en F32; el consumo real depende de los modelos MOSS congelados que alimentan las ramas (MOSS-0.6B y MOSS-Audio-8B-Instruct), no del cabezal.
- GPU recomendadas: cualquier GPU moderna; la model card reporta mediciones en RTX 5090 (SM120). El cabezal en si cabe en CPU.
- Cabe en GPU consumer: si, con margen amplio; la latencia de 0,77 ms se midio en una RTX 5090.
- Opciones de despliegue: carga directa con `safetensors` (PyTorch o NumPy); la version legada `v2` es pura NumPy. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,77 ms p50 y 0,7912 ms p95 por trama de 80 ms en RTX 5090; la version legada `v2` reporta 0,15 ms p50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimera Duplex-JEPA v4b | 315k (437,68 KB) | Por trama de 80 ms | AUROC W/Y 0,8932; 89,6% 5 clases; 1.415 ms antelacion barge-in | Apache-2.0 | Hugging Face (MATLOWAI) |
| Chimera Duplex-JEPA v2 (legado) | 1,27 MiB (GRU Reverse-REAP) | Por trama | 0,15 ms p50; sin metricas de AUROC publicadas | Apache-2.0 | Incluido en el mismo repo |
| VAD clasico (referencia de la model card) | No disponible | Por trama | 500 ms de espera; sin metricas de AUROC | No disponible | Estandar de la industria |
| `nvidia/Nemotron-3-Diarization` | No disponible | No disponible | 5,5 ms; tarea de diarizacion, no de turn-taking | OpenMDW-1.1 | Hugging Face |

No se dispone de datos de otros cabezales de turn-taking comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de estado de turno, no un modelo generativo: no produce texto, codigo ni respuestas.
- Depende de las representaciones de MOSS-0.6B y MOSS-Audio-8B-Instruct; su rendimiento esta condicionado a la calidad de esos modelos base.
- Las metricas reportadas (AUROC, precision 5 clases, antelacion de barge-in) provienen de la propia model card y de conjuntos de evaluacion limitados (48 ejemplos en Suite A, 8 hablantes no vistos en barge-in); no hay validacion independiente publicada.
- No se detalla la composicion del dataset de entrenamiento ni la distribucion de idiomas o acentos, lo que limita la evaluacion de sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin adopcion publica verificable.
- Requiere integrarse con un pipeline de extraccion de caracteristicas MOSS y, para full-duplex real, con AEC y diarizacion; no es un componente autonomo.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias (MOSS, Nemotron) tienen sus propias licencias que deben verificarse por separado.
- El campo de idiomas no esta disponible; no hay garantia de comportamiento uniforme entre idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/chimera-duplex-jepa-80ms-reflex
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Repositorio hyperflare-inference: https://github.com/matlowai/hyperflare-inference
- PlatoEar (MOSS-0.6B a Qwen4-35B): https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- PlatoKey (Qwen4-35B a H3): https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3
- Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
