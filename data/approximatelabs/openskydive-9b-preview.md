# approximatelabs/OpenSkydive-9B-preview

## Resumen

OpenSkydive-9B-preview es un modelo vision-language orientado a computer-use y control de escritorio en tiempo real, desarrollado por approximatelabs. Se presenta como un "motor de política motora" (motor policy) de pesos abiertos que consume capturas de pantalla y texto para emitir acciones de ratón y teclado (clics, arrastres continuos, anotaciones en pantalla) sobre escritorios Ubuntu. Su problema objetivo es la automatización fiable de interfaces gráficas: clics precisos, arrastres sostenidos, abstención cuando el objetivo no existe y control por voz.

El checkpoint publicado aquí es un preview canónico (`v0.2`) que parte de `LumineResearch/Lumine2` y del baseline congelado `approximatelabs/OpenSkydive-9B-v0.1-pre-alpha`. El autor declara mejoras sustanciales frente a `v0.1-pre-alpha` en arrastre continuo, anotaciones en pantalla, abstención ante objetivos ausentes y aborto por voz a mitad de arrastre, además de ganancias en `ComponentBench v1_96` y `OSWorld Holdout-60`. El modo de servicio por defecto es denso (`K=880`, `DISABLE_ROUTER=1`) con caché KV `paged_fp8`, con latencias declaradas de 111,7 ms p50 en modo `action_only` y 129,6 ms p50 en modo `reasoning` sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q.

La relevancia actual reside en que se distribuye como research preview con datos de post-entrenamiento declarados 100 % comercialmente seguros (`CC-BY-4.0` + `MIT`) y sin fuga de datos de entrenamiento de OSWorld, lo que lo hace evaluable para investigación en agentes GUI, aunque el propio autor recomienda supervisión humana y desaconseja la ejecución desatendida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en los tags de Hugging Face; el autor no describe la arquitectura en la model card) |
| Parámetros totales | no disponible (el nombre del repositorio indica 9B; el recuento de parámetros de Hugging Face figura como no verificado) |
| Parámetros activos | no disponible (se menciona un router con modo denso `K=880` y `DISABLE_ROUTER=1`, sin cifras de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se menciona caché KV en `paged_fp8`, no cuantizaciones de pesos) |
| Idiomas soportados | no disponible |
| Licencia | `other` — `research-preview-upstream-lumine2-ccby4-mit` |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repositorio 19,4 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo: no se indica si es un transformer denso, un MoE o una variante híbrida. Los tags de Hugging Face incluyen `qwen3_5`, lo que sugiere una base de la familia Qwen 3.5, y el pipeline es `image-text-to-text`, coherente con un modelo visión-lenguaje que recibe imagen de pantalla y texto. El autor menciona un router con un modo denso `K=880` seleccionable mediante `DISABLE_ROUTER=1`, lo que implica algún mecanismo de enrutamiento o selección de expertos/cabezas, pero sin especificar su naturaleza ni el número de parámetros activos.

El modelo es un fine-tune sobre `LumineResearch/Lumine2` y sobre el baseline propio `approximatelabs/OpenSkydive-9B-v0.1-pre-alpha`. El autor declara que los datos de post-entrenamiento son 100 % comercialmente seguros (`CC-BY-4.0` + `MIT`) y que no hay fuga de datos de entrenamiento de OSWorld (`0/369` verificados contra el digest canónico de OSWorld-369). No se publican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Como innovaciones destacables, la model card cita un modo de servicio denso con caché KV `paged_fp8`, un "2-Look Fovea" para grounding visual (recorte y segunda mirada) y un "Frontier 3-Lane Stack" para la evaluación de OSWorld.

## Capacidades

