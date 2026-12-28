# alexhegit/microduck-heist-stopgo-rocm

## Resumen

`alexhegit/microduck-heist-stopgo-rocm` es un controlador de política de locomoción para el robot caminante Microduck (de Pollen Robotics), entrenado con PPO sobre MuJoCo y exportado en formato ONNX. Recibe 61 observaciones y emite 14 objetivos de posición articular a 50 Hz, lo que lo convierte en un modelo de política robótica compacto pensado para ejecutarse en bucle de control en tiempo real, no en un modelo de lenguaje.

Según la model card, se trata de una resubmisión ROCm para el evento `sock-heist-6m` de la Microduck Arena, entrenada con `microduck_rl_unilab` sobre una GPU AMD ROCm, con un tiempo local reportado de 9,232 s y 5/5 en la ejecución diaria. El repositorio se mantiene como mirror de la copia mantenida en `alexhegit/microduck-policies` (ruta `heist-stopgo-xl330-unilab-v1`), cuyo `policy.onnx` comparte SHA-256 con el `policy.onnx` de este repositorio.

No hay información en la model card sobre arquitectura de red, número de parámetros, idiomas ni resultados de benchmarks, y el tamaño del repositorio aparece como 0,0 GB, por lo que la ficha refleja únicamente los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (entrenada con PPO sobre MuJoCo); detalles de capas y estructura no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones por paso, salida de 14 objetivos de posición articular, a 50 Hz |
| Tipos de cuantizacion | No disponible (exportación a ONNX, cuantización no indicada) |
| Idiomas soportados | No disponible (modelo de control robótico, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo `policy.onnx`; SHA-256 idéntico al de `heist-stopgo-xl330-unilab-v1.onnx` en `alexhegit/microduck-policies`) |

## Arquitectura y entrenamiento

Se trata de una política de control robótico entrenada con aprendizaje por refuerzo (PPO, Proximal Policy Optimization) sobre el simulador MuJoCo, usando el framework `microduck_rl_unilab`. El entrenamiento se realizó en una GPU AMD con ROCm, según indica la model card. No se detalla la arquitectura concreta de la red (tipo de capas, tamaño de representación, observaciones detalladas), ni el número de pasos de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas adicionales como dominio aleatorizado, currículum de recompensas o regularización.

El flujo de inferencia es un bucle de control a 50 Hz: recibe un vector de 61 observaciones del robot y produce 14 objetivos de posición articular. Al estar exportado a ONNX, es portable entre backends de ejecución y compatible con despliegue en distintos runtimes de inferencia, aunque no se especifica si el entrenamiento o la ejecución en el robot usan ONNX Runtime, ROCm u otro backend.

## Capacidades

- Control de locomoción de un robot caminante Microduck: genera 14 objetivos de posición articular a partir de 61 observaciones.
- Ejecución en bucle de control a 50 Hz, adecuada para políticas ligeras de tiempo real.
- Exportación a ONNX para portabilidad entre runtimes y plataformas.
- Entrenamiento con PPO en MuJoCo mediante `microduck_rl_unilab`.
- Despliegue en hardware AMD ROCm durante el entrenamiento.
- No es un modelo de lenguaje: no soporta tool calling, generación de texto, agentes, visión ni capacidades multilingües.

## Casos de uso

