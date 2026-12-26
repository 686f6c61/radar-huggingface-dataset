# laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-DPO

## Resumen

ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-DPO es un modelo experimental de síntesis de voz cantada (singing voice synthesis) desarrollado por LAION, publicado bajo licencia Apache-2.0 el 26 de diciembre de 2026. Se trata de un ajuste fino mediante Flow-DPO con adaptadores DoRA (r=128, alpha=256, en FP32 real) sobre el checkpoint SFT `laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT`, que a su vez parte del modelo base ACE-Step 1.5 XL. Su tarea principal es convertir una guía MIDI más una letra y una descripción de estilo en una interpretación cantada, con capacidad de clonación de voz zero-shot a partir de referencias de 8 a 12 segundos.

El modelo opera sobre un códec semántico de 25 Hz y un transformer de difusión de 4,17B parámetros (`AceStepTransformer1DModel`), condicionado por un codificador de texto/MIDI (`AceStepConditionEncoder`) y por `AceStepTimbreEncoder` para capturar el timbre de referencia. La relevancia de esta release radica en que documenta de forma cuantitativa el efecto de una etapa de optimización on-policy (Flow-DPO) sobre un modelo ya afinado con SFT: sube la precisión de entonación relativa a ±50 cents del 43,4% al 45,2% y la inteligibilidad lírica (menor WER) respecto al SFT, manteniendo costes de calidad perceptual casi idénticos.

La model card declara cobertura de 35 estilos de canto y hasta 34 idiomas en el conjunto de preferencias, mientras que los idiomas etiquetados oficialmente en el repo son en, de, fr, es, nl y "multilingual". El repositorio ocupa 10,8 GB e incluye los pesos fundidos en BF16 (`dit_full_bf16.pt`, `cond_enc_bf16.pt`) además de los safetensors del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión 1D (flow matching) `AceStepTransformer1DModel` sobre códec semántico de 25 Hz, con `AceStepConditionEncoder` (texto/MIDI) y `AceStepTimbreEncoder` (timbre de referencia) |
| Parametros totales | 4,17B (pesos fundidos `dit_full_bf16.pt`) |
| Parametros activos | No aplica (no es MoE); los adaptadores DoRA r=128, alpha=256 se funden en el modelo final |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos BF16 en el repo) |
| Idiomas soportados | en, de, fr, es, nl y multilingüe; el entrenamiento DPO cubre 34 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo) y `dit_full_bf16.pt` / `cond_enc_bf16.pt` en BF16 |

## Arquitectura y entrenamiento

El modelo es la etapa 3 de un pipeline de ajuste. Partiendo del checkpoint SFT (`laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT`, entrenado con fine-tuning completo sobre 51k clips con `AceStepTimbreEncoder`), se aplica un refinamiento on-policy con Flow-DPO. La minería (etapa M3) generó 4.276 pares de preferencias limpios con G=8 muestras por condición, abarcando 35 estilos de canto y 34 idiomas, puntuados con una función compuesta: 35% precisión de pitch MIDI F0 (`pyin`), 25% estética condicional a clases con 497 géneros, 15% calidad AudioBox (PQ/CE/anti-hiss), 15% inteligibilidad lírica con Whisper y 10% genuinidad y género con EARS.

La optimización (etapa M4) emplea DoRA en FP32 real con r=128 y alpha=256, beta=1500, peso SFT de 0,25, máscara de pitch en zonas voiced y onsets, `cond_enc` en FP32 puro y un guard distribuido `isfinite` con 13 pasos saltados. La validación reporta una precisión de preferencias held-out que sube del 51,17% al 66,67%, `DoRA_moved` del 100% y una paridad de fusión `merge_parity_cos = 0,999900`. El dataset de entrenamiento es sintético: `laion/synthetic-singing-voice-25hz-midi-latents-51k` (252 horas, 16.208 latentes de voz de referencia). No se detalla en la información disponible si hubo RLHF adicional.

## Capacidades