- Control de escritorio en tiempo real: emisión de acciones de ratón y teclado (clics, arrastres continuos, movimientos diagonales) sobre escritorios Ubuntu 1080p.
- Arrastre continuo calibrado: `CleanDrag v1` con 81,67 % de exactitud y 12,8 px de error medio, y 100 % en lienzo de GIMP y scrubbers de línea de tiempo.
- Anotaciones en pantalla en vivo: emisión de etiquetas `[ANNOTATE:]` con 93,3 % / 91,7 % de acierto y 0 % de clics accidentales.
- Abstención ante objetivo ausente: 98 % / 100 % de no-falso-clic en `Target-Absent Refusal-50`.
- Control por voz: cumplimiento de espera/silencio del 100 % y aborto por voz a mitad de arrastre del 90 % / 88 %.
- Razonamiento multimodal de pantalla: modos `action_only` y `reasoning`, con latencias p50 de 111,7 ms y 129,6 ms respectivamente.
- Grounding visual: `OSWorld-G` refinado (37,94 % / 39,89 % en denso `K=880`; 52,84 % / 54,96 % con 2-Look Fovea), `GroundCUA` MIT Click 72,91 % y `ScreenSpot-Pro` 41,37 % / 39,47 %.
- Capacidad conversacional: el pipeline y los tags incluyen `conversational`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: sí, evaluado en `ComponentBench v1_96` (76,04 %) y `OSWorld Holdout-60` (33,33 % en harness plano, 40,00 % con el Frontier 3-Lane Stack).
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas de escritorio supervisadas: el modelo puede ejecutar secuencias de clic y arrastre sobre Ubuntu 1080p con 93,3 % de acierto en primer clic y 100 % en arrastre diagonal continuo, adecuado para operaciones repetitivas de edición gráfica o gestión de ventanas con un operador humano vigilando.
- Tutor visual en pantalla: gracias a la emisión de etiquetas `[ANNOTATE:]` con 0 % de clics accidentales, sirve para señalar elementos de la interfaz al usuario en herramientas de soporte o formación sin riesgo de accionar controles por error.
- Agentes GUI de navegador: con 76,04 % en `ComponentBench v1_96` y un tiempo mediano de 5,46 s por tarea, es viable para flujos de rellenado de formularios y navegación multi-paso en entornos controlados.
- Automatización con control por voz: el 100 % de cumplimiento de espera/silencio y el 90 % de aborto a mitad de arrastre permiten integrarlo en asistentes de accesibilidad donde el usuario dicta y puede cancelar una acción en curso.
- Edición de imagen y línea de tiempo: el 100 % en lienzo de GIMP y scrubbers de línea de tiempo lo hace apto para arrastres precisos en herramientas de edición, donde el error de 12,8 px es aceptable para selecciones y recortes.
- Investigación en agentes computer-use: al declararse sin fuga de OSWorld y con datos de post-entrenamiento comercialmente seguros, es un candidato para reproducir experimentos de política motora y comparar contra otros modelos en el benchmark de 62 modelos del autor.
- Detección de objetivos ausentes en pipelines de automatización: el 98-100 % de abstención en `Target-Absent Refusal-50` permite usarlo como capa de seguridad que no actúa cuando el elemento esperado no está en pantalla.

## Benchmarks y rendimiento