- Evaluación de política en la Microduck Arena: se usa como entrada en el evento `sock-heist-6m` para medir el rendimiento de la política en tareas de locomoción, con el tiempo local reportado de 9,232 s y 5/5 ejecuciones correctas.
- Benchmarking reproducible de PPO sobre MuJoCo: el hecho de que el `policy.onnx` comparta SHA-256 con la copia mantenida en `microduck-policies` permite reproducir resultados y comparar variantes de entrenamiento.
- Despliegue en bucle de control real del Microduck: la política de 61 observaciones a 14 acciones a 50 Hz es compatible con un controlador de frecuencia fija en el robot o en un simulador.
- Integración en pipelines de inferencia ONNX: al estar en ONNX, se puede cargar en ONNX Runtime sobre GPU/CPU y encadenar con otros módulos de percepción, sin depender de un framework de entrenamiento.
- Portabilidad entre plataformas AMD ROCm y otros backends: la exportación a ONNX permite mover la política de entornos de entrenamiento ROCm a entornos de evaluación o producción con otro hardware.
- Estudio comparativo de políticas para robots tipo Microduck: sirve como referencia de entrenamiento PPO en MuJoCo frente a otras políticas.ejecutando la misma interfaz de observaciones y acciones.
- Verificación de integridad de artefactos: el SHA-256 compartido entre mirrors permite auditar que la versión usada en evaluación coincide con la publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona para esta resubmisión ROCm un tiempo local de 9,232 s y una puntuación de 5/5 en la ejecución diaria del evento `sock-heist-6m`, sin datos adicionales de métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tipo de modelo (política ligera en ONNX de 61 entradas y 14 salidas) sugiere requisitos muy bajos, pero no se aportan cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó sobre GPU AMD ROCm, y no se especifica el modelo concreto.
- Cabida en GPU de consumo: no disponible; no se indica hardware objetivo de despliegue.
- Opciones de despliegue: ejecución de `policy.onnx` mediante un runtime ONNX (ONNX Runtime u otro), dado que el artefacto publicado es ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de política robótica.
- Latencia y throughput estimados: no disponibles; se conoce únicamente la frecuencia de control objetivo de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alexhegit/microduck-heist-stopgo-rocm` | Política PPO MuJoCo (ONNX) | 61 observaciones / 14 objetivos articulares a 50 Hz | Apache 2.0 | Hugging Face (mirror de `heist-stopgo-xl330-unilab-v1`) |
| `heist-stopgo-xl330-unilab-v1` (en `alexhegit/microduck-policies`) | Política PPO MuJoCo (ONNX) | Misma interfaz; mismo SHA-256 que `policy.onnx` | Apache 2.0 | Hugging Face (copia mantenida) |

No se dispone de datos comparativos sobre otras políticas de la Microduck Arena ni sobre versiones alternativas de este controlador.

## Limitaciones y advertencias

- Repositorio mirror: la model card indica que la copia mantenida está en `alexhegit/microduck-policies` (ruta `heist-stopgo-xl330-unilab-v1`) y que este repositorio se conserva por compatibilidad con entradas existentes de la Arena. Las nuevas versiones se publican en el repositorio mantenido.
- Ausencia de documentación técnica: no se detalla la arquitectura de red, los parámetros totales, el dataset de entrenamiento ni las métricas de rendimiento, lo que dificulta su evaluación.
- Sin benchmarks publicados: no hay resultados comparativos que permitan valorar su rendimiento frente a otras políticas.
- Dominio restringido: es un modelo de control de locomoción para el Microduck y el evento `sock-heist-6m`, no un modelo de propósito general; no soporta texto, visión ni lenguaje.
- Generalización no verificada: al depender de una única métrica reportada (9,232 s, 5/5) en un evento específico, no hay evidencia publicada de robustez fuera de ese escenario.
- Licencia Apache 2.0: permite uso comercial con atribución y concesión de patentes, pero se debe revisar la procedencia del modelo base y las dependencias de entrenamiento (MuJoCo tiene su propia licencia, independiente de la del modelo).
- Repositorio de tamaño 0,0 GB y con 0 descargas y 0 likes en el momento de la consulta: disponibilidad y mantenimiento limitados.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-heist-stopgo-rocm
- Repositorio mantenido de políticas: https://huggingface.co/alexhegit/microduck-policies
- Copia mantenida de la política: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/heist-stopgo-xl330-unilab-v1
- ONNX en el repositorio mantenido: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/heist-stopgo-xl330-unilab-v1/heist-stopgo-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
