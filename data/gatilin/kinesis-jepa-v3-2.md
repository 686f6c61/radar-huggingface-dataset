# gatilin/Kinesis-JEPA-v3.2

## Resumen

Kinesis-JEPA v3.2 es un adaptador ligero de política residual consciente del contacto, cabecera de clasificación de fases de colocación/liberación y ensemble de dinámica de reenvío de tres miembros, entrenado mediante DAgger sobre el backbone congelado Kinesis-JEPA v3.1. Lo desarrolla el autor gatilin (Lin Xu) dentro del proyecto Kinesis, un agente robótico basado en world models en tiempo real. El modelo resuelve el problema del control de precisión en manipulación robótica, específicamente la corrección de trayectorias tras el contacto físico entre pinza y objeto, un régimen donde los controladores puramente visuales o de imitación fallan sistemáticamente.

Con solo 330.362 parámetros (0,33 M), v3.2 es tres órdenes de magnitud menor que los backbones de la familia (v3.1 tiene 12,52 M y v2 tiene 5,93 M). Su relevancia radica en que demuestra que un módulo residual de bajo coste computacional, acoplado a un backbone JEPA congelado, puede mejorar métricas de agarre bilateral y elevación post-contacto en el benchmark LIBERO de MuJoCo, aunque a costa de una tasa de éxito global menor en la evaluación emparejada. Es un caso de estudio de ingeniería de control robótico más que un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política residual + clasificador de fase + ensemble de dinámica (3 cabeceras) sobre backbone JEPA congelado (Kinesis-JEPA v3.1) |
| Parametros totales | 330.362 (0,33 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de control de 4 ticks por paso) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`v32.pt`, cargado con `torch.load` y `weights_only=True`) |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos principales sobre el backbone congelado `gatilin/Kinesis-JEPA-v3.1` (`KinesisJEPAv3` encoder + rollout + `ControlHeads`). El primero, `correction`, es una política residual y clasificador de fase que consume un vector latente `h` de 256 dimensiones junto con el estado de contacto bilateral de los dedos (2 bits actuales y 2 bits previos) y produce una acción residual de 7 grados de libertad para 4 ticks, además de logits de `place` y `release`. El segundo, `world[0..2]`, es un ensemble de tres cabeceras de dinámica remuestreada que predice 4 ticks de `(dx, dy, dz, aperture, rot_xyz, left_contact, right_contact)` condicionado en `[h, acciones candidatas de 4 ticks, delta dz del rollout JEPA, prior de v3.1, contacto bilateral]`, pensado para MPC con 21 candidatos y gating por incertidumbre.

El entrenamiento se realizó con DAgger sobre un corpus de 610 ventanas de 4 ticks generadas por DAgger, mezcladas con 9.962 ventanas de replay de demostraciones exitosas de LIBERO (`seed=320`, 400 actualizaciones). Se reservaron 78 ventanas de calibración held-out, con un umbral de dispersión del ensemble en el percentil 80 de 0,03977. La innovación técnica destacable es el uso de un ensemble de dinámica como estimador de incertidumbre para filtrar candidatos en MPC, combinado con la señal de contacto táctil bilateral como entrada explícita de la política.

## Capacidades

- Control robótico de manipulación con acciones de 7 grados de libertad (posición EEF, apertura, rotación).
- Predicción de contacto bilateral de los dedos (contacto izquierdo y derecho, 2 bits por estado).
- Clasificación de fases de manipulación: `place` y `release`.
- Política residual de corrección sobre un backbone congelado, orientada a corregir trayectorias tras el contacto.
- Modelo de dinámica de ensemble (3 miembros) para planificación MPC con 21 candidatos.
- Gating por incertidumbre basado en la dispersión del ensemble.
- Sin soporte de tool calling, agentes conversacionales, capacidades multilingües ni generación de texto: es un modelo específico de robótica.
- Sin modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Manipulación de precisión en simulación LIBERO: el modelo actúa como política residual sobre el backbone v3.1 para corregir la trayectoria de la pinza en las fases de colocación y liberación, donde el contacto físico introduce desviaciones que la política base no compensa.
- Control de agarre bilateral en robots con pinza de dos dedos: la entrada explícita de contacto izquierdo/derecho permite al modelo modular la apertura y la fuerza de cierre en función del estado táctil, mejorando el agarre bilateral (16/27 frente a 11/27 del baseline v3.1 en la evaluación emparejada).
- Planificación MPC con incertidumbre: el ensemble de tres cabeceras permite descartar candidatos de acción con alta dispersión predictiva, útil en entornos donde el modelo de dinámica es imperfecto y se quiere evitar acciones arriesgadas.
- Investigación en world models para robótica: el modelo sirve como módulo de evaluación de técnicas DAgger y ensembles de dinámica sobre backbones JEPA congelados, con métricas reproducibles en MuJoCo LIBERO.
- Prototipado de controladores de bajo coste: con 0,33 M de parámetros, el modelo puede ejecutarse en CPU o en GPUs de gama baja junto al backbone, lo que facilita iteración rápida en laboratorio.
- Detección de fases de tarea (place/release): los logits de fase pueden integrarse en máquinas de estados de manipulación para segmentar episodios y disparar transiciones de control.
- Evaluación comparativa de políticas robóticas: el modelo está pensado para evaluaciones emparejadas (8 tareas × 3 inicializaciones = 24 episodios por brazo), lo que lo hace adecuado como brazo de comparación en estudios de ablación.

