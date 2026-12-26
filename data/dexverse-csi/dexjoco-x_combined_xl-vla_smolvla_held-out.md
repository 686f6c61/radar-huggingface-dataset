# Dexverse-CSI/DexJoCo-X_combined_XL-VLA_smolvla_held-out

## Resumen

DexJoCo-X_combined_XL-VLA_smolvla_held-out es un checkpoint de política de manipulación robótica ("VLA", Vision-Language-Action) published por la organización Dexverse-CSI. Se trata de una instancia del modelo base SmolVLA (un VLA compacto de código abierto para robótica) adaptada al benchmark DexJoCo-X, que combina tareas de manipulación diestra con un solo brazo y con dos brazos (bimanual) bajo un único conjunto de pesos (cross-embodiment).

El checkpoint tiene 450.097.062 parámetros totales (unos 450 M) almacenados en safetensors, con un tamaño de repositorio de 0,9 GB, y se publica en formato de checkpoint de LeRobot (`pretrained_model`) junto con ficheros `settings.json`, `CONVENTION.md` y un `eval/metrics.json` con resultados por celda. Su relevancia radica en que sirve como referencia de generalización composicional: fue entrenado sobre 36 de las 42 celdas (tarea, mano) y evaluado sobre 6 celdas *held-out* no vistas durante el entrenamiento (3 de un brazo y 3 bimanuales).

La importancia práctica es doble: por un lado documenta un caso claro de fallo de generalización a combinaciones tarea-mano no vistas (0/150 en celdas held-out frente a 50,4 % y 17,6 % en las celdas entrenadas); por otro, permite reproducir el setup de evaluación y comparar con variantes del mismo linaje. No hay información disponible sobre licencia, idiomas soportados ni composición exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) sobre SmolVLA; detalles internos no disponibles |
| Parametros totales | 450.097.062 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors en precisión original) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue el patrón de un VLA para manipulación robótica: una política que consume observaciones visuales y de estado del robot y emite acciones continuas, en el linaje de SmolVLA, un modelo de visión-lenguaje-acción compacto diseñado para ejecutarse en hardware de consumo. No se dispone en la información proporcionada del detalle interno (encoder visual, backbone del lenguaje, cabeza de acciones, número de capas o dimensión oculta), por lo que no se puede describir con precisión.

El entrenamiento consistió en 30.000 pasos sobre 36 de las 42 celdas del benchmark DexJoCo-X, combinando en una única política tareas de un solo brazo y tareas bimanuales, con distintos espacios de mano (xhand, allegro, wuji). Las 6 celdas restantes (hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji, bimanual_microwave_cook:xhand, bimanual_photograph:allegro y bimanual_unlock_ipad:wuji) quedaron fuera del entrenamiento, de ahí el sufijo "held-out". No se especifica número de tokens, composición del dataset ni uso de RLHF o DPO; en robótica de imitación tampoco es habitual.

## Capacidades

- Generación de acciones continuas para tareas de manipulación robótica de un solo brazo (single-arm) y bimanual.
- Política única (single policy) que comparte pesos entre múltiples morfologías de mano (cross-embodiment: xhand, allegro, wuji).
- Condicionamiento visual y de estado del robot, integrado en el espacio de acciones combinado (referenciado por los repos de espacio `XL-VLA_space_combined_right_held-out` y `XL-VLA_space_combined_left_held-out`).
- Ejecución de 18 tareas single-arm y 18 tareas bimanual aprendidas durante el entrenamiento.
- Soporte de tool calling, agentes multi-paso, visión general o audio: no disponible (no aplica a un VLA de manipulación).
- Multi-step reasoning explícito: no disponible.

## Casos de uso

