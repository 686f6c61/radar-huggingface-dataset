# alexhegit/microduck-sprint-straight-cmd

## Resumen
`alexhegit/microduck-sprint-straight-cmd` es una política de control para el robot caminante Microduck, distribuida en formato ONNX y etiquetada como `microduck-policy` y `robotics`. El autor es la cuenta de Hugging Face `alexhegit`, y el modelo forma parte del evento `hill-climb-1m5` de la Microduck Arena, un espacio alojado por Pollen Robotics. La tarea concreta es un sprint en línea recta con control de rumbo en bucle cerrado.

La política recibió entrenamiento con PPO sobre el simulador MuJoCo, mediante el código `microduck_rl_unilab`, ejecutado en una GPU AMD con ROCm. El contrato de inferencia está definido: 61 observaciones de entrada y 14 objetivos de posición articular como salida, a una frecuencia de 50 Hz. La model card indica que este repositorio es un espejo: la copia mantenida se publica en `alexhegit/microduck-policies`, bajo el nombre `sprint-straight-cmd-xl330-unilab-v1`, con el mismo SHA-256.

La relevancia de la ficha radica en que documenta un caso real de políticas de robótica entrenadas y desplegadas en ONNX, con un flujo de trabajo completo de RL (simulación, entrenamiento PPO y exportación a un runtime de inferencia). La licencia es Apache 2.0, lo que permite reutilización comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (red neuronal; topología interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control sin contexto de texto) |
| Tipos de cuantización | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Datos de interfaz de la política, según la model card:

| Elemento | Valor |
|---|---|
| Entrada | 61 observaciones |
| Salida | 14 objetivos de posición articular |
| Frecuencia de control | 50 Hz |
| Tarea | Sprint en línea recta con control de rumbo en bucle cerrado |
| Identificador de checkpoint | `sprint_straight_cmd/model_32250` |
| Nombre mantenido en el repositorio principal | `sprint-straight-cmd-xl330-unilab-v1` |

## Arquitectura y entrenamiento
La política se obtiene mediante aprendizaje por refuerzo con el algoritmo PPO sobre MuJoCo, usando el proyecto `microduck_rl_unilab`. El contrato observación-acción es de 61 entradas y 14 salidas, y el bucle de control se ejecuta a 50 Hz. La tarea entrenada es un desplazamiento en línea recta con regulación de rumbo en bucle cerrado, es decir, la política corrige la orientación durante el avance y no solo ejecuta una trayectoria precomputada. El entrenamiento se realizó en una GPU AMD con ROCm, algo poco habitual en el ecosistema de RL para robótica, dominado por CUDA.

La model card no detalla la topología de la red (número de capas, anchuras, funciones de activación), el número de pasos de entrenamiento ni la composición del dominio de entrenamiento. Tampoco indica si se aplicó algún tipo de regularización por dominio o ruido en las observaciones. El artefacto exportado es un único fichero ONNX, lo que permite inferencia sin GPU y sin dependencias de entrenamiento; el repo ocupa 0,0 GB en el momento de la consulta. La versión mantenida se denomina `sprint-straight-cmd-xl330-unilab-v1` y conserva el mismo SHA-256 que `policy.onnx` en este espejo.

