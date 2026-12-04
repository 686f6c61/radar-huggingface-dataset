# Laplace-AI-Research/Oracle-Lyra

## Resumen

Oracle-Lyra es un adaptador LoRA de rango 16 desarrollado por Laplace Research que se monta sobre el modelo base Inkling 2 Mini (26.400 millones de parámetros) de Thinking Machines. No es un asistente de propósito general: es un modelo de investigación especializado en adquirir evidencia de forma presupuestada, emitir pronósticos binarios calibrados y decidir cuándo detener la recogida de información. En cada episodio el modelo observa un mundo binario sintético con una ley de probabilidad pública, un menú de lecturas de sensores con precio y un presupuesto de 0, 2, 4 u 8 créditos; debe comprar lecturas una a una o detenerse y reportar una probabilidad.

El adaptador añade 13.034.496 parámetros sobre el modelo base y se entrenó mediante ajuste supervisado sobre demostraciones de un profesor exacto. Es el modelo supervisado del par de semillas 173; su descendiente por aprendizaje por refuerzo es Oracle-Vega. Forma parte de una familia de seis modelos Oracle publicados el 1 de diciembre de 2026.

Su relevancia es metodológica: ofrece un entorno controlado y reproducible (simulador, gramática de acciones, scorer y baselines publicados) para estudiar la frontera entre exploración, coste de información y calibración probabilística. El autor advierte explícitamente de que no está pensado para pronosticar eventos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre transformer autorregresivo multimodal con bucle (looped transformer); adaptador en las proyecciones de atención de las 24 capas base y en el `lm_head`; capas MLP y de expertos congeladas |
| Parametros totales | 13.034.496 parámetros del adaptador sobre un modelo base de 26.400 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en evaluación (servicio base configurado a 65.536) |
| Tipos de cuantizacion | no disponible (solo se distribuye el adaptador en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 para el adaptador; el modelo base conserva su propia licencia y su política de uso aceptable |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 52 MB, 290 tensores) más `adapter_config.json`; librería PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre las proyecciones de atención de las 24 capas del modelo base y sobre la capa de unembedding (`lm_head`), dejando congeladas las capas MLP y de expertos. El modelo base, Inkling 2 Mini, es un transformer autorregresivo multimodal con bucle; el adaptador se sirvió como `thinkingmachines/Inkling-2-Mini:peft:65536:free` en el runtime alojado Tinker de Thinking Machines, que es donde se produjeron todos los resultados reportados. El tokenizador y la plantilla de chat corresponden a la revisión `c9d0283`.

El entrenamiento es puramente sintético: cada mundo procede del simulador Oracle, con ley de probabilidad pública y lecturas de sensores con semilla, sin datos web, personales ni de terceros. Se usó ajuste supervisado sobre demostraciones de un profesor exacto: 3.315 turnos de profesor y 76.476 tokens supervisados, batch de 64, entropía cruzada sobre la salida del asistente con las posiciones del prompt enmascaradas y tasa de aprendizaje 2e-4 (elegida frente a 1e-4 en la primera semilla). La selección de checkpoints se hizo solo sobre 256 mundos de desarrollo, con el criterio de tasa válida mínima del 99 %, luego mayor recompensa neta media, luego menos tokens de salida, trimestre más temprano y tasa de aprendizaje menor. Las familias de entrenamiento se mantuvieron separadas de las dos familias estructurales reservadas para evaluación fuera de distribución.

La función de recompensa por episodio es R = -(p-y)² - 0,01·c - 0,02·t/512, donde p es la probabilidad reportada, y la etiqueta real, c el coste de las lecturas compradas y t los tokens generados. Es decir, penaliza el error de calibración (Brier score), el gasto en sensores y la longitud de la respuesta. El autor documenta una desviación de protocolo no enmendada: se ejecutaron una tanda supervisada adicional y 16 pasos de optimizador de refuerzo más de los que permitía el diseño congelado.

## Capacidades