- Generación de voz cantada condicionada por una guía MIDI, una letra y un estilo descrito en texto.
- Clonación de voz zero-shot usando referencias de 8 a 12 segundos mediante `AceStepTimbreEncoder`.
- Clonación cross-lingual: la model card muestra un barítono de referencia en inglés cantando una guía MIDI en alemán.
- Control de estilo: 35 estilos de canto declarados, con ejemplos explícitos de "Operatic Classical Aria" y "Broadway Musical".
- Síntesis multilingüe: etiquetas oficiales en, de, fr, es, nl, y 34 idiomas en el conjunto de entrenamiento DPO.
- Soporte de condicionamiento por clases y parámetros de guiado (en los ejemplos, `cs=1.00`).
- No se documenta en la model card soporte de tool calling, uso como agente, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de timbre y la guía MIDI.

## Casos de uso

- Maquetas de producción musical: a partir de una línea MIDI de voz y una letra, generar una pista de voz cantada en el idioma y el estilo del proyecto, evitando necesidad de sesión con cantante para demos de composición. La guía MIDI fija la melodía y el modelo aporta prosodia y dicción.
- Prototipado de personajes de voz para videojuegos o doblaje musical: usar referencias de 8–12 segundos de un actor/actriz de voz para generar tomas cantadas de distintos temas y estilos con la misma identidad vocal, sin reentrenar.
- Localización de canciones: tomar la guía MIDI de una canción y generar versiones en otros idiomas (en, de, fr, es, nl y los 34 idiomas del espacio de entrenamiento) manteniendo la melodía, útil para test de mercado o versión internacional.
- Investigación sobre optimización por preferencias en modelos generativos de audio: el checkpoint y el dataset permiten reproducir la comparación entre SFT y Flow-DPO y estudiar métricas de pitch, inteligibilidad y calidad perceptual.
- Generación de datasets sintéticos de habla/canto: el dataset de laion y el propio modelo pueden usarse para producir clips etiquetados con MIDI y letra, útiles para entrenar modelos ASR o de reconocimiento de canto.
- Edición rápida de voces en postproducción: sustituir una voz en una maqueta existente usando una referencia de timbre del vocalista original, ajustando la melodía con MIDI.
- Educación y práctica vocal: crear versiones cantadas de partituras MIDI con estilos configurables (aria clásica, musical, etc.) para referencia auditiva.

## Benchmarks y rendimiento

Resultados de la model card sobre benchmarks held-out:

### A. Benchmark de 16 pistas en 5 idiomas (EN/DE/FR/ES/NL)

| Sistema | RPA ±50c ↑ | RPA ±100c ↑ | Chroma ↑ | Med Err ↓ | Voiced Rec ↑ | Lyric WER ↓ | Lyric Rec ↑ | Gender ↑ | AudioBox PQ ↑ | EARS Gen ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ground-Truth Original Singing | 52,7% | 70,2% | 52,8% | 0,35 st | 79,1% | 3,3% | 96,9% | 100,0% | 7,69 | 4,11 |
| Pilot V1 (LoRA r=64, 1,6k) | 43,7% | 62,3% | 44,4% | 0,41 st | 78,6% | 5,3% | 95,1% | 93,8% | 7,39 | 4,19 |
| V2-SFT (51k Full-FT + timbre_encoder) | 43,4% | 61,4% | 43,7% | 0,41 st | 78,4% | 4,0% | 96,4% | 93,8% | 7,37 | 4,17 |
| **V2-Flow-DPO (DoRA r=128, cs=1.00)** | **45,2%** | **63,8%** | **45,6%** | **0,41 st** | **80,1%** | **4,6%** | **96,0%** | **93,8%** | **7,41** | **4,18** |

### B. Clonación zero-shot (6 pares no vistos, referencia 8–12s)

| Condición | EARS SpkSim ↑ | Identity Cos ↑ | Timbre Cos ↑ | RPA ±50c ↑ | Chroma ↑ | AudioBox PQ ↑ | EARS Gen ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| V2-Flow-DPO solo caption | 0,2630 | 0,2876 | 0,2054 | 42,2% | 42,7% | 7,32 | 4,33 |
| **V2-Flow-DPO con referencia clonada** | **0,7070** | **0,6777** | **0,7752** | **43,1%** | **43,7%** | **7,45** | **4,29** |

