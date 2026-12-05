# CSI-Dex/pi05-dexjoco-x-xlvla-bimanual-mt-noemb

## Resumen

pi05-dexjoco-x-xlvla-bimanual-mt-noemb es un modelo de política visomotora (vision-language-action, VLA) para manipulación robótica bimanual diestra, desarrollado por CSI-Dex. Se trata de un ajuste fino completo del modelo base lerobot/pi05_base sobre el conjunto de datos DexJoCo-X training_v1, orientado a controlar siete manos robóticas distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand) sobre tres tareas bimanuales.

El modelo resuelve el problema de la generalización entre morfologías de mano: en lugar de entrenar una política por cada efector, se entrena una única política multitarea que cubre las 21 celdas del dataset (3 tareas x 7 manos). La variante "noemb" elimina el nombre de la mano del prompt, de modo que la política debe inferir el comportamiento a partir de la observación y no de una etiqueta textual de identidad del efector.

Con 3.616.769.814 parámetros (aproximadamente 3,6 mil millones) y un repositorio de 14,5 GB en safetensors, es un modelo de gran tamaño para el dominio de robótica. Su relevancia radica en que explora la transferencia cross-embodiment en manipulación diestra bimanual, un área donde la escasez de datos y la heterogeneidad de hardware son limitaciones centrales. El entrenamiento se realizó durante 30.000 pasos con un batch global de 128 sobre 32 GPUs B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi05 (lerobot/pi05_base); detalles internos no disponibles |
| Parametros totales | 3.616.769.814 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de instruccion se procesa en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de acciones | XL-VLA, 38 dimensiones por brazo (`ego_interleave38`) |
| Modelo base | lerobot/pi05_base |
| Pasos de entrenamiento | 30.000 (seed 42, batch global 128) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base, la política VLA de LeRobot, y se ajusta de forma completa, incluido el modelo de lenguaje (`DXJX_FREEZE_LANGUAGE=0`). La arquitectura concreta (composición de encoder visual, backbone lingüístico y cabeza de acciones) no se detalla en la model card; se indica únicamente la familia pi05 y el espacio de acciones XL-VLA de 38 dimensiones por brazo con el esquema `ego_interleave38`.

El entrenamiento se realizó sobre DexJoCo-X training_v1, con 50 demostraciones por celda, cubriendo tres tareas bimanuales (bimanual_microwave_cook, bimanual_photograph, bimanual_unlock_ipad) y siete manos robóticas, lo que da 21 celdas en total. Se trata de un ajuste multitarea con 30.000 pasos, semilla 42 y batch global de 128 distribuido en 32 GPUs B200. Una innovación destacable es la eliminación del prefijo `Embodiment: <hand>. ` de las instrucciones públicas de DexJoCo-X mediante la función `clean()` de `training/dexjoco_prompt.py`, aplicada tanto en entrenamiento como en evaluación; el checkpoint incluye `latent_stats.json` y `prompt.json` con la marca `strip_embodiment`. No se especifica en la información disponible si hubo RLHF, DPO ni el volumen total de tokens o frames de entrenamiento.

## Capacidades

- Control visomotor para manipulación robótica bimanual diestra a partir de observaciones e instrucciones en lenguaje natural.
- Política multitarea: cubre tres tareas (cocinar en microondas, fotografiar y desbloquear un iPad) en una sola red.
- Transferencia cross-embodiment: una única política para siete manos robóticas distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand).
- Generalización sin identidad explícita del efector: la variante "noemb" no recibe el nombre de la mano en el prompt, por lo que debe inferir el control a partir de la observación.
- Salida de acciones en espacio XL-VLA de 38 dimensiones por brazo.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en manipulación bimanual diestra: servir como política de referencia para experimentos de cocina simulada o real (bimanual_microwave_cook), permitiendo comparar estrategias de control entre morfologías de mano.
- Evaluación de transferencia cross-embodiment: al cubrir siete manos con una sola política, permite medir cuánto rendimiento se conserva al cambiar de efector sin reentrenar, un caso habitual en laboratorios de robótica.
- Benchmarking de políticas VLA: útil como baseline ajustado sobre pi05_base para comparar frente a políticas específicas por tarea o por mano en entornos de evaluación estandarizados.
- Automatización de tareas de fotografía con robot: la tarea bimanual_photograph puede emplearse para estudiar coordinación de dos brazos en tareas de precisión con objeto e instrumento.
- Manipulación de dispositivos interactivos: la tarea bimanual_unlock_ipad sirve para investigar control fino de dedos y agarre en objetos con partes móviles, aplicable a prototipos de interacción con pantallas táctiles.
- Reproducción de experimentos académicos: el checkpoint incluye estadísticas latentes y configuración de prompt, lo que facilita replicar el pipeline de evaluación con el código de HyeonseokE/cross_dex.
- Desarrollo de pipelines de evaluación de robótica: integrable como componente de políticas en frameworks LeRobot para pruebas de éxito/fracaso por celda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,6 mil millones de parámetros, en fp16/bf16 se requieren aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y del encoder visual.
- GPU recomendadas: el entrenamiento se realizó en 32 GPUs B200; para inferencia se recomienda al menos una GPU de datacenter (A100, H100, B200) por margen de memoria y latencia.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16, aunque la información disponible no confirma requisitos exactos ni el coste de las activaciones en inferencia.
- Opciones de despliegue: no se documentan en la información disponible; el ecosistema base es LeRobot, por lo que el despliegue se haría a través de sus utilidades de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-dexjoco-x-xlvla-bimanual-mt-noemb | 3,6 B | no disponible | VLA bimanual multitarea cross-embodiment | no disponible | Hugging Face (CSI-Dex) |
| lerobot/pi05_base | no disponible | no disponible | VLA base de LeRobot | no disponible | Hugging Face (LeRobot) |
| Otras políticas VLA open source (p. ej. OpenVLA, pi0) | no disponible en esta ficha | no disponible | Manipulación robótica | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el modelo base pi05_base es el punto de referencia directo.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre DexJoCo-X training_v1 con 50 demostraciones por celda: la cobertura de escenarios, objetos e iluminación es limitada y puede no generalizar fuera de las tres tareas y siete manos del dataset.
- La variante "noemb" exige eliminar el prefijo `Embodiment: <hand>. ` del prompt también en evaluación; si se introduce el nombre de la mano, el comportamiento puede desviarse del entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de sobreajuste a las condiciones de captura del dataset; no se documentan evaluaciones fuera de distribución.
- No se documentan sesgos, idiomas soportados ni comportamiento ante instrucciones ambiguas.
- El modelo es una política de control, no un asistente conversacional: no debe esperarse tool calling ni razonamiento de propósito general.
- Sin benchmarks publicados, no es posible validar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-xlvla-bimanual-mt-noemb
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Código de entrenamiento: https://github.com/HyeonseokE/cross_dex
- LeRobot (framework base): https://github.com/huggingface/lerobot
