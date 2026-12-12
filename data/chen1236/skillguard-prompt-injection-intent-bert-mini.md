# Chen1236/skillguard-prompt-injection-intent-bert-mini

## Resumen

SkillGuard es un clasificador de texto en ingles de cuatro clases, afinado a partir de Google BERT-Mini (`google/bert_uncased_L-4_H-256_A-4`), cuyo objetivo es detectar la intencion aparente de texto no confiable en el contexto de ataques de inyeccion de prompts. Lo desarrolla el usuario Chen1236 como parte del proyecto academico ISOM5160 y se emplea como Pipeline 2 en la demo SkillGuard. No genera texto ni ejecuta instrucciones: solo etiqueta el texto recibido en una de cuatro categorias (benign, instruction_override, system_prompt_extraction, data_exfiltration).

El modelo es extremadamente ligero: 11.171.588 parametros, encoder de 4 capas, tamano oculto 256 y 4 cabezas de atencion, con pesos FP32 de 44,69 MB. Se entreno sobre 18.004 ejemplos balanceados en ingles extraidos del dataset RedLockX, con una longitud maxima evaluada de 256 tokens. Su relevancia practica esta en servir como filtro de bajo coste y baja latencia en arquitecturas de agentes que reciben texto de terceros (entradas de usuario, contenido web, salidas de herramientas).

Conviene subrayar que las metricas publicadas son exploratorias y de misma fuente: el conjunto de datos es aproximadamente un 99,6 % sintetico y los resultados no han sido verificados de forma independiente en entornos reales. El autor advierte explicitamente de que la puntuacion no es una probabilidad calibrada de malicia y de que se requiere revision humana en decisiones criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Mini: 4 capas, hidden 256, 4 cabezas de atencion) con cabeza de clasificacion supervisada |
| Parametros totales | 11.171.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (incluyendo tokens especiales); limite evaluado, no truncar en silencio |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | Ingles (en); no evaluado en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 44,69 MB) |

## Arquitectura y entrenamiento

El modelo parte de BERT-Mini de Google, un encoder transformer reducido de 4 capas con tamano oculto 256 y 4 cabezas de atencion. Sobre esa base se anade una cabeza de clasificacion supervisada de cuatro clases. El entrenamiento se realizo en dos fases: primero con el encoder congelado y entrenamiento solo de la cabeza, y despues con fine-tuning completo. Se selecciono la epoca 3 por minima entropia cruzada de validacion, con batch size 16, learning rate 2e-5, 10 % de warmup y longitud maxima de entrada de 256 tokens.

Los datos proceden del dataset `blackXmask/RedLockX-Prompt-Injection-109K-DataSet` (revision `0953662bba33ef965b7e221fb8b08e09983c0499`), del que se seleccionaron 18.004 ejemplos balanceados en ingles (4.501 por clase). Los splits son agrupados y fijos, con aislamiento aproximado de casi duplicados: 12.596 de entrenamiento, 2.704 de validacion y 2.704 de test, semilla 42. El autor advierte de que el agrupamiento aproximado no garantiza independencia total de plantillas y de que el dataset es aproximadamente un 99,6 % sintetico, lo que limita la validez de los resultados como medida de rendimiento real en seguridad.

## Capacidades

- Clasificacion de texto en cuatro clases de intencion: benign, instruction_override, system_prompt_extraction y data_exfiltration.
- Deteccion de intentos de anulacion de instrucciones en texto no confiable.
- Deteccion de intentos de extraccion de prompts de sistema ocultos.
- Deteccion de intentos de divulgacion o transferencia de datos sensibles.
- Inferencia ligera y de baja latencia apta para filtrado previo en pipelines de agentes.
- No ejecuta instrucciones: solo etiqueta la intencion aparente del texto.
- Sin soporte de tool calling ni de function calling (es un clasificador, no un modelo generativo).
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- Sin capacidades multilingues evaluadas: solo ingles.

