# Datawhale/mindscape-bookmark-force-vla

## Resumen

`Datawhale/mindscape-bookmark-force-vla` es un paquete de checkpoints de política VLA (Vision-Language-Action) basados en la arquitectura π₀.₅, publicados por el equipo Embodied+ de Datawhale en el marco del hackathon DDC 2026. El modelo resuelve una tarea robótica concreta: controlar un brazo AIRBOT P7 con pinza G2P para pintar a la acuarela sobre un marcapáginas, incluyendo manipulación de tinta, alineación de pincel y trazos de bambú y sol. Se distribuye en dos variantes: una política visual de 7 grados de libertad (DoF) que consume únicamente RGB, y una política "force-aware" de 14 dimensiones que además integra lecturas de fuerza/par de 6 ejes y un flag de contacto.

La relevancia del paquete es doble: por un lado, demuestra un pipeline completo de VLA con control de fuerza y control de admitancia a 500 Hz sobre hardware real (AIRBOT P7 + G2P + RDK S600); por otro, incluye assets 3D (URDF, mallas STL, escenas USD de Isaac Sim 5.1 y MuJoCo) que permiten reproducir la simulación sin depender de recursos externos. El repositorio ocupa 19,1 GB e incluye vídeos de showcase, informes cuantitativos y código de inferencia para `lerobot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (PI05Policy, `lerobot`), política visuomotora VLA con entrada RGB y estado proprioceptivo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (prompts de habilidad en inglés, 4 skills) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `policy_preprocessor*.safetensors`, `policy_postprocessor*.safetensors`) |

## Arquitectura y entrenamiento

El paquete contiene dos checkpoints completos de `PI05Policy` de la librería `lerobot`, cada uno con `config.json`, pesos safetensors y preprocesadores/postprocesadores propios. La variante `pi05_ab_v2_full` (step 008000) recibe dos cámaras RGB de 3×224×224 (`observation.images.top` y `observation.images.wrist`) más un estado de 7 dimensiones (`j1..j7`) y produce 7 acciones de posición articular (`q_target[1..7]`). Se entrenó con 399 trayectorias y 34 434 frames durante 8 000 pasos con batch size 24. La variante `pi05_force_v1` (step 004000) amplía la observación a 14 dimensiones añadiendo fuerza/par de 6 ejes y un flag de contacto, y produce 8 acciones: 7 de posición articular más un objetivo de fuerza en Z (`fz_target`). Se entrenó 4 000 pasos con batch size 24 sobre trayectorias etiquetadas con fuerza.

Ninguna de las dos políticas consume canal de profundidad en inferencia: la compensación de altura y tilt del papel en el robot real se realiza mediante calibración de plano Z con 3 o 5 puntos usando el sensor F/T de 6 ejes, no con mapas de profundidad. El control de fuerza se implementa con un bucle interno híbrido de admitancia en Z a 500 Hz. El paquete incluye además un bundle de assets 3D de aproximadamente 223 MB (URDF oficial de AIRBOT P7, mallas STL de la pinza G2P, escena USD de un estudio chino de nogal para Isaac Sim, sensor RealSense D455 y texturas HDR).

## Capacidades

- Generación de acciones de control para un brazo robótico de 7 DoF a partir de observaciones visuales RGB de dos cámaras.
- Control de fuerza consciente del contacto: la variante `pi05_force_v1` integra fuerza/par de 6 ejes y un flag de contacto, y emite un objetivo de fuerza en Z junto con las posiciones articulares.
- Ejecución de 4 habilidades condicionadas por prompt en inglés: `skill_b1_align` ("align brush to bookmark start position"), `skill_b2_dip` ("dip brush into black ink well"), `skill_a2_sun` ("paint red sun on the bookmark") y `skill_a1_bamboo` ("paint bamboo stalk on the bookmark").
- Manipulación de precisión con pincel: inmersión en tintero, alineación con el marcapáginas y trazos sobre papel.
- Control de admitancia en Z a 500 Hz para evitar sobrepresión y colisiones durante el contacto.
- Capacidad de generalización ante perturbaciones visuales: la variante visual reporta éxito del 40,0 % al 100,0 % en perturbaciones no vistas de marcapáginas y paleta.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni razonamiento textual; el modelo es una política de acción, no un modelo de lenguaje conversacional.

## Casos de uso

- Pintura robótica de precisión sobre papel: el modelo ejecuta la secuencia completa de alineación de pincel, inmersión en tinta y trazo sobre el marcapáginas; la variante `pi05_force_v1` completa las 7 etapas encadenadas con 0 sobrepresiones y 0 colisiones, lo que la hace adecuada para tareas de contacto delicado.
- Manipulación con control de fuerza en entornos de contacto: el bucle de admitancia en Z a 500 Hz y la entrada de fuerza/par de 6 ejes permiten usar el modelo en tareas donde la presión sobre el objeto debe regularse (pintura, pulido, inserción), no solo en posicionamiento libre.
- Reproducción en simulación con MuJoCo e Isaac Sim: el bundle `assets_3d/` incluye URDF, mallas STL y escenas USD listas para reproducir la simulación de alta fidelidad sin recursos externos, útil para validar políticas antes de desplegar en hardware.
- Investigación en VLA visuomotora: los dos checkpoints permiten comparar una política puramente visual de 7 DoF frente a una política force-aware de 14 dimensiones sobre la misma tarea, con métricas publicadas (13,2–15,5 ms/step en la visual; 32,9 ms/step en la force-aware con error XY de 0,08 mm en la ruta A).
- Pintura de gran formato con desplazamiento de paleta: la ruta A documentada cubre un lienzo de 300×225 mm con 7 417 trazos y un desplazamiento de paleta de (+6, −5) mm, lo que sirve como caso de generalización ante cambios de posición de los útiles.
- Docencia y tutoriales de robótica encarnada: el paquete se acompaña de un capítulo completo del tutorial Every-Embodied de Datawhale (capítulo 06, #23) con código autónomo, pensado para que estudiantes reproduzcan el pipeline de Force-VLA y control de admitancia.
- Sustitución de sensores en el montaje real: al consumir solo RGB, el modelo es compatible con 2× Intel RealSense D435i (cámara superior y de muñeca) como alternativa a las Orbbec Gemini 336L usadas en el montaje original, lo que facilita réplicas con hardware más común.

## Benchmarks y rendimiento

| Metrica | pi05_ab_v2_full (7-DoF visual) | pi05_force_v1 (14-D force-aware) |
|---|---|---|
| Éxito ante perturbación no vista de marcapáginas/paleta | 40,0 % → 100,0 % | no disponible |
| Rollout encadenado de 7 etapas | no disponible | 7/7 etapas OK, 0 sobrepresiones, 0 colisiones |
| Error XY en ruta A con desplazamiento de paleta (+6, −5) mm | no disponible | 0,08 mm (PASS) |
| Latencia por paso | 13,2–15,5 ms/step | 32,9 ms/step |
| Trayectorias / frames de entrenamiento | 399 / 34 434 | no disponible (4 000 pasos, bs=24) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las reportadas por el autor para la tarea robótica específica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El repositorio completo ocupa 19,1 GB, pero ese tamaño incluye assets 3D, vídeos e informes; el tamaño de cada checkpoint no se detalla.
- GPU recomendadas: no se especifican modelos concretos. El código de ejemplo usa `PI05Policy.from_pretrained(...).to("cuda")`, por lo que se asume una GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en RTX 4090 u otras.
- Opciones de despliegue: inferencia con `lerobot` en Python (`PI05Policy` + `make_pre_post_processors`); servidores HTTP incluidos en el repositorio fuente (`pi05_policy_server.py` y `pi05_force_policy_server.py`); calibración de plano Z (`z_plane_calibration.py`) y bucle de admitancia a 500 Hz en el directorio `vla_force/` del repositorio GitHub.
- Latencia y throughput: 13,2–15,5 ms/step para la política visual y 32,9 ms/step para la force-aware, según los datos del autor.
- Hardware de robot asociado: AIRBOT P7 con pinza G2P y kit RDK S600; cámaras Orbbec Gemini 336L en el montaje original o 2× Intel RealSense D435i como alternativa.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Datawhale/mindscape-bookmark-force-vla` (pi05_ab_v2_full) | VLA π₀.₅ visual 7-DoF | 2× RGB 3×224×224 + estado 7 | 7 acciones articulares | Apache 2.0 | Hugging Face + GitHub |
| `Datawhale/mindscape-bookmark-force-vla` (pi05_force_v1) | VLA π₀.₅ force-aware 14-D | 2× RGB + estado 14 (incl. F/T 6 ejes + contacto) | 7 articulares + fz_target | Apache 2.0 | Hugging Face + GitHub |
| π₀.₅ base (`lerobot` PI05Policy) | VLA genérica | RGB + estado | acciones | según distribución de `lerobot` | `lerobot` |
| Otros VLA robóticos (p. ej. familias π₀, OpenVLA) | VLA | RGB + estado | acciones | variable | variable |

