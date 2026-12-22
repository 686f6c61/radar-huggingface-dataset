# ForenlyAI/frn-phail-policy

## Resumen

`frn-phail-policy` es un conjunto de pesos de política robótica publicado por ForenlyAI (equipo FRN) como parte de su participación en la Nebius × Positronic Physical AI Competition. Se trata de un ajuste fino del modelo π0.5 DROID de Physical Intelligence (`pi05_droid_jointpos`), orientado a control de manipuladores Franka en entornos simulados (MolmoSpaces y RoboLab). El repositorio contiene el checkpoint Orbax en fp32 y las estadísticas de normalización del checkpoint base.

El modelo no es un LLM de propósito general, sino una política visomotora (vision-language-action) que, dada una observación visual y una instrucción, predice acciones de articulaciones para un brazo Franka. Su relevancia radica en que documenta de forma reproducible una receta de ajuste fino y mezcla de pesos (WiSE-FT) sobre el backbone PaliGemma de π0.5, con resultados de competición publicados y código asociado bajo Apache-2.0.

El tamaño del repositorio es de 11,5 GB. La licencia de los pesos es Gemma Terms of Use, al ser un derivado de Gemma a través del backbone PaliGemma de π0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action) con backbone PaliGemma; checkpoint `pi05_droid_jointpos` de openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en fp32; la imagen de competición usa bf16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (los pesos no son Apache-2.0; solo el código lo es) |
| Formato de pesos | Orbax checkpoint (fp32) en `checkpoint/params/`, con `norm_stats.json` en `checkpoint/assets/droid/` |

## Arquitectura y entrenamiento

La política parte de `pi05_droid_jointpos` de openpi, un modelo vision-language-action construido sobre un backbone PaliGemma que combina percepción visual e instrucciones en lenguaje para emitir acciones de control en espacio de posiciones articulares (`jointpos`). El repositorio no detalla la arquitectura interna más allá de esta base.

El ajuste fino se realizó en dos fases, ambas con el encoder de imagen congelado, batch de 32 y learning rate con decaimiento coseno de 2,5e-5 a 2,5e-6. La fase E9 ejecutó 1.000 pasos sobre MolmoBot-Data de pick-and-place (`FrankaPickAndPlaceOmniCam`). La fase E10 ejecutó 2.000 pasos sobre una mezcla ponderada: pick y pick-and-place 25 %, put-next-to y color 30 %, move 25 % y drawer 20 %. Los episodios de drawer y move se generaron con los generadores de datos de MolmoSpaces, usando solo episodios exitosos y activos con licencia comercial segura.

Los pesos publicados son una mezcla en espacio de pesos al estilo WiSE-FT: 0,4 del modelo base + 0,4 de E10 + 0,2 de E9, elemento a elemento en float32. La imagen enviada a la competición empaqueta estos pesos convertidos a bf16 y sirve además, sin cambios, el modelo MolmoBot-Pi0-DROID de Ai2 detrás de un router de prompts para tareas del hogar de MolmoSpaces.

## Capacidades

- Generación de acciones de control para un brazo Franka en tareas de manipulación simulada (pick, pick-and-place, put-next-to, color, move, drawer).
- Política visomotora condicionada por instrucción en lenguaje y observación visual.
- Integración con el ecosistema openpi (`pi05_droid_jointpos`) y con el formato de estadísticas de normalización DROID.
- Despliegue como servidor de dos modelos con router de prompts para tareas de MolmoSpaces (combinando esta política con MolmoBot-Pi0-DROID).
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general, código, matemáticas, visión descriptiva ni audio.

## Casos de uso

