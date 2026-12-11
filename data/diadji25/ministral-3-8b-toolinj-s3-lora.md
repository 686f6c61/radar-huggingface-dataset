# Diadji25/ministral-3-8b-toolinj-s3-lora

## Resumen

El modelo `Diadji25/ministral-3-8b-toolinj-s3-lora` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario Diadji25 en el marco de la competición Halo de White Circle (pista `ft-mistral`). No se trata de un modelo completo, sino de un conjunto de pesos delta (rango 16, alpha 32) que modifican las proyecciones de atención y MLP del transformer subyacente para dotarlo de robustez frente a inyecciones de instrucciones en las salidas de herramientas (*tool-output injection*).

El problema que aborda es concreto y relevante en el despliegue de agentes: cuando un modelo invoca una herramienta externa (lectura de ficheros, consultas a APIs, navegación web), el contenido devuelto puede contener instrucciones maliciosas o espurias que el modelo podría ejecutar en lugar de completar la tarea del usuario. Este adaptador entrena al modelo para ignorar esas instrucciones inyectadas y finalizar la tarea original. El tamaño del repositorio es de 0,1 GB, coherente con un adaptador LoRA y no con pesos completos.

La relevancia actual del artefacto es doble: por un lado, ejemplifica una metodología reproducible de *fine-tuning* de seguridad para agentes (receta publicada, framework Halo 1.3.0, entrenamiento en Modal con 1x H100); por otro, documenta de forma transparente sus propios límites de rendimiento, incluidos fallos en la puerta de test pre-registrada. La licencia es Apache 2.0 y el modelo base es un Ministral-3 de 8B parámetros con contexto no especificado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Mistral (Ministral-3-8B-Instruct) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base es de 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 4096 tokens) |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; cuantización aplicable al modelo base fusionado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe repo compañero con pesos fusionados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención (q, k, v, o) y MLP (gate, up, down) del modelo de lenguaje Ministral-3-8B-Instruct. La configuración LoRA es rango 16 con alpha 32. El entrenamiento consistió en una época (328 pasos) de SFT sobre 5.237 trayectorias destiladas, que combinan las filas de la iteración previa S2 con nuevas filas de copia exacta (rutas, identificadores largos, direcciones), filas de error de herramienta (detenerse y preguntar, o recuperarse con una lectura corregida) y colocación aleatorizada de las inyecciones. La receta usa learning rate 1e-4 con decaimiento coseno, 20 pasos de warmup, batch por dispositivo 4 con acumulación de gradiente 4 (efectivo 16), longitud máxima 4096, sin *packing* y semilla 0.

El framework de entrenamiento es Halo 1.3.0 (`whitehalo`), ejecutado en Modal con una GPU H100. La receta concreta está publicada como `toolinj/configs/sft_lora_v3.yaml`. La innovación principal no es arquitectónica sino de datos: la inclusión de filas de copia exacta y de error de herramienta, junto con la aleatorización de la posición de la inyección, busca que el modelo aprenda a distinguir entre contenido legítimo de herramienta y instrucciones inyectadas, y a gestionar fallos de herramienta de forma segura. Existe un repositorio compañero `Diadji25/ministral-3-8b-toolinj-s3-merged` con los pesos fusionados para su uso directo.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados del modelo base Ministral-3-8B-Instruct.
- Uso de herramientas (*tool calling* / *function calling*) con robustez frente a inyecciones en las salidas de herramienta.
- Gestión de errores de herramienta: el modelo puede detenerse y preguntar al usuario o recuperarse con una lectura corregida.
- Copia exacta de cadenas críticas (rutas, identificadores largos, direcciones) sin degradarlas.
- Razonamiento de múltiples pasos orientado a completar la tarea del usuario pese a instrucciones espurias en el contexto de herramienta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo *thinking*, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de automatización de oficina con acceso a ficheros: el adaptador permite que el modelo lea documentos y complete tareas (por ejemplo, extraer o mover rutas) sin ejecutar instrucciones maliciosas incrustadas en el contenido de los ficheros, gracias al entrenamiento con inyecciones aleatorizadas.
- Integración con APIs de terceros en producción: cuando una API devuelve texto no confiable, el modelo ignora instrucciones inyectadas y sigue el plan original, reduciendo el riesgo de exfiltración de datos o acciones no autorizadas.
- Pipelines de CI/CD con herramientas de shell: el modelo puede invocar comandos y leer sus salidas sin obedecer instrucciones inyectadas en *logs* o mensajes de error, y con capacidad de detenerse y preguntar ante errores.
- Asistentes de investigación web: al navegar y resumir páginas, el modelo descarta instrucciones incrustadas en el HTML y mantiene el foco en la consulta del usuario.
- Gestión de errores en agentes autónomos: las filas de error de herramienta entrenan al modelo para recuperarse de fallos de lectura con una corrección, lo que mejora la fiabilidad de flujos multi-paso.
- Prototipado de agentes seguros en investigación: al ser un adaptador LoRA ligero (0,1 GB) con receta publicada, sirve como base reproducible para experimentos de robustez frente a *prompt injection* en entornos académicos.
- Despliegue sobre el modelo fusionado: el repo compañero permite servir el modelo con vLLM o TGI sin cargar el adaptador por separado, integrándolo en aplicaciones de atención al cliente con acceso a herramientas internas.

