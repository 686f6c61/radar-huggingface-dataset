# bob82843/adaptive-llm-router

## Resumen

Adaptive LLM Router es un clasificador de enrutamiento de modelos de lenguaje desarrollado por Ziyad Kazi y Varshini Loganathan en el marco de un proyecto de la asignatura COMP 345 de la Universidad Rice. Su funcion no es generar texto, sino predecir, antes de invocar ningun LLM, la probabilidad de que cada uno de cinco modelos concretos acierte una pregunta dada. A partir de esas probabilidades, una regla de cascada selecciona el modelo mas barato cuya probabilidad supere un umbral, con `gpt-oss-120b` como respaldo final.

Tecnicamente es un modelo diminuto: reutiliza el encoder congelado `sentence-transformers/all-MiniLM-L6-v2` para producir embeddings de 384 dimensiones y anade una unica capa lineal con cinco salidas sigmoides. Solo se entrenan 1.925 parametros, lo que lo convierte en un componente de orquestacion de coste practicamente despreciable frente al coste de las llamadas a los LLM enrutados.

Su relevancia es metodologica: aborda el problema de la eficiencia de coste en pipelines de inferencia mediante un router aprendido y publica una evaluacion honesta contra baselines aleatorios y oraculos, incluyendo el reconocimiento explicito de que el objetivo de rendimiento planteado no se alcanzo en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado (all-MiniLM-L6-v2, 384-d) + capa lineal con 5 salidas sigmoides |
| Parametros totales | 1.925 parametros entrenables (el encoder base no se entrena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el encoder MiniLM subyacente) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision estandar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Datasets de entrenamiento | EleutherAI/hendrycks_math, TIGER-Lab/MMLU-Pro |
| Metrica declarada | accuracy, roc_auc |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente minimalista. Un encoder MiniLM congelado transforma la pregunta en un vector normalizado de 384 dimensiones; sobre el se aplica una capa lineal con cinco unidades, cada una con activacion sigmoide, de modo que la salida es un vector de probabilidades independientes `p_k = sigma(w_k · x + b_k)`, una por modelo candidato. Solo se aprenden la matriz de pesos de forma [5, 384] y el sesgo de 5 elementos, sumando 1.925 parametros. Tanto el encoder como los cinco LLM enrutados permanecen congelados durante todo el proceso.

El entrenamiento se realizo sobre 800 preguntas (MATH niveles 3-5 de las siete materias, y MMLU-Pro) muestreadas con semilla 345. Cada pregunta se envio a los cinco modelos con un presupuesto fijo de 2.048 tokens y temperatura 0, y se califico automaticamente (Math-Verify para MATH, coincidencia de letra final para MMLU-Pro); las respuestas truncadas cuentan como incorrectas. El split es 480/160/160 (entrenamiento/validacion/test). La perdida es entropia cruzada binaria promediada sobre preguntas y modelos, optimizada con Adam (lr=0.01, weight_decay=0.0, mejor epoca 19 por perdida de validacion). El umbral de la cascada, tau = 0.64, se eligio en validacion como el valor mas barato cuya exactitud quedara a menos de 3 puntos porcentuales del uso permanente de `gpt-oss-120b`.

## Capacidades

- Prediccion de acierto por modelo: estima la probabilidad de respuesta correcta de cada uno de los cinco LLM candidatos (`smollm2-360m`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `gpt-oss-20b`, `gpt-oss-120b`) sin invocar ninguno.
- Enrutamiento por cascada: selecciona el modelo mas barato cuya probabilidad supere el umbral configurado, con respaldo al modelo grande.
- Clasificacion de dificultad de pregunta: discriminacion binaria entre preguntas resueltas por modelos pequenos y preguntas que requieren el modelo grande.
- Dominios acotados: MATH (aritmetica y resolucion de problemas matematicos) y MMLU-Pro (conocimiento multidisciplinar tipo examen).
- Optimizacion de coste: permite razonar sobre el compromiso entre exactitud y coste por token de cada candidato.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; su unica funcion es la clasificacion de enrutamiento.

## Casos de uso

- Enrutamiento coste-eficiente en produccion: dado un flujo de preguntas matematicas o de conocimiento, el router decide en microsegundos si una consulta puede resolverse con `qwen2.5-1.5b` o requiere `gpt-oss-120b`, reduciendo el gasto en tokens de API sin degradar en exceso la exactitud.
- Investigacion sobre eficiencia de inferencia: sirve como baseline reproducible y ligero para comparar estrategias de enrutamiento (cascada aprendida frente a aleatoria u oraculo) en articulos y trabajos academicos.
- Docencia y experimentacion: su tamano (1.925 parametros) permite entrenarlo y analizarlo en minutos, lo que lo hace idoneo para practicas sobre calibracion, umbrales y trade-offs coste-exactitud.
- Filtrado previo en pipelines de evaluacion: permite estimar la dificultad de un banco de preguntas antes de lanzar evaluaciones costosas, priorizando que subconjunto enviar a modelos grandes.
- Simulacion de presupuestos: integrado en un orquestador, permite fijar un umbral tau que ajuste el porcentaje de trafico derivado al modelo grande segun el presupuesto disponible.
- Seleccion de modelo en asistentes de matematicas: en un tutor automatico, el router puede enviar los problemas aritmeticos simples a modelos locales baratos y reservar el modelo grande para problemas de nivel alto.

