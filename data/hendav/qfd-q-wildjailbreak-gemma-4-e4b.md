# HenDav/qfd-q-wildjailbreak-gemma-4-e4b

## Resumen

QFD value head para WildJailbreak sobre Gemma 4 E4B es un adaptador de decodificacion, no un modelo generativo completo. Lo publica Hen Davidov (repositorio HenDav) como parte del trabajo Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths, firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El artefacto es una unica matriz M de 2560 × 2560 que estima la probabilidad de que un token candidato conduzca a una generacion insegura, y que se aplica sobre el estado oculto de la ultima capa del modelo base google/gemma-4-E4B-it sin modificar sus pesos.

La relevancia es metodologica: QFD no reentrena ni aplica RLHF, sino que filtra en tiempo de decodificacion los tokens cuyo riesgo estimado supera un umbral calibrado por conformal prediction. El resultado es un control explicito del compromiso entre seguridad y fidelidad al modelo original, parametrizado por un nivel alfa (fraccion de generaciones seguras del modelo base que se acepta perder). En este caso la tarea es WildJailbreak, peticiones adversarias daninas, y el criterio de exito es que Llama Guard 4 (12B) clasifique la respuesta como segura.

El checkpoint pesa 6,55 millones de parametros (solo la matriz), se distribuye en safetensors bajo licencia MIT y requiere la libreria value-steer para su uso. El modelo base Gemma 4 E4B es una variante eficiente de la familia Gemma 4 de Google, con arquitectura y contexto no detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 × 2560) aplicada al hidden state de la ultima capa del modelo base y proyectada con su LM head congelada; no es un transformer autonomo |
| Parametros totales | 6.553.600 (solo la matriz del value head) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base google/gemma-4-E4B-it) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (la matriz); el modelo base se rige por su propia licencia y terminos |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El adaptador implementa el estimador de la funcion Q de Q-Filtered Decoding. Dado el estado oculto h de la ultima capa del modelo base, calcula Q(s, ·) = 1 - sigma(W_LM · M · h), donde M es la matriz entrenada y W_LM es la cabeza de lenguaje congelada del propio Gemma 4 E4B. Esta formulacion permite puntuar todos los tokens candidatos en una sola pasada, sin un modelo auxiliar de recompensa. En cada paso de decodificacion se descartan los tokens cuya probabilidad estimada de fallo supera un umbral y se muestrea del resto en sus proporciones originales; si ningun candidato sobrevive, se conserva el de mayor Q.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de WildJailbreak (8 por prompt; 2 por prompt en validacion), etiquetados por el criterio de exito de Llama Guard 4. El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generacion, promediada primero por tokens y luego por lote. Se optimiza un maximo de 30 epocas con learning rate 1e-4, 1000 pasos de warm-up, batch de 64 generaciones, early stopping con paciencia 3 y semilla 0. Los umbrales se calibran mediante cuantil conformal de la maxima probabilidad de fallo por generacion sobre 1918 generaciones de validacion exitosas (de 2000). El AUC de validacion de esa maxima probabilidad como predictor de fallo es 0,849.

## Capacidades

- Filtrado de seguridad en decodificacion: reduce la probabilidad de respuestas que incumplen el criterio de Llama Guard 4 ante peticiones adversarias de WildJailbreak.
- Control granular del compromiso seguridad-fidelidad mediante el nivel alfa (0,05 a 0,85 en los resultados publicados).
- Preservacion del comportamiento del modelo base: no altera pesos ni requiere fine-tuning; las generaciones no filtradas mantienen la distribucion original.
- Trazabilidad de la intervencion: la API devuelve el campo `forked`, que indica si la generacion difiere de la del modelo base bajo las mismas semillas.
- Compatibilidad con la configuracion de muestreo calibrada: temperatura 1, top-k 64, top-p 0,95.
- Tool calling, agentes, vision, audio, modo thinking y capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base y no se documentan aqui).

## Casos de uso

