# napalna/tactile-v17-find-direct

## Resumen

`napalna/tactile-v17-find-direct` es un checkpoint de investigación de una política de aprendizaje por refuerzo (PPO) para un brazo robótico simulado UR10e equipado con una mano Sharpa Wave. El objetivo del modelo no es la manipulación finalista, sino la recolección de datos táctiles: el agente debe tocar, agarrar y levantar objetos de una mesa utilizando exclusivamente propiocepción y cinco pads táctiles en las puntas de los dedos, sin ninguna entrada visual. El autor lo publica como parte del proyecto `tactile-object-classification`, en la rama `exp/blind-collector`.

El checkpoint corresponde al paso 300,2 millones de pasos globales de entorno sobre un plan de 300 millones, entrenado con 2 GPUs y 4096 mundos paralelos en MuJoCo Warp con contactos rígidos. La observación combina ángulos, velocidades y targets articulares, pose del TCP, wrench de la brida, wrench táctil por pad, flag de contacto, punto, normal y acción previa, más una codificación CNN 1-D del tacto de los últimos 30 pasos. La acción son 28 incrementos de target articular (6 del brazo, 22 de la mano) a 20 Hz.

Es relevante porque ejemplifica una línea de trabajo emergente: políticas "ciegas" que generan datasets táctiles a gran escala en simulación para entrenar después modelos de percepción. No es un modelo de lenguaje ni un asistente; es un artefacto de robótica con un pipeline de RL muy específico y un repositorio de 0,0 GB que contiene pesos en formato `.pt`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política PPO (red `TacFind` con codificador CNN 1-D del tacto) para control continuo |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (histórico de 30 pasos táctiles como entrada) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, `torch.load(path)["model"]`) |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre MuJoCo Warp con contactos rígidos, en un escenario de mesa con 40 objetos YCB. El espacio de observación incluye estado propioceptivo del brazo y la mano (ángulos, velocidades y targets articulares, pose del TCP, wrench de la brida), señal táctil por pad (wrench táctil, flag de contacto, punto y normal de contacto) y la acción previa; a ello se suma una codificación CNN 1-D de la historia táctil de los últimos 30 pasos. La acción es un vector de 28 incrementos de target articular (6 del brazo UR10e y 22 de la mano Sharpa Wave) aplicados a 20 Hz.

La función de recompensa por paso es explícita y guía el comportamiento de recolección: `sense` 0,05 (fomentar el contacto), `grab` 0,0 (condición binaria: pulgar más otro pad sobre un mismo objeto durante 0,2 s y fuera de la mesa) y `lift` 5,0 × min(altura / 0,1 m, 1). El entrenamiento alcanzó 300,2 millones de pasos globales de entorno de un plan de 300 millones, con 2 GPUs y 4096 mundos en paralelo. No se documentan en la información disponible detalles sobre inicialización, currículo, RLHF/DPO (no aplica) ni innovaciones como decodificación especulativa.

## Capacidades

- Control continuo de un brazo UR10e de 6 grados de libertad y una mano Sharpa Wave de 22 actuadores a 20 Hz.
- Percepción táctil pura: integra wrench, punto y normal de contacto de cinco pads de punta de dedo.
- Codificación temporal del tacto mediante CNN 1-D sobre los últimos 30 pasos.
- Ejecución de conductas de contacto, agarre y elevación sobre 40 objetos YCB en simulación.
- Generación de trayectorias de recolección de datos táctiles para entrenamiento posterior de modelos de percepción.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento lingüístico, visión ni audio.
- No tiene capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Recolección de datasets táctiles a escala: el checkpoint se ejecuta en MuJoCo Warp con miles de mundos paralelos para generar episodios de contacto, agarre y elevación etiquetados con 40 objetos YCB, que después alimentan el entrenamiento de clasificadores táctiles.
- Estudio de políticas ciegas: sirve como referencia para investigar hasta qué punto la propiocepción y el tacto bastan para manipular sin visión, comparando curvas de recompensa y tasas de agarre frente a variantes con cámara.
- Preentrenamiento de representaciones táctiles: la CNN 1-D sobre 30 pasos puede reutilizarse como extractor de características en tareas posteriores de clasificación de objetos por tacto.
- Evaluación de entornos de simulación con contactos rígidos: el checkpoint permite validar la estabilidad de MuJoCo Warp con contactos stiff y 4096 mundos paralelos antes de escalar experimentos.
- Baseline para ablaciones de recompensa: la combinación `sense`/`grab`/`lift` documentada permite medir el efecto de modificar pesos o condiciones de agarre sobre la tasa de éxito.
- Docencia e investigación en RL robótico: un artefacto reproducible (config, métricas, curvas) para estudiar PPO en espacios de acción de 28 dimensiones con observaciones multimodales propioceptivas y táctiles.
- Generación de datos para sim-to-real: los episodios recolectados pueden usarse para entrenar políticas o perceptores que después se transfieran a un UR10e físico con mano Sharpa Wave.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el paso de entrenamiento (300,2 M de 300 M pasos globales de entorno) y la definición de la recompensa; no incluye tasas de éxito, precisión de agarre, curvas numéricas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política pequeña con codificador CNN 1-D, la inferencia individual es ligera, pero el tamaño exacto de la red no se documenta.
- GPU recomendadas: el entrenamiento se realizó con 2 GPUs y 4096 mundos paralelos en MuJoCo Warp; para inferencia basta una GPU consumer, aunque no se especifica modelo concreto.
- Cabe en GPU consumer: previsiblemente sí para inferencia, dado el tamaño del repositorio (0,0 GB) y la naturaleza de la política; no confirmado en la información disponible.
- Opciones de despliegue: carga mediante `torch.load(path)["model"]` en `tacfind.networks.model.TacFind`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la política opera a 20 Hz en simulación, pero no se reportan tiempos de inferencia por paso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de políticas táctiles ciegas ni resultados comparables de modelos de la misma categoría (por ejemplo, políticas de manipulación con visión o con tacto en MuJoCo) que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio, no una política de manipulación finalista; su propósito es recolectar datos táctiles, no resolver tareas de producción.
- Funciona únicamente en simulación (MuJoCo Warp) con un UR10e y una mano Sharpa Wave concretos; no hay evidencia de transferencia sim-to-real.
- No dispone de visión: depende por completo de propiocepción y tacto, lo que limita su aplicabilidad fuera del entorno entrenado.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución de los pesos.
- No se documentan sesgos, pero el conjunto de 40 objetos YCB introduce un sesgo de dominio claro hacia esas geometrías y materiales.
- Riesgo de sobreajuste al simulador y a los contactos rígidos de MuJoCo Warp; el comportamiento puede degradarse con cambios en fricción, masas o ruido de sensores.
- El repositorio tiene 0,0 GB y 0 descargas; la reproducibilidad depende del código en la rama `exp/blind-collector` y de la versión `20261206-162010_v17_find_direct`.
- No apto para aplicaciones lingüísticas, de visión, audio o agentes conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v17-find-direct
- Repositorio de código: https://github.com/AhnJinYoung/tactile-object-classification (rama `exp/blind-collector`)