## Casos de uso

- Filtro de entrada en agentes LLM: clasificar cada mensaje de usuario o contenido externo antes de pasarlo al modelo principal, descartando o marcando los que se etiqueten como instruction_override o system_prompt_extraction.
- Proteccion de prompts de sistema: detectar intentos de extraccion de instrucciones ocultas en aplicaciones de atencion al cliente o asistentes internos, derivando esos casos a revision.
- Prevencion de exfiltracion de datos: analizar salidas de herramientas o contenido recuperado (RAG) para identificar peticiones que intenten transferir informacion sensible fuera del sistema.
- Moderacion de contenido en comunidades o formularios: etiquetar texto de terceros con bajo coste computacional antes de su procesamiento por modelos mayores.
- Enrutado y triaje: usar la etiqueta predicha para decidir si un texto se procesa automaticamente, se revisa por un humano o se bloquea, gracias a su reducido tamano (11,2 M de parametros).
- Investigacion en seguridad de LLM: servir como linea base ligera y reproducible para comparar tecnicas de deteccion de inyeccion de prompts en entornos academicos.
- Despliegue en entornos con recursos limitados: al ocupar decenas de MB en FP32, puede ejecutarse en CPU o en GPUs de gama baja para filtrado de alto volumen.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Precision de validacion | 0,997411 |
| Entropia cruzada de validacion | 0,013676 |
| Precision en test retenido | 0,999260 |
| Entropia cruzada en test retenido | 0,004523 |
| Macro-F1 en test retenido | 0,999260 |
| MCC en test retenido | 0,999014 |

Estos resultados son exploratorios y de misma fuente; el dataset es aproximadamente un 99,6 % sintetico y las cifras no han sido verificadas de forma independiente en entornos reales. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (pesos de 44,69 MB mas activaciones para secuencias de hasta 256 tokens); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 o RTX 3050 en adelante es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles y despliegue en CPU con ONNX u otras rutas de inferencia ligeras.
- Latencia y throughput: no disponibles de forma publicada; por el tamano del modelo se espera latencia de milisegundos en CPU y throughput alto en GPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkillGuard (este modelo) | 11,2 M | 256 tokens | Clasificacion de intencion de inyeccion de prompts (4 clases, ingles) | Apache 2.0 | Hugging Face |
| BERT-Mini base (Google) | 11,2 M | 512 tokens | Modelo base de lenguaje, sin cabeza de clasificacion especifica | Apache 2.0 | Hugging Face |
| Clasificadores de prompt injection genericos | no disponible | no disponible | Deteccion binaria o multietiqueta de inyeccion | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; no se ha validado en otros idiomas.
- El dataset es aproximadamente un 99,6 % sintetico, por lo que el rendimiento en ataques reales y novedosos puede ser muy inferior al reportado.
- Las metricas son exploratorias y de misma fuente; no hay verificacion independiente.
- La puntuacion no es una probabilidad calibrada de malicia; no debe usarse como unica senal en decisiones criticas.
- Requiere revision humana en decisiones de seguridad criticas.
- Limite estricto de 256 tokens (incluyendo tokens especiales): el autor recomienda rechazar o dividir entradas mas largas en lugar de truncarlas en silencio.
- El agrupamiento aproximado de casi duplicados no garantiza independencia total de plantillas entre splits, lo que puede inflar las metricas.
- No evaluado en documentos largos, ataques novedosos ni habilidades de agente arbitrarias.
- El modelo solo clasifica la intencion aparente; no ejecuta instrucciones ni sustituye a un sistema completo de defensa.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones del dataset original recogidas en `DATA_LICENSE.txt` y `DATA_NOTICE.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chen1236/skillguard-prompt-injection-intent-bert-mini
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Dataset: https://huggingface.co/datasets/blackXmask/RedLockX-Prompt-Injection-109K-DataSet
- Demo SkillGuard: https://isom5160-skillguard-chenchen.streamlit.app/
