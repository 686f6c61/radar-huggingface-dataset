# Laplace-AI-Research/Oracle-Aquila

## Resumen

Oracle-Aquila es un adaptador LoRA de rango 16 desarrollado por Laplace Research sobre el modelo base Inkling 2 Mini (26.4B parámetros) de Thinking Machines. No es un asistente de propósito general, sino un modelo especializado en un problema muy concreto: la adquisición presupuestada de evidencia. En cada episodio, el modelo se enfrenta a un mundo binario sintético con una ley de probabilidad pública, un menú de lecturas de sensores con precios y un presupuesto de 0, 2, 4 u 8 créditos; debe decidir qué lectura comprar, cuándo parar y qué probabilidad reportar.

El adaptador tiene 13.034.496 parámetros entrenables distribuidos en 290 tensores, aplicados sobre las proyecciones de atención de las 24 capas del modelo base y sobre la cabeza de desembebido (`lm_head`), con las capas MLP y de expertos congeladas. Forma parte de una familia de seis modelos Oracle; Oracle-Aquila es el modelo supervisado del par de semillas 271, y su descendiente por aprendizaje por refuerzo es Oracle-Altair.

La relevancia del modelo es fundamentalmente investigadora: proporciona un banco de pruebas controlado y reproducible para estudiar cómo un modelo aprende a valorar la información, calibrar probabilidades y decidir cuándo dejar de recoger evidencia. Se publica bajo licencia Apache 2.0 (solo para los derechos de Laplace sobre el adaptador) y está explícitamente desaconsejado para pronosticar eventos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre transformer autorregresivo multimodal con bucle (looped transformer) |
| Parametros totales | 13.034.496 parámetros del adaptador sobre un modelo base de 26.4B parámetros |
| Parametros activos | no disponible (no es MoE; el adaptador es denso) |
| Longitud de contexto | 4.096 tokens en evaluación (el base se sirve con contexto de 65.536) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 (derechos de Laplace sobre el adaptador); el modelo base mantiene su propia licencia y política de uso aceptable |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 52 MB), configuración PEFT en `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling 2 Mini, un transformer autorregresivo multimodal con arquitectura de bucle (looped transformer) de 24 capas y 26.4B parámetros. El LoRA de rango 16 con alpha 32 se inserta únicamente en las proyecciones de atención de las 24 capas y en la matriz de desembebido (`lm_head`); las capas MLP y de expertos permanecen congeladas. El adaptador consta de 290 tensores y 13.034.496 parámetros entrenables.

El entrenamiento es supervisado (SFT) sobre demostraciones de un profesor exacto generadas por el simulador Oracle: 3.315 turnos de profesor con 76.476 tokens supervisados, batch de 64, entropía cruzada sobre la salida del asistente con las posiciones del prompt enmascaradas y tasa de aprendizaje 2e-4 (seleccionada frente a 1e-4 en la primera semilla). Los datos son completamente sintéticos: cada mundo procede del simulador, con ley de probabilidad pública y lecturas de sensores con semilla; no se usó ningún dato web, personal ni de terceros. Las familias de entrenamiento se mantienen separadas de las dos familias estructurales reservadas para evaluación fuera de distribución. La selección de checkpoints se hizo sobre 256 mundos de desarrollo, exigiendo primero una tasa de validez de al menos el 99 %, luego la mayor recompensa neta media, después menos tokens de salida, un cuartil anterior y una tasa de aprendizaje menor. El estudio reconoce una desviación de protocolo no enmendada: se ejecutaron una ronda supervisada más y 16 pasos de optimizador de RL más de los que permitía el diseño congelado.

## Capacidades

- Decisión secuencial sobre qué lectura de sensor adquirir en un menú con precios, en un entorno binario sintético con ley de probabilidad conocida.
- Decisión de parada: determinar cuándo dejar de comprar evidencia y emitir una respuesta final.
- Pronóstico binario calibrado: reporta una probabilidad `p` para el evento, evaluada mediante la recompensa neta `R = -(p-y)^2 - 0.01·c - 0.02·t/512`, donde `c` es el coste de las lecturas y `t` los tokens generados.
- Generación de una única acción por turno (compra de sensor o parada con probabilidad), con gramática de acciones definida por el entorno Oracle.
- Razonamiento multi-paso dentro de un episodio, con historial de observaciones acumulado en el contexto.
- Capacidades multimodales heredadas del modelo base (Inkling 2 Mini es multimodal), aunque la evaluación del adaptador se realizó solo con entrada de texto.
- No soporta tool calling genérico, agentes de propósito general ni conversación abierta: su formato de prompt y su gramática de acciones son específicos del simulador Oracle.

## Casos de uso

- Investigación en adquisición de evidencia: el modelo sirve como sujeto de estudio para analizar políticas de compra de información bajo restricciones de presupuesto, comparando la política aprendida con baselines del repositorio Oracle.
- Estudio de calibración probabilística: al reportar `p` y evaluarse con una regla de puntuación propia (Brier con costes), permite medir sesgos de sobreconfianza o infraconfianza en función del presupuesto disponible (0, 2, 4 u 8 créditos).
- Investigación en parada óptima: el modelo aprende cuándo el coste marginal de una lectura adicional supera su valor esperado; útil para estudiar políticas de parada en procesos de decisión secuencial.
- Reproducción de experimentos de SFT frente a RL: al existir Oracle-Altair (descendiente por RL del mismo par de semillas), permite comparar directamente el efecto del aprendizaje por refuerzo sobre la misma base y datos supervisados.
- Docencia y divulgación: el playground web reproduce episodios grabados y cálculos exactos en el navegador, lo que facilita explicar decisiones secuenciales bayesianas sin infraestructura propia.
- Validación de pipelines de evaluación: el repositorio Oracle incluye simulador, formato de prompt, gramática de acciones, scorer y baselines, de modo que el adaptador puede usarse para verificar la corrección de una implementación de evaluación antes de escalar a modelos mayores.
- Estudio de robustez fuera de distribución: las dos familias estructurales reservadas permiten medir la generalización del modelo a mundos con estructura distinta a la de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card define la métrica de evaluación (recompensa neta por episodio) pero el texto proporcionado se interrumpe antes de presentar los valores numéricos. No se inventan cifras.

## Requisitos de hardware

- El adaptador es un único archivo `adapter_model.safetensors` de 52 MB; los requisitos de hardware son los del modelo base Inkling 2 Mini (26.4B parámetros), no los del adaptador.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base, que no se documenta.
- GPU recomendadas: no disponible. Con 26.4B parámetros, el base en precisión completa requiere del orden de decenas de GB de VRAM, pero no se confirma ninguna configuración concreta.
- ¿Cabe en GPU de consumo? No disponible; no se especifica ninguna cuantización ni receta de inferencia local verificada.
- Opciones de despliegue: todos los resultados reportados se produjeron con el runtime alojado Thinking Machines Tinker, el mismo usado para el entrenamiento. No se proporciona una receta de inferencia autónoma probada, y la carga del adaptador sobre una copia local del base no se ha verificado para paridad numérica con los resultados reportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Oracle-Aquila | LoRA rango 16 sobre Inkling 2 Mini | 13.03M adaptador / 26.4B base | 4.096 en evaluación | SFT sobre profesor exacto | Apache 2.0 (adaptador) | Hugging Face |
| Oracle-Altair | LoRA sobre Inkling 2 Mini (descendiente RL del mismo par de semillas) | no disponible | no disponible | RL | no disponible | Hugging Face |
| Otros modelos Oracle (4 restantes de la familia de seis) | LoRA sobre Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | no disponible |
| Inkling 2 Mini (modelo base) | Transformer autorregresivo multimodal con bucle | 26.4B | 65.536 (servicio) | no disponible | propia del proveedor | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- El modelo no es un asistente de propósito general y no está destinado a pronosticar eventos reales; su dominio es exclusivamente el simulador Oracle.
- Los datos de entrenamiento son sintéticos y el modelo solo ha sido evaluado en ese entorno; no hay evidencia de transferencia a dominios reales.
- Idiomas: solo inglés, según la model card.
- Contexto de evaluación limitado a 4.096 tokens, muy por debajo del contexto de 65.536 del base servido.
- La licencia Apache 2.0 cubre únicamente los derechos de Laplace sobre el adaptador; el modelo base queda sujeto a su propia licencia y a la Inkling 2 Mini Acceptable Use Policy.
- No se proporciona una receta de inferencia local verificada ni se ha comprobado la paridad numérica al cargar el adaptador sobre una copia local del base; los resultados reportados dependen del runtime Tinker.
- El servicio alojado no expuso una revisión inmutable de los pesos servidos, lo que dificulta la reproducibilidad exacta.
- El estudio reconoce una desviación de protocolo no enmendada (una ronda supervisada adicional y 16 pasos de RL adicionales respecto al diseño congelado), lo que debe tenerse en cuenta al interpretar los resultados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al operar en un entorno sintético con gramática de acciones restringida, el modo de fallo principal es la acción inválida, no la fabulación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laplace-AI-Research/Oracle-Aquila
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo descendiente por RL Oracle-Altair: https://huggingface.co/Laplace-AI-Research/Oracle-Altair
- Artículo de lanzamiento: https://laplaceresearch.org/oracle/
- System card: https://laplaceresearch.org/oracle/system-card/
- Repositorio de código Oracle: https://github.com/Laplace-AI-Research/oracle
- Dataset Oracle: https://huggingface.co/datasets/Laplace-AI-Research/Oracle-Dataset
- Dataset card: https://github.com/Laplace-AI-Research/oracle/blob/main/docs/dataset-card.md
- Playground: https://laplaceresearch.org/playground/oracle/
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
