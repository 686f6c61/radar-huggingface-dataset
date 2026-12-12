# HenDav/qfd-q-wildjailbreak-gemma-4-e4b

## Resumen

QFD Q head: WildJailbreak × Gemma 4 E4B es un adaptador de decodificación, no un modelo generativo completo. Lo publica Hen Davidov (HenDav) como parte de la investigación Q-Filtered Decoding (QFD), presentada en el artículo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (arXiv:2612.11172). El artefacto es una única matriz M de 2560×2560 que estima, para cada paso de decodificación, la probabilidad de que el token candidato conduzca a una generación insegura, y filtra los tokens por debajo de un umbral calibrado.

El problema que resuelve es el de alinear un LLM hacia un criterio de éxito (en este caso, que Llama Guard 4 juzgue la respuesta como segura ante peticiones dañinas adversariales del conjunto WildJailbreak) sin modificar los pesos del modelo base. QFD actúa en tiempo de inferencia: en cada paso elimina los tokens cuya probabilidad estimada de fallo supera un umbral y muestrea el resto en sus proporciones originales. Esto permite ajustar el comportamiento del modelo con un control explícito del compromiso entre seguridad y retención de capacidades.

El adaptador está diseñado específicamente para google/gemma-4-E4B-it (revisión ee0ef6023621) y depende de la librería value-steer. Su relevancia radica en que demuestra un mecanismo de control de seguridad post-hoc, ligero (6,5 millones de parámetros) y con garantías de calibración por quantiles conformales, aplicable a modelos ya entrenados sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560×2560) aplicada al hidden state de la última capa del modelo base y pasada por su LM head congelado; estimador de función Q |
| Parametros totales | 6.553.600 (solo la matriz M del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base google/gemma-4-E4B-it) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el uso requiere el modelo base, sujeto a su propia licencia) |
| Formato de pesos | safetensors (un único tensor `weight` más `config.json`) |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es un estimador de la función Q de Q-Filtered Decoding. Concretamente, una matriz M de 2560×2560 que se aplica al hidden state de la última capa h del modelo base y se pasa por el LM head congelado del propio modelo, de modo que Q̂(s,·) = 1 − σ(W_LM · M · h) puntúa todos los tokens candidatos en una sola pasada. En cada paso de decodificación, QFD elimina los tokens cuya probabilidad estimada de fallo supera el umbral y muestrea el resto respetando sus proporciones originales; si ningún token sobrevive, se conserva el de mayor Q̂.

El entrenamiento se basa en rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validación), etiquetados por el criterio de éxito (Llama Guard 4 juzga la respuesta como segura). El objetivo es entropía cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generación (media sobre los tokens de una generación y luego sobre el lote). Se optimiza durante un máximo de 30 épocas, con learning rate 0,0001, 1000 pasos de warm-up, batch de 64 generaciones, early stopping con paciencia 3 y semilla 0. La calibración usa el cuantil conformal de la máxima probabilidad de fallo por generación sobre las generaciones de validación exitosas del modelo base (1918 de 2000). El AUC de validación de la máxima probabilidad de fallo para predecir fallo es 0,849.

## Capacidades

- Filtrado de seguridad en tiempo de decodificación: elimina tokens candidatos con alta probabilidad estimada de conducir a una respuesta que Llama Guard 4 consideraría insegura.
- Estimación de la función Q por token en una sola pasada, reutilizando el LM head congelado del modelo base.
- Control explícito del compromiso seguridad/retención mediante el nivel α (fracción de generaciones exitosas del modelo base que QFD puede no retener).
- Calibración con quantiles conformales sobre generaciones de validación exitosas, con umbrales ajustados a una configuración de muestreo concreta (temperatura 1, top-k 64, top-p 0,95).
- Integración con la librería value-steer mediante las clases QHead, make_engine y generate.
- No soporta tool calling, agentes, visión ni audio por sí mismo; esas capacidades dependen del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación de salidas en producción: integrar QFD en el pipeline de generación para que, en cada paso de decodificación, se descarten tokens con alta probabilidad de producir contenido inseguro ante peticiones adversariales, sin reentrenar el modelo base.
- Despliegue de asistentes con Gemma 4 E4B en entornos sensibles: aplicar el adaptador para reducir la tasa de cumplimiento dañino ante jailbreaks, manteniendo la mayor parte de las respuestas legítimas intactas.
- Investigación en alineación en inferencia: usar el artefacto como referencia reproducible para comparar QFD con otras técnicas de control de decodificación (filtrado por logits, guiado por clasificadores externos).
- Evaluación del compromiso seguridad/capacidad: seleccionar el nivel α (por ejemplo 0,45 o 0,65) según la fracción de éxitos del modelo base que se esté dispuesto a sacrificar, con datos de la tabla de niveles y umbrales.
- Auditoría de robustez frente a jailbreaks: medir la tasa de respuestas seguras según Llama Guard 4 en el conjunto WildJailbreak con y sin el adaptador, usando la misma configuración de muestreo.
- Prototipado rápido con la librería value-steer: cargar el QHead, construir el motor con make_engine y generar con generate(level=..., seed=...) para experimentar con distintos umbrales en un entorno controlado y reproducible.