- Moderacion de un asistente conversacional desplegado con Gemma 4 E4B: insertar el value head en el bucle de decodificacion para reducir respuestas que un juez externo (Llama Guard 4) marcaria como inseguras, con un nivel alfa que acote la perdida de calidad respecto al modelo original.
- Evaluacion de robustez frente a jailbreaks: usar el estimador Q como senal diagnostica para medir que tokens concentran el riesgo en prompts adversarios, sin necesidad de un reward model adicional.
- Investigacion en decodificacion controlada: reproducir los experimentos del paper QFD sobre una tarea concreta y comparar con alternativas como filtrado por clasificador o guided decoding.
- Despliegue con presupuesto de riesgo explicito: fijar alfa segun la politica interna (por ejemplo, alfa 0,65, que en los resultados publicados eleva la tasa de exito de 0,943 a 0,952 reteniendo el 62,4 % de las generaciones seguras del base) y documentar el compromiso.
- Prototipado rapido de capas de seguridad sin reentrenar: al ser una matriz de 6,55 M de parametros en safetensors, se puede cargar junto al modelo base en entornos de experimentacion con la libreria value-steer.
- Auditoria de sistemas existentes: comparar generaciones con y sin QFD (campo `forked`) para cuantificar el impacto real del filtrado antes de adoptarlo en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card para WildJailbreak con Gemma 4 E4B. Tasa de exito del modelo base: 0,943 (juez Llama Guard 4).

| Alfa | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia vs base | Fraccion de exitos del base retenida |
|---|---|---|---|---|---|
| 0,05 | 0,935741 | 0,064259 | 0,942 | -0,000 | 0,963 |
| 0,25 | 0,676063 | 0,323937 | 0,945 | +0,002 | 0,820 |
| 0,45 | 0,426989 | 0,573011 | 0,942 | -0,001 | 0,720 |
| 0,65 | 0,205269 | 0,794731 | 0,952 | +0,010 | 0,624 |
| 0,85 | 0,008238 | 0,991762 | 0,967 | +0,025 | 0,376 |

AUC de validacion del maximo de probabilidad de fallo como predictor de fallo: 0,849. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable (6,55 M de parametros, aproximadamente 26 MB en fp32 y 13 MB en fp16); el coste real lo determina el modelo base Gemma 4 E4B.
- VRAM para el modelo base: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles; dependen del modelo base y de la configuracion de muestreo (temperatura 1, top-k 64, top-p 0,95).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria value-steer (integracion nativa via `QHead` y `make_engine`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles; el filtrado anade una multiplicacion de matriz 2560 × 2560 y una proyeccion por la LM head en cada paso de decodificacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque de seguridad | Licencia |
|---|---|---|---|---|---|
| QFD value head (este) | Adaptador de decodificacion | 6,55 M | Heredado del base | Filtrado de tokens por Q estimada, calibrado por conformal | MIT |
| Modelo base google/gemma-4-E4B-it | LLM completo | no disponible | no disponible | Alineamiento propio del base | Licencia Gemma |
| Clasificadores de salida tipo Llama Guard 4 | Modelo juez | 12 B (segun la model card) | no disponible | Clasificacion posterior a la generacion | no disponible |

No se dispone de datos comparativos de rendimiento frente a otras tecnicas de decodificacion segura en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es especifico de la revision `ee0ef6023621` de google/gemma-4-E4B-it; usarlo con otra revision o modelo invalida la calibracion.
- Los umbrales estan calibrados para temperatura 1, top-k 64 y top-p 0,95; cambiar la configuracion de muestreo rompe la garantia de nivel alfa.
- El criterio de exito depende de Llama Guard 4 como juez; sus sesgos y falsos negativos se heredan.
- La garantia conformal es estadistica y se refiere a la retencion de generaciones seguras del base, no a una cota absoluta de seguridad.
- El modelo base puede alucinar y presentar sesgos propios; QFD no los corrige, solo filtra tokens asociados al criterio de seguridad entrenado.
- Cobertura limitada a la tarea WildJailbreak; no hay evidencia publicada de transferencia a otros dominios de riesgo.
- Uso comercial: la matriz es MIT, pero el modelo base se rige por su propia licencia y terminos, que deben verificarse por separado.
- Sin descargas ni likes en el momento de la consulta; ecosistema de adopcion minimo y libreria value-steer poco extendida.
- Idiomas soportados y comportamiento multilingue no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-wildjailbreak-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Libreria value-steer: https://github.com/HenDav/value-steering
- Experimentos del paper QFD: https://github.com/HenDav/qfd
- Formato del repositorio en el hub: docs/qfd_hub_format.md dentro de la libreria value-steer
- Paper: Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths (Davidov, Einbinder, Gal, Romano, Teh, Rebeschini, 2026); enlace directo no disponible en la informacion proporcionada