- Evaluación reproducible en competición: el repositorio permite reconstruir la imagen `forenlyai/frn-policy@sha256:b35391dfe3ca67e532a8f470b410a49221e6830ebc547d757e67b5aebec1767f` y ejecutar `positronic eval run` con las evaluaciones de la competición para verificar los resultados publicados (Total 0.5559 en el run #13).
- Investigación en mezcla de pesos para políticas robóticas: sirve como referencia concreta de una receta WiSE-FT (0,4 base + 0,4 E10 + 0,2 E9) aplicada a un modelo VLA, con scripts de mezcla y empaquetado disponibles en el repositorio de código.
- Benchmarking de políticas Franka en simulación: puede compararse frente a `pi05_droid_jointpos` y `MolmoBot-Pi0-DROID` en los entornos MolmoSpaces y RoboLab para medir el efecto del ajuste fino con datos de manipulación.
- Generación de datos sintéticos de manipulación: los generadores de MolmoSpaces usados en E10 (drawer y move) pueden reutilizarse para producir episodios etiquetados y entrenar variantes de la política.
- Punto de partida para ajuste fino adicional: al estar el checkpoint en fp32 y con las estadísticas de normalización incluidas, es posible continuar el entrenamiento sobre nuevas tareas de manipulación con el mismo pipeline de openpi.
- Estudio de licencias y trazabilidad en IA física: el repositorio documenta atribuciones (MolmoBot-Data ODC-BY 1.0, MolmoSpaces ODC-BY 1.0 y CC BY 4.0, base openpi) y restricciones de la sección 3.2 de Gemma Terms of Use, útil como caso práctico de cumplimiento en modelos derivados.

## Benchmarks y rendimiento

Resultados publicados en la model card para la competición (plataforma Positronic):

| Ejecución | Total | MolmoSpaces stage 2 | MolmoSpaces lab v5 | RoboLab stage 2 | RoboLab lab v5 |
|---|---|---|---|---|---|
| Run #13 (imagen v2p) | 0.5559 | 0.42 | 0.65 | 0.59 | 0.55 |
| Run #21 (entrada final, misma imagen) | 0.4837 | no disponible | no disponible | no disponible | no disponible |

El ruido entre ejecuciones en la plataforma se estima en ±0,04. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 11,5 GB en fp32; la imagen de competición usa bf16, lo que reduce el requisito de memoria aproximadamente a la mitad respecto al checkpoint fp32.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de dos modelos empaquetado por el propio repositorio de código (con router de prompts) y evaluación mediante `positronic eval run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ForenlyAI/frn-phail-policy` | `pi05_droid_jointpos` (openpi) | Política Franka simulada (MolmoSpaces, RoboLab) | Gemma Terms of Use | Hugging Face, 11,5 GB |
| `allenai/MolmoBot-Pi0-DROID` | π0-DROID | Política para tareas del hogar en MolmoSpaces | no disponible en la información proporcionada | Hugging Face (propiedad de Ai2) |
| `pi05_droid_jointpos` (openpi) | π0.5 | Política general DROID | no disponible en la información proporcionada | Repositorio Physical-Intelligence/openpi |

No se dispone de datos de parámetros, contexto ni rendimiento comparativo de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La política se ajustó específicamente para las evaluaciones simuladas de la competición (Franka en MolmoSpaces y RoboLab); su generalización fuera de esos entornos no está demostrada.
- No ha sido evaluada en hardware real por el equipo autor. La model card advierte explícitamente de no usarla en un robot físico sin una revisión de seguridad propia.
- Los pesos son un derivado de Gemma y están sujetos a Gemma Terms of Use y a la Gemma Prohibited Use Policy; no se publican bajo Apache-2.0 (solo el código). Aplican las restricciones de la sección 3.2 de Gemma Terms of Use a cualquier redistribución.
- El rendimiento presenta ruido entre ejecuciones de aproximadamente ±0,04 en la plataforma de evaluación, por lo que diferencias pequeñas en la puntuación total no son concluyentes.
- Los datos de entrenamiento se limitaron a episodios exitosos y activos con licencia comercial segura; no se documenta el tratamiento de sesgos ni de fallos de manipulación.
- No se dispone de información sobre idiomas soportados, cuantizaciones disponibles ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/ForenlyAI/frn-phail-policy
- Repositorio de código (Apache-2.0): https://github.com/forenly-ai/frn-phail-policy
- Write-up del método: https://github.com/forenly-ai/frn-phail-policy/blob/main/WRITEUP.md
- Competición Nebius × Positronic Physical AI: https://competition.phail.ai/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset MolmoBot-Data: https://huggingface.co/datasets/allenai/molmobot-data
- MolmoSpaces: https://github.com/allenai/molmospaces
- Base openpi: https://github.com/Physical-Intelligence/openpi
- MolmoBot-Pi0-DROID: https://huggingface.co/allenai/MolmoBot-Pi0-DROID