No se dispone de datos de benchmarks comparativos con otros modelos VLA en la información proporcionada; la comparativa se limita a las características estructurales.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (pintura de marcapáginas con AIRBOT P7 + G2P) y en 4 habilidades concretas condicionadas por prompt; no es un VLA generalista.
- Los prompts de habilidad están en inglés y son fijos; no se documenta soporte multilingüe ni comprensión de instrucciones abiertas.
- La política visual (`pi05_ab_v2_full`) no incorpora información de fuerza; para tareas de contacto delicado es preferible la variante force-aware, que a su vez tiene mayor latencia (32,9 ms/step frente a 13,2–15,5 ms/step).
- No consume profundidad: la compensación de altura y tilt del papel depende de calibración externa con sensor F/T (3 o 5 puntos), lo que añade un paso de puesta a punto en el robot real.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto en el sentido de modelos de lenguaje, al tratarse de una política de acción; no obstante, el éxito reportado del 100 % corresponde a perturbaciones concretas y no garantiza generalización a otros objetos o entornos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de hardware y assets de terceros (AIRBOT P7, pinza G2P, RealSense/Orbbec, Isaac Sim) cuyas licencias deben verificarse por separado.
- El repositorio incluye vídeos de showcase y assets 3D que inflan el tamaño a 19,1 GB; para descargar solo los checkpoints conviene usar el filtro `--include` documentado.
- No se han publicado resultados de benchmarks estándar ni métricas de robustez fuera de la tarea descrita.

## Enlaces

- Hugging Face: https://huggingface.co/Datawhale/mindscape-bookmark-force-vla
- GitHub del proyecto: https://github.com/Ethan-Chen-plus/ddc2026-mindscape-bookmark
- Tutorial Every-Embodied (capítulo 06, #23): https://github.com/datawhalechina/every-embodied/tree/main/06-%E7%AD%96%E7%95%A5%E6%8A%93%E5%8F%96%E6%88%96%E6%8A%93%E5%8F%96VLA/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A7%E5%88%B6%E3%80%81VLA%E3%80%81VLM/23-Force-VLA%E6%B0%B4%E5%A2%A8%E7%BB%98%E7%94%BB%E4%B8%8E%E5%AF%BC%E7%BA%B3%E5%8A%9B%E6%8E%A7%E5%AE%9E%E6%88%98
- Demo web interactiva: https://ethan-chen-plus.github.io/ddc2026-mindscape-bookmark/
