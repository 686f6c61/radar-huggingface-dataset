# adpretko/celerity-3900m-8k-ad0p99-ild

## Resumen

Celerity 3.9B 8K — ILD 0.99 es un modelo de lenguaje de aproximadamente 3.882 millones de parametros (3,88 B) desarrollado por el usuario adpretko y publicado en Hugging Face bajo el identificador `adpretko/celerity-3900m-8k-ad0p99-ild`. Se trata de un transformer denso de 40 capas con un tamano oculto de 2048 y 16 cabezas de atencion, entrenado con una longitud maxima de secuencia de 8192 tokens sobre el dataset CommonPile en su version expandida, dentro de una campana de entrenamiento sin repeticion de datos ("no-repeat training campaign").

El modelo se presenta como la version "corregida" de un experimento anterior incompleto, con un total de 77.642.137.600 tokens de entrenamiento repartidos en 47.389 pasos con un batch global de 200. La perdida de validacion reportada es de 1,7595 y la perplejidad de 5,8096, con una precision de validacion de 0,6192. La nomenclatura "ILD 0.99" hace referencia a una tasa de dropout de atencion de 0,99 con escalado lineal por capa, un ajuste inusualmente alto para un modelo de este tamano.

El interes del modelo es principalmente experimental: se publica con codigo personalizado (`custom_code`) y requiere `trust_remote_code=True` para cargarse, sin pipeline declarado, sin licencia especificada y sin idiomas documentados. El repositorio ocupa 7,8 GB y no cuenta con descargas ni likes en el momento de la consulta, lo que lo situa como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only, presumiblemente), 40 capas |
| Parametros totales | Aproximadamente 3,882 mil millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 7,8 GB; probablemente pesos PyTorch, no confirmado) |

Otros parametros tecnicos declarados en la model card:

| Parametro | Valor |
|---|---|
| Hidden size | 2048 |
| Cabezas de atencion | 16 |
| Dropout de atencion | 0,99 |
| Escalado de dropout de atencion | Lineal por capa |
| Dropout residual | 0,0 |
| Batch global | 200 |
| Pasos de entrenamiento | 47.389 |
| Tokens de entrenamiento | 77.642.137.600 |
| Perdida de validacion | 1,7595273729083007 |
| Perplejidad de validacion | 5,8096747398376465 |
| Precision de validacion | 0,6192479133605957 |
| Checkpoint origen | checkpoint_47389.mdl |
| Commit del conversor | 0e3d5d375695293479df9d2a3717f05f71a345b4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con 40 capas, tamano oculto de 2048 y 16 cabezas de atencion, lo que da una dimension por cabeza de 128. La longitud maxima de secuencia es de 8192 tokens. La innovacion tecnica mas destacable declarada es el uso de un dropout de atencion de 0,99 con escalado lineal a lo largo de las capas: un valor muy superior al habitual (tipicamente 0,0-0,1) que sugiere una estrategia de regularizacion agresiva, probablemente orientada a evitar sobreajuste en un regimen de entrenamiento sin repeticion de datos. El dropout residual es 0,0.

El entrenamiento se realizo sobre el dataset CommonPile expandido, preparado especificamente para la campana "no-repeat", en la que cada token se ve una sola vez. Se completaron 47.389 pasos con un batch global de 200, acumulando 77.642.137.600 tokens, lo que equivale a aproximadamente 20 tokens por parametro, un ratio de entrenamiento dentro de lo razonable para modelos de este tamano. No se menciona en la model card el uso de RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento. El checkpoint origen (`checkpoint_47389.mdl`) fue convertido a formato Hugging Face mediante un conversor identificado por su commit.

## Capacidades

- Generacion de texto autoregresiva: el modelo es un LM causal de 3,88 B de parametros con contexto de 8192 tokens, adecuado para continuacion y generacion de texto.
- Razonamiento y conocimiento general: la precision de validacion de 0,6192 y la perplejidad de 5,81 indican un ajuste razonable, aunque no se documentan capacidades especificas de razonamiento.
- Codigo y matematicas: no se declara ningun entrenamiento especifico ni evaluacion en estas areas; no disponible.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: los idiomas no estan declarados; CommonPile es un corpus predominantemente en ingles, por lo que el soporte multilingue es presumiblemente limitado.
- Capacidades especiales (vision, audio, thinking mode): ninguna declarada.

## Casos de uso

