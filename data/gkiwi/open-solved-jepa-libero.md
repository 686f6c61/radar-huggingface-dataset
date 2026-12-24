# gkiwi/open-solved-jepa-libero

## Resumen

`gkiwi/open-solved-jepa-libero` es un repositorio de checkpoints entrenados y registros de evaluación derivados del proyecto `vanwayplus/open_solved_jepa`, evaluados sobre las cuatro suites de LIBERO (40 tareas de manipulación robótica). El modelo se enmarca en la familia de arquitecturas JEPA (Joint Embedding Predictive Architecture), orientadas a aprender representaciones latentes del entorno que permitan predecir acciones y dinámicas sin reconstruir píxeles explícitamente.

El repositorio no contiene un modelo generativo de lenguaje ni un agente conversacional: es un artefacto de investigación del ámbito de la robótica y el aprendizaje de representaciones visuales. Incluye tres checkpoints de 62,5 MB cada uno, denominados `frame_align.pt`, `platonic_intact.pt` y `visual_intact.pt`, junto con métricas de validación y evaluación offline detalladas (MAE de acción, similitud coseno tangencial, CKA tangencial, rango efectivo de encoder y proyector, tasas de inversión contrafactual y escalado de adverbios no vistos).

Su relevancia actual reside en que documenta de forma exhaustiva un conjunto de experimentos comparativos sobre representaciones de acciones en entornos robóticos simulados (LIBERO), con diferencias marcadas entre variantes: por ejemplo, `frame_align` alcanza un `retrieval_r1_all_suites` de 0,9375 mientras `visual_intact` obtiene 0,0, y `platonic_intact` exhibe una tasa de inversión motora media de 0,672 frente a 0,0 de `frame_align`. Todo ello lo convierte en material útil para investigadores que estudien codificación de acciones y alineamiento de espacios latentes en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture); detalles internos (encoder/proyector, backbone) no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints PyTorch en precision nativa) |
| Idiomas soportados | No disponible (modelo de robótica/visión, no de texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`frame_align.pt`, `platonic_intact.pt`, `visual_intact.pt`; 62,5 MB cada uno) |

Otros datos relevantes del repositorio: tamaño total aproximado de 0,3 GB, librería `pytorch`, pipeline declarado `robotics`, etiquetas `jepa`, `robotics`, `libero`, `open_solved_jepa`. Creado el 15 de diciembre de 2026; última actualización el mismo día.

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia JEPA, un enfoque de aprendizaje auto-supervisado que predice representaciones latentes de una vista o paso temporal a partir de otra, en lugar de reconstruir la entrada observada. En este contexto robótico, el modelo se evalua mediante métricas que examinan si el espacio latente del encoder y del proyector preserva la estructura de las acciones (mapeo entre representaciones visuales y comandos motores) en el benchmark LIBERO.

El entrenamiento se realizó sobre las cuatro suites de LIBERO (40 tareas) durante aproximadamente 4.300 a 4.400 segundos por variante (`frame_align`: 4382,1 s; `platonic_intact`: 4379,6 s; `visual_intact`: 4303,8 s). No se documenta el número de tokens, episodios ni el régimen de datos en la model card. Las diferencias de diseño entre las tres variantes (`frame_align`, `platonic_intact`, `visual_intact`) apuntan a distintas estrategias de regularización o alineamiento de las representaciones latentes: `platonic_intact` congelaría o mantendría intacta la estructura del espacio platónico, `visual_intact` preservaría la representación visual, y `frame_align` alinearía fotogramas en el tiempo. Esta interpretación es inferida del nombre y de las métricas, no está confirmada explícitamente en la información disponible.

## Capacidades

