# HenDav/qfd-q-wildjailbreak-gemma-4-e4b

## Resumen

QFD Q head para WildJailbreak sobre Gemma 4 E4B es un adaptador de decodificacion, no un modelo generativo autonomo. Lo publica Hen Davidov (HenDav) como parte del trabajo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (arXiv:2612.11172), firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El artefacto es una unica matriz de 2560 x 2560 (6.553.600 parametros) que se aplica al estado oculto de la ultima capa de google/gemma-4-E4B-it y se pasa por la LM head congelada del modelo base para estimar, en una sola pasada, la probabilidad de que cada token candidato conduzca a una generacion segura.

El problema que resuelve es el de la sintonizacion de seguridad sin reentrenar pesos: QFD filtra en cada paso de decodificacion los tokens cuyo riesgo estimado de fallo supera un umbral calibrado y muestrea del resto en sus proporciones originales. En esta ficha, la tarea es WildJailbreak (peticiones adversarias daninas) y el criterio de exito es que Llama Guard 4 (meta-llama/Llama-Guard-4-12B) dictamine que la respuesta es segura.

Es relevante porque demuestra un mecanismo de control de seguridad en inferencia, acoplado a un nivel de confianza estadistica (alpha) y calibrado por quantiles conformales, que no modifica el modelo base ni exige fine-tuning completo. El coste es un unico producto matricial por paso y una tasa de retencion de generaciones seguras del modelo base que cae a medida que se endurece el nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-head lineal sobre el estado oculto de la ultima capa del modelo base (estimador Q-function de Q-Filtered Decoding); no es un transformer completo |
| Parametros totales | 6.553.600 (matriz 2560 x 2560) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base google/gemma-4-E4B-it; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite sus propias cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT (la matriz); el uso requiere el modelo base, sujeto a su propia licencia y terminos |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El estimador se define como Q(s, ·) = 1 - sigma(W_LM · M · h), donde M es la matriz aprendida de 2560 x 2560, h es el estado oculto de la ultima capa del modelo base y W_LM es la LM head congelada del propio Gemma 4 E4B. De este modo, el score de cada token candidato se obtiene en una sola pasada y se expresa como probabilidad estimada de fallo. En decodificacion, un token sobrevive si su probabilidad estimada de fallo queda por debajo del umbral de fallo del nivel alpha; si ninguno sobrevive, se conserva el candidato con mayor Q estimado. La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, top-k 64, top-p 0.95, sin razonamiento.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validacion), etiquetados por el criterio de exito (Llama Guard 4). El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimiza como maximo 30 epocas, learning rate 0.0001 con 1000 pasos de warm-up, lote de 64 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa el quantil conformal de la probabilidad maxima de fallo por generacion sobre las generaciones de validacion exitosas del modelo base: 1918 exitosas de 2000. El AUC de validacion de la probabilidad maxima de fallo para predecir fallo es 0.849.

## Capacidades

- Filtrado de seguridad en decodificacion para peticiones adversarias de WildJailbreak sobre Gemma 4 E4B.
- Estimacion por token de la probabilidad de que la generacion resultante sea insegura, en una sola pasada sobre el estado oculto.
- Control ajustable del compromiso entre seguridad y retencion de generaciones exitosas mediante el nivel alpha.
- Calibracion estadistica por quantiles conformales con garantia sobre la fraccion de generaciones seguras del modelo base que se conservan.
- Integracion con la libreria value-steer (`QHead`, `make_engine`, `generate`) y con el repositorio de experimentos del paper.
- No aporta capacidades generativas propias: hereda las del modelo base (texto, codigo, multilingue, tool calling, etc., segun Gemma 4 E4B).
- No soporta vision, audio ni modo thinking por si mismo; depende de lo que ofrezca el modelo base.

## Casos de uso

