# ErtasAI/qmsum-summarizer-lfm2.5-1.2b-lora

## Resumen

El modelo `ErtasAI/qmsum-summarizer-lfm2.5-1.2b-lora` es un adaptador LoRA para resumen de reuniones orientado a consulta (query-focused summarization) sobre transcripciones del corpus QMSum. Lo desarrolla Ertas AI (Edward Xi Yang) como segunda etapa de un pipeline de dos fases: un cross-encoder localiza y empaqueta los fragmentos de transcripcion mas relevantes para una pregunta dada, y este adaptador genera el resumen a partir unicamente de esos fragmentos. La propuesta central es comprobar si esa descomposicion permite que un modelo de 1.200 millones de parametros compita con modelos frontera a los que se entrega la transcripcion completa, y en metricas ROUGE el resultado es afirmativo.

El adaptador se monta sobre `LiquidAI/LFM2.5-1.2B-Instruct`, un modelo de la familia LFM de Liquid AI, y se entrena con QLoRA de 4 bits (r=16, alpha 32, dropout 0.05, `all-linear`, learning rate 2e-4), lo que supone 11.108.352 parametros entrenables, el 0,94% del total de 1.181.448.960. El resultado es un artefacto de 44,46 MB en safetensors que se distribuye como adaptador PEFT, no como modelo completo.

