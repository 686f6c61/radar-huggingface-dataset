# ABLingss/TideSvc

## Resumen
TideSVC es un sistema de conversion de voz cantada (singing voice conversion, SVC) zero-shot y bilingue (mandarin e ingles) desarrollado por ABLingss, que opera a 44,1 kHz con un unico checkpoint de 60 millones de parametros (`TideSVC-1226.pth`). El modelo transforma el timbre de una grabacion vocal de origen para que suene como un cantante objetivo no visto durante el entrenamiento, manteniendo el contenido linguistico y la melodia original.

Su relevancia tecnica radica en dos aspectos: la desvinculacion de contenido y tono, que elimina residuos del codec portadores de timbre y combina tokens content-only de FACodec (C0+C1) con Relative Pitch-Aware Neighborhood Interaction, reduciendo la fuga de timbre local a 2 s en mas de 21 puntos porcentuales frente a HQ-SVC; y la unificacion de modos offline y streaming sobre los mismos pesos. Reporta un RTF de 0,073 en sintesis offline y 0,035 en streaming acelerado, con un preset de baja latencia (12 frames, 185,8 ms de buffering, 194,3 ms de latencia en caliente y 0,66 GiB de VRAM en una RTX 4090).

El modelo se distribuye en Hugging Face con pipeline audio-to-audio, un repo de 1,1 GB y una licencia restringida a investigacion academica no comercial, lo que limita su uso en productos comerciales sin autorizacion expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codec neuronal con tokens FACodec y modulo Relative Pitch-Aware Neighborhood Interaction; detalle completo solo en el paper) |
| Parametros totales | 60 M (checkpoint unico `TideSVC-1226.pth`) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible; contexto acotado por ventana de streaming (32 frames por defecto, 12 frames en preset `low-latency`) |
| Tipos de cuantizacion | No disponible (repo de 1,1 GB distribuido en formato PyTorch `.pth`) |
| Idiomas soportados | Mandarin e ingles (bilingue zero-shot) |
| Licencia | `non-commercial-academic-research` (licencia `other`; codigo bajo MIT) |
| Formato de pesos | PyTorch (`.pth`) |
| Frecuencia de muestreo | 44,1 kHz |
| Pipeline HF | `audio-to-audio` |
| Tarea | Singing voice conversion (SVC) zero-shot |
| Modes / presets | `quality` (32f PyTorch), `speed` (32f acelerado, 0,035 RTF), `low-latency` (12f overlap-smoothed) |

## Arquitectura y entrenamiento
TideSVC parte de una arquitectura de conversion de voz basada en codec neuronal con un modulo de interaccion vecinal sensible al tono relativo (Relative Pitch-Aware Neighborhood Interaction). Las decisiones de diseno mas destacadas que reporta el autor son el descarte de residuos del codec portadores de hablante y el uso exclusivo de tokens de contenido FACodec (C0 y C1) para condicionar la reconstruccion. Combinado con el modulo de pitch relativo, esto reduce la fuga de timbre del cantante original a 2 s en mas de 21 puntos porcentuales frente a HQ-SVC, manteniendo la similaridad de hablante, la precision de F0 y la naturalidad subjetiva.

El modelo se distribuye con un unico checkpoint que sirve para tres modos: sintesis offline de calidad (32 frames), streaming acelerado (32 frames, 0,035 RTF) y streaming de baja latencia con solapamiento suavizado (12 frames). La evaluacion cubre benchmarks en mandarin e ingles, con NMOS de 3,793 segun el autor. No se ha detallado en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni la existencia de etapas de RLHF o DPO.

## Capacidades
- Conversion de voz cantada zero-shot: transforma la voz de un cantante origen a un cantante objetivo no visto durante el entrenamiento.
- Soporte bilingüe mandarin e ingles, con control determinista de semilla y desplazamiento de tono en semitonos (`--f0-shift-semitones`).
- Sintesis offline a 44,1 kHz con RTF de 0,073 y modo acelerado a 0,035 RTF.
- Streaming en tiempo real con ventana acotada: 32 frames por defecto (371,5 ms de buffering, 0,68 GiB de VRAM) y 12 frames en modo `low-latency` (185,8 ms de buffering, 194,3 ms de latencia en caliente, 0,66 GiB de VRAM en RTX 4090).
- Interfaz CLI (`infer.py`) y API en Python para el modo streaming, con presets `quality`, `speed` y `low-latency`.
- Entrada y salida en audio de 44,1 kHz; pipeline `audio-to-audio` en Hugging Face y demo Gradio en HF Space.
- No se documentan capacidades de tool calling, agentes, vision, audio-to-text ni generacion de texto.

