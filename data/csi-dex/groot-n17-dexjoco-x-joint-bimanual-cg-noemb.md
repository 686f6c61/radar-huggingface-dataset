# CSI-Dex/groot-n17-dexjoco-x-joint-bimanual-cg-noemb

## Resumen

GR00T N1.7 DexJoCo-X bimanual es un ajuste fino (fine-tune) completo del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario CSI-Dex. El modelo esta especializado en manipulacion diestra bimanual (dos brazos con manos antropomorficas) sobre el conjunto de datos DexJoCo-X, con un objetivo concreto: generalizacion de composicion, es decir, que el modelo sepa combinar habilidades y manos que no ha visto juntas durante el entrenamiento.

La variante entrenada aqui usa espacio de acciones en articulaciones (joint space), con 32 dimensiones por brazo, y elimina el nombre de la mano del prompt de instruccion. Esto ultimo es relevante: en el dataset publico DexJoCo-X las instrucciones llevan un prefijo del tipo "Embodiment: <hand>. " que aqui se elimina mediante la funcion `clean()` de `training/dexjoco_prompt.py`, tanto en entrenamiento como en evaluacion, de modo que el modelo debe inferir el tipo de mano a partir de la observacion visual y no de una etiqueta textual.

Con 3.144.016.000 parametros y un repositorio de 6,9 GB en safetensors, se trata de un modelo de politica visuomotora de gran tamano para estandares de robotica, pensado para investigacion en generalizacion de destrezas y no para despliegue comercial directo (la licencia no esta declarada en la informacion disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (modelo base: vision + LLM + proyector + DiT); detalles internos no disponibles |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (solo pesos; sin estado del optimizador DeepSpeed) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica que combina un codificador visual, un modelo de lenguaje y un proyector, junto con un modulo de difusion (DiT) para la generacion de acciones. El ajuste fino es completo: se entrenan el LLM, el modulo de vision, el proyector y el DiT, segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los datos de robotica.

El entrenamiento se realizo durante 30.000 pasos con semilla 42 y un tamano de batch global de 128 (32 por 4 GPU B200), usando el entrenador oficial Isaac-GR00T en el commit 708617f y la etiqueta de embodiment `NEW_EMBODIMENT` para todas las manos. Los datos provienen de DexJoCo-X training_v1, con 50 demostraciones por celda, sobre tres tareas bimanuales (bimanual_microwave_cook, bimanual_photograph y bimanual_unlock_ipad) y siete manos (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand), lo que da 18 celdas entrenadas. Se reservaron tres celdas para evaluacion de generalizacion de composicion: bimanual_microwave_cook con xhand, bimanual_photograph con allegro y bimanual_unlock_ipad con wuji. El espacio de acciones es en articulaciones, con 32 dimensiones por brazo (derecho nativo 0:32, izquierdo nativo 40:72). El codigo de entrenamiento esta en el repositorio HyeonseokE/cross_dex, con los scripts copiados en `training/`.

## Capacidades

- Manipulacion robotica bimanual en espacio de articulaciones con 32 dimensiones por brazo.
- Generacion de acciones visuomotoras condicionadas por instruccion en lenguaje natural e imagen.
- Generalizacion de composicion: combinar tareas y manos no vistas conjuntamente durante el entrenamiento (evaluacion en tres celdas reservadas).
- Adaptacion a siete morfologias de mano distintas mediante una unica etiqueta de embodiment.
- Inferencia del tipo de mano a partir de la observacion, sin nombre de mano en el prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision para percepcion; no se documentan otras.

## Casos de uso

- Investigacion en generalizacion de composicion: el modelo permite evaluar si una politica entrenada en 18 celdas tarea-mano transfiere a combinaciones no vistas, usando las tres celdas reservadas como banco de pruebas controlado.
- Manipulacion bimanual con manos heterogeneas: util para laboratorios que cambian de efector final (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand) sin reentrenar desde cero, gracias a la etiqueta unica de embodiment.
- Tareas de cocina simulada: la tarea bimanual_microwave_cook sirve como escenario de referencia para coordinar dos brazos en acciones secuenciales sobre un microondas.
- Fotografia robotica: la tarea bimanual_photograph se puede usar para estudiar coordinacion de agarre y posicionamiento fino de camara con dos brazos.
- Desbloqueo de dispositivos: bimanual_unlock_ipad es un caso de interaccion precisa con objetos planos y bisagras, util para validar control fino en espacio de articulaciones.
- Base para ajuste fino posterior: al ser un fine-tune completo sobre GR00T-N1.7-3B, sirve como punto de partida para nuevos dominios de manipulacion diestra, reutilizando los scripts de `training/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; como referencia, 3.144 millones de parametros en precision de 16 bits suponen aproximadamente 6,3 GB solo de pesos, sin contar el codificador visual ni el DiT.
- El entrenamiento se realizo en 4 GPU B200 con batch global de 128 (32 por GPU), lo que indica requisitos de memoria elevados para el ajuste fino completo.
- GPU recomendadas: no disponibles de forma explicita; por tamano, se requiere al menos una GPU profesional (A100, H100 o similar) para inferencia comoda, y varias B200 para reentrenamiento.
- Cabe en GPU de consumo: no confirmado; probablemente no en configuraciones de 8-12 GB, y dudoso en 24 GB sin cuantizacion, dato no disponible.
- Opciones de despliegue: el modelo usa el entrenador oficial Isaac-GR00T; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CSI-Dex/groot-n17-dexjoco-x-joint-bimanual-cg-noemb | 3.144.016.000 | no disponible | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B (modelo base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Otras variantes de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Entrenado exclusivamente sobre DexJoCo-X training_v1 con tres tareas y siete manos; el rendimiento fuera de ese dominio no esta documentado.
- Requiere eliminar el prefijo "Embodiment: <hand>. " del prompt en evaluacion mediante `clean()`; si se omite, la distribucion de entrada no coincide con la de entrenamiento.
- Solo se incluyen pesos; no se incluye el estado del optimizador DeepSpeed, lo que limita reanudar el entrenamiento exactamente donde se dejo.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- El modelo esta pensado para investigacion en robotica; no se documentan garantias de seguridad para operacion fisica real.

## Enlaces

- Hugging Face: https://huggingface.co/CSI-Dex/groot-n17-dexjoco-x-joint-bimanual-cg-noemb
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Codigo de entrenamiento: https://github.com/HyeonseokE/cross_dex
