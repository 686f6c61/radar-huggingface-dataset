# INSAIT-Institute/ARP-1B-DynBump

## Resumen

ARP-1B-DynBump es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el INSAIT Institute y presentado en el artículo "Asynchronous Reasoning and Control for Efficient Robot Manipulation" (arXiv:2611.05155). Se trata de un modelo de 1B de parámetros (212,8 millones reales en safetensors) construido sobre el backbone InternVL3.5-1B, al que se añade un experto de acción basado en flow matching. Su particularidad es la inferencia asíncrona: el experto de acción consume fotogramas frescos de cámara mientras la memoria del VLM permanece desactualizada, lo que permite al brazo robótico reaccionar a cambios imprevistos en la escena.

El checkpoint corresponde específicamente al experimento Dyn-Bump del artículo, donde el objeto objetivo es desviado de su trayectoria a mitad del alcance. Gracias a esa lectura asíncrona de la imagen, el brazo puede girar y seguir el objeto, alcanzando un 44,7% de éxito frente al 12,7% de una variante tipo π0 sin entrada visual fresca en el experto de acción.

Es un modelo de nicho, orientado a investigación en manipulación robótica y no a uso conversacional general. Su relevancia actual radica en que demuestra que desacoplar la latencia del razonamiento visual-lenguaje del bucle de control mejora la robustez ante dinámicas imprevistas, un problema abierto en los sistemas VLA convencionales. El código de carga no está publicado todavía, por lo que el checkpoint no es utilizable de forma autónoma en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: backbone VLM InternVL3.5-1B + experto de acción con flow matching |
| Parametros totales | 212.825.863 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), más norm_stats.json y config.json |

## Arquitectura y entrenamiento

El modelo combina un backbone vision-language InternVL3.5-1B (heredero de la familia InternVL) con un experto de acción separado que genera trayectorias mediante flow matching con 5 pasos de integración. El experto produce chunks de acción de 20 pasos y consume 64 tokens visuales frescos por inferencia, con imágenes de entrada de 256x256 píxeles. La clave arquitectónica es la separación temporal: el VLM razona con una memoria que puede estar desactualizada (latencia de 2 pasos de control, periodo de 5 pasos en la configuración `ours-async_d2`), mientras el experto de acción lee la cámara en cada paso, permitiendo correcciones reactivas.

El entrenamiento se realizó sobre demostraciones sintéticas de grasping en simulación con objetos en movimiento (conjuntos `dyn_track` y `dyn_bump`), durante 30.000 pasos. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La normalización de estados y acciones se realiza por z-score, con parámetros almacenados en `norm_stats.json`.

## Capacidades

- Manipulación robótica visual: genera acciones de brazo a partir de observaciones de cámara de 256x256.
- Seguimiento de objetos dinámicos: el experto de acción reacciona a cambios de trayectoria del objeto en tiempo real gracias a la lectura asíncrona de fotogramas.
- Razonamiento visual-lenguaje heredado del backbone InternVL3.5-1B (comprensión de escena y grounding visual).
- Generación de chunks de acción de 20 pasos mediante flow matching con 5 pasos de integración.
- Inferencia asíncrona configurable: latencia del VLM de 2 pasos de control y periodo de 5 pasos (`d_vlm_steps=2`, `t_vlm_steps=5`).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Investigación en manipulación reactiva: reproducir el experimento Dyn-Bump para estudiar cómo la latencia del VLM afecta al éxito en tareas con objetos que cambian de trayectoria; el checkpoint está pensado exactamente para este escenario.
- Benchmark de políticas VLA asíncronas: comparar el rendimiento de ARP frente a variantes síncronas tipo π0 usando el mismo backbone y datos, como hace el artículo.
- Estudio de desacoplamiento percepción-control: analizar el efecto de los parámetros `d_vlm_steps` y `t_vlm_steps` sobre la robustez del seguimiento en simulación.
- Desarrollo de sistemas de grasping en entornos simulados: servir como punto de partida para entrenar políticas sobre objetos en movimiento con el pipeline de datos `dyn_track`/`dyn_bump`.
- Evaluación de flow matching como experto de acción: comparar la generación de trayectorias por flow matching (5 pasos) frente a alternativas de difusión en tareas de alcance.
- Base para fine-tuning en robótica de investigación: al ser Apache-2.0 y derivar de InternVL3.5-1B, puede adaptarse a nuevos dominios de manipulación una vez publicado el código de carga.

## Benchmarks y rendimiento

Resultados del artículo para Dyn-Bump con un golpe programado en cada episodio (p = 1), sobre 150 episodios:

| Política | Éxito |
|---|---|
| ARP-1B (este checkpoint, asíncrono) | 44,7% (67/150) |
| Baseline tipo π0 (mismo modelo y datos sin entrada de cámara fresca en el experto de acción) | 12,7% (19/150) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 212,8 millones de parámetros y pesos en safetensors (repo de 0,8 GB), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4 GB de VRAM debería bastar, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí (RTX 3060, RTX 4060 o superiores), aunque no está verificado.
- Opciones de despliegue: no disponible; la carga requiere el código ARP, que aún no se ha publicado ("coming soon").
- Latencia y throughput estimados: no disponibles; la configuración asíncrona del artículo fija latencia de 2 pasos de control y periodo de 5 pasos, pero no se traducen a milisegundos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARP-1B-DynBump | 212,8 M (backbone 1B) | no disponible | VLA asíncrona para manipulación | Apache-2.0 | Pesos publicados; código pendiente |
| Baseline tipo π0 (en el artículo) | mismo backbone y datos | no disponible | VLA síncrona | no disponible | Referencia interna del paper |
| OpenGVLab/InternVL3_5-1B | 1B | no disponible | VLM generalista | Apache-2.0 | Público en Hugging Face |

No se dispone de datos de benchmarks comunes entre estos modelos más allá de la comparación interna del artículo (44,7% frente a 12,7% en Dyn-Bump).

## Limitaciones y advertencias

- El código de carga no está publicado; el checkpoint no puede utilizarse de forma autónoma actualmente.
- Entrenado exclusivamente en simulación con objetos en movimiento; no hay evidencia de transferencia a robots reales.
- Rendimiento absoluto moderado: 44,7% de éxito en Dyn-Bump, lejos de una política fiable para producción.
- Especializado en una única tarea (seguimiento y alcance de objetos dinámicos); no es un modelo generalista.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe; al ser un modelo de acción, el riesgo relevante es de fallo físico en el robot.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del backbone InternVL3.5-1B (también Apache-2.0) debe respetarse.
- No hay información sobre cuantizaciones soportadas ni sobre el formato de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/INSAIT-Institute/ARP-1B-DynBump
- Artículo: https://arxiv.org/abs/2611.05155
- Página del proyecto: https://arp.insait.ai
- Colección ARP: https://huggingface.co/collections/INSAIT-Institute/arp-asynchronous-reasoning-and-control-6b13dd721608b0905bcad663
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B
- Código: no disponible (anunciado como "coming soon")
