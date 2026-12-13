# ishitag925/pi05-bee-seated16-half149-dagger-flat-lr5e-6-from36000-20261118

## Resumen

pi05-bee-seated16-half149-dagger-flat-lr5e-6-from36000-20261118 es un checkpoint de política robótica (policy) derivado de Pi0.5, entrenado mediante ajuste fino supervisado (SFT) combinado con rondas de DAgger (Dataset Aggregation) sobre un conjunto de datos de manipulación de marcos de colmena ("bee frame"). Lo desarrolla el usuario ishitag925 y se publica bajo la librería openpi, el ecosistema de entrenamiento e inferencia de políticas robóticas de Physical Intelligence. El modelo no es un LLM de propósito general: es un controlador visuomotor que mapea observaciones (imágenes de cámara y estado del robot) a secuencias de acciones motoras de 50 pasos para un brazo robótico Piper-X.

El interés de esta ficha es doble. Por un lado, documenta un caso realista de iteración DAgger en robótica: el modelo parte del checkpoint 36000 de un modelo base previo, retiene 149 de las 297 episodios originales y agrega trayectorias de "expert takeover" (el planificador/controlador automatizado toma el control cuando el aprendiz falla o se estanca en una extracción parcial del marco). Por otro, muestra el flujo de trabajo de openpi con checkpoints cada 500 actualizaciones, normalización asociada y trazabilidad de commits del dataset. El checkpoint verificado más reciente es el 45000, con 10000 actualizaciones adicionales en cola hasta el paso 46000 a una tasa de aprendizaje plana de 5e-6.

La relevancia práctica es acotada: es un artefacto de investigación muy específico (tarea de pickup de marcos de colmena con un robot Piper-X), con un repositorio de 223,9 GB y cero descargas en el momento de la consulta. No obstante, para quien entrene políticas robóticas con openpi, sirve como ejemplo documentado de cómo se estructura un pipeline DAgger con checkpoints verificables y provenance de dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (política visuomotora de openpi); detalles de capas y atención no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos por chunk) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints en `checkpoints/STEP/params` con activos de normalización (formato de fichero no especificado) |
| Libreria | openpi |
| Modelo base | ishitag925/pi05-bee-frame-pickup-yaw7-297-seated16-b64-rtx6000-from7500-20261117 |
| Dataset | ishitag925/bee-seated16-half149-dagger-from36000-20261118 |
| Checkpoint verificado | 45000 |
| Actualizaciones en cola | 10000 hasta el paso 46000 |
| Tasa de aprendizaje | 5e-6 plana |
| Batch global | 64 sobre 2 GPUs |
| Optimizador | AdamW reinicializado en el paso 36000; estado completo retenido localmente |
| EMA | deshabilitado |
| Tarea | pickup de marcos de colmena con robot Piper-X |

## Arquitectura y entrenamiento

El modelo se basa en Pi0.5, una política visuomotora de tipo vision-language-action (VLA) del ecosistema openpi. La arquitectura interna (número de capas, dimensiones, mecanismo de atención) no se detalla en la información proporcionada, por lo que no se puede confirmar si emplea atención completa, atención lineal u otro esquema. Lo que sí se especifica es la interfaz de acción: el adaptador lee directamente `expert_action_chunk`, que contiene 50 comandos expertos reales subsecuentes, con padding dentro de cada episodio. Es decir, el modelo predice chunks de 50 acciones motoras a partir de observaciones.

El entrenamiento combina SFT con DAgger. El conjunto de datos retiene exactamente 149 de los 297 episodios originales y agrega trayectorias de takeover experto: el aprendiz controla cada rollout hasta que se observa un fallo o un levantamiento parcial estancado, momento en el que el planificador/controlador automatizado completa la extracción del marco y una sujeción con agarre de dos segundos. El entrenamiento usa las observaciones y acciones registradas bajo control experto; los prefijos del aprendiz quedan solo como provenance. El ajuste es de modelo completo (full fine-tuning) sobre dos GPUs con batch global 64, sin EMA, y con AdamW reinicializado solo en el paso 36000 porque el artefacto origen del Hub contiene parámetros de política; el estado completo del optimizador se conserva localmente y se reanuda entre rondas DAgger. Cada checkpoint de 500 actualizaciones se publica con activos de normalización y un registro de provenance, y cada checkpoint anota el commit exacto del dataset. Los snapshots inmutables locales evitan que la rotación de checkpoints descarte una subida, y se verifican los hashes de los ficheros remotos.

## Capacidades

- Control visuomotor para manipulación robótica: genera chunks de 50 acciones motoras para un brazo Piper-X a partir de observaciones de cámara y estado del robot.
- Ejecución de la tarea de pickup de marcos de colmena ("bee frame"), incluyendo extracción completa del marco y sujeción con agarre de dos segundos.
- Aprendizaje por imitación con corrección experta: incorpora trayectorias de takeover experto mediante DAgger para corregir fallos y estancamientos del aprendiz.
- Reanudación de entrenamiento: soporta continuar desde checkpoints concretos (por ejemplo, 36000) conservando el estado del optimizador entre rondas.
- Trazabilidad de datos: cada checkpoint registra el commit exacto del dataset y verifica hashes remotos.
- No se documentan capacidades de lenguaje, tool calling, agentes multi-step, visión general, audio ni modo de razonamiento explícito; es una política robótica especializada, no un modelo conversacional.

