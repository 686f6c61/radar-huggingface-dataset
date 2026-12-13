# diogenesoftoronto/loopwork-inkling-elastic

## Resumen

Loopwork · Elastic Inkling-2-Mini es un adaptador LoRA de rango 16 publicado por diogenesoftoronto (Keith Noel, Not Organic) para el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo independiente: es un adaptador PEFT que se carga sobre los pesos del modelo base y modifica el comportamiento de su bloque compartido cuando este se ejecuta con distinto numero de pasadas. El objetivo declarado es hacer que el modelo sea menos sensible al numero de pasadas por su bloque recurrente, permitiendo que quien lo invoca fije entre una y cuatro pasadas antes de la inferencia.

El adaptador se entrena sobre UltraChat 200k (split `train_sft`, con un 0,1% reservado) con una funcion de perdida mixta: mitad entropia cruzada sobre la respuesta y mitad divergencia KL inversa respecto al Inkling-2-Mini congelado a tres pasadas y sin adaptador. El entrenamiento se realizo con Halo Hopper 1.3.0 sobre una unica GPU Modal H200, semilla 42, 300 actualizaciones y 4.800 secuencias con tope de 2.048 tokens. El adaptador tiene 7.716.864 parametros entrenables y se distribuye bajo licencia Apache 2.0.

La relevancia actual del adaptador es acotada y muy especifica: participa en la White Circle Halo Competition, pista `ft-inkling`, y publica una evaluacion de ranking de opciones multiples sobre codigo Python que muestra una mejora media de 17,25 puntos cuando se compara con el modelo base en profundidades de una a cuatro pasadas, a costa de una perdida de 1,58 puntos en la profundidad nativa de tres pasadas. No hay pesos base en el repositorio (0,0 GB) y no se ha publicado informacion sobre licencia de los pesos base, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer con bloque compartido recurrente (Inkling-2-Mini) |
| Parametros totales | 7.716.864 parametros entrenables en el adaptador; parametros del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el modelo base; el entrenamiento uso un tope de 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador); licencia del modelo base no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y sin dropout, aplicado sobre las capas de atencion del modelo base Inkling-2-Mini. El modelo base emplea un bloque compartido que se recorre varias veces (pasadas) y la profundidad efectiva se fija externamente por quien invoca el modelo. El adaptador no elige profundidad: solo busca que el rendimiento sea mas estable a traves de las profundidades 1, 2, 3 y 4. El repositorio contiene unicamente el adaptador E2; la cabeza de puntuacion E9 y los pesos especificos de decision son experimentos separados descritos en el informe enlazado.

