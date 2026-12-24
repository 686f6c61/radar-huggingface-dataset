# learner1119/act-posco-r2s-v7-tpn22d42-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-tpn22d42-m45-square-joint27-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4 por el usuario learner1119. Su cometido es manipular un saggar cuadrado de 400 g depositándolo con el brazo y la mano derechos sobre la bandeja derecha, dentro de un modelo real2sim de MuJoCo que replica la pantalla derecha como pared de colisión.

El modelo consume observaciones multimodales (cámara de cabeza y muñeca derecha, renders de MuJoCo) y predice objetivos absolutos de articulación con 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 80.000 pasos sobre un único NVIDIA B200 con 22 de los 45 episodios de teleoperación humana disponibles, seleccionados con semilla 42.

Es relevante como ejemplo de reproducción mínima y trazable de una política de imitación: la model card documenta el muestreo exacto del subconjunto de datos, los hiperparámetros y el esquema de checkpoints. No obstante, es un artefacto de investigación con cero descargas, sin licencia declarada y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política por episodio; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `checkpoint-<step>/model.pt` (pesos + estadísticas de normalización) |

Otros datos relevantes de la model card: modalidad de entrada imágenes de 192 x 336 píxeles (cámaras de cabeza y muñeca derecha, render MuJoCo); estado y acción de 27 dimensiones absolutas (brazo derecho 7 + mano derecha 20); normalización mean/std; optimizador AdamW con learning rate 5e-5; batch de 32; semilla 42; 80.000 pasos con checkpoint cada 10.000; entrene sobre una NVIDIA B200; tamaño del repositorio 1,2 GB.

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un chunk de 30 acciones futuras a partir de la observación actual, lo que reduce el error de composición a largo plazo típico de enfoques paso a paso. Aquí la entrada combina dos vistas de cámara renderizadas en MuJoCo y el vector de estado articular, y la salida son 27 objetivos absolutos de articulación.

El entrenamiento se realizó sobre el subconjunto `posco_r2s_v7_tpn22d42_m45_square_joint27`, formado por 22 de los 45 episodios de teleoperación humana reasignados al modelo real2sim v7 de MuJoCo, muestreados con `numpy.default_rng(42).permutation(45)[:22]`. La model card indica que el draw de 11 episodios de la misma semilla está contenido en este draw de 22, lo que facilita experimentos de ablación comparables. El saggar pesa 400 g y la pantalla derecha se modela como pared de colisión. No se informa del número de tokens de entrenamiento, de la composición del dataset de teleoperación ni de si se aplicaron etapas de RLHF o DPO: en robótica de imitación este tipo de supervisión no es estándar y la model card no documenta ninguna.

## Capacidades

- Generación de trayectorias de control: predice chunks de 30 pasos de objetivos articulares absolutos para 27 grados de libertad del brazo y la mano derechos.
- Política de una sola tarea: exclusivamente el transporte de un saggar cuadrado sobre la bandeja derecha en el simulador v7; no generaliza a otras tareas ni a objetos distintos.
- Percepción visual multimodal: consume simultáneamente la cámara de cabeza y la cámara de muñeca derecha con resolución 192 x 336.
- Integración con LeRobot 0.4.4: los checkpoints incluyen pesos y estadísticas de normalización en el mismo archivo `model.pt`, por lo que no requieren artefactos externos.
- Despliegue en bucle de simulación: diseñado para ejecutarse en MuJoCo (real2sim) con la pantalla derecha como pared de colisión.
- No soporta tool calling, ni agentes multi-paso, ni capacidades lingüísticas o multilingües: es un modelo de control robótico, no un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitación robótica: permite reproducir exactamente el muestreo de 22 de 45 episodios con semilla 42 para estudiar la sensibilidad al número y selección de episodios de teleoperación.
- Evaluación real2sim de políticas: sirve para medir la brecha sim-a-real antes de desplegar el control en un robot físico, gracias al modelo MuJoCo con la pantalla derecha como pared de colisión.
- Comparación con el draw de 11 episodios de la misma semilla: el subconjunto contenido permite aislar el efecto del volumen de datos manteniendo constantes los episodios visitados.
- Línea base de una tarea de pick-and-place con articulación de mano: el formato joint27 (7 del brazo + 20 de la mano) es directamente reutilizable como referencia contra políticas que controlen la mano mediante sinergias.
- Estudio de chunking de acciones: el chunk de 30 pasos sirve para evaluar la compensación entre suavidad de trayectoria y reactividad ante colisiones en el agarre del saggar.
- Docencia e investigación de robótica de imitación: un pipeline completo, con o sin semilla documentada, hiperparámetros y esquema de checkpoints cada 10.000 pasos, utilizables como ejemplo reproducible en cursos.
- Pruebas de carga de checkpoints en LeRobot 0.4.4: el formato `model.pt` con pesos y estadísticas permite verificar el flujo de carga de políticas ACT sin dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,2 GB, que corresponde al conjunto de checkpoints `model.pt` del transformer ACT y las estadísticas de normalización; el peso de una inferencia individual no está desglosado.
- Entrenamiento: la model card indica un único NVIDIA B200 durante 80.000 pasos, con checkpoints cada 10.000.
- VRAM para inferencia: no disponible de forma explícita; el modelo es pequeño en comparación con LLM de miles de millones de parámetros (el repositorio completo ocupa 1,2 GB), por lo que cabe con holgura en GPU de consumo, si bien no se ha confirmado el valor exacto.
- GPU recomendadas: no disponible en la model card; por tamaño del artefacto, una RTX 4090 o una A100/H100 de inferencia serían sobredimensionadas, pero no hay confirmación.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch es la ruta documentada; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de política de control.
- Latencia y throughput: no se han publicado.