Su relevancia es doble: por un lado, demuestra que el entrenamiento sobre fragmentos recuperados reduce drasticamente los requisitos de computo (5,5 horas de GPU en una RTX 5070 Ti de 16 GB); por otro, publica un export cuantizado Q4_K_M medido en llama.cpp con una perdida de calidad cuantificada y un intervalo de confianza, algo poco habitual en adaptadores de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LFM2.5 de Liquid AI) con adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 1.181.448.960 (modelo base); 11.108.352 entrenables en el adaptador (0,94%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento usa secuencias de 6.144 tokens |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; export Q4_K_M en GGUF para inferencia; bf16 para evaluacion de referencia |
| Idiomas soportados | ingles (`en`) |
| Licencia | lfm1.0 (LFM Open License v1.0), etiquetada como `other` en el repositorio |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para el export cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base LFM2.5-1.2B-Instruct, un transformer decoder-only de Liquid AI. La adaptacion emplea QLoRA de 4 bits con rango 16, alpha 32, dropout 0.05 y aplicacion `all-linear`, optimizando con learning rate 2e-4. El entrenamiento cubre 1.095 objetivos de span dorado sobre las consultas especificas de QMSum, durante 3 epocas, 207 pasos de optimizador, batch efectivo de 16 y longitud de secuencia de 6.144 tokens. Todo el proceso consumio aproximadamente 5,5 horas de GPU en una unica NVIDIA RTX 5070 Ti de 16 GB, a las que se suman unos 7 minutos para entrenar el localizador.

La innovacion tecnica no esta en el adaptador en si, sino en la descomposicion del problema: en lugar de entrenar al modelo para leer transcripciones completas, se le entrena exclusivamente sobre los fragmentos que un cross-encoder ha seleccionado previamente contra la consulta, con un presupuesto de palabras fijo. El prompt de entrenamiento (consulta mas spans localizados) debe reproducirse exactamente con el harness del repositorio de codigo, ya que el autor advierte que un prompt construido a mano no replica los numeros publicados. La decodificacion es greedy.

## Capacidades

- Resumen de reuniones orientado a consulta: dada una transcripcion y una pregunta sobre ella, produce una respuesta breve y fundamentada en la reunion.
- Generacion de texto corto y condensado (media de 57,9 a 58,4 palabras por resumen en las mediciones del autor).
- Operacion sobre fragmentos recuperados, no sobre transcripciones completas: es el regimen para el que fue entrenado y fuera de el no se ha evaluado.
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible; no se menciona ni se evalua.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es una etapa unica dentro de un pipeline externo.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Resumen de actas de reunion bajo demanda: un usuario formula una pregunta concreta ("que se decidio sobre el presupuesto de Q3") y el pipeline localiza los tramos relevantes y genera una respuesta breve. El adaptador es adecuado porque fue entrenado exactamente en ese formato de consulta mas spans.
- Procesamiento por lotes de reuniones corporativas: al operar sobre fragmentos con presupuesto de 2.000 a 3.000 palabras en lugar de transcripciones completas, el coste por consulta baja a 2,629 s en bf16 y unos 0,39 s en Q4_K_M, lo que permite procesar cientos de reuniones en una sola GPU de consumo.
- Despliegue en dispositivo o en el borde: el export Q4_K_M con el adaptador en GGUF f16 corre en llama.cpp y mantiene 34,35 ROUGE-1 frente a 35,39 en bf16, con cero generaciones vacias; encaja en portatiles y estaciones de trabajo sin GPU dedicada de gama alta.
- Extraccion de decisiones y action items de reuniones de proyecto: combinado con el localizador MiniLM, permite responder preguntas de seguimiento sobre quien se comprometio a que y cuando, con una latencia inferior a 3 segundos por consulta.
- Analisis de reuniones de investigacion o clinicas con preguntas acotadas: el enfoque query-focused evita resumir toda la sesion y se centra en el aspecto solicitado, lo que reduce la longitud de salida y el coste de revision humana.
- Prototipado e investigacion en summarization: el pipeline completo (localizador mas adaptador) es reproducible con el harness publico y sirve como linea base barata para comparar estrategias de recuperacion o de empaquetado de spans.
- Integracion como etapa de un sistema RAG sobre transcripciones: el adaptador consume los spans que le entrega cualquier recuperador compatible y genera la respuesta final, por lo que puede sustituir a un modelo mayor en la fase de generacion cuando el dominio es resumen de reuniones.

## Benchmarks y rendimiento

Evaluacion sobre el split de test oficial completo de QMSum (n=281), decodificacion greedy, un unico scorer congelado y una sola pasada de test por configuracion. Scoring con `rouge-score==0.1.2` (f-measure, Porter stemming) y `bert-score==0.3.13` con roberta-large.

| Configuracion | Localizador | Presupuesto | R1 | R2 | R-L | R-Lsum | BERTScore |
|---|---|---|---|---|---|---|---|
| Protocolo exacto | MiniLM L6, ventanas de 900 palabras (22,7M) | 3.000 palabras | 33,39 | 10,65 | 22,83 | 29,30 | 0,8680 |
| Desviada, promovida | MiniLM L12, ventanas de 375 palabras (33M) | 2.000 palabras | 35,41 | 12,28 | 24,63 | 31,36 | 0,8733 |

El propio autor advierte que la diferencia entre ambas filas no es demostrablemente robusta al reajuste de semilla: una ejecucion con nueva semilla de la configuracion desviada puntuo por debajo de la de protocolo exacto, y el rango de variacion por semilla de entrenamiento en este benchmark es de 1,59 ROUGE-1. Los numeros no son comparables con cifras publicadas de QMSum, que usan otras implementaciones de ROUGE bajo un protocolo que el benchmark nunca especifico.

Export cuantizado en llama.cpp b9351 (medido el 2026-08-04), base Q4_K_M mas LoRA f16 en GGUF (SHA256 del adaptador exportado `5cf1ee8f659e39a63860d31b2546153fdad624fecd2718e38d532088bf9655e5`):

| Variante | ROUGE-1 de validacion |
|---|---|
| Pipeline bf16 | 35,39 |
| Export Q4_K_M | 34,35 |
| Diferencia | -1,04, IC 95% [-1,98, -0,11] |

Latencia: 2,629 s por consulta de extremo a extremo en la configuracion de protocolo exacto, de los cuales el localizador aporta 0,022 s. En Q4_K_M, 0,39 s por consulta en una unica ejecucion (unas 7 veces mas rapido), dato indicativo al provenir de una sola medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.181 millones de parametros; en bf16 requiere del orden de 2,4 GB solo para pesos, mas cache KV y overhead, por lo que 6-8 GB de VRAM son suficientes en la practica. El adaptador anade 44,46 MB.
- Entrenamiento: una unica NVIDIA RTX 5070 Ti de 16 GB basto para el QLoRA de 4 bits con secuencia de 6.144, en unas 5,5 horas de GPU.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 5070 Ti) para inferencia; A100 o H100 no son necesarias dado el tamano, y solo tendrian sentido para procesar lotes grandes en paralelo.
- Cabe en GPU consumer: si, con holgura; el export Q4_K_M reduce aun mas el requisito y permite incluso ejecucion en CPU via llama.cpp.
- Opciones de despliegue: transformers con PEFT (ruta de referencia para reproducir los numeros), llama.cpp con GGUF para el export cuantizado, y cualquier servidor compatible con adaptadores PEFT. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 2,629 s por consulta en bf16 y 0,39 s por consulta en Q4_K_M (medicion unica); el localizador anade 0,022 s. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LFM2.5 1.2B + LoRA) | 1.181M totales, 11,1M entrenables | no disponible (entrena a 6.144) | Resumen de reuniones query-focused sobre spans recuperados | lfm1.0 | Hugging Face, adaptador PEFT |
| Modelo frontera con transcripcion completa | no disponible | no disponible | Resumen zero-shot o few-shot de la transcripcion entera | variable | API o pesos abiertos |
| Modelos especializados en QMSum de mayor tamano | no disponible | no disponible | Fine-tuning supervisado sobre QMSum | variable | no disponible |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada: el paper compara contra modelos frontera a los que se entrega la transcripcion completa, pero no se detallan en la model card los nombres, tamanos ni resultados de esos sistemas. La unica comparacion interna es entre las dos configuraciones de localizador de la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado para una sola tarea y evaluado en un solo benchmark: no es apto para chat general, QA factual ni usos criticos para la seguridad.
- Fidelidad no medida: las metricas reportadas son solapamiento de tokens y similitud de embeddings; ninguna de las dos detecta si el resumen afirma cosas que no ocurrieron en la reunion.
- Dependencia estricta del pipeline: espera recibir spans recuperados, no una transcripcion completa. Usarlo con la transcripcion entera o con un prompt construido a mano queda fuera del regimen entrenado y no reproduce los numeros publicados.
- Solo ingles.
- La ventaja de la configuracion promovida sobre la de protocolo exacto no es robusta al reajuste de semilla; el rango de variacion por semilla es de 1,59 ROUGE-1.
- Los numeros no son comparables con cifras publicadas de QMSum por diferencias en la implementacion de ROUGE y en el protocolo de evaluacion.
- La cuantizacion Q4_K_M degrada la calidad de forma medible (-1,04 ROUGE-1, IC 95% que excluye cero); para cualquier afirmacion sobre rendimiento en dispositivo debe citarse 34,35, nunca la cifra bf16.
- Licencia lfm1.0: es necesario revisar los terminos de la LFM Open License v1.0 antes de un uso comercial, ya que el repositorio la etiqueta como `other`.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero relevante dado que el modelo genera texto libre a partir de fragmentos y no verifica la grounding de sus afirmaciones.
- El repositorio tiene un tamano de 0,0 GB reportado y solo 10 descargas, lo que sugiere una validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ErtasAI/qmsum-summarizer-lfm2.5-1.2b-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Localizador, configuracion promovida: https://huggingface.co/ErtasAI/qmsum-locator-minilm-l12-w375
- Localizador, configuracion de protocolo exacto: https://huggingface.co/ErtasAI/qmsum-locator-minilm-l6-w900
- Codigo, protocolo y predicciones por consulta: https://github.com/ErtasAI/qmsum-retrieved-span-training
- Paper: https://arxiv.org/abs/2609.25028
- Referencia del benchmark QMSum: https://arxiv.org/abs/2104.05938
