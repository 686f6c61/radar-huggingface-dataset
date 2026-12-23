# cwz19/wam-rl-robotwin-ckpt

## Resumen

WAM RL checkpoints (RoboTwin) es una colección de pesos de políticas de robótica entrenadas mediante aprendizaje por refuerzo (RL) sobre la política Efficient-WAM RoboTwin (etapa 3), construida sobre el modelo de generación de vídeo Wan2.2-TI2V-5B. El repositorio, publicado por el usuario cwz19, agrupa checkpoints de distintos experimentos de ajuste fino con RL orientados a tareas de manipulación en el entorno de simulación RoboTwin.

La colección se organiza en directorios por ejecución, cada uno con `latest.pt` o `best.pt` y un fichero `final_eval.json` con la tasa de éxito por tarea sobre 48 episodios. Los nombres de los directorios indican la configuración del experto entrenado: `action_*` corresponde solo al experto de acción, `both_*` combina vídeo y acción, y `video_*` entrena únicamente el experto de vídeo. También se incluye `evals_only/` con los JSON de evaluación de ejecuciones cuyos pesos no se subieron.

El interés de este repositorio es acotado pero específico: sirve como referencia reproducible de resultados de RL en políticas robóticas basadas en modelos de vídeo, con evaluaciones por tarea ya calculadas. No es un modelo de lenguaje ni un asistente general; es un artefacto de investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política Efficient-WAM (etapa 3) sobre Wan2.2-TI2V-5B, con expertos de acción y de vídeo |
| Parametros totales | No disponible (el modelo base Wan2.2-TI2V-5B tiene aproximadamente 5.000 millones de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La política subyacente es Efficient-WAM RoboTwin en su etapa 3, construida sobre Wan2.2-TI2V-5B, un modelo de generación de vídeo texto-imagen-a-vídeo de aproximadamente 5.000 millones de parámetros. La política se descompone en un experto de acción y un experto de vídeo, y los checkpoints del repositorio reflejan distintas combinaciones de entrenamiento: solo acción (`action_*`), vídeo y acción conjuntos (`both_*`) y solo vídeo (`video_*`).

El ajuste se realiza mediante aprendizaje por refuerzo sobre el entorno de simulación RoboTwin. Cada ejecución incluye un fichero `final_eval.json` con la tasa de éxito por tarea evaluada sobre 48 episodios, lo que permite comparar directamente las configuraciones. No se dispone de información sobre el algoritmo de RL empleado, el número de pasos de entrenamiento, la composición del dataset ni si hubo etapas previas de imitación o supervisión.

## Capacidades

- Ejecución de políticas de manipulación robótica en el entorno simulado RoboTwin.
- Generación de acciones motoras condicionadas por observaciones (experto de acción).
- Generación de predicciones de vídeo del entorno (experto de vídeo).
- Combinación de ambos expertos en la variante `both_*`.
- Evaluación reproducible por tarea mediante los ficheros `final_eval.json` (48 episodios por tarea).
- No soporta tool calling, agentes de lenguaje, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados de RL en robótica: cargar `best.pt` o `latest.pt` de una ejecución concreta y reevaluar sobre RoboTwin para verificar las tasas de éxito reportadas en `final_eval.json`.
- Comparación de configuraciones de experto: contrastar `action_*`, `both_*` y `video_*` para determinar si el experto de vídeo aporta mejora en tareas específicas de manipulación.
- Análisis de curvas de éxito por tarea: usar los JSON de `evals_only/` para estudiar qué tareas son más sensibles al ajuste con RL aunque no se disponga de los pesos.
- Punto de partida para nuevo ajuste fino: reutilizar los checkpoints como inicialización en experimentos posteriores de RL o imitación sobre RoboTwin.
- Estudio de políticas basadas en modelos de vídeo: analizar cómo un modelo de generación de vídeo de 5.000 millones de parámetros se comporta como base de una política de control.
- Validación de pipelines de evaluación: integrar los `final_eval.json` en herramientas de seguimiento de experimentos para comparar ejecuciones de forma automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `final_eval.json` con tasas de éxito por tarea sobre 48 episodios, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- El repositorio ocupa 17,7 GB, lo que sugiere pesos en precisión completa o mixta de un modelo de aproximadamente 5.000 millones de parámetros más los expertos adicionales.
- VRAM estimada para inferencia: no disponible con precisión; para un modelo de ~5.000 millones de parámetros en fp16 se requieren del orden de 10-12 GB solo para pesos, más memoria para activaciones y el entorno de simulación.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB o superiores (RTX 4090, A100 40/80 GB, H100), pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: no disponible. Los pesos están en `.pt` de PyTorch y requieren el código de Efficient-WAM RoboTwin para cargarse; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si se permite uso comercial, modificación o redistribución. Debe consultarse con el autor antes de cualquier uso en producción.
- El modelo base Wan2.2-TI2V-5B tiene sus propias condiciones de licencia que pueden afectar a los checkpoints derivados.
- Ámbito muy restringido: son políticas para el simulador RoboTwin, no modelos de lenguaje ni de propósito general. No deben evaluarse con benchmarks de NLP.
- No se documenta el algoritmo de RL, la composición de datos ni el número de pasos, lo que dificulta la reproducibilidad completa.
- Los pesos de algunas ejecuciones no se subieron (solo sus JSON en `evals_only/`), por lo que no todas las configuraciones son reproducibles.
- El repositorio procede de una limpieza de almacenamiento ("Auton scratch cleanup"), lo que sugiere que puede no mantenerse ni recibir soporte.
- Riesgo de sobreajuste a las tareas concretas de RoboTwin evaluadas; no hay evidencia de generalización a otros entornos o robots reales.
- No se especifican sesgos ni riesgos de alucinación en el sentido habitual de modelos de lenguaje, al no ser aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/cwz19/wam-rl-robotwin-ckpt
- Modelo base referenciado en la model card: `jiajun0613/Efficient-WAM_RoboTwin` (no se proporciona URL directa en la información disponible)
- Modelo de vídeo base: Wan2.2-TI2V-5B (no se proporciona URL directa en la información disponible)
- Entorno de simulación: RoboTwin (no se proporciona URL directa en la información disponible)