## Comparativa con modelos similares

| Aspecto | ACT posco (este modelo) | Políticas ACT estándar de LeRobot (referencia) | Diffusion Policy (referencia) |
|---|---|---|---|
| Parámetros | no disponible | no disponible | no disponible |
| Ventana de observación | chunk de 30 pasos; contexto no disponible | chunk configurable (por defecto, habitualmente 100) | horizonte de predicción configurable |
| Licencia | no disponible | Apache-2.0 en el repositorio de LeRobot | no disponible en la información proporcionada |
| Disponibilidad | 0 descargas, 1 like; artefacto de investigación | amplia, integrado en LeRobot | disponible en repositorios de investigación |
| Rendimiento | sin benchmarks | sin benchmarks en la información disponible | sin benchmarks en la información disponible |

No se han proporcionado datos de benchmarks ni de parámetros de los comparadores en la información disponible, por lo que la comparativa se limita a los aspectos de disponibilidad y formato.

## Limitaciones y advertencias

- Tarea única: no se puede reutilizar fuera del transporte del saggar cuadrado con brazo y mano derechos sobre la bandeja derecha.
- Dominio simulado (real2sim): los episodios provienen de un replay de teleoperación humana en el modelo MuJoCo v7, no de ejecución en robot físico; no hay evidencia de transferencia real.
- Licencia no declarada: sin licencia, no se puede asumir permiso de uso comercial; el artefacto debe tratarse como no licenciado para producción.
- Sin benchmarks ni métricas de éxito: no hay tasas de acierto, número de episodios de evaluación ni comparación con líneas base.
- Subconjunto reducido de datos: entrenado con 22 de 45 episodios, seleccionados con una semilla concreta; la model card no documenta el rendimiento con otros muestreos ni con el conjunto completo.
- Cero descargas y bajo interés de la comunidad (1 like): no hay evidencia de uso o validación externa.
- Sesgos: no documentados; en un pipeline de imitación se heredan los sesgos de la teleoperación humana utilizada, no analizados en la model card.
- Riesgo de alucinación y generalización en escenarios no vistos: propio de las políticas de imitación, especialmente con 22 episodios y una sola configuración de objeto y trayectoria.
- Ficha elaborada sin código de la model card ni configuraciones de inferencia accesibles, por lo que los detalles del pipeline (por ejemplo, resolución de inferencia o conversiones del vector de estado) no se han podido contrastar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tpn22d42-m45-square-joint27-80k
- Repositorio de LeRobot 0.4.4 (framework de carga): https://github.com/huggingface/lerobot
- Documentación de ACT en LeRobot: no disponible en la información proporcionada
- Dataset asociado `posco_r2s_v7_tpn22d42_m45_square_joint27` (metadatos referenciados en la model card: `meta/subset.json`): no disponible como enlace en la información proporcionada
- Paper de ACT (Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware): no disponible en la información proporcionada
