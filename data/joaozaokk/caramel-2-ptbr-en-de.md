# JoaoZaokk/Caramel-2-PTBR-EN-DE

## Resumen

Caramel-2-PTBR-EN-DE es un ajuste fino multilingüe del modelo de síntesis de voz (text-to-speech) `naklecha/caramel-2`, desarrollado por el usuario JoaoZaokk. El modelo base, de 1.1B parámetros y licencia Apache 2.0, fue creado por Nishant Aklecha en Cloudy y destilado a partir de VoxCPM2 de OpenBMB. Esta versión, identificada como `v5` (`step2000`), reentrena el modelo sobre un corpus de 42,91 horas de portugués brasileño (PT-BR) real y conversacional, hasta un total de 25.231 clips, manteniendo además capacidades en inglés y alemán.

El problema que resuelve es la generación de voz expresiva y natural en portugués brasileño con soporte nativo de code-switching PT-BR + inglés, algo poco común en modelos TTS multilingües de código abierto. Incluye 9 voces validadas (2 en inglés, 5 en PT-BR, 2 en alemán) con perfiles de estilo como `normal`, `happy`, `laughs`, `whisper` y `excited`, además de etiquetas de pausa explícitas como `<p:200>`.

Es relevante porque demuestra que es posible obtener un WER medio del 3,86% en 12 prompts con un modelo de 1.1B parámetros y una huella de VRAM de aproximadamente 2,8 GiB en `bfloat16` a 48 kHz mono, lo que lo hace desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acústica pura (sin `lm_head` de texto), safetensors con 415 tensores; destilada de VoxCPM2 |
| Parametros totales | 1.100.845.632 (~1.1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor solo documenta `bfloat16`; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en), portugués brasileño (pt-BR), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `voices.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del TTS `naklecha/caramel-2`, que a su vez fue destilado de VoxCPM2 de OpenBMB. La arquitectura es puramente acústica: 415 tensores en safetensors, sin `lm_head` de texto ni cabecera de seguridad/refusal. La salida es audio mono a 48 kHz. El entrenamiento parte de un warm-start desde el checkpoint `v6` en PT-BR limpio, con un injerto de KVs de 9 voces (EN + PT-BR de `v6`, y DE de `v4.1`), manteniendo los KVs de inglés congelados bit-exact (0,00% WER en evaluación EN).

El esquema de entrenamiento emplea 3.000 pasos con `micro_bs=4`, `grad_accum=4`, `lr=8e-6 -> 1e-6`, `kv_lr=1e-5` y `warmup=100`, con un pico de VRAM de 9,63 GiB y 3.289 s sobre una RTX 3090. El checkpoint seleccionado es `step2000`. La mezcla de datos es 64,87% PT-BR, 18,07% EN y 17,07% DE. El corpus PT-BR consta de 42,91 h (25.231 clips): Common Voice PT-BR (10.289 clips), Tagarela PT-BR (8.423), podcasts de NotebookLM PT-BR (6.519), referencias limpias pt-BR (1.293), pausas (384), cues no verbales (181) y code-switching pt+en (548). El modelo soporta etiquetas de pausa `<p:200>`, `<p:500>`, `<p:900>` y prompts de estilo desde `caramel_torch_v2.py`.

## Capacidades

- Síntesis de voz expresiva multilingüe en inglés, portugués brasileño y alemán.
- Estilos de entrega configurables: `normal`, `happy`, `laughs`, `whisper`, `excited`.
- Code-switching nativo PT-BR + inglés en una misma emisión.
- Control de pausas mediante etiquetas `<p:200>`, `<p:500>`, `<p:900>`.
- 9 voces predefinidas con perfiles diferenciados (femenino/masculino, narración calmada, alta energía, juguetona).
- Generación con `best_of=4` y `steps=16` como configuración documentada de inferencia.
- Salida de audio mono a 48 kHz en `bfloat16`.
- No dispone de tool calling, ni de capacidades de visión o de agente; es un modelo exclusivamente TTS.

## Casos de uso

- **Locución de contenido en PT-BR con estilos**: usar `caramel-2-ptbr-female` en estilo `normal` para narración calmada de artículos o vídeos, aprovechando el WER medido del 2,58% en prompts PT-BR.
- **Podcasts en portugués brasileño**: las voces `caramel-2-ptbr-kore` y `caramel-2-ptbr-puck` aportan energía conversacional y ritmo natural, adecuadas para intros, transiciones y segmentos de opinión.
- **Code-switching en publicidad o tutoriales técnicos**: la voz `caramel-2-ptbr-male` mantiene el cambio entre PT-BR e inglés en la misma frase, útil para contenidos de desarrollo de software con terminología técnica en inglés.
- **Audiolibros y narración clara**: `caramel-2-ptbr-tutor3` está pensada para narración didáctica, con la limpieza de entrega y el control de pausas como principal ventaja.
- **Asistentes de voz con moderación de coste**: al requerir aproximadamente 2,8 GiB de VRAM en `bfloat16`, el modelo cabe en GPU de consumo y puede desplegarse en un portátil con RTX 3060 o superior para prototipos de voz en local.
- **Contenido multilingüe en alemán**: con las voces `caramel-2-de-female` y `caramel-2-de-male` se pueden generar locuciones alemanas para prototipos, aunque la calidad medida es inferior (WER 23,08%).

## Benchmarks y rendimiento

Evaluación medida de `v5` (`step2000`, `whisper-large-v3`, `best_of=4`, `steps=16`):

| Conjunto | WER medio | CER medio | Notas |
|---|---|---|---|
| Todos (12 prompts) | 3,86% | no disponible | vs 6,61% en `step1000`, 5,99% en `step3000` |
| PT-BR (9 prompts) | 2,58% | no disponible | varios prompts con 0,00% WER |
| EN (2 prompts) | 0,00% | no disponible | KVs de EN congeladas bit-exact |
| DE (1 prompt) | 23,08% | 6,67% | única muestra alemana |
| EOS limpio | 12/12 | no disponible | parada correcta en todos los prompts |
| HNR medio | 0,661 | no disponible | mayor HNR indica menor ruido |

Detalle por prompt:

| ID | Idioma | Voz | Estilo | WER | CER | HNR | Duración |
|---|---|---|---|---|---|---|---|
| `pt_demo_f` | pt | `caramel-2-ptbr-female` | normal | 5,88% | 2,27% | 0,669 | 5,60 s |
| `pt_demo_kore` | pt | `caramel-2-ptbr-kore` | normal | 5,88% | 2,27% | 0,697 | 5,76 s |
| `pt_demo_m` | pt | `caramel-2-ptbr-male` | normal | 0,00% | 0,00% | 0,657 | 5,12 s |
| `pt_oi_f` | pt | `caramel-2-ptbr-female` | normal | 0,00% | 0,00% | 0,716 | 5,28 s |
| `pt_cities_f` | pt | `caramel-2-ptbr-female` | normal | 0,00% | 0,00% | 0,661 | 7,04 s |
| `pt_opa_f` | pt | `caramel-2-ptbr-female` | happy | 0,00% | 0,00% | 0,741 | 5,92 s |
| `pt_cs_en_f` | pt | `caramel-2-ptbr-female` | normal | 5,88% | 5,75% | 0,674 | 6,40 s |
| `pt_laughs_m` | pt | `caramel-2-ptbr-male` | laughs | 5,56% | 8,14% | 0,638 | 9,76 s |
| `pt_whisper_f` | pt | `caramel-2-ptbr-female` | whisper | 0,00% | 0,00% | 0,585 | 6,40 s |
| `en_intro_f` | en | `caramel-2-female` | normal | 0,00% | 0,00% | 0,629 | 9,60 s |
| `en_outro_f` | en | `caramel-2-female` | normal | 0,00% | 0,00% | 0,647 | 5,92 s |
| `de_demo_m` | de | `caramel-2-de-male` | excited | 23,08% | 6,67% | 0,618 | 6,40 s |

## Requisitos de hardware

- **VRAM pico de inferencia**: ~2,8 GiB en `bfloat16` (dato del autor).
- **VRAM de entrenamiento**: 9,63 GiB pico con `micro_bs=4` y `grad_accum=4` sobre RTX 3090.
- **GPU recomendadas**: cualquier GPU consumer con 4 GiB o más de VRAM en `bfloat16` (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia. No se documenta soporte en A100/H100, aunque por tamaño no hay impedimento técnico.
- **¿Cabe en consumer GPU?**: sí, con amplio margen dado el pico de ~2,8 GiB.
- **Opciones de despliegue**: el autor proporciona `caramel_torch_v2.py` con `CaramelEngineTorchV2` sobre PyTorch y CUDA. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: generaciones de 5 a 10 segundos de audio con `best_of=4` y `steps=16` en configuración documentada; no se publican cifras de RTF ni de throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2-PTBR-EN-DE (`v5`) | 1.1B | no disponible | en, pt-BR, de | Apache 2.0 | Hugging Face |
| `naklecha/caramel-2` (base) | 1.1B | no disponible | en, y otros según el modelo base | Apache 2.0 | Hugging Face |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | no disponible | fuente de destilación |
| Otros TTS multilingües comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos suficientes en la información proporcionada para comparar con alternativas como XTTS, Bark o Kokoro; los datos figuran como "no disponible".

## Limitaciones y advertencias

- **Alemán débil**: único prompt medido con WER del 23,08% y CER del 6,67%; el idioma está presente pero con calidad notablemente inferior a PT-BR (2,58%) y EN (0,00%).
- **Idiomas CJK y francés excluidos**: los perfiles `zh`, `ja`, `ko` y `fr` no se incluyen en `voices.safetensors`; solo entran 9 voces validadas.
- **Respiración en voces energéticas**: `caramel-2-ptbr-kore` puede presentar una respiración natural ligera; para entrega más limpia se recomiendan `caramel-2-ptbr-female` y `caramel-2-ptbr-male`.
- **Alucinación acústica**: al ser un modelo acústico puro sin cabeza de seguridad ni `lm_head`, no hay mecanismo interno de moderación; no se ha medido la tasa de alucinación.
- **Sin cuantizaciones publicadas**: solo se documenta `bfloat16`; no hay GGUF, GPTQ ni AWQ oficiales, lo que limita el despliegue en CPU.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar los términos heredados del modelo base y de la destilación de VoxCPM2.
- **Modelo muy reciente**: creado el 22 de diciembre de 2026, con solo 93 descargas y 0 likes; no hay validación independiente de la comunidad.
- **Sesgos**: no se documentan análisis de sesgo ni longitud de prompt máxima; la ventana de contexto efectiva del modelo TTS no está especificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/Caramel-2-PTBR-EN-DE
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Repositorio de Cloudy (autor del modelo base): https://cloudy.so
- OpenBMB VoxCPM2 (fuente de la destilación): no se ha proporcionado enlace directo en la información disponible.
- Informe de evaluación completo: `eval_report.json` en el repositorio del modelo.
- Script de inferencia: `caramel_torch_v2.py` en el repositorio del modelo.
