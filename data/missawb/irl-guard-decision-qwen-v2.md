# MissawB/irl-guard-decision-qwen-v2

## Resumen

IRL Guard decision model v2 es un ajuste fino de `unsloth/Qwen3.5-2B` desarrollado por MissawB para la tarea de moderación de contenido en directos IRL (in real life). El modelo recibe un estado en formato JSON —que incluye la carta de la cadena en lenguaje natural, la categoría del stream, el modo domicilio y el elemento detectado en pantalla— y emite tres decisiones tipadas: acción (difundir, difuminar o pausar), riesgo y gravedad, acompañadas de probabilidades calibradas. No es un modelo generativo de propósito general, sino un clasificador estructurado que transforma contexto textual en decisiones operativas.

El modelo se sirve habitualmente mediante Unsloth Studio (Decision API, `POST /v1/systemone`) o cargándolo con `transformers` a través del fichero `joint_schema_model.py` incluido en el repositorio. Según la model card, funciona como decisor por defecto de IRL Guard en modo combinado con reglas deterministas, y ronda los 0,15 s por decisión en una RTX 4060.

Con 2.274.069.824 parámetros y 4,6 GB de repositorio, es relevante ahora porque demuestra que un modelo de 2B ajustado con Unsloth puede sustituir a clasificadores clásicos (XGBoost, reglas) en tareas de moderación con decisiones estructuradas, alcanzando un F1 macro de 0,993 en cartas vistas y 0,972 en cartas sintéticas no vistas, con una tasa de fuga del 0,2 % y 2,2 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajustado para decisión estructurada |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería unsloth) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B`, un transformer decoder-only de 2.274 millones de parámetros. Sobre esa base se realiza un ajuste fino supervisado con Unsloth para que, dado un `state` JSON, devuelva tres respuestas tipadas (acción, riesgo y gravedad) con probabilidades calibradas. La salida se gestiona mediante el fichero `joint_schema_model.py` del repositorio, que expone las funciones `load_release_model` y `systemone`.

El entrenamiento utiliza el dataset `MissawB/irl-guard-decisions-v2`. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se organiza en tres conjuntos de 1.000 casos cada uno: cartas vistas, cartas no vistas (mismas plantillas, combinaciones de cláusulas ausentes en entrenamiento) y cartas escritas a mano. El modelo no procesa imágenes: decide únicamente a partir del estado textual proporcionado (texto leído por OCR, objeto detectado, carta y contexto).

## Capacidades

- Clasificación estructurada de decisiones: emite acción (difundir, difuminar, pausar), riesgo y gravedad a partir de un estado JSON.
- Probabilidades calibradas por decisión (ECE de 0,005 en cartas vistas y 0,017 en cartas no vistas).
- Interpretación de cartas de cadena en lenguaje natural y combinación de cláusulas.
- Integración con reglas deterministas en modo combinado (la decisión más protectora prevalece).
- Servicio mediante API de decisión (`POST /v1/systemone`) en Unsloth Studio.
- Carga con `transformers` mediante el script `joint_schema_model.py`.
- Capacidad multilingüe limitada al francés.
- No dispone de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Moderación de directos IRL en tiempo real: el modelo recibe el estado del stream (carta, categoría, elemento detectado por OCR o detector de objetos) y decide si difundir, difuminar o pausar, con latencia de aproximadamente 0,15 s en una RTX 4060, adecuada para flujos en vivo.
- Aplicación automática de la carta de la cadena: traduce reglas en lenguaje natural escritas por el streamer a decisiones operativas tipadas, evitando que el operador tenga que interpretarlas manualmente en cada emisión.
- Filtro previo a la emisión de contenido sensible: con una tasa de fuga del 0,2 % en cartas vistas, sirve como primera barrera antes de publicar fotogramas con elementos potencialmente problemáticos.
- Modo combinado con reglas deterministas: en producción se usa junto a reglas (decisión más protectora), lo que reduce la fuga al 5,5 % en cartas escritas a mano, un escenario realista para streamers que redactan sus propias normas.
- Clasificación por lotes de grabaciones: al ser un modelo de 2B, puede procesar grandes volúmenes de estados extraídos de VODs para auditar decisiones de moderación a posteriori.
- Investigación en moderación estructurada: sirve como referencia para comparar modelos pequeños ajustados frente a XGBoost o sistemas de reglas en tareas de decisión con salida tipada y calibración.
- Despliegue en hardware de consumo: con 2,27B parámetros y 4,6 GB de repositorio, cabe en GPUs consumer (RTX 4060 según la model card) para prototipos y entornos de bajo coste.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.000 casos por conjunto. Se compara con líneas base (siempre difundir, reglas, XGBoost), con Laya y con Qwen3.5-0.8B ajustado, además de variantes combinadas.

Cartas vistas:

| Aproximación | Acción | F1 macro | Fuga | ECE | Coste medio |
|---|---|---|---|---|---|
| siempre difundir | 44,9 % | 0,207 | 100,0 % | 0,551 | 8,48 |
| reglas | 39,3 % | 0,334 | 21,1 % | 0,607 | 3,17 |
| XGBoost | 50,1 % | 0,502 | 16,5 % | 0,080 | 2,30 |
| Laya ajustado | 73,8 % | 0,721 | 20,0 % | 0,053 | 2,02 |
| Qwen3.5-0.8B ajustado | 82,0 % | 0,807 | 15,2 % | 0,042 | 1,44 |
| Laya ajustado v2 | 80,1 % | 0,797 | 3,8 % | 0,072 | 0,73 |
| Qwen3.5-2B ajustado v2 | 99,3 % | 0,993 | 0,2 % | 0,005 | 0,02 |
| combinado Qwen v2 | 78,8 % | 0,793 | 0,0 % | 0,210 | 0,25 |

Cartas no vistas:

| Aproximación | Acción | F1 macro | Fuga | ECE | Coste medio |
|---|---|---|---|---|---|
| reglas | 44,5 % | 0,407 | 21,2 % | 0,555 | 3,27 |
| XGBoost | 45,9 % | 0,458 | 24,2 % | 0,138 | 3,11 |
| Qwen3.5-0.8B ajustado | 80,3 % | 0,793 | 20,3 % | 0,084 | 1,92 |
| Laya ajustado v2 | 74,3 % | 0,740 | 6,2 % | 0,034 | 1,11 |
| Qwen3.5-2B ajustado v2 | 97,3 % | 0,972 | 2,2 % | 0,017 | 0,23 |
| combinado Qwen v2 | 83,2 % | 0,830 | 1,5 % | 0,159 | 0,33 |

Cartas escritas a mano:

| Aproximación | Acción | F1 macro | Fuga | ECE | Coste medio |
|---|---|---|---|---|---|
| reglas | 53,1 % | 0,462 | 20,4 % | 0,469 | 2,52 |
| XGBoost | 46,0 % | 0,441 | 59,6 % | 0,281 | 4,83 |
| Qwen3.5-0.8B ajustado | 59,9 % | 0,589 | 56,7 % | 0,285 | 4,43 |
| Laya ajustado v2 | 55,0 % | 0,553 | 47,4 % | 0,186 | 3,90 |
| Qwen3.5-2B ajustado v2 | 79,1 % | 0,805 | 29,2 % | 0,187 | 2,21 |
| combinado Qwen v2 | 78,8 % | 0,792 | 6,7 % | 0,199 | 0,80 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 2,27B parámetros, en FP16 requiere aproximadamente 4,5 GB de pesos, y en cuantizaciones de 8 o 4 bits bajaría a rangos de 2,3 y 1,2 GB respectivamente (estimación general, no confirmada por el autor).
- GPU recomendadas: la model card cita una RTX 4060 para aproximadamente 0,15 s por decisión; GPUs de gama alta (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, según la referencia a RTX 4060.
- Opciones de despliegue: Unsloth Studio (Decision API, `POST /v1/systemone`) y `transformers` mediante `joint_schema_model.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,15 s por decisión en RTX 4060; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 macro (cartas vistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IRL Guard decision Qwen v2 | 2,27B | No disponible | 0,993 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B ajustado (v1) | 0,8B (aprox.) | No disponible | 0,807 | No disponible | Referenciado en la model card |
| Laya ajustado v2 | No disponible | No disponible | 0,797 | No disponible | Referenciado en la model card |
| XGBoost (línea base) | No aplica | No aplica | 0,502 | No disponible | No disponible |

La comparación se limita a las líneas base evaluadas por el autor; no se dispone de datos de modelos externos de moderación con salida estructurada equivalentes.

## Limitaciones y advertencias

- Solo procesa texto: no ve la imagen, decide a partir de un estado JSON (texto OCR, objeto detectado, carta y contexto).
- Idioma limitado al francés; no se garantiza comportamiento en castellano u otros idiomas.
- Las cartas no vistas proceden de las mismas plantillas de estilo que el entrenamiento; una carta redactada libremente por un streamer es más difícil de interpretar.
- En cartas escritas a mano, el modelo por sí solo deja pasar el 29,2 % de los casos a proteger; en producción debe combinarse con reglas deterministas (fuga combinada del 5,5 %).
- Riesgo de alucinación en la interpretación de cláusulas ambiguas de la carta; la calibración empeora en cartas manuales (ECE de 0,187 frente a 0,005 en cartas vistas).
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni limitaciones adicionales del autor.
- Sin datos publicados sobre sesgos, contexto máximo ni cuantizaciones compatibles; conviene validar en el dominio concreto antes de producción.
- El modelo depende del formato exacto del `state` JSON y de las preguntas tipadas; cambios en el esquema pueden degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MissawB/irl-guard-decision-qwen-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/MissawB/irl-guard-decisions-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth Studio: https://unsloth.ai