- Investigacion sobre regularizacion en LLMs: el valor atipico de dropout de atencion (0,99) con escalado lineal lo convierte en un sujeto de estudio para analizar el efecto de una regularizacion extrema en el entrenamiento de transformers; se usaria como punto de comparacion frente a modelos entrenados con dropout convencional.
- Experimentos de entrenamiento sin repeticion de datos: al estar entrenado sobre CommonPile expandido en regimen no-repeat, sirve para estudiar la eficiencia de datos y el sobreajuste en campanas de una sola pasada, con 77,6 B de tokens vistos una unica vez.
- Generacion de texto en ingles de dominio general: con 8192 tokens de contexto y perplejidad de 5,81, puede emplearse para tareas de continuacion de texto y resumen en entornos de investigacion donde la licencia no sea un impedimento.
- Reproducibilidad de pipelines de conversion: el repositorio documenta el commit del conversor y el checkpoint origen, lo que permite reproducir el proceso de conversion de formato `.mdl` a pesos Hugging Face y auditar la cadena de procedencia.
- Baseline en evaluaciones comparativas: como modelo denso de 3,9 B con contexto de 8K, puede actuar como referencia en estudios que comparen arquitecturas o regimenes de entrenamiento a esa escala.
- Fine-tuning experimental: su tamano (3,88 B) permite ajuste fino con recursos moderados en tareas downstream de investigacion, siempre que se respete `trust_remote_code=True` y se asuma la ausencia de licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 1,7595 |
| Perplejidad de validacion | 5,8097 |
| Precision de validacion | 0,6192 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 7,8 GB solo para pesos (3,88 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, en torno a 9-11 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5-3 GB para pesos.
- GPU recomendadas: una RTX 4090 (24 GB) o una A100 (40/80 GB) cubren holgadamente la inferencia en FP16; una RTX 3090 (24 GB) o RTX 4080 (16 GB) tambien son suficientes en FP16 o 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits, y en 16 GB o mas en FP16.
- Opciones de despliegue: al requerir `custom_code` y `trust_remote_code=True`, el despliegue con vLLM, TGI o llama.cpp no esta garantizado; la ruta mas segura es `transformers` con `trust_remote_code=True`. La conversion a GGUF para llama.cpp u Ollama requeriria trabajo adicional no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa fiable. A continuacion se comparan solo caracteristicas estructurales con alternativas de tamano similar ampliamente conocidas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 3.9B 8K — ILD 0.99 | 3,88 B | 8192 | No disponible | Hugging Face, requiere trust_remote_code |
| Qwen2.5-3B | 3,09 B | 32768 | Apache 2.0 (mayoria de variantes) | Hugging Face, ampliamente soportado |
| Llama 3.2 3B | 3,21 B | 131072 | Llama 3.2 Community License | Hugging Face, ecosistema amplio |
| Phi-3.5-mini | 3,82 B | 131072 | MIT | Hugging Face, integrado en multiples runtimes |

La comparacion de rendimiento con estos modelos no es posible con los datos disponibles; no se han publicado evaluaciones del modelo en benchmarks estandar.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido; en la practica, debe tratarse como no apto para produccion hasta que el autor la aclare.
- Idiomas no documentados: la model card no declara idiomas soportados y el corpus de entrenamiento (CommonPile) es mayoritariamente anglofono, por lo que el rendimiento en castellano es incierto y probablemente deficiente.
- Ausencia de alineacion: no se menciona RLHF, DPO ni filtrado de seguridad, por lo que el modelo puede generar contenido sesgado, toxico o inseguro sin las salvaguardas habituales.
- Riesgo de alucinacion: sin evaluaciones de fidelidad ni fases de alineacion, la tendencia a inventar hechos no esta caracterizada.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo personalizado del repositorio, lo que supone un riesgo de seguridad que debe auditarse antes de usarlo en entornos controlados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad mas alla de las metricas de validacion del entrenamiento.
- Modelo experimental: cero descargas y cero likes en el momento de la consulta, y una revision que reemplaza un experimento anterior incompleto; no hay historial de uso en produccion.
- Dropout de atencion de 0,99: un valor extremo que puede afectar a la estabilidad de la inferencia en configuraciones no previstas por el autor.
- Fecha de creacion futura (2026-12-10) en los metadatos: inconsistencia que conviene verificar antes de confiar en la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-3900m-8k-ad0p99-ild