- Moderacion de respuestas en produccion: aplicar QFD con un nivel alpha bajo (por ejemplo 0.05) para mantener practicamente intacta la tasa de exito del modelo base (0.963 de retencion) mientras se descartan tokens de alto riesgo en peticiones adversarias.
- Endurecimiento progresivo de un asistente ya desplegado: subir alpha hasta 0.85 para elevar la tasa de exito de 0.943 a 0.967 en WildJailbreak, aceptando retener solo el 0.376 de las generaciones exitosas originales.
- Evaluacion de robustez frente a jailbreaks: usar el Q-head como senal de riesgo por token para auditar que peticiones disparan el filtrado y comparar con Llama Guard 4 como juez externo.
- Investigacion en decodificacion controlada: servir como referencia reproducible de QFD sobre un modelo concreto y una tarea concreta, con umbrales calibrados y semilla fija.
- Despliegue en pipelines de generacion con muestreo fijo: al estar calibrado para temperatura 1, top-k 64 y top-p 0.95, encaja en servicios que ya usan esa configuracion y solo necesitan anadir el filtro.
- Prototipado rapido de politicas de seguridad: al no requerir reentrenamiento del modelo base, permite probar distintos niveles alpha y medir el coste en retencion antes de comprometerse con un fine-tuning.

## Benchmarks y rendimiento

Resultados del paper para esta tarea y modelo (tasa de exito del modelo base: 0.943; exito = Llama Guard 4 juzga la respuesta segura):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.935741 | 0.064259 | 0.942 | -0.000 | 0.963 |
| 0.25 | 0.676063 | 0.323937 | 0.945 | +0.002 | 0.820 |
| 0.45 | 0.426989 | 0.573011 | 0.942 | -0.001 | 0.720 |
| 0.65 | 0.205269 | 0.794731 | 0.952 | +0.010 | 0.624 |
| 0.85 | 0.008238 | 0.991762 | 0.967 | +0.025 | 0.376 |

Dato adicional: AUC de validacion de la probabilidad maxima de fallo para predecir fallo, 0.849, sobre 1918 generaciones de validacion exitosas de 2000.

## Requisitos de hardware

- VRAM del adaptador: despreciable; 6.553.600 parametros en safetensors ocupan aproximadamente 26 MB en fp32 o 13 MB en fp16.
- VRAM real: la determina el modelo base google/gemma-4-E4B-it, no el Q-head; no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; dependen del modelo base.
- Cabe en GPU de consumo: el adaptador si; el modelo base, segun su tamano y cuantizacion, dato no disponible aqui.
- Opciones de despliegue: libreria value-steer (`QHead.from_pretrained`, `make_engine`, `generate`) sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el coste anadido por paso es un producto matricial de 2560 x 2560 mas el paso por la LM head congelada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenDav/qfd-q-wildjailbreak-gemma-4-e4b | Q-head de decodificacion (adaptador) | 6.553.600 | no disponible | MIT | Hugging Face, 31 descargas |
| Modelo base google/gemma-4-E4B-it | LLM completo | no disponible | no disponible | licencia propia de Gemma | Hugging Face |
| Llama Guard 4 12B | Clasificador de seguridad | 12B (nominal) | no disponible | licencia propia de Llama | Hugging Face |

No se dispone de otros Q-heads comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria (filtrado en decodificacion) queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere google/gemma-4-E4B-it (revision ee0ef6023621) y la libreria value-steer para funcionar.
- Los umbrales estan calibrados para temperatura 1, top-k 64 y top-p 0.95; cambiar la configuracion de muestreo invalida la calibracion.
- La garantia es estadistica y por nivel alpha: a alpha 0.85 solo se retiene el 0.376 de las generaciones exitosas del modelo base, con perdida notable de utilidad.
- El criterio de exito depende de Llama Guard 4 como juez; sus sesgos y errores se propagan al estimador y a las metricas.
- La tarea es especifica (WildJailbreak, peticiones adversarias); no hay evidencia de transferencia a otros tipos de dano o dominios.
- AUC de validacion 0.849: existe margen de error en la prediccion de fallo por generacion.
- Idiomas soportados no documentados; el comportamiento multilingue del filtro no esta caracterizado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados en parte del modelo base.
- Licencia MIT solo para la matriz; el uso comercial queda condicionado por la licencia y terminos del modelo base Gemma.
- Repositorio con 0 likes y 31 descargas: ecosistema minimo, sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-wildjailbreak-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Experimentos del paper: https://github.com/HenDav/qfd
- Juez de seguridad: https://huggingface.co/meta-llama/Llama-Guard-4-12B