## Casos de uso

- Automatización de la extracción de marcos de colmena en apicultura de investigación: el modelo controla el brazo Piper-X para extraer marcos completos y mantener una sujeción de dos segundos, tarea para la que fue entrenado específicamente con 149 episodios y correcciones DAgger.
- Iteración DAgger en laboratorio de robótica: sirve como punto de partida para nuevas rondas de corrección experta; el flujo documentado (checkpoints cada 500 pasos, provenance de dataset, reanudación del optimizador) es replicable para otros investigadores que quieran añadir correcciones sin reiniciar el entrenamiento.
- Referencia de reproducibilidad: al anotar cada checkpoint con el commit exacto del dataset y verificar hashes remotos, el modelo se puede usar como ejemplo de pipeline auditable en publicaciones o informes internos de un grupo de robótica.
- Evaluación comparativa de políticas VLA: permite comparar el rendimiento de Pi0.5 con y sin DAgger sobre la misma tarea y el mismo robot, midiendo la mejora en tasa de éxito de extracción y en estabilidad del agarre.
- Base para transferencia a tareas similares de manipulación de objetos planos con agarre: el adaptador que lee `expert_action_chunk` de 50 comandos puede reutilizarse para reentrenar sobre otros objetos con la misma interfaz de acción.
- Despliegue en banco de pruebas con dos GPUs: el entrenamiento documentado usa batch global 64 sobre dos GPUs, lo que da una referencia de configuración para reproducir el ajuste fino en hardware equivalente (por ejemplo, RTX 6000, según el nombre del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de tasa de éxito, error de posición, ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (223,9 GB) incluye múltiples checkpoints y activos de normalización, no el peso de un único modelo en memoria.
- GPU recomendadas: el modelo base se entrenó en configuración de dos GPUs tipo RTX 6000 (según el identificador `rtx6000` del nombre); el ajuste fino documentado usa dos GPUs con batch global 64.
- ¿Cabe en GPU de consumo? No disponible; no se especifica el tamaño de parámetros ni el formato de pesos, por lo que no se puede confirmar.
- Opciones de despliegue: librería openpi (entrenamiento e inferencia). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-bee-seated16-half149-dagger-flat-lr5e-6-from36000-20261118 | no disponible | no disponible (chunks de 50 acciones) | Pickup de marcos de colmena con Piper-X | no disponible | Hugging Face, 0 descargas |
| ishitag925/pi05-bee-frame-pickup-yaw7-297-seated16-b64-rtx6000-from7500-20261117 (modelo base) | no disponible | no disponible | Pickup de marcos de colmena con Piper-X | no disponible | Hugging Face |
| Otras políticas openpi / Pi0.5 públicas | no disponible | no disponible | Manipulación robótica general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (pickup de marcos de colmena) con un robot concreto (Piper-X); no es un modelo de propósito general y no se espera que generalice a otros objetos, brazos o entornos sin reentrenamiento.
- Dataset reducido: solo 149 episodios tras el filtrado de 297 originales, lo que limita la diversidad de escenarios y aumenta el riesgo de sobreajuste a las condiciones de laboratorio.
- Dependencia del planificador/controlador experto: las trayectorias de takeover provienen de un planificador/controlador automatizado, no de un operador humano; los fallos de ese controlador se propagan al entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Sin datos de benchmarks: no hay métricas publicadas de tasa de éxito ni de robustez, por lo que no se puede evaluar su rendimiento de forma objetiva sin ejecutarlo.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí riesgo de acciones erróneas o inseguras en el robot; se requiere supervisión y paradas de seguridad en el banco de pruebas.
- Idiomas no aplicables: el modelo no tiene interfaz de lenguaje; cualquier capa de instrucciones en lenguaje natural requeriría un componente adicional.
- Repositorio de gran tamaño (223,9 GB): la descarga y el almacenamiento pueden ser costosos; verificar los hashes remotos antes de usar los checkpoints.
- Checkpoint verificado más reciente: 45000; el 46000 está en cola y puede no estar disponible o estar incompleto en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ishitag925/pi05-bee-seated16-half149-dagger-flat-lr5e-6-from36000-20261118
- Modelo base: https://huggingface.co/ishitag925/pi05-bee-frame-pickup-yaw7-297-seated16-b64-rtx6000-from7500-20261117
- Dataset: https://huggingface.co/datasets/ishitag925/bee-seated16-half149-dagger-from36000-20261118
- Librería openpi: no disponible en la información proporcionada (repositorio no enlazado en la model card)
- Paper de Pi0.5: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