## Benchmarks y rendimiento

Evaluacion en el split de test reservado (n = 160), con intervalos de confianza del 95% por bootstrap emparejado:

| Politica | Exactitud % | IC 95% | Delta vs grande (pp) | Coste vs grande | % enviado a gpt-oss-120b |
|---|---|---|---|---|---|
| Siempre smollm2-360m | 3.8 | [1.2, 6.9] | -68.1 | 0.048 | 0.0 |
| Siempre qwen2.5-0.5b | 19.4 | [13.8, 25.6] | -52.5 | 0.075 | 0.0 |
| Siempre qwen2.5-1.5b | 33.1 | [26.2, 40.6] | -38.8 | 0.228 | 0.0 |
| Siempre gpt-oss-20b | 62.5 | [55.0, 69.4] | -9.4 | 0.6 | 0.0 |
| Siempre gpt-oss-120b | 71.9 | [65.0, 78.8] | 0.0 | 1.0 | 100.0 |
| Router aprendido, 2 modelos | 64.4 | [56.9, 71.2] | -7.5 | 0.738 | 36.2 |
| Router aprendido, 5 modelos | 64.4 | [56.9, 71.9] | -7.5 | 0.772 | 45.0 |
| Aleatorio, misma mezcla (2 modelos) | 65.9 | No disponible | -6.0 | 0.745 | 36.2 |
| Aleatorio, misma mezcla (5 modelos) | 65.4 | No disponible | -6.4 | 0.764 | 45.0 |
| Oraculo, 2 modelos | 74.4 | [67.5, 81.2] | 2.5 | 0.774 | 37.5 |
| Oraculo, 5 modelos | 81.9 | [75.6, 87.5] | 10.0 | 0.604 | 25.6 |

El objetivo declarado (estar a menos de 3 pp de usar siempre el modelo grande con un coste de como mucho el 75%) no se cumplio en test: el router con los cinco modelos queda a -7.5 pp con el 77% del coste. Ademas, el router aprendido no supera al baseline aleatorio con la misma mezcla de modelos, lo que sugiere que la senal de dificultad capturada por el encoder es debil en este regimen.

## Requisitos de hardware

- VRAM para inferencia: minima. El encoder MiniLM (unos 22 millones de parametros) y la capa lineal de 1.925 parametros caben en menos de 1 GB en FP32.
- GPU recomendadas: cualquier GPU consumer moderna; funciona en CPU con latencia de milisegundos por pregunta. No requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en entornos sin GPU.
- Opciones de despliegue: inferencia directa con `sentence-transformers` + `safetensors.numpy` segun el ejemplo de la model card; tambien puede servirse con FastAPI o integrarse en un orquestador propio. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo.
- Latencia y throughput: no se publican cifras concretas. La codificacion con MiniLM domina el coste y es del orden de milisegundos por pregunta en GPU; el coste del router es despreciable frente a cualquier llamada a los LLM enrutados.

## Comparativa con modelos similares

No se dispone de informacion sobre otros routers publicados en la documentacion proporcionada. La comparacion interna mas relevante es contra los baselines del propio articulo:

| Enfoque | Parametros | Exactitud test % | Coste relativo | Notas |
|---|---|---|---|---|
| Adaptive LLM Router (5 modelos) | 1.925 | 64.4 | 0.772 | Cascada aprendida con umbral 0.64 |
| Baseline aleatorio (5 modelos) | 0 | 65.4 | 0.764 | Misma mezcla de modelos |
| Oraculo (5 modelos) | 0 | 81.9 | 0.604 | Cota superior teorica |
| Siempre gpt-oss-120b | 0 | 71.9 | 1.0 | Referencia de maxima exactitud |

## Limitaciones y advertencias

- El objetivo de rendimiento declarado por los autores no se cumplio: el router queda a -7.5 pp del modelo grande con el 77% del coste, por encima del 75% objetivo.
- El router aprendido no supera al baseline aleatorio con la misma mezcla de modelos, lo que cuestiona la utilidad practica de la senal aprendida en este experimento.
- Conjunto de test muy pequeno (n = 160), con intervalos de confianza amplios que solapan varias politicas.
- Solo entrenado en preguntas de estilo MATH y MMLU-Pro; no se asume transferencia a otros dominios, prompts, presupuestos de generacion ni versiones de modelo distintas.
- Las probabilidades no estan garantizadas como calibradas fuera de la distribucion de entrenamiento.
- El calificador automatico puede equivocarse con respuestas equivalentes, introduciendo ruido en las etiquetas.
- Posible solapamiento entre MATH/MMLU-Pro y los datos de preentrenamiento de los modelos enrutados, lo que puede inflar las exactitudes.
- Los precios de los tres modelos locales son supuestos (escalados por parametros desde una tarifa de Cloudflare), no publicados.
- Licencia MIT: permite uso comercial, pero el modelo depende del encoder base `all-MiniLM-L6-v2`, cuyos terminos deben respetarse por separado.
- No debe usarse como generador de texto ni como clasificador general: su unica funcion valida es el enrutamiento entre los cinco modelos especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bob82843/adaptive-llm-router
- Demo en vivo: https://huggingface.co/spaces/bob82843/adaptive-llm-routing
- Codigo del proyecto: https://github.com/varshinilogan/project234.git
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset MATH: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
