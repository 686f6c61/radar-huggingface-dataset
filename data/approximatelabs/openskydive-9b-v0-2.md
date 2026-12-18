# approximatelabs/OpenSkydive-9B-v0.2

## Resumen

OpenSkydive-9B-v0.2 es un modelo de vision-lenguaje (pipeline `image-text-to-text`) desarrollado por approximatelabs, especializado en control de escritorio y agentes GUI. Se trata de un ajuste fino sobre LumineResearch/Lumine2 (y sobre su propia versión previa OpenSkydive-9B-v0.1-pre-alpha) orientado a una "motor policy" en tiempo real: traduce observaciones de pantalla en acciones de ratón y teclado sobre escritorios Ubuntu.

La versión v0.2 corrige cuatro modos de fallo declarados en la v0.1-pre-alpha: calibración de arrastre continuo, anotaciones en pantalla, abstención cuando el objetivo no existe y cancelación por voz a mitad de arrastre. El modo de servicio por defecto es denso (`K=880`, `DISABLE_ROUTER=1`, caché KV `paged_fp8`), con latencias de 111,7 ms p50 en modo `action_only` y 129,6 ms p50 en modo `reasoning` sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q.

Es relevante ahora porque publica pesos abiertos con datos de post-entrenamiento declarados como 100 % seguros para uso comercial (CC-BY-4.0 + MIT), sin fugas de entrenamiento de OSWorld, y porque ofrece métricas en vivo sobre escritorios KVM reales en lugar de solo benchmarks sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en los tags de Hugging Face; el modelo base es LumineResearch/Lumine2) |
| Parametros totales | no disponible (el recuento de parámetros aparece sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona caché KV `paged_fp8`, no cuantizaciones de pesos) |
| Idiomas soportados | no disponible |
| Licencia | `other` — `research-preview-upstream-lumine2-ccby4-mit` (CC-BY-4.0 + MIT según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

Otros datos disponibles: tamaño del repositorio 19,4 GB; pipeline `image-text-to-text`; modelo base LumineResearch/Lumine2 y approximatelabs/OpenSkydive-9B-v0.1-pre-alpha; etiquetas `computer-use`, `gui-agent`, `desktop-control`, `motor-policy`, `vision-language-model`, `real-time`, `research-preview`.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarlo como modelo de visión-lenguaje para control de escritorio y de los tags de Hugging Face, que incluyen `qwen3_5` y `transformers`. Se indica un modo denso `K=880` con `DISABLE_ROUTER=1`, lo que sugiere la existencia de un mecanismo de enrutamiento desactivable en la inferencia por defecto, pero no se especifica su naturaleza (MoE, atención dispersa u otro). Tampoco se publican el número de tokens de entrenamiento ni la composición del dataset.

Sí se declaran propiedades del post-entrenamiento: datos 100 % seguros para uso comercial (CC-BY-4.0 + MIT) y cero fugas de entrenamiento de OSWorld (0/369 verificados contra el digest canónico de OSWorld-369). Entre las innovaciones descritas están la calibración de arrastre continuo, las anotaciones estructuradas en pantalla mediante etiquetas think con formato `[ANNOTATE: box x1 y1 x2 y2 ...]`, la abstención cuando el objetivo no está presente y la cancelación por voz a mitad de arrastre. No se menciona RLHF ni DPO de forma explícita.

## Capacidades

- Control de escritorio en tiempo real: clics, arrastres continuos (incluidos diagonales), desplazamientos y secuencias de acciones sobre Ubuntu 1080p.
- Agente GUI de múltiples pasos con razonamiento intermedio en modo `reasoning`.
- Anotaciones visuales estructuradas en pantalla (`[ANNOTATE:]`) con etiquetas think, sin clics accidentales.
- Abstención ante objetivos ausentes (refusal) para evitar clics falsos.
- Cancelación por voz y cumplimiento de espera silenciosa (`QUIET_HOLD`) durante la ejecución.
- Modos de servicio diferenciados: `action_only` (más rápido) y `reasoning` (con traza de pensamiento).
- Integración en una pila de tres carriles ("Frontier 3-Lane Stack") junto a otros modelos de voz y affordance.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de tareas de escritorio en Ubuntu: el modelo puede cerrar ventanas, arrastrar elementos y operar controles de interfaz en pasos discretos; en la demo publicada cierra una terminal en 4 pasos de motor y entra en `QUIET_HOLD`.
- Agentes GUI supervisados para soporte remoto: con 93,3 % de acierto en primer clic a 1080p y abstención del 98-100 % cuando el objetivo no existe, es adecuado para asistir a un operador humano que confirma cada acción.
- Edición gráfica y líneas de tiempo: la calibración de arrastre alcanza el 81,67 % de exactitud en `CleanDrag v1` y el 100 % en lienzo de GIMP y scrubbers de línea de tiempo, útil para automatizar gestos precisos en herramientas creativas.
- Tutor visual en pantalla: el modo `[ANNOTATE:]` resalta regiones antes de actuar (93,3 % / 91,7 % de acierto de caja, 0 % de clics accidentales), aplicable a guías interactivas y onboarding de software.
- Control por voz con interrupción: la cancelación por voz a mitad de arrastre (90 % / 88 %) y el cumplimiento de espera silenciosa (100 %) permiten integrarlo en asistentes de escritorio con micrófono real.
- Evaluación de agentes de navegador: con 76,04 % en `ComponentBench v1_96` y mediana de 5,46 s (2,83× más rápido que v0.1), sirve como política motora en pipelines de test de interfaces web.
- Investigación en políticas motoras: la publicación de pesos, demos sin cortes y métricas reproducibles lo hace apto como línea base para estudiar control de escritorio en tiempo real.

## Benchmarks y rendimiento

| Benchmark | v0.1-pre-alpha | OpenSkydive-9B-v0.2 | Delta |
|---|---:|---:|---:|
| OSWorld Holdout-60 (Frontier 3-Lane Stack) | 29,17 % | 40,00 % (24/60, 0 errs, 125,4 ms) | +10,83 pts |
| OSWorld Holdout-60 (mismo arnés, plano) | 29,17 % (18/60) | 33,33 % (20/60, 0 errs, 149,5 ms) | +4,16 pts |
| ComponentBench v1_96 (96 tareas UI) | 65,62 % (mediana 15,47 s) | 76,04 % (mediana 5,46 s) | +10,42 pts (2,83× más rápido) |
| CleanDrag v1 (120 arrastres) | 30,83 % / 28,33 % | 81,67 % / 81,67 % | +50,84 pts |
| Primer clic en Ubuntu 1080p (N=3, 51 ensayos) | 72,5 % | 93,3 % | +20,8 pts |
| Arrastre diagonal continuo 1080p | 50,0 % (0/3) | 100,0 % (3/3) | +50,0 pts |
| `[ANNOTATE:]` tutor en pantalla | 0,0 % | 93,3 % / 91,7 % | +92,5 pts |
| Target-Absent Refusal-50 | 26,0 % | 98,0 % / 100,0 % | +73,0 pts |
| Voice Wait / Quiet Hold | 75,0 % | 100,0 % / 100,0 % | +25,0 pts |
| Mid-Drag Voice Abort | 20,0 % | 90,0 % / 88,0 % | +69,0 pts |
| OSWorld-G Refined — Dense K=880 (564) | 34,22 % / 33,87 % | 37,94 % / 39,89 % (43,73 % G-only) | +4,70 pts |
| OSWorld-G Refined — 2-Look Fovea (564) | 50,00 % | 52,84 % / 54,96 % (86,9 % crop recall) | +3,90 pts |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92 % / 83,82 % | 72,91 % / 72,41 % (83,82 % 2f) | +0,74 pts |
| ScreenSpot-Pro Full (1.581, 2-Look s1=1) | 45,79 % | 41,37 % / 39,47 % (media 40,42 %) | -5,37 pts |

Rendimiento de servicio declarado: 111,7 ms p50 (9,0 Hz) en `action_only` y 129,6 ms p50 (7,7 Hz) en `reasoning` sobre RTX PRO 6000 Blackwell Max-Q. La model card reconoce explícitamente la caída en ScreenSpot-Pro como un compromiso honesto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (19,4 GB) no permite inferir la huella de pesos ni de VRAM, y la model card no publica cifras por cuantización.
- GPU de referencia en las mediciones: NVIDIA RTX PRO 6000 Blackwell Max-Q (111,7-129,6 ms p50 según modo).
- Otras GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; no se han publicado requisitos mínimos.
- Opciones de despliegue: `transformers` (librería declarada) y `endpoints_compatible` según los tags de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,0 Hz en `action_only` y 7,7 Hz en `reasoning` con el modo denso `K=880` y caché KV `paged_fp8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-v0.2 | no disponible | no disponible | OSWorld Holdout-60 33,33 % plano / 40,00 % stack; ComponentBench 76,04 % | other (CC-BY-4.0 + MIT) | Pesos abiertos en Hugging Face |
| OpenSkydive-9B-v0.1-pre-alpha | no disponible | no disponible | OSWorld Holdout-60 29,17 %; ComponentBench 65,62 % | other | Pesos abiertos en Hugging Face |
| LumineResearch/Lumine2 (modelo base) | no disponible | no disponible | no disponible | no disponible | Referenciado como base en Hugging Face |

No se dispone de datos de otros modelos de control de escritorio comparables en la información proporcionada.

## Limitaciones y advertencias

- Etiqueta `research-preview`: la propia model card recomienda operación supervisada y desaconseja la ejecución desatendida en escritorio.
- Regresión en ScreenSpot-Pro: cae 5,37 puntos respecto a v0.1-pre-alpha (41,37 % / 39,47 % frente a 45,79 %).
- Licencia `other` con nombre compuesto (`research-preview-upstream-lumine2-ccby4-mit`): hay que verificar las condiciones exactas del upstream Lumine2 antes de uso comercial, pese a que la model card declara datos de post-entrenamiento seguros para uso comercial.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingües.
- Longitud de contexto no disponible, lo que impide planificar tareas de agente con historiales largos.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; la abstención del 98-100 % en objetivos ausentes mitiga los clics falsos, pero no se han publicado evaluaciones de sesgo.
- Las métricas de OSWorld Holdout-60 son sobre 60 tareas, con N=3 en varios ensayos en vivo, por lo que la varianza estadística es apreciable.
- El modo por defecto desactiva el enrutador (`DISABLE_ROUTER=1`); no se documenta el comportamiento ni el rendimiento con el enrutador activo.

## Enlaces

- Hugging Face: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.2
- Versión previa: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.1-pre-alpha
- Modelo base: LumineResearch/Lumine2 (referenciado en la model card; sin URL directa en la información disponible)
- Demos incluidas en el repositorio: `demos/v01_vs_v02_live_diagonal_drag_1x.mp4`, `demos/v01_vs_v02_live_tutor_then_act_1x.mp4`, `demos/v02_affordance40_real_mic_close_terminal_1x.mp4` (y sus contact sheets y ficheros de telemetría JSON)
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
