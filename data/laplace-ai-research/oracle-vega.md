# Laplace-AI-Research/Oracle-Vega

## Resumen

Oracle-Vega es un adaptador LoRA de rango 16 desarrollado por Laplace Research (Laplace-AI-Research) sobre el modelo base multimodal thinkingmachines/Inkling-2-Mini, de 26.400 millones de parametros. Forma parte de la familia Laplace Oracle, compuesta por seis adaptadores disenados especificamente para investigar la adquisicion de evidencia con presupuesto: el modelo decide que lectura de sensor comprar, que probabilidad respalda esa evidencia y cuando detenerse. No es un asistente de proposito general ni un modelo de pronostico de eventos reales.

El modelo opera en episodios sinteticos: recibe un mundo binario con una ley de probabilidad publica, un menu de sensores con precios y un presupuesto de 0, 2, 4 u 8 creditos. En cada turno compra una lectura o se detiene y emite una probabilidad calibrada. Oracle-Vega es la variante de aprendizaje por refuerzo del par de semillas 173 y parte de Oracle-Lyra, continuando el entrenamiento con la recompensa de la tarea.

Su relevancia es de investigacion: proporciona un entorno controlado y reproducible para estudiar toma de decisiones secuencial, calibracion probabilistica y politicas de parada bajo coste. El adaptador pesa 52 MB (13.034.496 parametros) y se distribuye con licencia Apache 2.0 sobre los derechos de Laplace en el adaptador, mientras el modelo base conserva su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre transformer autorregresivo multimodal con bucles (looped transformer) |
| Parametros totales | 13.034.496 parametros del adaptador sobre 26.400 millones del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en evaluacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (derechos de Laplace sobre el adaptador); el modelo base mantiene su propia licencia |
| Formato de pesos | safetensors (adapter_model.safetensors, 52 MB); configuracion en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 sobre las proyecciones de atencion de las 24 capas del modelo base y sobre el unembedding (lm_head), manteniendo congeladas las capas MLP y de expertos. El adaptador consta de 290 tensores. El modelo base es un transformer autorregresivo multimodal con bucles. La entrada es texto en el formato de prompt de Oracle (observacion publica e historial del episodio) y la salida es una accion por turno: compra de sensor o parada con probabilidad.

El entrenamiento usa exclusivamente datos sinteticos generados por el simulador Oracle, con ley de probabilidad publica y lecturas de sensores con semilla; no se emplearon datos web, personales ni de terceros. Oracle-Vega continua desde Oracle-Lyra con 32 lotes de aprendizaje por refuerzo, cada uno con 16 mundos y cuatro rollouts por mundo a temperatura 1, tasa de aprendizaje 3e-5, ventajas leave-one-out dentro de cada mundo y un objetivo de suma de tokens con muestreo por importancia. La recompensa neta del episodio es R = -(p-y)^2 - 0.01·c - 0.02·t/512, donde p es la probabilidad emitida, y el resultado binario, c el coste de sensores y t los tokens generados. La seleccion de checkpoints se hizo sobre 256 mundos de desarrollo con umbral de tasa valida del 99 %, priorizando recompensa neta media, menos tokens de salida, trimestre anterior y menor tasa de aprendizaje. El System Card reporta una desviacion de protocolo: un run supervisado y 16 pasos de optimizador de RL adicionales respecto al diseno congelado.

## Capacidades

- Decision secuencial de adquisicion de evidencia: elige que sensor comprar en cada turno segun coste y valor informativo esperado.
- Politica de parada con presupuesto: decide cuando detenerse dado un limite de 0, 2, 4 u 8 creditos.
- Pronostico binario calibrado: emite una probabilidad calibrada sobre el resultado del mundo sintetico.
- Razonamiento multi-paso dentro de un episodio, con historial de observaciones y acciones.
- Formato de accion estricto: una accion por turno (compra o parada) segun la gramatica de acciones del repositorio Oracle.
- Capacidad multimodal heredada del modelo base, aunque la evaluacion se realizo solo con entrada de texto.
- Idioma: ingles.

## Casos de uso