El entrenamiento se realizo con Halo Hopper 1.3.0 sobre una GPU Modal H200, semilla 42, 300 actualizaciones, 4.800 secuencias y un tope de 2.048 tokens, con learning rate pico de 0,0001 y 20 pasos de calentamiento. Cada micro-lote muestrea una profundidad uniforme entre 1 y 4. La funcion objetivo combina al 50% entropia cruzada sobre la respuesta y al 50% divergencia KL inversa hacia el Inkling-2-Mini congelado a tres pasadas con el adaptador desactivado. El dataset es UltraChat 200k (`train_sft`), generado originalmente con ChatGPT, con un 0,1% reservado. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional sobre el modelo base, condicionada por el adaptador.
- Estabilidad de rendimiento a traves de profundidades de 1 a 4 pasadas, segun la evaluacion publicada.
- Ranking de opciones multiples en preguntas de codigo Python (tarea medida en la evaluacion publicada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documentan modos especiales como thinking, vision o audio.
- No se documenta una cabeza de decision propia: el adaptador E2 no incluye el modulo E9.

## Casos de uso

- Evaluacion de robustez a profundidad recurrente: util para investigadores que quieran medir como varia el rendimiento de Inkling-2-Mini al cambiar el numero de pasadas por el bloque compartido, ya que el adaptador reduce la sensibilidad a esa eleccion segun la evaluacion publicada.
- Investigacion sobre adaptadores LoRA en modelos con bloque compartido: sirve como referencia reproducible (semilla 42, 300 actualizaciones, Halo Hopper 1.3.0) para estudiar el efecto de una perdida mixta de entropia cruzada y KL inversa.
- Experimentos de destilacion ligera: el uso de KL inversa hacia el modelo congelado a tres pasadas es un patron reutilizable para otros adaptadores que busquen aproximar el comportamiento nativo desde profundidades menores.
- Ranking de opciones multiples sobre codigo: el adaptador mejora el ranking en la evaluacion publicada sobre 400 preguntas de ocho repositorios, por lo que puede usarse como componente en pipelines de evaluacion de codigo con opciones multiples.
- Reproduccion de resultados: el script `experiments/loopwork/scripts/eval_inkling.py` y el dataset publico de evaluacion permiten replicar las cifras en una H200 con la imagen Hopper 1.3.0.
- Estudio de compromisos entre profundidad y calidad: util para decidir si conviene servir el modelo a 1, 2 o 4 pasadas en lugar de la profundidad nativa de 3, aceptando la perdida de 1,58 puntos en la profundidad nativa a cambio de mejoras de 20 puntos en profundidades bajas.
- Base para extensiones: al ser un adaptador PEFT aislado, puede combinarse con otros adaptadores o con la cabeza E9 en experimentos posteriores, aunque esta combinacion no esta documentada.

## Benchmarks y rendimiento

Evaluacion publica del autor sobre 400 preguntas de ocho repositorios, promediando tres permutaciones de las opciones de respuesta. Ambos modelos vieron las mismas permutaciones y el entrenamiento se realizo una sola vez.

| Pasadas | Base | Adaptador |
|---|---:|---:|
| 1 | 30,58% | 50,58% |
| 2 | 46,08% | 68,58% |
| 3 (nativa) | 81,92% | 80,33% |
| 4 | 43,50% | 71,58% |
| Media equiponderada | 50,52% | 67,77% |

La ganancia media de 17,25 puntos tiene un intervalo bootstrap del 95% de +15,1 a +19,4 puntos. En la profundidad nativa el cambio es de −1,58 puntos (intervalo −3,2 a +0,1) y el adaptador aumenta la perdida de WikiText en 0,038 nats/token. La prueba mide ranking de opciones multiples sobre codigo Python y no establece calidad general de instrucciones, ausencia de exposicion en preentrenamiento ni aceleracion de servicio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyos pesos no se incluyen en este repositorio.
- GPU recomendadas: el autor entreno sobre una GPU Modal H200; no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA en safetensors y requiere cargar el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor advierte explicitamente que la evaluacion no establece una aceleracion de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loopwork · Elastic Inkling-2-Mini (este adaptador) | 7.716.864 entrenables en el adaptador; base no disponible | no disponible | Media equiponderada 67,77% en ranking de codigo a 1-4 pasadas | Apache 2.0 (adaptador) | Hugging Face, requiere modelo base |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Media equiponderada 50,52% en la misma evaluacion | no disponible | Hugging Face |
| Adaptadores LoRA genericos sobre Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no elige la profundidad: quien invoca debe fijar entre una y cuatro pasadas antes de la inferencia.
- En la profundidad nativa de tres pasadas el adaptador empeora ligeramente el resultado (−1,58 puntos) y aumenta la perdida de WikiText en 0,038 nats/token.
- La evaluacion se limita a ranking de opciones multiples sobre codigo Python en 400 preguntas de ocho repositorios; no mide calidad general de instrucciones ni seguridad.
- El autor advierte que la evaluacion no establece ausencia de exposicion en preentrenamiento ni aceleracion de servicio.
- El repositorio no contiene pesos base (0,0 GB): sin thinkingmachines/Inkling-2-Mini el adaptador no es utilizable.
- El dataset de entrenamiento (UltraChat 200k) fue generado con ChatGPT, lo que puede introducir sesgos y estilo del modelo generador.
- Solo se publica el adaptador E2; la cabeza E9 y los pesos de decision son experimentos separados y no estan incluidos.
- No hay informacion sobre idiomas, sesgos especificos, riesgo de alucinacion o restricciones de la licencia del modelo base.
- El adaptador tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente conocida.
- El hash SHA-256 de los pesos es `5899db222dcbf5d2fcc50e000f13c44e27a8e929da6648cc8892397c7273944f`, util para verificar integridad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/diogenesoftoronto/loopwork-inkling-elastic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k/tree/8049631c405ae6576f93f445c6b8166f76f5505a
- Dataset de evaluacion publica: https://huggingface.co/datasets/diogenesoftoronto/loopwork-code-eval
- Informe del proyecto: https://huggingface.co/spaces/diogenesoftoronto/loopwork