## Capacidades
- Generación de comandos de posición articular: 14 objetivos de posición a partir de 61 observaciones, a 50 Hz.
- Control de rumbo en bucle cerrado durante un sprint en línea recta sobre el robot Microduck.
- Inferencia mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch en el despliegue.
- Integración como entrada en la Microduck Arena, evento `hill-climb-1m5`.
- Funcionamiento exclusivamente como política de control: no procesa texto, imágenes ni audio.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso
- Evaluación en la Microduck Arena: subir el `policy.onnx` como entrada del evento `hill-climb-1m5` para comparar la política frente a otras con el mismo robot y la misma tarea.
- Referencia para reproducir un pipeline de RL: el par `microduck_rl_unilab` más este ONNX sirve como ejemplo funcional de PPO en MuJoCo con exportación a ONNX, útil para equipos que quieran construir su propio pipeline.
- Punto de partida para ajuste fino de una política de locomoción: la tarea de sprint recto con control de rumbo es una habilidad base razonable sobre la que entrenar variantes (giros, cambios de velocidad) reutilizando el contrato 61 en 14 a 50 Hz.
- Validación de despliegue en hardware de borde: al ser ONNX de tamaño reducido, permite comprobar la latencia de inferencia en placas como Jetson o Raspberry Pi con ONNX Runtime antes de comprometer un diseño.
- Formación técnica interna: la ficha y el artefacto documentan un caso de entrenamiento de RL en ROCm con un robot realista de juguete, útil para externas sobre alternativas a CUDA en robótica.
- Pruebas de regresión en simulación: integrar la política en un bucle MuJoCo propio y medir desviación lateral y rumbo para fijar un umbral de aceptación antes de sustituir políticas existentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión. La red es pequeña (61 entradas, 14 salidas) y el repositorio ocupa 0,0 GB, por lo que se espera inferencia en CPU con muy poca memoria; el autor no publica el tamaño del fichero ONNX ni el número de parámetros.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una GPU AMD con ROCm, pero la model card no especifica el modelo de GPU.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido; no hay confirmación explícita en la model card.
- Despliegue: inferencia mediante ONNX Runtime (CPU o GPU), o cualquier runtime compatible con ONNX. No se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: el bucle de control está fijado a 50 Hz, lo que deja un presupuesto de 20 ms por iteración; no se publican medidas de latencia reales ni de composición del bucle (sensores, comunicación con actuadores).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / Salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-sprint-straight-cmd` | Política de locomoción Microduck | 61 observaciones / 14 objetivos a 50 Hz | PPO + MuJoCo, ROCm | Apache 2.0 | Hugging Face, espejo del repo `alexhegit/microduck-policies` |
| `sprint-straight-cmd-xl330-unilab-v1` | Misma política, versión mantenida | 61 observaciones / 14 objetivos a 50 Hz | PPO + MuJoCo, ROCm | Apache 2.0 | `alexhegit/microduck-policies`, mismo SHA-256 |
| Otras políticas de la Microduck Arena (`hill-climb-1m5`) | Políticas de locomoción | no disponible | no disponible | no disponible | Hugging Face Spaces (Pollen Robotics) |

No se dispone de datos públicos de comparación con otras políticas del mismo evento; la única comparación disponible es la equivalencia exacta entre este espejo y la versión mantenida en el repositorio principal.

## Limitaciones y advertencias
- Es un espejo, no la fuente principal: las nuevas versiones se publican en `alexhegit/microduck-policies`. Para trabajo nuevo conviene usar la versión mantenida.
- La model card mezcla nombres: el encabezado interno dice `hill-straight-rocm`, pero el ID del repositorio y la versión mantenida se refieren a `sprint-straight-cmd`. Puede haber confusión sobre la tarea exacta entre el remolino `hill-climb-1m5` de la arena y la tarea de sprint recto.
- Tarea muy estrecha: solo sprint en línea recta con control de rumbo. No cubre giros, obstáculos, terrenos variables ni otras habilidades de locomoción.
- No se documenta el dominio de entrenamiento (ruido, fricción, masa, retardos), por lo que la transferencia a hardware físico es incierta y puede degradarse fuera de las condiciones de simulación.
- Alucinación: no aplica en el sentido de modelos de lenguaje, pero sí el riesgo de comportamiento fuera de distribución no validado en simulación.
- No hay datos de sesgos ni de idioma: el modelo no es lingüístico, así que las evaluaciones de sesgo y multilingüismo no aplican.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y avisos de cambios; no impone restricciones de uso específicas sobre robótica.
- Para producción: exige validación física, límites de seguridad de las articulaciones y pruebas de fallo antes de controlar un robot real. La model card no incluye protocolo de pruebas ni datos de fiabilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: disponibilidad de soporte comunitario no verificable.

## Enlaces
- https://huggingface.co/alexhegit/microduck-sprint-straight-cmd
- https://huggingface.co/alexhegit/microduck-policies
- https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/sprint-straight-cmd-xl330-unilab-v1
- https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sprint-straight-cmd-xl330-unilab-v1/sprint-straight-cmd-xl330-unilab-v1.onnx
- https://huggingface.co/spaces/pollen-robotics/microduck-arena
- https://github.com/rocPAI-Forge/microduck_rl_unilab