## Benchmarks y rendimiento

Calibración held-out (N = 78 ventanas):

| Metrica | Valor |
|---|---|
| Error de posición EEF a 4 ticks | 6,25 mm |
| MAE de apertura de pinza | 5,83 mm |
| Brier score de contacto bilateral (vs persistencia) | 0,0165 (hold: 0,0128) |
| MAE de acción 6-DoF vs experto scripted (antes → después) | 0,2927 → 0,2905 |

Evaluación emparejada independiente en MuJoCo LIBERO (8 tareas × 3 inicializaciones held-out = 24 episodios por brazo):

| Brazo de política | Tasa de éxito | Contacto de dedo no-drawer | Agarre bilateral | Elevación post-contacto |
|---|---|---|---|---|
| v3.1 Direct (baseline) | 4/24 (16,7 %) | 15/27 | 11/27 | 11/27 |
| v3.2 Direct | 3/24 (12,5 %) | 17/27 | 16/27 | 15/27 |
| v3.2 Un-Gated Ensemble MPC | 4/24 (16,7 %) | 16/27 | 13/27 | 11/27 |
| v3.2 Uncertainty-Gated MPC | 2/24 (8,3 %) | 18/27 | 12/27 | 10/27 |

Los datos muestran que v3.2 Direct mejora el agarre bilateral y la elevación post-contacto respecto al baseline, pero reduce la tasa de éxito global. El MPC con gating por incertidumbre maximiza el contacto de dedo no-drawer (18/27) pero obtiene la peor tasa de éxito (2/24).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,33 M de parámetros en FP32, el modelo ocupa aproximadamente 1,3 MB, pero requiere cargar el backbone v3.1 congelado (12,52 M de parámetros, ~50 MB en FP32) para funcionar.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer es suficiente (RTX 3060, RTX 4090), e incluso CPU es viable.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: PyTorch nativo mediante `torch.load` y el paquete `jepa_lab.v32` del repositorio Kinesis; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput: no disponible en la información proporcionada. Como referencia de la familia, el modelo M0 de la misma serie reporta 775 Hz, pero no se da una cifra para v3.2.

## Comparativa con modelos similares

| Modelo | Params | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kinesis-JEPA v3.2 (este) | 0,33 M | Política residual + ensemble MPC sobre v3.1 | Apache-2.0 | Hugging Face |
| Kinesis-JEPA v3.1 | 12,52 M | Backbone de control 4-tick (base congelada) | Apache-2.0 | Hugging Face |
| Kinesis-JEPA v3.3 | 0,46 M | Estimador de 7 fases + dinámica de objetos + gating adaptativo | Apache-2.0 | Hugging Face |
| Kinesis-JEPA v2 | 5,93 M | Producción robusta (M3), 37,5 % SR LIBERO | Apache-2.0 | Hugging Face |
| Kinesis-JEPA M1-RollJEPA | 2,84 M | Ablación controlada (predictor latente BPTT) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de robótica externos a la familia Kinesis en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado exclusivamente con datos de simulación LIBERO y 610 ventanas DAgger, sin evidencia de generalización a robots reales en esta versión.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el ensemble de dinámica puede producir predicciones de contacto y trayectoria poco fiables fuera de la distribución de entrenamiento.
- Limitaciones de contexto: la ventana de control es de 4 ticks por paso; no se documenta soporte para horizontes más largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; sin restricciones adicionales conocidas.
- Caveat importante para producción: la tasa de éxito global de v3.2 (12,5 % directo, 8,3 % con MPC gated) es inferior a la del baseline v3.1 (16,7 %), por lo que no debe desplegarse como política principal sin validación adicional. Las mejoras se concentran en métricas de contacto y agarre, no en éxito de tarea.
- El modelo depende del backbone congelado v3.1 (sha256 `e95c3f4451e6e3c9...`); cambios en ese backbone invalidan los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El tamaño del repo es 0,0 GB según metadatos, lo que puede indicar que los pesos no están subidos o que el reporte está incompleto.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
- Modelo base: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Repositorio Kinesis: https://github.com/isLinXu/Kinesis
- Kinesis-JEPA v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Kinesis-JEPA v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA v3.3: https://huggingface.co/gatilin/Kinesis-JEPA-v3.3
- Kinesis-JEPA M1-RollJEPA: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Kinesis-JEPA M2-OpenSolved-ZTCTA: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Kinesis-JEPA M0-OnlineLinear: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