| Benchmark / capacidad | v0.1-pre-alpha | OpenSkydive-9B-v0.2 | Delta |
|---|---:|---:|---:|
| OSWorld Holdout-60 (Frontier 3-Lane Stack) | 29,17 % | 40,00 % (24/60, 0 errores, 125,4 ms) | +10,83 pts |
| OSWorld Holdout-60 (harness plano) | 29,17 % (18/60) | 33,33 % (20/60, 0 errores, 149,5 ms) | +4,16 pts |
| ComponentBench v1_96 (96 tareas de UI) | 65,62 % (63/96, mediana 15,47 s) | 76,04 % (73/96, mediana 5,46 s) | +10,42 pts (2,83× más rápido) |
| CleanDrag v1 (120 arrastres) | 30,83 % / 28,33 % (56,4 px error) | 81,67 % / 81,67 % (12,8 px error) | +50,84 pts |
| Primer clic en Ubuntu 1080p (N=3, 51 ensayos) | 72,5 % | 93,3 % (90 %, 100 %, 90 %) | +20,8 pts |
| Arrastre diagonal continuo 1080p | 50,0 % (0/3) | 100,0 % (3/3) | +50,0 pts |
| `[ANNOTATE:]` Screen Tutor | 0,0 % | 93,3 % / 91,7 % (100 % tag, 0 % clic) | +92,5 pts |
| Target-Absent Refusal-50 | 26,0 % | 98,0 % / 100,0 % | +73,0 pts |
| Cumplimiento de espera/silencio por voz | 75,0 % | 100,0 % / 100,0 % | +25,0 pts |
| Aborto por voz a mitad de arrastre | 20,0 % | 90,0 % / 88,0 % | +69,0 pts |
| OSWorld-G refinado, denso K=880 (564) | 34,22 % / 33,87 % | 37,94 % / 39,89 % (43,73 % solo G) | +4,70 pts |
| OSWorld-G refinado, 2-Look Fovea (564) | 50,00 % | 52,84 % / 54,96 % (86,9 % recall de recorte) | +3,90 pts |
| GroundCUA MIT Click (203) / 2-Frame (68) | 71,92 % / 83,82 % | 72,91 % / 72,41 % (83,82 % 2f) | +0,74 pts |
| ScreenSpot-Pro completo (1.581, 2-Look s1=1) | 45,79 % | 41,37 % / 39,47 % (media 40,42 %) | -5,37 pts (trade-off declarado) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. El autor indica que todas las cifras se midieron en evaluaciones held-out y escritorios Ubuntu 22.04 KVM en vivo, con dos réplicas independientes reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 19,4 GB en safetensors; el autor no publica estimaciones de VRAM por cuantización.
- GPU de referencia declarada: NVIDIA RTX PRO 6000 Blackwell Max-Q, con 111,7 ms p50 (9,0 Hz) en modo `action_only` y 129,6 ms p50 (7,7 Hz) en modo `reasoning`.
- GPU recomendadas adicionales: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se confirma ni descarta que quepa en RTX 4090 u otras).
- Opciones de despliegue: el autor indica servicio con modo denso `K=880` (`DISABLE_ROUTER=1`) y caché KV `paged_fp8`; la librería es `transformers` y el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,0 Hz en `action_only` y 7,7 Hz en `reasoning` sobre la GPU de referencia; las evaluaciones de OSWorld reportan 125,4 ms y 149,5 ms por acción según el harness.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-v0.2 (este) | 9B según nombre del repo (no verificado) | no disponible | OSWorld Holdout-60 33,33-40,00 %; ComponentBench 76,04 % | `research-preview-upstream-lumine2-ccby4-mit` | Hugging Face, preview canónico |
| OpenSkydive-9B-v0.1-pre-alpha | 9B según nombre del repo | no disponible | OSWorld Holdout-60 29,17 %; ComponentBench 65,62 % | no disponible | Hugging Face, baseline congelado |
| LumineResearch/Lumine2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de otros modelos de computer-use comparables en la información proporcionada, por lo que la comparativa se limita a los checkpoints de la propia familia OpenSkydive y su base Lumine2.

## Limitaciones y advertencias

- Es un research preview: el autor recomienda explícitamente operación supervisada y desaconseja la ejecución desatendida de escritorio.
- Licencia `other` con nombre `research-preview-upstream-lumine2-ccby4-mit`: las condiciones exactas de uso comercial no están detalladas en la model card y deben verificarse antes de producción.
- Regresión en `ScreenSpot-Pro`: cae de 45,79 % a 41,37 % / 39,47 % frente a `v0.1-pre-alpha`, un trade-off que el propio autor califica de honesto.
- Rendimiento absoluto moderado en OSWorld: 33,33 % en harness plano y 40,00 % con el Frontier 3-Lane Stack, lejos de una fiabilidad de producción sin supervisión.
- Riesgo de alucinación y de falsos clics: aunque la abstención ante objetivo ausente alcanza 98-100 %, no es perfecta y el modelo puede actuar sobre elementos incorrectos en interfaces no vistas.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de escritorio de larga duración sin medir el límite real.
- Arquitectura y parámetros activos no documentados: dificulta estimar coste de inferencia y planificar el despliegue.
- El repositorio es un preview canónico con checkpoints rotativos (`pre-v0.2`, `pre-v0.3`, ...): para reproducibilidad hay que fijar `revision="pre-v0.2"`.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Baseline congelado: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.1-pre-alpha
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Web oficial: https://openskydive.ai
- Benchmarks (62 modelos): https://openskydive.ai/benchmarks/
- Ecosistema abierto (50+ proyectos): https://openskydive.ai/ecosystem/
- Guía de versiones: https://openskydive.ai/which-openskydive/
- GitHub: https://github.com/approximatelabs/OpenSkydive
- Discord: https://discord.gg/c8BhwSZxCK
