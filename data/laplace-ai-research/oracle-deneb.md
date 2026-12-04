# Laplace-AI-Research/Oracle-Deneb

## Resumen

Oracle-Deneb es un adaptador LoRA de rango 16 desarrollado por Laplace Research como parte de la familia Laplace Oracle, compuesta por seis modelos. No es un asistente de propósito general: es un modelo especializado en adquirir evidencia con presupuesto limitado, emitir pronósticos binarios calibrados y decidir cuándo detener la recogida de información. En cada episodio el modelo observa un mundo binario sintético con una ley de probabilidad pública, un menú de lecturas de sensores con precio y un presupuesto de 0, 2, 4 u 8 créditos; debe comprar lecturas de una en una o detenerse y reportar una probabilidad.

El adaptador se monta sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer autorregresivo multimodal con bucles de 26.400 millones de parámetros. El adaptador en sí tiene 13.034.496 parámetros (un único archivo `adapter_model.safetensors` de 52 MB) y se aplica sobre las proyecciones de atención de las 24 capas del base y sobre el `lm_head`, dejando congeladas las capas MLP y de expertos.

Oracle-Deneb es el modelo de aprendizaje por refuerzo del par de semillas 389: parte de Oracle-Cygnus y continúa el entrenamiento optimizando directamente la recompensa de la tarea. Su relevancia es acotada pero nítida: sirve como banco de pruebas reproducible para investigar razonamiento bajo coste de información, calibración probabilística y políticas de parada. El autor advierte explícitamente que no está pensado para pronosticar eventos reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre transformer autorregresivo multimodal con bucles (Inkling 2 Mini) |
| Parametros totales | 13.034.496 en el adaptador, sobre un base de 26.400 millones |
| Parametros activos | no disponible (el base no se documenta como MoE en la información proporcionada) |
| Longitud de contexto | 4.096 tokens en evaluación |
| Tipos de cuantizacion | no disponible (depende del runtime del modelo base) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 para el adaptador; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (`adapter_model.safetensors`, formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado a las proyecciones de atención de las 24 capas del base y al `lm_head`, con 290 tensores en total. Las capas MLP y de expertos permanecen congeladas. El modelo base es un transformer autorregresivo multimodal con bucles, servido como `thinkingmachines/Inkling-2-Mini:peft:65536:free`; el tokenizador y la plantilla de chat corresponden a la revisión `c9d0283`. La entrada es texto en el formato de prompt de Oracle (observación pública e historial del episodio) y la salida es una acción por turno: compra de sensor o parada con probabilidad. En evaluación se usó temperatura 0, esfuerzo cero, un máximo de 128 tokens generados por turno y 512 por episodio.

Los datos de entrenamiento son íntegramente sintéticos: cada mundo procede del simulador Oracle, con ley de probabilidad pública y lecturas de sensores con semilla, sin datos web, personales ni de terceros. Las familias de entrenamiento se mantienen separadas de las dos familias estructurales reservadas para evaluación fuera de distribución. Oracle-Deneb continúa desde Oracle-Cygnus con 32 lotes de aprendizaje por refuerzo; cada lote contiene 16 mundos y cuatro rollouts por mundo a temperatura 1, con tasa de aprendizaje 3e-5, ventajas leave-one-out dentro de cada mundo y un objetivo de suma de tokens con muestreo por importancia. La recompensa es la recompensa neta de la tarea. La selección de checkpoints se hizo solo sobre 256 mundos de desarrollo, con criterios en cascada: tasa de validez de al menos el 99 %, mayor recompensa neta media, menos tokens de salida, cuarto más temprano y menor tasa de aprendizaje. El estudio ejecutó un paso supervisado y 16 pasos de optimizador de refuerzo más de lo que permitía su diseño congelado, desviación que la System Card reporta sin enmendar.

## Capacidades

- Pronóstico binario calibrado: emite una probabilidad tras razonar sobre la ley pública del mundo y las lecturas observadas.
- Adquisición de evidencia con presupuesto: elige qué sensor comprar en cada paso según su coste en créditos y su valor informativo esperado.
- Política de parada: decide cuándo dejar de comprar lecturas y reportar, equilibrando precisión y coste.
- Razonamiento multi-paso dentro de un episodio: mantiene el historial de acciones y observaciones en una ventana de 4.096 tokens.
- Salida estructurada según una gramática de acciones definida en el repositorio Oracle (compra o parada con probabilidad).
- No soporta tool calling genérico, ni funciones de agente fuera del simulador, ni visión, audio o generación de código como capacidades entrenadas.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en adquisición de evidencia con coste: el modelo sirve como política de referencia entrenada por RL para comparar contra baselines heurísticos o supervisados en el simulador Oracle, usando el scorer y el código del repositorio.
- Estudio de calibración probabilística: al emitir probabilidades binarias en mundos con ley conocida, permite medir error cuadrático, calibración y sobreconfianza de forma exacta y reproducible.
- Análisis de políticas de parada: con presupuestos de 0, 2, 4 y 8 créditos, se puede estudiar cómo varía la relación coste-precisión y qué estrategias de stopping emergen del entrenamiento por refuerzo.
- Evaluación fuera de distribución: las dos familias estructurales reservadas permiten probar la generalización de la política a mundos con estructura distinta de la vista en entrenamiento.
- Reproducción de experimentos de RL: la receta (32 lotes, 16 mundos por lote, cuatro rollouts, ventajas leave-one-out, tasa 3e-5) está documentada y puede replicarse sobre el mismo base para estudiar estabilidad del entrenamiento.
- Docencia y divulgación: el playground web reproduce episodios grabados y cálculos exactos en el navegador, útil para explicar razonamiento bayesiano y valor de la información sin infraestructura propia.
- Comparación entre los seis modelos Oracle: al compartir base y formato de prompt, permite aislar el efecto del par de semillas y de la fase de RL frente a la supervisada.

## Benchmarks y rendimiento

La información proporcionada solo define la métrica de recompensa neta por episodio, R = -(p-y)² - 0.01·c - ..., truncada en el material disponible. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 52 MB; los requisitos reales son los del modelo base Inkling 2 Mini de 26.400 millones de parámetros.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base (no documentada aquí).
- GPU recomendadas: no disponible. Por el tamaño del base, un despliegue en precisión completa requeriría GPUs de centro de datos (A100/H100); no se confirma en la documentación.
- Ajuste en GPU de consumo: no confirmado; requeriría cuantización del base, extremo no verificado por el autor.
- Opciones de despliegue: todos los resultados reportados se produjeron en el runtime alojado Thinking Machines Tinker usado para el entrenamiento. No se proporciona receta de inferencia autónoma probada, y la carga local del adaptador no se ha verificado para paridad numérica con los resultados reportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oracle-Deneb | 13,03 M de adaptador sobre base de 26,4 B | 4.096 tokens | Adquisición de evidencia y pronóstico binario | Apache 2.0 (adaptador) | Hugging Face, pesos PEFT |
| Oracle-Cygnus | no disponible | no disponible | Misma tarea; predecesor supervisado de Deneb | no disponible | Hugging Face |
| Inkling 2 Mini | 26,4 B | no disponible | Modelo base multimodal de propósito general | licencia propia del base | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente de propósito general y no debe usarse para pronosticar eventos reales; el propio autor lo restringe a investigación sobre evidencia con presupuesto, calibración y parada.
- Entrenado exclusivamente con datos sintéticos del simulador Oracle; no ha visto datos web, personales ni de terceros, lo que limita su transferencia fuera de ese entorno.
- Solo inglés.
- Ventana de contexto de 4.096 tokens en evaluación; episodios más largos no están cubiertos.
- Dependencia del formato de prompt y de la gramática de acciones del repositorio Oracle; fuera de ese formato el comportamiento no está caracterizado.
- Paridad numérica no verificada en carga local: los resultados reportados se obtuvieron en el runtime alojado Tinker, y el servicio no exponía una revisión inmutable de los pesos servidos.
- Desviación de protocolo declarada: un paso supervisado y 16 pasos de optimizador de refuerzo por encima del diseño congelado.
- La licencia Apache 2.0 cubre únicamente los derechos de Laplace sobre el adaptador; el uso del base queda sujeto a la política de uso aceptable de Thinking Machines.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al operar sobre mundos sintéticos con ley pública, el modo de fallo relevante es la mala calibración o la política de compra subóptima, no la factualidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laplace-AI-Research/Oracle-Deneb
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del tokenizador y plantilla de chat: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Artículo de lanzamiento: https://laplaceresearch.org/oracle/
- System Card: https://laplaceresearch.org/oracle/system-card/
- Código (simulador, prompt, gramática de acciones, scorer, baselines): https://github.com/Laplace-AI-Research/oracle
- Dataset: https://huggingface.co/datasets/Laplace-AI-Research/Oracle-Dataset
- Dataset card: https://github.com/Laplace-AI-Research/oracle/blob/main/docs/dataset-card.md
- Playground: https://laplaceresearch.org/playground/oracle/
- Modelo predecesor Oracle-Cygnus: https://huggingface.co/Laplace-AI-Research/Oracle-Cygnus
- Política de uso aceptable de Inkling 2 Mini: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