Datos de entrenamiento/validación adicionales: precisión de preferencias held-out 51,17% → 66,67%, `merge_parity_cos = 0,999900`, `skipped_steps = 13`.

## Requisitos de hardware

- Modelo de 4,17B parámetros en BF16 (±8,3 GB de pesos solo para el transformer; el repo completo ocupa 10,8 GB incluyendo codificador de condición y otros artefactos).
- VRAM estimada para inferencia: no disponible con exactitud en la información proporcionada; por tamaño de pesos BF16 se necesitan del orden de 10–12 GB para pesos más activaciones y buffers, y probablemente más con generación de audio larga.
- GPU recomendadas: no disponible en la información. Por tamaño, cabe previsiblemente en GPUs de 24 GB (RTX 4090, A10G, L4 24GB); para despliegues de alto throughput serían razonables A100 40/80GB o H100.
- Cabe en GPU consumer de 24 GB en BF16 según el tamaño de pesos; no se detalla compatibilidad con GPUs de menor VRAM ni cuantizaciones GGUF/INT8 publicadas.
- Opciones de despliegue: la model card no documenta vLLM, llama.cpp, Ollama ni TGI; por el tipo de modelo (transformer de difusión de audio) requiere un runtime específico de ACE-Step.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (RPA ±50c) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-DPO (este) | 4,17B (pesos fundidos) | No disponible | 45,2% (16 pistas held-out) | Apache-2.0 | Hugging Face, repo de 10,8 GB |
| ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT | No disponible | No disponible | 43,4% | No disponible | Hugging Face (base model) |
| Pilot V1 (LoRA r=64, 1,6k) | No disponible | No disponible | 43,7% | No disponible | Space `laion/acestep-25hz-midi-singing-pilot` |
| Otros sistemas de SVS con clonación zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con las versiones previas del propio modelo; no hay datos de modelos externos de síntesis de voz cantada en las fuentes consultadas.

## Limitaciones y advertencias

- Release marcada como "Flagship Experimental Open Research Release": no se documenta uso en producción ni SLA.
- Gap claro frente a grabaciones reales: el modelo alcanza 45,2% de RPA ±50c frente al 52,7% del ground truth, y 4,6% de WER lírico frente al 3,3% de la referencia.
- Clonación zero-shot: sin referencia, el Timbre Cos cae a 0,2054 y EARS SpkSim a 0,2630; incluso con referencia se alcanza EARS SpkSim de 0,7070, lejos de identidad perfecta. La calidad de la clonación depende de referencias limpias de 8–12 segundos.
- Riesgo de alucinación lírica y prosódica: el modelo genera dicción a partir de MIDI y letra; no hay verificación automática de contenido ni filtros anti-abuso documentados.
- Sesgos de género/identidad: la métrica de género se mantiene en 93,8%, lo que sugiere cierta pérdida de fidelidad de género en la clasificación respecto al ground truth (100%).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la clonación de voz de personas reales plantea riesgos legales por imagen, voz y consentimiento que la licencia no cubre; es responsabilidad del usuario.
- Idiomas: la etiqueta oficial lista 5 idiomas más "multilingual", aunque el entrenamiento DPO cubre 34; la calidad en idiomas no etiquetados no está verificada.
- No se documentan cuantizaciones oficiales ni un runtime de inferencia estándar, lo que complica el despliegue.
- El único enlace de búsqueda web devuelto no está relacionado con el modelo (foro de Canal+), por lo que no se incorpora información adicional de la web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-DPO
- Modelo base SFT: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT
- Space interactivo de demo: https://huggingface.co/spaces/laion/acestep-25hz-midi-singing-pilot
- Dataset de latentes MIDI 25 Hz: https://huggingface.co/datasets/laion/synthetic-singing-voice-25hz-midi-latents-51k
- Toolkit de captions procedimentales (GitHub, MIT): https://github.com/LAION-AI/procedural-singing-voice-captions
- Muestras de audio en el repo (ejemplos): https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-DPO/resolve/main/samples/en_v2_dpo_singing.mp3
