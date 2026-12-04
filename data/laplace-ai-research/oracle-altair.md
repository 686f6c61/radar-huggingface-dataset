# Laplace-AI-Research/Oracle-Altair

## Resumen

Oracle-Altair es un adaptador LoRA de rango 16 desarrollado por Laplace Research (Laplace-AI-Research) sobre el modelo base multimodal Inkling 2 Mini de Thinking Machines. Forma parte de la familia Laplace Oracle, un conjunto de seis modelos disenados especificamente para investigar la adquisicion de evidencia con presupuesto limitado, el pronostico binario calibrado y la decision de parada. No es un asistente de proposito general: su tarea es decidir que lecturas de sensores comprar, que probabilidad soportan y cuando detenerse, dentro de un mundo sintetico con una ley de probabilidad publica y un presupuesto de 0, 2, 4 u 8 creditos.

El adaptador tiene 13.034.496 parametros entrenables sobre un modelo base de 26,4B, lo que lo convierte en un objeto de investigacion ligero y reproducible. Se entrena en dos fases: parte de Oracle-Aquila (otro adaptador de la misma familia) y continua con 32 lotes de aprendizaje por refuerzo, usando recompensa neta por episodio y ventajas leave-one-out. Su relevancia actual radica en que aborda un problema poco explorado en la literatura de agentes: la gestion optima de informacion bajo coste, con calibracion probabilistica como metrica central.