- Representación visual y latente de escenas robóticas en LIBERO (cuatro suites, 40 tareas).
- Predicción de acciones motoras a partir de representaciones, evaluada con `val_action_mae` entre 0,0367 y 0,0409 según variante.
- Alineamiento entre espacio visual y espacio de acciones, medido con `val_tangent_cos` (rango 0,26 a 0,79) y `val_tangent_cka` (0,26 a 0,78).
- Análisis de invarianza/inversión contrafactual de pares de acciones opuestas (encender/apagar, coger/dejar, empujar/tirar, meter/sacar, abrir/cerrar, izquierda/derecha): `frame_align` mantiene `overall_motor_reversal_rate` 0,0; `platonic_intact` alcanza 0,672.
- Evaluación de generalización a adverbios no vistos (`unseen_adverb_scaling_accuracy`: 0,275 en `frame_align`, 0,1875 en `platonic_intact`; 160 ensayos).
- Recuperación de identidad entre suites (`retrieval_r1_all_suites`: 0,9375 en `frame_align`, 0,91875 en `platonic_intact`, 0,0 en `visual_intact`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni agentes conversacionales.

## Casos de uso

- Investigación sobre representaciones de acciones en robótica: comparar cómo tres variantes de entrenamiento JEPA codifican pares de acciones opuestas y evaluar la calidad de la separación latente mediante CKA y coseno tangencial.
- Reproducción de experimentos de LIBERO: utilizar los checkpoints para repetir las métricas publicadas (`alignment`, `counterfactual_reversal`, `unseen_adverb_scaling`) y validar resultados en un nuevo entorno.
- Selección de variante para un pipeline robótico: `frame_align` es la opción con menor `val_action_mae` (0,0367) y nula inversión motora; `platonic_intact` muestra mayor coseno tangencial (0,7335 en offline) pero una tasa de inversión motora sustancial (0,672), lo que orienta la elección según el criterio (precisión de acción o preservación semántica).
- Estudio de abstracción temporal: la métrica `temporal_delta_energy_ratio` (0,0103 en `platonic_intact`, 0,0447 en `visual_intact`, 0,0470 en `frame_align`) permite analizar cuánta energía representacional se concentra en cambios temporales frente a contenido estático.
- Base para aprendizaje por transferencia en tareas robóticas: los checkpoints de 62,5 MB son ligeros y pueden servir como inicialización o congelados en tareas de manipulación relacionadas con LIBERO.
- Análisis de sensibilidad a modificadores adverbiales: usar `unseen_adverb_scaling_accuracy` para estudiar si el modelo responde a cambios de velocidad ("rápido" frente a "lento") no presentes en entrenamiento.
- Publicación y auditoría de investigación: los logs JSON incluidos en la model card permiten verificar reproducibilidad de las métricas declaradas por terceros.

## Benchmarks y rendimiento

El repositorio no proporciona resultados de benchmarks clásicos de NLP (MMLU, HumanEval, GSM8K). Publica métricas específicas de representación robótica sobre LIBERO. Se resumen a continuación.

| Metrica | frame_align | platonic_intact | visual_intact |
|---|---|---|---|
| `val_action_mae` (validacion) | 0,03670 | 0,03814 | 0,04087 |
| `val_tangent_cos` (validacion) | 0,2612 | 0,7857 | 0,4533 |
| `val_tangent_cka` (validacion) | 0,2889 | 0,7819 | 0,3611 |
| `encoder_eff_rank` | 20,98 | 25,52 | 47,83 |
| `projector_eff_rank` | 22,59 | 2,16 | 11,74 |
| `temporal_delta_energy_ratio` | 0,0470 | 0,0103 | 0,0447 |
| `val_tangent_cos` (offline) | 0,2659 | 0,7335 | 0,3314 |
| `val_tangent_cka` (offline) | 0,2639 | 0,7238 | 0,1862 |
| `retrieval_r1_all_suites` | 0,9375 | 0,9188 | 0,0 |
| `retrieval_r1_libero_goal` | 1,0 | 1,0 | 0,0 |
| `encoder_eff_rank` (offline) | 21,48 | 26,44 | 49,95 |
| `projector_eff_rank` (offline) | 22,91 | 2,22 | 13,37 |
| `overall_motor_reversal_rate` | 0,0 | 0,6722 | no disponible |
| `overall_latent_reversal_rate` | 0,0 | 0,8333 | no disponible |
| `unseen_adverb_scaling_accuracy` | 0,275 | 0,1875 | no disponible |

Detalle de inversión contrafactual (n = 30 por categoría en cada variante):

| Categoria | frame_align motor / latent | platonic_intact motor / latent |
|---|---|---|
| `turn_on_off` | 0,0 / 0,0 | 0,4 / 1,0 |
| `pick_up_put_down` | 0,0 / 0,0 | 0,9333 / 1,0 |
| `push_pull` | 0,0 / 0,0 | 0,9667 / 1,0 |
| `put_in_take_out` | 0,0 / 0,0 | 0,9667 / 1,0 |
| `open_close` | 0,0 / 0,0 | 0,0 / 0,0 |
| `left_right` | 0,0 / 0,0 | 0,7667 / 1,0 |

## Requisitos de hardware

- Tamaño de cada checkpoint: 62,5 MB. El repositorio completo ocupa aproximadamente 0,3 GB.
- VRAM estimada: no disponible explícitamente; con pesos de 62,5 MB es presumible que la inferencia quepa en GPUs de consumo muy limitadas (por ejemplo, RTX 3060 o superiores) o incluso en CPU, aunque no se documenta la arquitectura interna ni el tamaño de entrada (resolución de imagen, número de frames).
- GPU recomendadas: no disponible. Para reproducción de entrenamiento e inferencia completa sobre LIBERO lo razonable sería una GPU de gama media con al menos 8-12 GB, pero es una extrapolación no confirmada por el autor.
- Opciones de despliegue: al ser checkpoints de PyTorch sin `config.json` de transformers, el despliegue depende del código de `vanwayplus/open_solved_jepa`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia cualitativa, el propio repositorio compara tres variantes de la misma familia JEPA sobre LIBERO (`frame_align`, `platonic_intact` y `visual_intact`), que actúan como alternativas internas: `frame_align` prioriza recuperación y ausencia de inversión motora, `platonic_intact` maximiza coseno tangencial y CKA pero con inversión contrafactual elevada, y `visual_intact` prioriza rango efectivo de encoder con recuperación nula.

| Criterio | frame_align | platonic_intact | visual_intact |
|---|---|---|---|
| Maestria de accion (MAE, menor mejor) | 0,0367 | 0,0381 | 0,0409 |
| Alineamiento tangencial (cos) | 0,266 | 0,734 | 0,331 |
| Recuperacion R@1 (todas las suites) | 0,9375 | 0,9188 | 0,0 |
| Inversion motora contrafactual | 0,0 | 0,6722 | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Tamaño del checkpoint | 62,5 MB | 62,5 MB | 62,5 MB |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el uso comercial está permitido; cualquier uso en producción requiere contactar con el autor antes.
- El repositorio no documenta la arquitectura interna, los datos de entrenamiento completos ni los hiperparámetros; sin acceso al código de `vanwayplus/open_solved_jepa` no es posible reproducir el entrenamiento.
- Las métricas publicadas son internas del proyecto y no están contrastadas con estándares externos; conviene tratarlas como informativas.
- `platonic_intact` presenta una tasa de inversión motora y latente muy elevada (0,672 y 0,833), lo que indica que el modelo no discrimina correctamente acciones opuestas en varias categorías.
- `visual_intact` obtiene `retrieval_r1_all_suites` de 0,0, lo que sugiere incapacidad de recuperar identidad entre suites; no es adecuado para tareas de reconocimiento cruzado.
- El escalado de adverbios no vistos (`unseen_adverb_scaling_accuracy`) es bajo en todas las variantes (0,275 en `frame_align`, 0,1875 en `platonic_intact`), lo que limita la generalización a modificaciones de velocidad no vistas.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta; no existe validación de la comunidad.
- Es un modelo de robótica simulado (LIBERO/MuJoCo); no se documenta rendimiento en robots reales.
- El repositorio incluye solo checkpoints y logs; no se incluye código de inferencia ni scripts de evaluación, por lo que el uso requiere obtener el pipeline original.
- No dispone de capacidades de lenguaje, tool calling ni razonamiento multi-paso; no debe considerarse un "modelo de IA general".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gkiwi/open-solved-jepa-libero
- Proyecto base mencionado en la model card: `vanwayplus/open_solved_jepa` (repositorio referenciado, sin URL directa proporcionada; presumiblemente en Hugging Face).
- Benchmark LIBERO: no se proporciona URL en la información disponible.
- Paper de JEPA: no se proporciona URL en la información disponible.
- Demos y blogs: no disponibles.