- Decisión secuencial de adquisición de evidencia: elige qué lectura de sensor comprar en cada turno según su precio y la información esperada.
- Detención con presupuesto: decide cuándo dejar de comprar y reportar, gestionando presupuestos de 0, 2, 4 u 8 créditos.
- Pronóstico binario calibrado: emite una probabilidad puntual evaluada con Brier score.
- Salida estructurada por gramática de acciones: una acción por turno, compra de sensor o parada con probabilidad.
- Razonamiento multi-paso dentro de un episodio: hasta 512 tokens generados por episodio y 128 por turno en evaluación.
- Modo de inferencia determinista en la evaluación reportada: temperatura 0 y esfuerzo cero.
- Procesamiento de texto únicamente como entrada (observación pública e historial del episodio en el formato de prompt Oracle).
- Capacidades multilingües: solo inglés.
- No se documenta soporte de tool calling genérico, uso de agentes fuera del bucle Oracle, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en adquisición de evidencia con coste: el modelo sirve como sujeto experimental en el simulador Oracle para estudiar políticas de compra de información bajo presupuesto, comparándolas con los baselines publicados en el repositorio.
- Estudio de calibración probabilística: al reportar probabilidades puntuales evaluadas con Brier score, permite analizar la relación entre evidencia adquirida y error de calibración en condiciones controladas.
- Análisis de políticas de parada: con presupuestos discretos de 0 a 8 créditos, es útil para medir cuánta información adicional justifica su coste antes de detenerse.
- Reproducción de experimentos de ajuste supervisado frente a refuerzo: el par Lyra (supervisado) y Vega (refuerzo) permite aislar el efecto del RL sobre la misma base y el mismo entorno.
- Evaluación fuera de distribución de robustez estructural: las dos familias estructurales reservadas permiten medir la generalización del adaptador a mundos con estructura distinta a la de entrenamiento.
- Docencia y divulgación de razonamiento bajo incertidumbre: el playground público reproduce episodios grabados y cálculos exactos en el navegador, lo que facilita explicar trade-offs entre exploración y explotación.
- Desarrollo de metodología de evaluación de agentes: la gramática de acciones, el scorer y el formato de prompt publicados permiten reutilizar el entorno para comparar otros modelos o adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define la métrica de recompensa neta por episodio (R = -(p-y)² - 0,01·c - 0,02·t/512) y menciona evaluaciones sobre 256 mundos de desarrollo y dos familias estructurales reservadas, pero el texto proporcionado se interrumpe antes de incluir las cifras. No se reproducen números que no aparezcan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base Inkling 2 Mini de 26.400 millones de parámetros; el adaptador añade solo 52 MB. No se dispone de cifras concretas de VRAM en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; dependen del modelo base.
- ¿Cabe en GPU de consumo? No disponible. Con 26.400 millones de parámetros, la viabilidad en GPU de consumo dependería de la cuantización del base, que no se documenta.
- Opciones de despliegue: los resultados reportados se produjeron exclusivamente en el runtime alojado Tinker de Thinking Machines. La carga del adaptador sobre una copia local del modelo base no se ha verificado para paridad numérica y no se proporciona una receta de inferencia autónoma probada. Los nombres de módulo del `adapter_config.json` siguen la arquitectura del base y deben comprobarse contra el runtime antes de cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oracle-Lyra | 13,0 M de adaptador sobre base de 26,4 B | 4.096 en evaluación | LoRA supervisado para adquisición de evidencia y pronóstico calibrado | Apache 2.0 (adaptador) | Hugging Face, 8 descargas |
| Oracle-Vega | no disponible en la información proporcionada | no disponible | Descendiente por refuerzo del mismo par de semillas | no disponible | Hugging Face |
| Inkling 2 Mini | 26,4 B | 65.536 en servicio | Modelo base multimodal autorregresivo con bucle | licencia propia del base | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es un asistente de propósito general y no está destinado a pronosticar eventos reales; su dominio es un simulador sintético.
- Solo admite inglés y entrada de texto; no se documentan capacidades multimodales propias más allá de las del base.
- El adaptador solo tiene sentido junto al modelo base Inkling 2 Mini y al formato de prompt Oracle; fuera de ese formato no hay garantías.
- No se ha verificado la paridad numérica al cargar el adaptador en local y no existe una receta de inferencia autónoma probada; los resultados reportados dependen del runtime alojado Tinker.
- El servicio alojado no expuso una revisión inmutable de los pesos servidos, lo que dificulta la reproducibilidad exacta.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está entrenado para emitir una probabilidad y una acción, no para conversar.
- Sesgos: el entrenamiento es totalmente sintético y sin datos web ni personales, por lo que los sesgos sociales típicos no aplican del mismo modo, pero tampoco hay evaluación de sesgos documentada.
- Desviación de protocolo declarada: se ejecutaron una tanda supervisada adicional y 16 pasos de refuerzo más de los previstos en el diseño congelado.
- La licencia Apache 2.0 cubre únicamente los derechos de Laplace sobre el adaptador; el modelo base mantiene su propia licencia y su política de uso aceptable, que condicionan el uso comercial.
- Con 8 descargas y 0 likes en el momento de la consulta, el ecosistema de validación independiente es prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laplace-AI-Research/Oracle-Lyra
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del tokenizador y plantilla de chat: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Artículo de publicación: https://laplaceresearch.org/oracle/
- System card: https://laplaceresearch.org/oracle/system-card/
- Código (simulador, prompt, gramática de acciones, scorer, baselines): https://github.com/Laplace-AI-Research/oracle
- Dataset: https://huggingface.co/datasets/Laplace-AI-Research/Oracle-Dataset
- Dataset card: https://github.com/Laplace-AI-Research/oracle/blob/main/docs/dataset-card.md
- Playground: https://laplaceresearch.org/playground/oracle/
- Oracle-Vega (descendiente por refuerzo): https://huggingface.co/Laplace-AI-Research/Oracle-Vega
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
