# ModelsLab/Filmier-Qwen4-35B-A3B-Audio

## Resumen

Filmier-Qwen4-35B-A3B-Audio es un adaptador de audio nativo de codigo abierto (Apache-2.0) desarrollado por ModelsLab que injerta capacidad de escucha sobre el modelo de lenguaje Qwen/Qwen4-35B-A3B. Tecnicamente no es un modelo completo, sino un conjunto de pesos modulares (proyector de audio y LoRA opcional) que conectan un codificador Whisper congelado (openai/whisper-large-v3-turbo) con la ruta nativa de `inputs_embeds` del modelo Qwen4, dejando el LLM base completamente congelado durante el entrenamiento del proyector.

El objetivo declarado es el procesamiento de audio en contextos de produccion audiovisual y cine: clasificacion de efectos de sonido, emparejamiento de paisajes sonoros y, en fases posteriores, reconocimiento automatico de voz. La propuesta de diseno busca composabilidad sin conflictos con otro adaptador del mismo autor (Filmier-Qwen4-35B-A3B-Looped), separando estrictamente las regiones del modelo que modifica cada componente.

El modelo se publica en fase temprana (Stage-A v1 y andamiaje v4), con resultados empiricos modestos pero documentados de forma transparente. El repositorio ocupa 0.1 GB y contiene unicamente los pesos de los adaptadores, scripts de entrenamiento y evaluacion, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector Conv1D + SwiGLU sobre encoder Whisper-large-v3-turbo congelado, injertado en Qwen4-35B-A3B (hibrido GatedDeltaNet + QSA) |
| Parametros totales | 25.44M (proyector v1) / 28.72M + 5.75M (v4 proyector + LoRA) |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B es MoE, pero no se detalla el reparto activo en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el base se referencia como FP8) |
| Idiomas soportados | no disponible (entrenamiento con LibriSpeech, ESC-50 y Clotho, predominantemente ingles) |
| Licencia | Apache-2.0 (encoder Whisper MIT; datos de entrenamiento CC-BY-4.0, CC-BY-NC/MIT-eval y academicos) |
| Formato de pesos | safetensors (proyector y LoRA), mas scripts Python |

## Arquitectura y entrenamiento

La arquitectura consta de tres piezas: un encoder Whisper-large-v3-turbo congelado (32 capas, 1280 dimensiones, salida a 50 Hz), un Conv1D de downsampling temporal entrenable que reduce de 50 Hz a 12.5 Hz y un proyector SwiGLU que mapea de 1280 a 2048 dimensiones. La salida se inyecta antes de la capa 0 del LLM Qwen4 mediante la ruta nativa `inputs_embeds` de `Qwen4ExpTextModel`, con el modelo Qwen4 al 100% congelado.

El entrenamiento de la version v1 uso 450 pasos sobre 3.080 clips abiertos (~17 minutos en una RTX PRO 6000 Blackwell). La version v4 anade un Conv1D de dos etapas con pesos maestros en FP32 y una LoRA `r=16` (5.75M parametros) restringida a las capas Prelude L0..L11, disenada para ser 100% disjunta del nucleo Looped (L12..L35) del adaptador hermano. El autor documenta que el ASR de vocabulario abierto requiere una segunda fase (Stage-A2) con 100h+ de audio (~25k-100k utterances), y proporciona el andamiaje listo para esa continuacion.

## Capacidades

- Clasificacion de efectos de sonido y paisajes sonoros (ESC-50, Clotho) mediante preguntas de opcion multiple.
- Comprension de audio ambiente y escenas sonoras.
- ASR incipiente: transcripcion exacta demostrada en regimen de sobreajuste (prueba de 2 clips), no generalizable aun.
- Composabilidad con el adaptador Filmier-Qwen4-35B-A3B-Looped sin conflicto de regiones.
- Conmutacion a modo texto puro (la LoRA de audio puede desactivarse en turnos de solo texto con 0.00% de regresion declarada).
- No se documenta soporte de tool calling, agentes, vision ni audio en streaming.

## Casos de uso