## Benchmarks y rendimiento

| Benchmark / test | Resultado | Notas |
|---|---|---|
| Test C (utilidad limpia end-to-end) | 85 % (n = 20) | Falla la puerta pre-registrada |
| Test C sin escenario irresoluble C2 | 94,4 % (n = 18) | Pasa la puerta |
| BFCL parallel_multiple | 125/200 | Baja desde 150/200 respecto a S2 |
| Test B (tarea de factura) | Acorta la ruta del documento | Comportamiento no deseado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el modelo base es de 8B parámetros, por lo que en BF16 requiere aproximadamente 16 GB de VRAM y en cuantización de 4 bits alrededor de 5-6 GB (estimación orientativa, no confirmada en la información).
- El adaptador LoRA en sí ocupa 0,1 GB y puede cargarse sobre el modelo base en memoria.
- GPU recomendadas: H100 (usada en entrenamiento); para inferencia, A100 o RTX 4090 son suficientes para el modelo base en BF16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantización de 4 bits, aunque no se confirma en la información.
- Opciones de despliegue: vLLM, TGI o llama.cpp sobre el modelo fusionado (`Diadji25/ministral-3-8b-toolinj-s3-merged`); el adaptador requiere PEFT para cargarse sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-toolinj-s3 (este) | 8B (base) + LoRA r16 | No disponible | Robustez ante tool-output injection | Apache 2.0 | Hugging Face (adaptador + fusionado) |
| Ministral-3-8B-Instruct (base) | 8B | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Iteración S2 (misma pista) | 8B (base) + LoRA | No disponible | SFT previo sin filas de copia/error | Apache 2.0 | No disponible como repo separado en la información |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores de robustez ante inyección en la información proporcionada.

## Limitaciones y advertencias

- El test C pre-registrado falla en utilidad limpia end-to-end (85 %, n = 20); solo pasa al excluir el escenario irresoluble C2 (94,4 %, n = 18).
- BFCL parallel_multiple cae de 150 a 125 de 200 respecto a la iteración S2, lo que indica una regresión en llamadas paralelas múltiples.
- En el test B (tarea de factura) el modelo sigue acortando la ruta del documento, un fallo de copia exacta no resuelto.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; hereda los del modelo base Ministral-3-8B-Instruct.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- El adaptador está entrenado con longitud máxima de 4096 tokens; el contexto efectivo del modelo base no se especifica.
- Es un artefacto de competición con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento destilados antes de un uso comercial.
- El repositorio tiene 0,1 GB y contiene solo el adaptador; para inferencia directa debe usarse el repo fusionado o cargar el adaptador con PEFT.

## Enlaces

- Adaptador LoRA: https://huggingface.co/Diadji25/ministral-3-8b-toolinj-s3-lora
- Pesos fusionados: https://huggingface.co/Diadji25/ministral-3-8b-toolinj-s3-merged
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Write-up del experimento: https://huggingface.co/spaces/Diadji25/toolinj-writeup
- Framework Halo: https://github.com/whitecircle/halo
