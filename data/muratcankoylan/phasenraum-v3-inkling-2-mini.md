# MuratcanKoylan/phasenraum-v3-inkling-2-mini

## Resumen

Phasenraum v3 Inkling 2 Mini es un adaptador LoRA de aprendizaje por refuerzo construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla MuratcanKoylan y está orientado a una tarea muy específica: actuar como director de shaders audiovisuales. Dado el análisis visual-acústico de una pista musical completa y un brief de estilo visual, el modelo genera un programa WebGL2/GLSL 330 completo en dos pasadas, junto con capítulos estructurales y parámetros en vivo.

El modelo no es un LLM de propósito general, sino una política multimodal de dos turnos entrenada con Tinker de Thinking Machines mediante `stable_reinforce`. El adaptador tiene rango 32 y entrena atención, MLP y unembed. Se entrenó durante 230 pasos acumulados de RL sobre 8.280 trayectorias de dos turnos, con un corpus de 154 pistas musicales permisivas y anclas visuales CC0/dominio público.

Su relevancia es acotada pero clara: demuestra que el ajuste fino con RL sobre un modelo pequeño puede especializarse en la generación de código creativo (GLSL) condicionado por audio y estilo, superando a modelos de mayor tamaño en esa tarea concreta según las métricas del autor. La licencia MIT facilita su reutilización, aunque el alcance práctico está limitado al dominio de shaders audiovisuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Inkling-2-Mini) con adaptador LoRA (rank 32, atención + MLP + unembed) |
| Parámetros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base no especifica tamaño) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el checkpoint usa `max_tokens=10240` en generación) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos de sampler de Tinker (referencias `tinker://`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y añade un adaptador LoRA de rango 32 que entrena atención, MLP y unembed. La política es multimodal y opera en dos turnos: en el primero genera el programa GLSL de dos pasadas (simulación ping-pong RGBA16F en `Buffer A` y composición en `Image`), capítulos estructurales con interpolación quíntica C2 y cinco parámetros en vivo (`uP0..uP4`); en el segundo turno ejecuta autorreparación y refinamiento visual tras la verificación con ModernGL.

El entrenamiento se realizó con Tinker de Thinking Machines usando `stable_reinforce`, con 230 pasos acumulados de RL y 8.280 trayectorias de dos turnos. El corpus incluye 154 pistas permisivas (71 CC-BY, 46 CC-BY-SA, 37 CC0; sin NC ni ND) de 7 géneros, con cero solapamiento de artistas entre entrenamiento (107) y holdout (47). Las anclas visuales se codificaron con DINOv3 ViT-L/16 y SigLIP 2 SO400M a partir de 48 imágenes positivas y 16 negativas CC0/dominio público. Dos estilos (`lidar_topography_grid` y `analog_oscilloscope_crt`) se excluyeron por completo del entrenamiento para evaluar zero-shot. El juicio se hizo con `Inkling-Small` en modo ciego y con audio nativo.

## Capacidades

- Generación de programas GLSL 330 completos para WebGL2, con estructura de dos pasadas (simulación y composición).
- Síntesis de capítulos estructurales (3 a 7) con interpolación quíntica C2 a partir de fronteras de capítulo y envolventes de banda.
- Producción de parámetros en vivo (`uP0..uP4`) ligados al análisis de audio.
- Condicionamiento multimodal: espectrograma Log-Mel, curvas HPSS armónico/percursivo, envolventes de banda a 10 Hz y etiquetas de timbre LAION-CLAP.
- Adaptación a briefs de estilo visual, incluidos estilos no vistos en entrenamiento (zero-shot).
- Autorreparación y refinamiento visual en un segundo turno tras verificación con hardware ModernGL.
- Sincronización rítmica: generación de tiras de movimiento bloqueadas al beat y diagnóstico de sincronía a 15 FPS.
- No se documentan capacidades de tool calling, agentes generales ni multilingüismo.

## Casos de uso

- Generación automática de visuales para directos de música electrónica: el modelo recibe el análisis de una pista completa y produce un shader que reacciona a envolventes y beats, adecuado para techno, ambient o drum and bass.
- Producción de visuales para videoclips: a partir de una pista y un brief de estilo, genera el programa GLSL y los capítulos estructurales que marcan la narrativa visual del tema.
- Herramientas de creación para artistas VJ: integración en un estudio que permita al usuario describir un estilo y obtener un shader listo para renderizar en WebGL2.
- Prototipado rápido de shaders audiovisuales: el segundo turno de autorreparación reduce la iteración manual al corregir errores de compilación o de sincronía detectados por ModernGL.
- Investigación en RL multimodal: sirve como referencia reproducible de entrenamiento con `stable_reinforce` sobre audio y visión, con trazas completas y manifiestos incluidos.
- Evaluación de generalización zero-shot: los estilos excluidos del entrenamiento permiten medir la capacidad de adaptación a briefs nuevos en un pipeline de investigación.
- Generación de visuales educativos o científicos: el corpus incluye imágenes científicas y de dominio público, lo que facilita su uso en contextos divulgativos con licencias permisivas.

## Benchmarks y rendimiento

Resultados del holdout del autor (`n=36`, 7 géneros, 42 artistas no vistos):

| Régimen | Pass | Reward [IC 95%] | Seen | 0-Shot | Sync 15 FPS | CC0 Craft | Style Spec | Win vs Gold |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `frontier_inkling_small_audio` | 25,0% | 0,076 [0,034; 0,122] | 0,034 | 0,160 | 0,203 | 0,058 | 0,037 | 0,0% |
| `base_inkling_2_mini_e05` | 77,8% | 0,327 [0,259; 0,391] | 0,311 | 0,360 | 0,287 | 0,294 | 0,234 | 6,9% |
| `base_inkling_2_mini_bok4` | 97,2% | 0,447 [0,408; 0,481] | 0,441 | 0,460 | 0,427 | 0,378 | 0,234 | 9,7% |
| `frontier_inkling_2_small_e05` | 86,1% | 0,405 [0,343; 0,463] | 0,414 | 0,387 | 0,398 | 0,363 | 0,250 | 12,5% |
| `frontier_inkling_2_small` | 88,9% | 0,432 [0,370; 0,489] | 0,408 | 0,481 | 0,395 | 0,406 | 0,279 | 19,4% |
| `rl_r1_step120` | 97,2% | 0,452 [0,407; 0,500] | 0,478 | 0,400 | 0,415 | 0,390 | 0,282 | 20,8% |
| `rl_r2_step110` | 100,0% | 0,514 [0,477; 0,549] | 0,502 | 0,536 | 0,467 | 0,409 | 0,318 | 27,8% |
| `rl_r2_step110_bok4` | 100,0% | 0,566 [0,530; 0,601] | 0,548 | 0,602 | 0,581 | 0,451 | 0,395 | 30,6% |
| `gold_baselines` | 100,0% | 0,603 [0,574; 0,631] | 0,570 | 0,669 | 0,558 | 0,463 | 0,315 | referencia |

Comparación ciega cara a cara con audio y vídeo (`n=36`):

| Enfrentamiento | Global [IC 95%] | Seen (n=24) | Zero-shot (n=12) |
|---|---:|---:|---:|
| `v3 RL R2 (K=1)` vs `Base Inkling-2-Mini (K=1)` | 80,6% [68,1%; 91,7%] | 83,3% | 75,0% |
| `v3 RL R2 (K=1)` vs `Base Inkling-2-Mini (BoK-4)` | 66,7% [52,8%; 79,2%] | 68,8% | 62,5% |
| `v3 RL R2 (K=1)` vs `Frontier Inkling-2-Small (e0.5)` | 66,7% [52,8%; 80,6%] | 62,5% | 75,0% |
| `v3 RL R2 (BoK-4)` vs `Base Inkling-2-Mini (BoK-4)` | 62,5% [48,6%; 76,4%] | 58,3% | 70,8% |
| `v3 RL R2 (K=1)` vs `Frontier Inkling-2-Small (e0.7)` | 59,7% [45,8%; 73,6%] | 70,8% | 37,5% |

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador LoRA es ligero (rank 32), pero el modelo base no declara tamaño ni requisitos.
- GPU recomendadas: no disponible. La verificación de shaders requiere ModernGL con soporte de hardware, pero no se especifica GPU mínima.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: los pesos se distribuyen como referencias de sampler de Tinker (`tinker://`), lo que implica despliegue mediante la infraestructura de Tinker. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El checkpoint usa `max_tokens=10240` y `effort=0.5`, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (reward holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phasenraum v3 Inkling 2 Mini (`rl_r2_step110`) | No disponible (LoRA sobre Inkling-2-Mini) | No disponible | 0,514 [0,477; 0,549] | MIT | Hugging Face |
| Inkling-2-Mini base (`e05`) | No disponible | No disponible | 0,327 [0,259; 0,391] | No disponible | Hugging Face |
| Inkling-2-Mini base (`bok4`) | No disponible | No disponible | 0,447 [0,408; 0,481] | No disponible | Hugging Face |
| Inkling-2-Small (`e05`) | No disponible | No disponible | 0,405 [0,343; 0,463] | No disponible | Hugging Face |

No se dispone de datos de modelos comparables fuera de la familia Inkling en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo genera shaders GLSL audiovisuales; no es un LLM de propósito general y su uso fuera de ese dominio no está validado.
- Dependencia de Tinker: los pesos se publican como referencias de sampler, lo que puede dificultar el despliegue fuera de esa infraestructura.
- Sesgos: el corpus se limita a 7 géneros musicales y a estilos visuales concretos; el rendimiento en géneros o estilos fuera de esa distribución (más allá de los dos estilos zero-shot evaluados) es incierto.
- Riesgo de alucinación: no se documenta una tasa de error específica, pero la generación de código GLSL puede producir programas que no compilen; el segundo turno de autorreparación mitiga parcialmente este riesgo.
- Contexto e idioma: no se especifican la longitud de contexto efectiva ni los idiomas soportados; el prompt y la documentación están en inglés.
- Licencia: MIT para el adaptador, pero el modelo base y las dependencias (DINOv3, SigLIP 2, LAION-CLAP) pueden tener condiciones propias que conviene revisar antes de un uso comercial.
- Validación limitada: las métricas proceden del propio autor, con `n=36` en holdout y juicio automático con `Inkling-Small`; no hay evaluación independiente.
- Repositorio vacío: el tamaño del repo es 0,0 GB, por lo que los pesos podrían no estar alojados directamente en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuratcanKoylan/phasenraum-v3-inkling-2-mini
- Código, artículo de investigación y estudio en vivo: https://github.com/muratcankoylan/phasenraum
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint principal (Tinker): `tinker://7a32d7ec-7b8d-55d0-8661-dcc59b04e0c2:train:0/sampler_weights/final`
- Checkpoint etapa 1 (Tinker): `tinker://3ea6400f-ae7f-5f82-b4b1-1ddb98c8214e:train:0/sampler_weights/final`