- Investigacion en adquisicion de evidencia con presupuesto: el modelo sirve como politica de referencia en experimentos que comparan estrategias de compra de informacion bajo coste, gracias a su entrenamiento especifico con recompensa que penaliza el coste de sensores y los tokens.
- Estudio de calibracion probabilistica: al emitir probabilidades sobre resultados binarios en mundos con ley publica, permite medir calibracion y comparar con baselines del repositorio Oracle.
- Analisis de politicas de parada: con presupuestos de 0, 2, 4 y 8 creditos, se puede evaluar cuando el modelo decide dejar de adquirir evidencia y como afecta al error cuadratico de la prediccion.
- Reproduccion de experimentos de RL: el adaptador y el simulador del repositorio permiten replicar el entrenamiento por refuerzo con ventajas leave-one-out y objetivo de suma de tokens.
- Evaluacion fuera de distribucion: las familias estructurales retenidas del simulador permiten estudiar generalizacion a mundos no vistos durante el entrenamiento.
- Docencia y divulgacion: el Playground reproduce episodios grabados y calculos exactos en el navegador, util para explicar toma de decisiones secuencial y calibracion.
- Comparacion entre variantes Oracle: al ser la variante RL del par de semillas 173 frente a Oracle-Lyra (punto de partida supervisado), permite aislar el efecto del aprendizaje por refuerzo.

## Benchmarks y rendimiento

La model card define la metrica de recompensa neta por episodio, R = -(p-y)^2 - 0.01·c - 0.02·t/512, y menciona seleccion de checkpoints sobre 256 mundos de desarrollo con tasa valida minima del 99 %, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador es un unico archivo adapter_model.safetensors de 52 MB; los requisitos de hardware son los del modelo base Inkling-2-Mini de 26.400 millones de parametros.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base.
- GPU recomendadas: no disponibles; deben consultarse en la model card del modelo base.
- Todos los resultados reportados se generaron con el runtime alojado Thinking Machines Tinker usado durante el entrenamiento.
- La carga del adaptador sobre una copia local del modelo base no se ha verificado para paridad numerica con los resultados reportados, y no se proporciona una receta de inferencia independiente probada.
- Opciones de despliegue: el runtime Tinker es el unico entorno validado; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oracle-Vega | 13,03 M de adaptador sobre 26,4 B | 4.096 tokens | LoRA RL para adquisicion de evidencia con presupuesto | Apache 2.0 (adaptador) | Hugging Face |
| Oracle-Lyra | no disponible | no disponible | LoRA supervisado, punto de partida de Oracle-Vega | no disponible | Hugging Face |
| Inkling-2-Mini | 26,4 B | no disponible | Transformer multimodal autorregresivo con bucles (modelo base) | licencia propia de Thinking Machines | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente de proposito general ni esta destinado al pronostico de eventos reales; su uso previsto es la investigacion en entornos sinteticos.
- Entrenado exclusivamente con datos sinteticos del simulador Oracle; puede degradarse fuera de la distribucion de mundos del simulador.
- Solo soporta ingles.
- Contexto de evaluacion limitado a 4.096 tokens, con un maximo de 128 tokens generados por turno y 512 por episodio.
- Depende del formato de prompt y de la gramatica de acciones del repositorio Oracle; no funciona correctamente con otros formatos.
- La paridad numerica al cargar el adaptador en local no esta verificada; no hay receta de inferencia independiente probada.
- El servicio alojado no expuso una revision inmutable de los pesos servidos, lo que limita la reproducibilidad exacta.
- El System Card reporta una desviacion de protocolo respecto al diseno congelado (un run supervisado y 16 pasos de RL adicionales).
- Licencia Apache 2.0 solo cubre los derechos de Laplace sobre el adaptador; el modelo base se rige por su propia licencia y su politica de uso aceptable.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laplace-AI-Research/Oracle-Vega
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Articulo de lanzamiento: https://laplaceresearch.org/oracle/
- System Card: https://laplaceresearch.org/oracle/system-card/
- Codigo: https://github.com/Laplace-AI-Research/oracle
- Dataset: https://huggingface.co/datasets/Laplace-AI-Research/Oracle-Dataset
- Playground: https://laplaceresearch.org/playground/oracle/
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Oracle-Lyra: https://huggingface.co/Laplace-AI-Research/Oracle-Lyra