- Referencia para investigación en generalización composicional: permite evaluar cómo se comporta una política entrenada con combinaciones específicas tarea-mano cuando se le pide una combinación no vista; los resultados publicados (0/150 en held-out) documentan exactamente el fallo a estudiar.
- Línea base en benchmarks de manipulación diestra: sirve como punto de partida para comparar políticas nuevas sobre DexJoCo-X con un protocolo ya definido (50 episodios por celda).
- Pipeline de evaluación estandarizado: el repo incluye `eval/metrics.json` con resultados por celda, útil para construir herramientas de reporting y reproducir el experimento antes de proponer mejoras.
- Transferencia entre encarnaciones de mano: el checkpoint demuestra cómo una misma política puede cargarse en espacios de acción de mano distintos si se respeta la convención (ver `CONVENTION.md`).
- Reentrenamiento fino por tarea: las celdas entrenadas alcanzan hasta 50,4 % en single-arm, lo que lo hace viable como base para fine-tuning específico en una tarea nueva partiendo de pesos ya adaptados al dominio robótico.
- Integración con LeRobot: al estar en formato `pretrained_model` de LeRobot, puede cargarse en pipelines de robótica basados en esa librería (control de brazos en laboratorio, banco de pruebas físico) sin conversión adicional.

## Benchmarks y rendimiento

| Celdas | Single-arm | Bimanual |
|---|---|---|
| Held-out (3 + 3) | 0/150 (0,0 %) | 0/150 (0,0 %) |
| Entrenadas (18 + 18) | 454/900 (50,4 %) | 158/900 (17,6 %) |

Se evaluaron 50 episodios por celda. El número total de celdas es 42: 36 entrenadas (18 single-arm + 18 bimanual) y 6 held-out (3 + 3). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (fp16/bf16): ~0,9 GB solo de pesos; con overhead de activaciones y búferes visuales, contar con al menos 2-4 GB para inferencia en un único dispositivo.
- Compatible con GPU de consumo de gama media (RTX 3060, 4060, 4070, 4080, 4090) dado el tamaño de 450 M de parámetros; también con GPUs de clase servidor (A100, H100) para despliegues por lotes o evaluación masiva.
- Opciones de despliegue: formato de checkpoint de LeRobot (`pretrained_model`); no está publicado como GGUF ni como tensor para vLLM/TGI (estos no aplican a modelos de acción, sino a LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_XL-VLA_smolvla_held-out | 450.097.062 | no disponible | held-out 0/150 (0/0 %); entrenadas 50,4 % single-arm, 17,6 % bimanual | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible en esta búsqueda |
| Otros VLA de manipulación (p. ej. OpenVLA, RT-2) | no disponible | no disponible | no disponible | no disponible | no disponible en esta búsqueda |

No se dispone de datos comparativos de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Generalización composicional nula en las celdas held-out: 0/150 episodios exitosos en single-arm y 0/150 en bimanual cuando la combinación (tarea, mano) no se vio en entrenamiento.
- Rendimiento bajo incluso en celdas entrenadas: 50,4 % en single-arm y 17,6 % en bimanual (con 900 episodios por bloque), lo que indica que no debe usarse en producción real sin un fine-tuning específico.
- Sesgo de dominio: el modelo está entrenado exclusivamente sobre el benchmark DexJoCo-X (21 tareas, 3 tipos de mano); se desconoce su comportamiento fuera de ese dominio.
- Licencia no disponible: no consta licencia publicada en el Hub, por lo que el uso comercial no puede asumirse permitido; hay que consultar al autor antes de cualquier despliegue.
- Idiomas: no disponible (el modelo consume instrucciones o condicionamientos; no se especifica cobertura lingüística).
- Riesgo de alucinación en acciones: al ser una política de acción continua, puede producir comandos plausibles pero incorrectos en estado nunca visto; no hay mecanismo de verificación publicado.
- Datos del repo: 0 descargas y 0 likes; el checkpoint es muy reciente (creado el 26 de diciembre de 2026) y no tiene evidencia de uso por terceros.
- Depende de convenciones externas empaquetadas en `CONVENTION.md` y `settings.json`; un uso incorrecto de las convenciones de espacio de mano invalidaría la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_XL-VLA_smolvla_held-out
- Espacio de mano derecho: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_held-out
- Espacio de mano izquierdo: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_held-out