## Casos de uso
- Prototipado de canciones con cantante virtual: se graba una interpretacion de referencia o se usa una voz cantante base y se aplica TideSVC para convertirla a la voz de un cantante objetivo no visto, con control de semitonos para ajustar tesitura y semilla fija para reproducibilidad.
- Doblaje musical y traduccion de canciones: al ser bilingue mandarin/ingles, se puede convertir la voz de una grabacion en un idioma a la voz de un cantante objetivo en el otro idioma, manteniendo melodia y contenido.
- Investigacion en separacion de contenido y timbre: el modulo de tokens content-only FACodec y la interaccion sensibles al tono relativo lo hacen adecuado como baseline para experimentos de disentanglement de cantante, especialmente por sus metricas de fuga de timbre local a 2 s.
- Aplicaciones interactivas de streaming (karaoke, visualizacion en vivo): con el preset `low-latency` a 185,8 ms de buffering y 0,66 GiB de VRAM, cabe junto a otros procesos en una GPU de consumo y puede ofrecer conversion en directo en entornos de demostracion controlados.
- Evaluacion comparativa de sistemas SVC: al ser un checkpoint unico de 60 M con metricas publicadas (similaridad de hablante, precision de F0, NMOS 3,793) y RTF conocidos, sirve como referencia ligera frente a modelos mayores.
- Educacion y ensenanza de canto asistida por IA: para mostrar a estudiantes como su interpretacion suena con distintos timbres, siempre con autorizacion expresa de las voces fuente y objetivo.
- Restauracion o re-generacion de pistas vocales en proyectos academicos: conversiones offline de alta calidad sobre grabaciones de 44,1 kHz en entornos de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas internas (NMOS 3,793, RTF 0,073 offline y 0,035 acelerado, reduccion de fuga de timbre local a 2 s >21 pp frente a HQ-SVC, 371,5 ms / 0,68 GiB en streaming 32f y 185,8 ms / 194,3 ms / 0,66 GiB en streaming 12f), pero sin tabla comparativa de benchmarks con modelos externos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada en inferencia: ~0,66–0,68 GiB en streaming (medido en RTX 4090 con preset 32f y 12f); el modo offline no reporta VRAM medida, aunque con 60 M de parametros se espera que quepa comodamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 4090 para el modo de baja latencia (metricas medidas); cualquier GPU NVIDIA con al menos 2–4 GiB de VRAM libre deberia soportar los modos de streaming; CUDA 12.8 (el autor instala PyTorch con `--extra-index-url https://download.pytorch.org/whl/cu128`).
- Caben en GPU de consumo: si, dado el tamano de 60 M y los ~0,7 GiB de VRAM en streaming.
- Opciones de despliegue: inferencia via `infer.py` (CLI) y API de streaming en Python del repo de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: 0,073 RTF offline (preset `quality`), 0,035 RTF (preset `speed`), latencia en caliente de 194,3 ms y 185,8 ms de buffering con preset `low-latency` (12 frames, solapamiento suavizado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TideSVC (este modelo) | 60 M | Streaming 12–32 frames | NMOS 3,793; >21 pp menos fuga de timbre local que HQ-SVC a 2 s; RTF 0,035 | Solo investigacion academica no comercial | HF, GitHub, ModelScope, HF Space |
| HQ-SVC | No disponible | No disponible | Referencia base en la comparativa del autor; peor similaridad de hablante y fuga de timbre | No disponible | No disponible |
| Otros sistemas SVC | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa completa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Licencia restringida: los pesos `TideSVC-1226.pth` solo se permiten para investigacion academica no comercial; cualquier uso comercial requiere autorizacion expresa. El codigo si se libera bajo MIT.
- Consentimiento: el autor exige autorizacion legal y consentimiento del interprete para las voces de origen y destino, lo que es critico ante el riesgo de deepfakes de voz cantada.
- Idiomas: solo mandarin e ingles; no se garantiza calidad en otras lenguas.
- Ventana de streaming acotada (32 o 12 frames); contextos largos fuera de esa ventana pueden degradar la coherencia en streaming.
- Riesgo de alucinacion entendido como artefactos de audio o derivas tonales; no se reportan metricas de robustez en condiciones de ruido o grabaciones de baja calidad.
- Sesgos y cobertura: no se documentan sesgos especificos ni composicion del dataset de entrenamiento (cantantes, generos o dominios cubiertos).
- No apto para despliegues comerciales sin revisar condiciones legales; no se documentan opciones de cuantizacion publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/ABLingss/TideSvc
- GitHub: https://github.com/ABLingss/TideSvc
- ModelScope: https://www.modelscope.cn/models/ABLingsss/TideSvc
- Paper (arXiv 2612.45736): https://arxiv.org/abs/2612.45736
- Demo de audio: https://ablingss.github.io/TideSvc-Demo/
- HF Space (demo Gradio): https://huggingface.co/spaces/ABLingss/TideSvc
- Licencia MIT del codigo: https://github.com/ABLingss/TideSvc/blob/main/LICENSE
