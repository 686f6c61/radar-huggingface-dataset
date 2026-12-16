# learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s43-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s43-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), un modelo de visión-lenguaje-acción (VLA) de 3.000 millones de parámetros. El modelo está especializado en una tarea concreta: coger un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha, en el contexto de un experimento comparativo entre las variantes de datos POSCO v6 (TP, MP y GRP).

El autor, `learner1119`, ha realizado un ajuste fino sobre datos sintéticos generados en MuJoCo (variante "GRP loose v6"), en los que las trayectorias de movimiento se perturban con una banda gaussiana (sigma de 0,15 rad, escala de longitud de 1 s) excepto durante el cierre y la apertura de la mano, de modo que la pose de agarre varía entre episodios. El entrenamiento se ejecutó durante 50.000 pasos con un único NVIDIA B200, con el VLM congelado y guardando un checkpoint cada 10.000 pasos.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para estudiar la robustez al ruido en datos de imitación. La información pública disponible es muy limitada (sin licencia, sin idiomas declarados y con cero descargas), por lo que debe tratarse como un experimento de laboratorio más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA de NVIDIA, base `nvidia/GR00T-N1.7-3B`): VLM congelado + cabezal de política de difusión para acciones |
| Parámetros totales | 3.000 millones (según el modelo base GR00T-N1.7-3B; no se detalla en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo activo + 20 articulaciones de la mano activa, objetivos absolutos de articulación |
| Horizonte de acción | 30 pasos |
| Tamaño del repositorio | 12,6 GB |
| Semilla y pasos | semilla 43, 50.000 pasos, checkpoint cada 10.000 |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un modelo de visión-lenguaje-acción que combina un modelo de visión-lenguaje congelado con un cabezal de política que predice secuencias de acciones (horizonte 30) condicionadas por observaciones visuales y el estado articular. En este ajuste fino el VLM se mantiene congelado y solo se entrena el cabezal de acción, con una tasa de aprendizaje de 1e-4 y un tamaño de lote de 32.

Los datos de entrenamiento son episodios sintéticos de MuJoCo de la variante MP_MuJoCo_GRP loose v6: los episodios MP v6 se ejecutan con una banda de trayectoria gaussiana aleatoria (sigma 0,15 rad, escala de longitud 1 s) aplicada en todo el episodio salvo durante el cierre y la apertura de la mano. La pose de agarre varía por episodio (apertura de palma medida en el agarre de aproximadamente 1 a 2 cm) y solo se conservan los episodios que terminan limpiamente. La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`). Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras son la de cabeza y la de muñeca activa (render de MuJoCo). La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` en `meta/` del dataset.

## Capacidades

- Política de imitación de una sola tarea: mueve el brazo y la mano derechos (27 articulaciones en total) para agarrar un saggar cuadrado y colocarlo sobre la bandeja derecha.
- Predicción de acciones en espacio articular absoluto con horizonte de 30 pasos.
- Condicionamiento multimodal: utiliza imágenes de la cámara de cabeza y de la muñeca activa, además del estado articular actual.
- Robustez a variaciones de trayectoria y de pose de agarre gracias al entrenamiento con banda gaussiana (sigma 0,15 rad) y poses de agarre variables.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe: es un modelo de control motor, no un asistente conversacional.

## Casos de uso

- Investigación en imitación robótica: sirve como punto de comparación entre las variantes de datos POSCO v6 (TP, MP y GRP) para medir el efecto del ruido gaussiano en la trayectoria sobre la tasa de éxito de la tarea.
- Evaluación de robustez al dominio sim-a-real: entrenado con episodios de MuJoCo y layouts reales, permite estudiar la transferencia desde simulación a un entorno físico con 10 layouts reales reservados por tarea.
- Manipulación de precisión con mano articulada: el espacio joint27 (7 del brazo + 20 de la mano) permite probar estrategias de agarre con apertura de palma variable (1-2 cm) en objetos de geometría rígida como un saggar.
- Reproducción de experimentos: la configuración, la semilla (43) y el plan de checkpoints cada 10.000 pasos permiten replicar el ajuste fino en un único B200.
- Generación de datos sintéticos de referencia: los episodios GRP loose v6 pueden usarse como baseline para entrenar políticas más generales o para aumentar datasets de manipulación.
- Benchmark interno de políticas VLA: al estar construido sobre GR00T N1.7-3B, permite comparar el rendimiento del cabezal ajustado frente al modelo base en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,6 GB, por lo que la inferencia en precisión completa (bf16/fp16) de un modelo de 3.000 millones de parámetros requiere del orden de 6-8 GB de pesos más el estado de la política y los buffers de imagen; no se especifica la memoria total necesaria.
- GPU recomendadas: el entrenamiento se realizó en un NVIDIA B200; para inferencia se espera que funcione en GPU de datacenter (A100, H100, B200) y probablemente en GPU de consumo con suficiente VRAM, aunque el autor no lo documenta.
- Cabe en GPU de consumo: no disponible (no confirmado por el autor).
- Opciones de despliegue: no disponible; al ser un checkpoint de GR00T N1.7, el despliegue previsible pasa por el stack de NVIDIA GR00T/Isaac, no por vLLM, llama.cpp ni Ollama, que no aplican a modelos VLA de control.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s43-50k | 3.000 M (base GR00T N1.7-3B) | no disponible | Política de una tarea (saggar cuadrado, brazo derecho) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3.000 M | no disponible | VLA generalista | no disponible | Hugging Face (modelo base) |
| Otras variantes POSCO v6 (TP, MP) | no disponible | no disponible | Misma tarea, distinto esquema de datos | no disponible | no disponible en la información proporcionada |

La comparación cuantitativa de rendimiento entre estas variantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos; cualquier uso fuera del saggar cuadrado y la bandeja derecha requiere reentrenamiento.
- Entrenado principalmente con datos sintéticos de MuJoCo; el rendimiento en el mundo real no está documentado y solo se reservan 10 layouts reales por tarea para evaluación.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue.
- Cero descargas y cero likes: no hay evidencia pública de validación por parte de terceros.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; en un modelo de control motor estos riesgos se traducen en fallos de agarre o colisiones, no en texto incorrecto.
- El VLM está congelado durante el ajuste fino, lo que limita la adaptación de la comprensión visual a entornos nuevos.
- No se documentan requisitos de hardware, latencia ni procedimiento de despliegue, lo que dificulta la reproducción en producción.
- El nombre del repositorio incluye la variante "grp-loose" y la semilla 43; no hay garantía de que otros checkpoints del mismo experimento se comporten igual.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s43-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