La release es de diciembre de 2026, bajo licencia Apache 2.0 para los derechos de Laplace sobre el adaptador, aunque el modelo base conserva su propia licencia y politica de uso aceptable. El modelo esta pensado exclusivamente para investigacion y no debe emplearse para pronosticar eventos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre transformer autorregresivo multimodal con bucles (looped transformer); adaptadores en proyecciones de atencion de las 24 capas y en el unembedding (`lm_head`) |
| Parametros totales | 13.034.496 parametros del adaptador sobre un modelo base de 26,4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en evaluacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (derechos de Laplace sobre el adaptador); el modelo base conserva su licencia |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 52 MB), configuracion PEFT en `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling 2 Mini, un transformer autorregresivo multimodal con arquitectura de bucles (looped transformer) de 24 capas y 26,4B parametros. El LoRA de rango 16 con alpha 32 se inserta unicamente en las proyecciones de atencion de las 24 capas y en el `lm_head` (unembedding), dejando congeladas las capas MLP y de expertos. El adaptador consta de 290 tensores en total. La entrada es texto en el formato de prompt de Oracle (observacion publica e historial del episodio) y la salida es una accion por turno: compra de sensor o parada con probabilidad. La evaluacion usa temperatura 0, esfuerzo cero, maximo 128 tokens generados por turno y 512 por episodio.

El entrenamiento es completamente sintetico: cada mundo proviene del simulador Oracle, con ley de probabilidad publica y lecturas de sensores sembradas; no se usaron datos web, personales ni de terceros. Las familias de entrenamiento se mantienen separadas de las dos familias estructurales reservadas para evaluacion fuera de distribucion. Oracle-Altair parte de Oracle-Aquila y continua con 32 lotes de RL (16 mundos por lote, cuatro rollouts por mundo a temperatura 1, learning rate 3e-5, ventajas leave-one-out por mundo y objetivo de suma de tokens con muestreo por importancia). La recompensa es la recompensa neta de la tarea: R = -(p-y)^2 - 0.01·c, donde p es la probabilidad reportada, y el resultado binario y c el coste de las lecturas. La seleccion de checkpoints se hizo sobre 256 mundos de desarrollo: primero tasa de validez minima del 99%, luego mayor recompensa neta media, luego menos tokens de salida, trimestre mas temprano y learning rate mas bajo. El estudio reporta una desviacion de protocolo no enmendada: una ejecucion supervisada adicional y 16 pasos de optimizador RL mas de los permitidos por el diseno congelado.

## Capacidades

- Decision secuencial de adquisicion de evidencia: elige que sensor comprar en cada turno dentro de un menu con precios y presupuesto limitado.
- Pronostico binario calibrado: reporta una probabilidad p para un resultado binario, optimizando el error cuadratico respecto al resultado.
- Politica de parada: decide cuando dejar de comprar lecturas y emitir la probabilidad final.
- Razonamiento multi-paso dentro de un episodio: gestiona hasta 512 tokens generados por episodio con historial acumulado.
- Aprendizaje por refuerzo con recompensa compuesta (precision menos coste).
- Capacidad multimodal heredada del modelo base (Inkling 2 Mini es multimodal), aunque la evaluacion de Oracle-Altair es solo de texto.
- Soporte de tool calling / function calling: no disponible como capacidad general; la "compra de sensores" es una gramatica de acciones especifica del simulador, no un protocolo de herramientas estandar.
- Soporte de agentes: si, en el sentido acotado de agente de adquisicion de informacion dentro del entorno Oracle.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo thinking explicito; la parada y la calibracion son el nucleo del comportamiento entrenado.

## Casos de uso

- Investigacion en adquisicion de evidencia con presupuesto: el modelo sirve como politica de referencia para estudiar como un agente decide que informacion comprar bajo coste, usando el simulador y el scorer del repositorio Oracle para reproducir episodios y comparar con baselines.
- Estudio de calibracion probabilistica: al optimizar el error cuadratico de la probabilidad reportada, es util para analizar curvas de calibracion y comparar con metodos como temperature scaling o ensembles en tareas binarias sinteticas.
- Analisis de politicas de parada: permite investigar el trade-off entre coste de informacion y precision, midiendo cuantos creditos gasta el modelo antes de detenerse en funcion del presupuesto (0, 2, 4 u 8).
- Benchmark de agentes en entornos con recompensa compuesta: se puede integrar como baseline RL en evaluaciones de agentes que combinan precision y coste, gracias a su formato de accion y scorer publicos.
- Reproduccion de experimentos de RL con LoRA: el adaptador y el dataset sintetico permiten reproducir el pipeline de entrenamiento (32 lotes, ventajas leave-one-out, objetivo token-sum) en el runtime Tinker o en infraestructura propia.
- Docencia y divulgacion: el playground web que reproduce episodios grabados y calculos exactos sirve para explicar conceptos de valor de la informacion, calibracion y parada optima sin necesidad de desplegar el modelo.
- Evaluacion fuera de distribucion: las dos familias estructurales reservadas permiten medir la generalizacion de la politica a mundos no vistos, un caso de uso metodologico para investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metrica de recompensa neta por episodio (R = -(p-y)^2 - 0.01·c) y el criterio de seleccion de checkpoints (tasa de validez minima del 99% en 256 mundos de desarrollo, luego recompensa neta media), pero no incluye tablas numericas de resultados ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base Inkling 2 Mini (26,4B parametros); el adaptador anade solo 52 MB. No se dispone de cifras concretas de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion; dependeran del modelo base y de la cuantizacion elegida.
- Cabe en GPU consumer: no disponible; con 26,4B parametros, la viabilidad en GPU consumer dependera de la cuantizacion del modelo base, que no se documenta.
- Opciones de despliegue: todos los resultados reportados se produjeron en el runtime alojado Thinking Machines Tinker. No se proporciona una receta de inferencia autonoma probada; la carga local del adaptador no se ha verificado para paridad numerica con los resultados reportados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oracle-Altair | 13,03M adaptador sobre 26,4B base | 4.096 tokens | Adquisicion de evidencia y pronostico binario calibrado | Apache 2.0 (adaptador) | Hugging Face, runtime Tinker |
| Oracle-Aquila | no disponible en la informacion | no disponible | Misma familia Oracle; punto de partida de Altair | no disponible | Hugging Face |
| Inkling 2 Mini (base) | 26,4B | no disponible | Modelo multimodal de proposito general | Licencia propia de Thinking Machines | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion con alternativas de la misma categoria (politicas de adquisicion de informacion) no esta disponible.

## Limitaciones y advertencias

- No es un asistente de proposito general: esta disenado exclusivamente para investigacion sobre adquisicion de evidencia con presupuesto, pronostico binario calibrado y parada.
- No debe usarse para pronosticar eventos reales; los mundos de entrenamiento y evaluacion son sinteticos.
- Solo soporta ingles.
- El contexto de evaluacion es de 4.096 tokens, adecuado para episodios del simulador pero limitado para otras tareas.
- El adaptador espera el formato de prompt y la gramatica de acciones especificos del repositorio Oracle; fuera de ese formato su comportamiento no esta garantizado.
- La carga local del adaptador no se ha verificado para paridad numerica con los resultados reportados, y no se ofrece receta de inferencia autonoma probada.
- El servicio alojado no exponia una revision inmutable de los pesos servidos, lo que dificulta la reproducibilidad exacta.
- Se reporta una desviacion de protocolo no enmendada en el estudio (una ejecucion supervisada adicional y 16 pasos RL extra).
- La licencia Apache 2.0 cubre solo los derechos de Laplace sobre el adaptador; el modelo base Inkling 2 Mini conserva su propia licencia y politica de uso aceptable, que debe respetarse para uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al operar sobre mundos sinteticos, los sesgos relevantes serian los del simulador y del modelo base.
- Uso comercial: permitido por Apache 2.0 para el adaptador, sujeto a la licencia y politica de uso aceptable del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Laplace-AI-Research/Oracle-Altair
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Articulo de release: https://laplaceresearch.org/oracle/
- System card: https://laplaceresearch.org/oracle/system-card/
- Codigo: https://github.com/Laplace-AI-Research/oracle
- Dataset: https://huggingface.co/datasets/Laplace-AI-Research/Oracle-Dataset
- Playground: https://laplaceresearch.org/playground/oracle/
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Oracle-Aquila: https://huggingface.co/Laplace-AI-Research/Oracle-Aquila
- Revision del tokenizer y chat template: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
