# DanielJeongsooLee/cocopower-multitarget-6comp

## Resumen

CoCoPower multi-target Joint (six components) es un conjunto de modelos de grafos neuronales (graph neural networks) orientados a electronica de potencia, publicado por el usuario DanielJeongsooLee en Hugging Face. El paquete agrupa una red de propuesta de ciclo de trabajo (duty proposal network) y dos modelos subrogados fisicos que predicen la relacion de tension (voltage ratio) y la eficiencia de un convertidor de seis componentes.

El sistema esta pensado para evaluacion congelada: los directorios de cada modelo contienen un punto de entrada de inferencia y tres ficheros safetensors que deben cargarse con la arquitectura CoCoPower correspondiente. Incluye las rondas R0 (pesos iniciales publicados) y R1-R3 tras tres rondas de entrenamiento multiobjetivo, ademas de una variante MSE que replica la supervision de Task-net sin el termino Utility sobre los subrogados R3.

Su relevancia es acotada pero especifica: sirve como referencia reproducible para investigacion en optimizacion de convertidores mediante aprendizaje automatico, con un panel de validacion fijo y exclusiones de grupo documentadas. El autor advierte explicitamente de que son modelos de investigacion y que los valores de Train Best incluidos son mediciones previas, no una evaluacion de los modelos liberados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural networks (CoCoPower), con red de propuesta de duty y dos subrogados fisicos (voltage ratio, eficiencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tres ficheros por directorio de modelo) |

## Arquitectura y entrenamiento

La arquitectura es de tipo graph neural network, especializada en representar circuitos o topologias de electronica de potencia. El bundle contiene tres componentes con funciones diferenciadas: una red que propone ciclos de trabajo (duty proposal network) y dos subrogados fisicos que aproximan la relacion de tension y la eficiencia electrica del convertidor de seis componentes.

El entrenamiento se documenta en rondas. R0 parte de los pesos iniciales publicados del modelo seal-6comp-full-range-d9-targets27; R1, R2 y R3 corresponden a tres rondas sucesivas de entrenamiento multiobjetivo. La variante MSE reproduce la supervision de Task-net eliminando el termino Utility y empleando los subrogados de la ronda R3. El perfil de evaluacion registra los hashes del panel de validacion, el identificador del simulador y las exclusiones de grupo del entrenamiento, lo que permite reproducir la evaluacion de forma autocontenida. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni el uso de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Prediccion de la relacion de tension de un convertidor de seis componentes mediante subrogado fisico.
- Prediccion de eficiencia energetica del convertidor mediante subrogado fisico.
- Propuesta de ciclos de trabajo (duty cycles) para el diseno o control del convertidor.
- Evaluacion multiobjetivo con supervision Task-net y termino Utility.
- Carga de pesos en formato safetensors con arquitectura CoCoPower.
- Reproduccion de evaluacion mediante panel de validacion fijo con hashes verificables.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Optimizacion de diseno de convertidores: el subrogado de relacion de tension permite evaluar rapidamente configuraciones de seis componentes sin ejecutar el simulador fisico completo en cada iteracion, acelerando la busqueda de puntos de operacion.
- Estimacion de eficiencia en bucle de diseno: el subrogado de eficiencia proporciona una prediccion barata que se puede usar como funcion objetivo en optimizacion multiobjetivo junto al subrogado de tension.
- Generacion de ciclos de trabajo candidatos: la duty proposal network sugiere valores de duty que luego se validan con los subrogados fisicos, reduciendo el espacio de busqueda en estudios de control.
- Investigacion reproducible en aprendizaje automatico para electronica de potencia: el panel de validacion congelado y los hashes registrados permiten comparar variantes (R0 frente a R3, MSE frente a Utility) en condiciones identicas.
- Benchmarking de metodos subrogados: al liberar tres rondas de entrenamiento con la misma arquitectura, el bundle sirve para medir el efecto del entrenamiento multiobjetivo sobre el error de los subrogados.
- Prototipado de pipelines de inferencia con safetensors: el punto de entrada de inferencia incluido en cada directorio permite integrar los tres modelos en un flujo de evaluacion automatizado.
- Estudio de robustez ante exclusiones de grupo: las exclusiones documentadas en el perfil permiten analizar el comportamiento del modelo en regiones del espacio de diseno no vistas durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los valores de Train Best incluidos resumen mediciones existentes y no miden el rendimiento de los modelos liberados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio figura como 0.0 GB y no se detalla el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa de los ficheros safetensors con la arquitectura CoCoPower; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de grafos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoCoPower multi-target Joint (6comp) | GNN para electronica de potencia | no disponible | no aplicable | no disponible | Hugging Face |
| seal-6comp-full-range-d9-targets27 (pesos iniciales R0) | GNN para electronica de potencia | no disponible | no aplicable | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo declara explicitamente como research model, sin garantias de uso en produccion.
- Los valores de Train Best incluidos no constituyen una evaluacion de rendimiento de los modelos liberados.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- No se especifican parametros, dataset de entrenamiento ni metricas de validacion, lo que impide estimar coste computacional y precision fuera del panel incluido.
- El modelo esta restringido a la topologia de seis componentes y al rango de operacion cubierto por el simulador y el panel de validacion; fuera de ese dominio la fiabilidad de los subrogados no esta garantizada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion en el sentido de predicciones fisicamente invalidas fuera del dominio de entrenamiento: plausible en subrogados, aunque no se cuantifica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielJeongsooLee/cocopower-multitarget-6comp
- Pesos iniciales R0 (seal-6comp-full-range-d9-targets27): https://huggingface.co/tjwjdgns011119/seal-6comp-full-range-d9-targets27/tree/f139ec69fc7e5f0f7222893bf386c3faafe3b7bf
- Dataset del panel de validacion y Train Best: https://huggingface.co/datasets/DanielJeongsooLee/cocopower-multitarget-panels/tree/84ecd2b91e869ef8fb6ffd2e5834a9dd2af0c985/6comp
