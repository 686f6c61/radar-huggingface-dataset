# ambitionmagician/drbrentallenjensen-cellular-computation

## Resumen

Cellular Computation Specialist es un modelo especializado y afinado sobre HuggingFaceTB/SmolLM3-3B, publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-cellular-computation`. Está orientado a un único tema: computación celular, es decir, autómatas celulares, computación biológica y molecular y fenómenos de emergencia computacional. Su propuesta es ofrecer un asistente temático que funcione completamente en local, sin nube ni cuenta, sobre hardware convencional.

El artefacto distribuido es una cuantización GGUF Q4_K_M de un adaptador especializado fusionado en el modelo base SmolLM3-3B, con un tamaño de repositorio de 1,9 GB y 3.075.098.624 parámetros totales según los metadatos del Hub. Se ejecuta en runners compatibles con llama.cpp y mediante Ollama. La ventana de contexto efectiva tras la cuantización y la modalidad de pensamiento del modelo base no se detallan en la información disponible.

Su relevancia práctica reside en el formato de entrega: un modelo pequeño, cuantizado en 4 bits y con licencia Apache-2.0 que puede desplegarse en portátiles o entornos sin GPU dedicada como ayuda de estudio. El autor documenta una mejora de F1 en un examen sintético propio (de 0,2293 a 0,3250, delta +0,0958), con la advertencia explícita de que eso demuestra aprendizaje sobre una distribución sintética, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de HuggingFaceTB/SmolLM3-3B); detalle fino no disponible |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer decoder-only de 3,07 mil millones de parámetros, con un adaptador especializado de "Cellular Computation" fusionado (merge) posteriormente. Sobre el modelo fusionado se aplicó una cuantización GGUF Q4_K_M, lo que reduce el peso a aproximadamente 1,9 GB en disco. No se documentan en la información disponible ni el número de tokens empleados en el entrenamiento, ni la composición del dataset, ni si se utilizó RLHF, DPO o modos de pensamiento.

El ajuste se evalúa con un "sealed exam receipt": un examen congelado antes del entrenamiento, sobre el que se mide F1 de conjuntos de tokens. El resultado pasa de 0,2293 en el modelo base a 0,3250 en el modelo afinado, con un delta de +0,0958 y un umbral exigido de +0,05. El propio autor aclara que el conjunto está formado por preguntas y respuestas sintéticas variadas, no por plantillas repetidas, por lo que la métrica solo avala el aprendizaje sobre esa distribución sintética.

No se mencionan innovaciones técnicas propias más allá de la fusión de un adaptador temático y su cuantización Q4_K_M; decodificación especulativa, atención lineal u otras optimizaciones no figuran en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a un dominio concreto: autómatas celulares (por ejemplo, Rule 110 y Game of Life), cómputo biológico y molecular, y emergencia computacional.
- Explicación de conceptos como la universalidad de autómatas celulares y la comparación entre cómputo con ADN y cómputo en silicio.
- Conversación multiturno en inglés, según la etiqueta `conversational` del repositorio.
- Ejecución completamente offline sobre hardware convencional, sin dependencia de APIs ni cuentas.
- Compatible con endpoints y con runners de llama.cpp en formato GGUF Q4_K_M.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de pensamiento explícito: no disponible en la información proporcionada; cualquier etiqueta think propia del modelo base no se documenta en esta ficha.

## Casos de uso

- Ayuda de estudio para autómatas celulares: el modelo puede explicar cómo pasar de una regla local como Rule 110 a la universalidad computacional, con preguntas de ejemplo como las que propone el autor ("How can Game of Life build a computer?"). Es adecuado por su foco temático y su ejecución local sin coste de API.
- Práctica interactiva de Rule 110 y Game of Life: se puede pedir al modelo que describa configuraciones iniciales y evolución de pasos, para luego verificar la simulación con un script propio, ya que el modelo no ejecuta código.
- Apoyo a asignaturas de computación natural o bioinformática: como tutor de repaso en inglés sobre cómputo molecular y ADN, comparando costes y límites frente al silicio, siempre validando las cifras contra fuentes primarias.
- Prototipado de asistentes temáticos offline: por su peso de 1,9 GB en GGUF Q4_K_M y su integración con llama.cpp u Ollama, sirve para montar un chat de aula o laboratorio sin conectividad y sin GPU dedicada.
- Ejercicios de evaluación de modelos pequeños: el propio esquema de "sealed exam" con F1 de token sets puede replicarse para medir cómo cambia el rendimiento al afinar over un modelo de 3 B en un dominio estrecho.
- Generación de borradores de guiones o preguntas de examen: el modelo puede producir listas de preguntas sobre emergencia, universalidad y computación distribuida sin procesador central, que después un docente revisa y corrige.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Modelo afinado | Delta | Notas |
|---|---|---|---|---|
| Sealed Cellular Computation exam (F1 de conjunto de tokens) | 0,2293 | 0,3250 | +0,0958 | Examen congelado antes del entrenamiento; datos sintéticos variados; umbral de aceptacion +0,05 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de esta evaluación interna (no hay MMLU, HumanEval, GSM8K ni comparativas externas).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo GGUF Q4_K_M de 1,9 GB, más la memoria de contexto (dependiente de la ventana que se configure, extremo no documentado).
- GPU recomendadas: no se indican modelos concretos; por tamaño, funciona en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o inferiores con al menos 3-4 GB de VRAM libre; también puede ejecutarse en Apple Silicon con Metal.
- Cabe en GPU de consumo: si, con holgura en cuantización Q4_K_M; también en CPU usando llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp y cualquier runner compatible con GGUF; Ollama (`ollama run ambitionmagician/drbrentallenjensen-cellular-computation`); "endpoints compatible" segun las etiquetas del repositorio. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-cellular-computation | 3,075 B (Q4_K_M, 1,9 GB) | no disponible | F1 0,3250 en examen sintetico propio | apache-2.0 | HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3,075 B | no disponible | F1 0,2293 en el mismo examen | no disponible en la informacion proporcionada | Hugging Face |
| Otros especialistas GGUF Q4_K_M de ~3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al modelo base, del que el afinado parte con una mejora de 0,0958 puntos de F1 en la evaluación sintética documentada. No se han encontrado en la información disponible otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte que el modelo "puede ser fluido y equivocado" y recomienda verificar cualquier afirmación crítica contra fuentes primarias.
- Naturaleza del ajuste: la mejora en F1 proviene de preguntas y respuestas sintéticas variadas, no de plantillas repetidas, y demuestra aprendizaje en esa distribución, no dominio real de la materia.
- Alcance tematico: es un especialista de un solo tema; fuera de computación celular, autómatas y cómputo biológico su utilidad frente a un modelo general de 3 B no está documentada.
- Idioma: solo inglés (`language: en`); el rendimiento en castellano no está evaluado.
- Contexto: la longitud de ventana no aparece en la información disponible, por lo que conversaciones largas pueden truncarse sin aviso.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el autor indica que está pensada como ayuda educativa o de estudio y que los conceptos de investigación se etiquetan por estado de prueba cuando corresponde.
- El README incluye direcciones de criptomonedas para donaciones y enlaces a kits de pago en Gumroad; son contenido del autor y no forman parte del artefacto del modelo.
- El número de descargas (189) y la ausencia de "likes" indican un modelo de comunidad sin validación independiente amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-cellular-computation
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-cellular-computation
- Kits de pago del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: HuggingFaceTB/SmolLM3-3B (referenciado como `base_model` en los metadatos del repositorio)
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