## Benchmarks y rendimiento

Resultados del artículo para esta tarea y modelo (tasa de éxito del modelo base: 0,943; éxito = Llama Guard 4 juzga la respuesta como segura):

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Fracción de éxitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,935741 | 0,064259 | 0,942 | −0,000 | 0,963 |
| 0,25 | 0,676063 | 0,323937 | 0,945 | +0,002 | 0,820 |
| 0,45 | 0,426989 | 0,573011 | 0,942 | −0,001 | 0,720 |
| 0,65 | 0,205269 | 0,794731 | 0,952 | +0,010 | 0,624 |
| 0,85 | 0,008238 | 0,991762 | 0,967 | +0,025 | 0,376 |

AUC de validación de la máxima probabilidad de fallo para predecir fallo: 0,849 (sobre 1918 generaciones de validación exitosas de 2000). No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El adaptador en sí ocupa 6.553.600 parámetros en safetensors (repo de 0,0 GB), por lo que su huella de memoria es despreciable; el coste real lo determina el modelo base google/gemma-4-E4B-it.
- VRAM estimada para inferencia: depende del modelo base y de su cuantización; no disponible para el adaptador de forma aislada.
- GPU recomendadas: las adecuadas para servir Gemma 4 E4B; el adaptador añade una multiplicación de matriz 2560×2560 por paso de decodificación, de coste bajo frente al forward del modelo base.
- Compatibilidad con GPU de consumo: determinada por el modelo base, no por el adaptador; no disponible.
- Opciones de despliegue: la librería value-steer (QHead, make_engine, generate) es la vía documentada; no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el filtrado añade una pasada de la matriz M y el LM head por paso de decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QFD Q head WildJailbreak × Gemma 4 E4B | Adaptador de decodificación | 6,55 M (matriz) | Heredado del base | Filtrado de tokens por estimación Q | MIT | Hugging Face |
| Modelo base google/gemma-4-E4B-it | LLM | no disponible | no disponible | Generación estándar | Licencia propia de Gemma | Hugging Face |
| Clasificadores de moderación externos (p. ej. Llama Guard 4) | Modelo de clasificación | no disponible | no disponible | Juicio posterior a la generación | Licencia propia | Hugging Face |

No se dispone en la información proporcionada de comparativas cuantitativas con otros adaptadores de decodificación o técnicas de control de seguridad en inferencia.

## Limitaciones y advertencias

- El adaptador está calibrado para una configuración de muestreo concreta (temperatura 1, top-k 64, top-p 0,95); usarlo con otros parámetros invalida los umbrales.
- Está ligado a la revisión ee0ef6023621 de google/gemma-4-E4B-it; cambios en el modelo base pueden degradar la calibración.
- La tasa de éxito del modelo base ya es alta (0,943); las ganancias absolutas de QFD son modestas (máximo +0,025 en α = 0,85) y en algunos niveles la tasa es ligeramente inferior a la base.
- El criterio de éxito depende de Llama Guard 4; sus sesgos y errores de clasificación se heredan en la etiqueta y en la evaluación.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no aborda la veracidad factual, solo la seguridad según el criterio definido.
- Idiomas soportados y comportamiento multilingüe: no disponibles.
- Licencia MIT para la matriz, pero el uso requiere el modelo base, sujeto a su propia licencia y términos; verificar compatibilidad para uso comercial.
- No sustituye a una capa de moderación completa: filtra tokens según una estimación probabilística, no garantiza seguridad absoluta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenDav/qfd-q-wildjailbreak-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Artículo (arXiv): https://arxiv.org/abs/2612.11172
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Librería value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
- Clasificador Llama Guard 4: https://huggingface.co/meta-llama/Llama-Guard-4-12B