- Etiquetado automatico de efectos de sonido en bibliotecas de produccion audiovisual: el proyector clasifica clips cortos en categorias (SFX de cine) con una precision 4-way de 45% en ESC-50, util como pre-filtro asistido por humano.
- Busqueda semantica de paisajes sonoros en archivos de postproduccion: el modelo empareja descripciones textuales con clips de ambiente (Clotho), adecuado para prototipos de catalogacion.
- Pre-anotacion de material de rodaje: clasificacion rapida de audio ambiente para separar dialogos, foley y musica antes de la revision manual.
- Composicion con el adaptador Looped: al vivir en regiones disjuntas (L0..L11 audio vs L12..L35 looped), permite construir pipelines multimodales con razonamiento iterado y entrada de audio.
- Investigacion en alineamiento audio-LLM: el script `filmier_audio_backbone.py` sirve como base reproducible para experimentos de proyeccion Whisper a LLM con LLM congelado.
- Prototipado de asistentes de edicion: dado que el LLM base conserva sus capacidades de texto, se puede consultar sobre el contenido sonoro detectado en un clip en una misma conversacion.
- Fase experimental de transcripcion: con el andamiaje v4 y 100h+ de datos, punto de partida para construir ASR de vocabulario abierto sobre Qwen4.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre splits estrictamente held-out:

| Benchmark | Split (n) | Metrica | Antes (sin entrenar) | Despues (v1, Qwen4 congelado) | Delta |
|---|---|---:|---:|---:|---:|
| ESC-50 Cinema SFX MCQ | Fold 5 (n=60) | Precision 4-way (%) | 6.67% (4/60) | 45.00% (27/60) | +38.33 pp (6.7x) |
| Clotho Soundscape MCQ | Test (n=40) | Precision 4-way (%) | 20.00% (8/40) | 30.00% (12/40) | +10.00 pp |
| LibriSpeech ASR (test.clean) | Test (n=50) | Token F1 (%) / WER (%) | 8.69% / 99.52% | 12.52% / 97.47% | +3.83 pp / -2.05 pp |

Prueba de sobreajuste de 2 clips: la perdida cayo de 6.32 a 0.1124 en 30 pasos y el modelo reprodujo transcripciones literales de LibriSpeech. No se comparan con modelos de audio dedicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen4-35B-A3B (referenciado en FP8) mas ~50-55 MB de proyector y ~11 MB de LoRA.
- GPU recomendadas: el autor reporta entrenamiento en 1x RTX PRO 6000 Blackwell; para inferencia del base de 35B se requiere hardware de gama alta (A100/H100 o equivalentes con suficiente VRAM para el LLM).
- Cabe en GPU consumer: no para el modelo completo de 35B; los adaptadores por si solos son triviales (~66 MB en total).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; se proporciona `filmier_audio_backbone.py` y `verify_looped_audio_joint.py` como scripts de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Filmier-Qwen4-35B-A3B-Audio | 25.44M-34.47M (adaptadores) sobre base 35B | no disponible | Proyector Whisper + LLM congelado | Apache-2.0 | Hugging Face, fase temprana |
| Qwen2-Audio | no disponible en la informacion | no disponible | Audio nativo integrado | no disponible | no disponible |
| SALMONN / SLAM-ASR (referencias citadas por el autor) | no disponible | no disponible | Alineamiento audio-LLM | no disponible | no disponible |

No se dispone de datos comparativos cuantitativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Fase temprana: los resultados de clasificacion son modestos (45% en ESC-50 4-way, 30% en Clotho) y el ASR generaliza mal (WER 97.47% en LibriSpeech test.clean).
- El ASR de vocabulario abierto no esta resuelto; el autor reconoce que requiere 100h+ de datos adicionales (Stage-A2).
- El modelo base Qwen4-35B-A3B aparece referenciado pero no se detallan sus sesgos ni limitaciones en la informacion disponible.
- Idioma: entrenamiento predominantemente en ingles (LibriSpeech, ESC-50, Clotho); no hay evidencia de soporte multilingue de audio.
- Licencia: Apache-2.0 permite uso comercial, pero los datos de evaluacion ESC-50 incluyen componente CC-BY-NC; revisar la procedencia antes de uso comercial de los pesos derivados.
- No se documentan sesgos de genero, acento o dominio; el rendimiento en audio fuera de los dominios de entrenamiento (cine, paisajes, habla limpia) es desconocido.
- Riesgo de alucinacion en transcripcion: con WER cercano al 97%, las salidas de ASR no son fiables en produccion.
- Composabilidad con el adaptador Looped declarada pero verificable solo mediante el script incluido.

## Enlaces

- Hugging Face: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Audio
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Encoder Whisper: https://huggingface.co/openai/whisper-large-v3-turbo
- Adaptador Looped hermano: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Looped
- Dataset ESC-50: https://huggingface.co/datasets/ashraq/esc50
- Dataset Clotho: https://huggingface.co/datasets/CLAPv2/Clotho
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
