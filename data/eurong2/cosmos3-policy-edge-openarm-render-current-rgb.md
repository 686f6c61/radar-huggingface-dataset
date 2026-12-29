# Eurong2/cosmos3-policy-edge-openarm-render-current-rgb

## Resumen

Cosmos3 policy (Edge) para OpenArm es un ajuste fino del modelo base Cosmos3-Edge orientado a robótica de manipulación bimanual. El autor (Eurong2) lo ha entrenado exclusivamente sobre 7.069 episodios simulados de pick-and-place (más 343 de validación), sin datos de robot real, para el robot OpenArm. El modelo recibe una vista RGB de cámara de cabeza, un render del robot desde la misma cámara, el estado articular y una instrucción en lenguaje natural, y predice conjuntamente el RGB futuro, el render futuro y una secuencia de 32 acciones a 20 Hz con comandos articulares de 28 dimensiones.

La particularidad de esta variante es el enrutado de atención: las acciones pueden leer el flujo de render y el fotograma RGB actual, pero la atención desde las acciones hacia el RGB futuro está bloqueada. El autor publica dos versiones hermanas con los mismos datos y pasos: `rgb-only` (sin render) y `rgb-render` (las acciones leen ambos flujos de vídeo). Es relevante porque ejemplifica el patrón actual de políticas robóticas basadas en modelos de vídeo (world models) aplicadas a robots bimanuales de código abierto, y porque el checkpoint se distribuye en formato DCP de PyTorch con pesos en bfloat16 y EMA en float32.

El modelo se sirve mediante el repositorio `openarm-mine` del autor y solo se ha validado en inferencia offline sobre ventanas simuladas: no se ha probado en el robot ni en bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion/generativo de video Cosmos3-Edge adaptado como politica robotica (prediccion conjunta de video RGB, render y acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de 9 fotogramas de video por cada 32 acciones) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16 y EMA en float32) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | PyTorch distributed checkpoint (DCP); `net.*` en bfloat16 y `net_ema.*` en float32 |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Edge y se ajusta para actuar como política visuomotora sobre el robot bimanual OpenArm. La entrada combina una vista RGB de la cámara de cabeza, un render del robot desde esa misma cámara, el estado articular y una instrucción; la salida es conjunta: RGB futuro, render futuro y 32 pasos de acción a 20 Hz con comandos de junta de 28 dimensiones. El diseño de atención permite que las acciones consulten el render y el RGB actual, pero bloquea la atención de las acciones hacia el RGB futuro; esta variante se denomina en el repositorio como "actions read render + current rgb".

El entrenamiento usó 7.069 episodios simulados de pick-and-place (343 adicionales reservados para validación), sin datos de robot real, durante 60.000 pasos con batch de 32. La configuración de vídeo emplea 9 fotogramas por cada 32 acciones con `resolution: '256'`. No se documenta en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento, ni la composición detallada del dataset más allá de la simulación.

## Capacidades

- Predicción de acciones robóticas bimanuales: 28-D de comandos articulares, en chunks de 32 pasos a 20 Hz.
- Predicción conjunta de vídeo RGB futuro y render futuro del robot.
- Condicionamiento multimodal: imagen RGB, render, estado articular e instrucción en lenguaje natural.
- Enrutado de atención selectivo: las acciones leen render y RGB actual, sin acceso al RGB futuro.
- Acondicionamiento por instrucción textual (no se especifica el idioma ni el formato de instrucción).
- Inferencia offline validada sobre ventanas simuladas; no se ha probado en bucle cerrado ni en robot real.

## Casos de uso

- Investigación en políticas visuomotoras bimanuales: el modelo sirve como línea base reproducible para estudiar el efecto de condicionar las acciones en un render del robot frente a solo RGB, comparando con las variantes `rgb-only` y `rgb-render` del mismo autor.
- Evaluación offline de políticas en simulación: permite medir error de predicción de acciones (MAE) sobre episodios de validación sin necesidad de ejecutar el robot, como en la comprobación reportada en A100 (0.108 rad frente a 0.291 rad de mantener quieto).
- Generación de datos sintéticos de vídeo para entrenamiento: al predecir RGB y render futuros, el modelo puede usarse para aumentar episodios simulados de pick-and-place con nuevas trayectorias condicionadas por instrucción.
- Estudio de world models en robótica: la arquitectura permite analizar cómo el modelo representa la dinámica de la escena y del propio cuerpo del robot a partir de render y RGB.
- Base para ajuste fino en tareas de manipulación concretas: el checkpoint DCP con pesos bfloat16 y EMA facilita reentrenar sobre nuevos episodios simulados o datos reales del OpenArm.
- Transferencia sim-to-real como línea de trabajo: aunque no se ha probado en hardware, el pipeline de servido del repositorio `openarm-mine` permite desplegar el modelo en el robot para experimentos de transferencia.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| MAE brazo derecho y mano | 0.108 rad | 60 ventanas simuladas no vistas, en A100 |
| Referencia mantener quieto | 0.291 rad | Mismo conjunto de evaluación |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 20,2 GB en disco; el checkpoint contiene dos copias de los pesos (`net.*` en bfloat16 y `net_ema.*` en float32), lo que implica una huella de VRAM del orden de decenas de GB en inferencia, si bien no se publica una cifra exacta.
- Comprobado en una NVIDIA A100 (la model card indica "Checked on an A100"); no se especifican modelos alternativos recomendados.
- No hay datos sobre si cabe en GPU de consumo (RTX 4090, etc.); dado el tamaño del repo y la doble copia de pesos, es poco probable en configuraciones de 24 GB sin cuantización adicional, pero no está confirmado.
- Opciones de despliegue: servidor propio del autor en `https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy` (instrucciones en `cosmos3_policy/OPENARM.md`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Datos | Contexto / acción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3 policy Edge - OpenArm (render + current rgb) | Cosmos3-Edge | 7.069 episodios simulados | 32 acciones a 20 Hz, 9 fotogramas de vídeo | no disponible | Hugging Face (Eurong2) |
| Cosmos3 policy Edge - OpenArm rgb-only | Cosmos3-Edge | 7.069 episodios simulados | Igual, sin render | no disponible | Hugging Face (Eurong2) |
| Cosmos3 policy Edge - OpenArm rgb-render | Cosmos3-Edge | 7.069 episodios simulados | Igual, acciones leen ambos vídeos | no disponible | Hugging Face (Eurong2) |

No se dispone de datos de rendimiento comparativos entre las tres variantes en la información proporcionada. Alternativas de otros autores para OpenArm o políticas basadas en Cosmos3: no disponible.

## Limitaciones y advertencias

- Entrenado únicamente con datos simulados (pick-and-place); no hay evidencia de rendimiento en el robot real ni en bucle cerrado.
- La evaluación publicada se limita a 60 ventanas simuladas de episodios no vistos, con una única métrica de MAE de acciones.
- La licencia no está indicada, por lo que el uso comercial y la redistribución no están claramente autorizados.
- No se especifican idiomas soportados ni el formato exacto de instrucción en lenguaje natural.
- El checkpoint no incluye el estado del optimizador y las rutas del `config.yaml` apuntan a rutas de clúster del autor.
- El repositorio de servido contiene otras carpetas para otros modelos que no cargan estos pesos; hay que usar estrictamente `cosmos3_policy`.
- Sin datos de sesgos, alucinación en vídeo generado ni comportamiento fuera de la distribución de pick-and-place simulado.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb
- Variante rgb-only: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-only
- Variante rgb-render: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-render
- Servidor de política: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy
- Instrucciones de despliegue: `cosmos3_policy/OPENARM.md` (en el repositorio anterior)
