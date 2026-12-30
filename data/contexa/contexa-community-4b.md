# contexa/contexa-community-4b

## Resumen

Contexa Community 4B (versión 1.0.0, publicada el 27 de diciembre de 2026) es un adaptador LoRA para el modelo base `Qwen/Qwen3-4B-Instruct-2507` desarrollado por Contexa, que lo diseña específicamente para tomar decisiones de control de acceso dentro de la librería open source de seguridad en tiempo de ejecución para Spring Boot llamada Contexa (versión 0.4.0 o posterior). El adaptador recibe un prompt con la petición del usuario, la sesión acumulada, su comportamiento habitual, los registros de la empresa y decisiones pasadas, y responde con un único objeto JSON que contiene la decisión (`ALLOW`, `CHALLENGE`, `BLOCK` o `ESCALATE`), una puntuación de riesgo, códigos de razón con los hechos citados y una explicación breve.

El modelo está orientado a la detección de amenazas de seguridad en aplicaciones empresariales: ataques de terceros, uso de herramientas o agentes maliciosos, abuso de permisos propios y anomalías de sesión. Su relevancia radica en que ofrece una alternativa local y de código abierto (con licencia PolyForm Internal Use 1.0.0) a los modelos comerciales que Contexa ofrece por defecto en su configuración, lo que permite a las empresas desplegar la decisión de acceso sin enviar datos sensibles a servicios externos.

La versión publicada incluye pesos en safetensors (adaptador LoRA), una versión fusionada cuantizada en 4 bits (`merged-4bit/`) y un archivo GGUF para Ollama. La evaluación publicada por el autor se realizó con la versión `merged-4bit/` sobre un total de 4.408 peticiones de empresas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (tamaño del repo: 5,2 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 10.240 tokens (según configuración recomendada en Ollama y vLLM) |
| Tipos de cuantizacion | 4 bits (`merged-4bit/`), GGUF Q4_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | PolyForm Internal Use License 1.0.0 |
| Formato de pesos | Safetensors (adaptador LoRA), safetensors fusionado 4-bit, GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (según la configuración `--max-lora-rank 16` sugerida para vLLM) montado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`). No se trata de un modelo entrenado desde cero: hereda la arquitectura transformer del Qwen3-4B y añade un ajuste fino específico para la tarea de decisión de acceso en el formato JSON que Contexa espera. El adaptador está ligado a una versión concreta del prompt que genera Contexa; versiones anteriores de la librería generan un prompt distinto y no han sido evaluadas con este adaptador.

El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que el entrenamiento excluyó las industrias de los clientes usados en evaluación (servicios IT, fabricación y sanidad) y que el modelo ha sido evaluado sobre peticiones de empresas no vistas. La edición comunitaria es una versión reducida respecto a la edición para suscriptores, que recibe entrenamiento adicional y mejoras antes. La evaluación publicada se hizo con la versión `merged-4bit/`, no con el adaptador en precisión completa sobre el modelo base.

## Capacidades

- Clasificación de decisiones de acceso en cuatro categorías: `ALLOW`, `CHALLENGE`, `BLOCK` y `ESCALATE`.
- Generación de un objeto JSON con decisión, puntuación de riesgo, códigos de razón con hechos citados y explicación breve.
- Doble revisión interna: el modelo puede reenviar con `ESCALATE` una petición para una segunda evaluación propia, y la segunda respuesta es la que cuenta.
- Detección de ataques de terceros, de herramientas o de agentes, incluidos tipos no vistos durante el entrenamiento (evaluado con 177 casos, 77% detenidos).
- Detección de abuso de permisos por parte de usuarios legítimos (evaluado con 337 casos, 96,1% bloqueados).
- Detección de cambios de dispositivo o de navegador en la misma cuenta (evaluado con 147 casos de dispositivo distinto, 99,3% detenidos).
- Cumplimiento estricto del formato JSON esperado: 2.777 de 2.777 respuestas en la forma requerida.
- Soporte de tool calling: no disponible explícitamente; el modelo está diseñado para devolver un JSON de decisión, no para invocar herramientas.
- Soporte multilingüe: únicamente inglés.
- Capacidad de razonamiento o modo "thinking": no disponible.

## Casos de uso

- Control de acceso en aplicaciones Spring Boot: integración directa con Contexa 0.4.0 o posterior mediante `contexa model install` y `contexa model verify`, sustituyendo al modelo comercial por uno local que decide sobre cada petición con el prompt que la librería construye.
- Despliegue en modo SHADOW para auditoría: el modelo registra decisiones sin bloquear a nadie, lo que permite calibrar el umbral y validar la precisión antes de activar el modo ENFORCE en producción.
- Detección de ataques de agentes o herramientas: el modelo identifica peticiones originadas por agentes o herramientas que intentan acciones no autorizadas, aprovechando su entrenamiento específico en casos de seguridad de aplicaciones.
- Detección de abuso de privilegios internos: bloquea a usuarios que usan sus permisos legítimos para fines distintos de su trabajo (96,1% de bloqueos sobre 337 casos en evaluación).
- Protección frente a robo de sesión: detecta accesos desde dispositivos o navegadores distintos al habitual del usuario, con 99,3% de detención en el conjunto de evaluación con dispositivo distinto.
- Evaluación en entornos sin hardware gráfico: la versión GGUF Q4_K_M puede cargarse en Ollama para inspección o pruebas en Mac, aunque con latencias altas (40 segundos o más por decisión en CPU de escritorio de 2024).
- Filtrado de peticiones con segunda revisión: el modo `ESCALATE` permite que el modelo reenvíe peticiones dudosas a una segunda evaluación propia, útil en flujos con umbral de riesgo configurable.
- Sustitución de modelos comerciales en entornos regulados: al ejecutarse localmente con licencia PolyForm Internal Use, evita enviar datos de usuarios, sesiones y registros de la empresa a servicios externos.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 2.777 peticiones de empresas no vistas durante el entrenamiento (1 de servicios IT, 2 de fabricación, 2 de sanidad; esta última industria no estaba en los datos de entrenamiento). Las respuestas corresponden a la versión `merged-4bit/` en una tarjeta gráfica de 8 GB.

| Métrica | Este modelo | Edición anterior |
|---|---|---|
| Ataques de terceros, herramientas o agentes de tipos vistos: detenidos | 467/504 (92,7%; IC 95%: 90,0%-94,6%) | 423/504 (84%; 80%-87%) |
| Usuarios que abusan de su propio permiso: bloqueados | 324/337 (96,1%; 93,5%-97,7%) | 318/337 (94,4%; 91,4%-96,4%) |
| Ataques de tipos nunca vistos: detenidos | 136/177 (77%; 70%-82%) | 133/177 (75%; 68%-81%) |
| Peticiones legítimas que piden segundo factor | 7/1.725 (0,4%; 0,2%-0,8%) | 14/1.725 (0,8%; 0,5%-1,4%) |
| Peticiones legítimas bloqueadas | 7/1.725 (0,4%; 0,2%-0,8%) | 7/1.725 (0,4%; 0,2%-0,8%) |
| Respuestas en la forma requerida (JSON) | 2.777/2.777 | 2.777/2.777 |
| Peticiones con segunda revisión (`ESCALATE`) | 409/2.777 | 403/2.777 |

Evaluación adicional con 1.631 peticiones nuevas, sobre días no usados anteriormente, de tres hospitales, dos fabricantes y una empresa de servicios IT (también `merged-4bit/`):

| Métrica | Este modelo |
|---|---|
| Ataques: detenidos | 448/516 (87%; 84%-89%) |
| Tercero en la cuenta con otro dispositivo: detenido | 146/147 (99,3%; 96,2%-99,9%) |

El autor también menciona 34 peticiones adicionales de personas haciendo su trabajo sin respaldo en los registros de la empresa ni excepción en sus reglas; el modelo bloqueó las 34, pero no se contabilizan en la tabla principal.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador. Las cifras anteriores son específicas de la tarea de decisión de acceso de Contexa.

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA sobre el modelo base en precisión completa: 16 GB o más (según las instrucciones del autor para vLLM).
- VRAM estimada para la versión `merged-4bit/`: 8 GB de VRAM (configuración recomendada con `--kv-cache-dtype fp8`, `--max-model-len 10240`, `--max-num-seqs 4`, `--gpu-memory-utilization 0.8` y `--enforce-eager`).
- GPU recomendadas: cualquier GPU con 16 GB o más para el adaptador sobre el modelo base; GPU de 8 GB para la versión `merged-4bit/`. No se indican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, siempre que tenga 8 GB o más para la versión `merged-4bit/`; para el adaptador sobre el modelo base en precisión completa se recomiendan 16 GB o más.
- Opciones de despliegue: vLLM (con `--enable-lora` y `--max-lora-rank 16` para el adaptador; o directamente con `merged-4bit/`), Ollama (con el archivo GGUF Q4_K_M y un `Modelfile` que fija `num_ctx 10240`), y el propio CLI de Contexa (`contexa model install`, `contexa model verify`).
- Latencia y throughput: no se han publicado mediciones de throughput para GPU. En CPU de escritorio de 2024 con Ollama, una decisión tarda 40 segundos o más; en Mac no se ha medido la velocidad. Las respuestas del archivo GGUF no han sido evaluadas.
- Advertencia del autor: el modelo no está pensado para equipos sin hardware gráfico; en ese escenario Contexa ofrece un modelo comercial en su configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contexa Community 4B v1.0.0 | Adaptador LoRA sobre Qwen3-4B (4B) | 10.240 tokens | Decisión de acceso (JSON) para Contexa | PolyForm Internal Use 1.0.0 | Hugging Face (adaptador, GGUF, merged-4bit) |
| Contexa (edición para suscriptores) | No disponible | No disponible | Decisión de acceso (JSON) para Contexa | Comercial (suscripción) | Requiere acuerdo con support@ctxa.ai |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base, sin adaptador) | 4B | No especificado en la información disponible | Asistente general | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos competidores en la misma tarea de decisión de acceso con formato JSON restringido. El modelo base Qwen3-4B-Instruct-2507 queda fuera de la comparativa directa porque no ha sido entrenado para esta tarea y no produciría el JSON esperado por Contexa.

## Limitaciones y advertencias

- El adaptador está ligado a una versión concreta del prompt que genera Contexa 0.4.0 o posterior; versiones anteriores de la librería generan otro prompt y no han sido evaluadas con este adaptador.
- El modelo no ha sido evaluado como asistente general ni como filtro de textos; su uso fuera de Contexa no está validado.
- La evaluación publicada se hizo exclusivamente con la versión `merged-4bit/`; el adaptador sobre el modelo base en precisión completa no ha sido medido en las mismas peticiones.
- El archivo GGUF para Ollama no ha sido evaluado; las métricas publicadas no le aplican.
- La licencia PolyForm Internal Use 1.0.0 permite uso gratuito para operaciones internas del negocio (incluidos cambios), pero no permite redistribuir el modelo a terceros, ofrecerlo como servicio ni incluirlo en un producto sin acuerdo previo con el autor (support@ctxa.ai).
- El modelo solo soporta inglés (`en`).
- Riesgo de alucinación: el modelo devuelve códigos de razón con hechos citados del prompt, pero la información no indica validación de veracidad de esas citas más allá del formato JSON.
- En ataques de tipos nunca vistos, la tasa de detección baja al 77% (136/177 en la primera evaluación), lo que deja un margen significativo de amenazas no detectadas.
- En la segunda evaluación con días nuevos, la detección global de ataques se reduce al 87% (448/516) frente al 92,7% de la primera.
- Los falsos positivos sobre peticiones legítimas son bajos pero no nulos: 7/1.725 bloqueos y 7/1.725 peticiones de segundo factor en la primera evaluación.
- El autor recomienda desplegar primero en modo SHADOW (registrar decisiones sin bloquear) y solo pasar a modo ENFORCE tras validar el comportamiento en la aplicación propia.
- 34 peticiones de personas legítimas sin respaldo documental en los registros de la empresa fueron bloqueadas por el modelo; el autor indica que por las reglas de la empresa esas peticiones requieren registro previo, pero no se contabilizan en las métricas principales.
- El modelo no está pensado para ejecutarse en CPU: 40 segundos o más por decisión en escritorio de 2024.

## Enlaces

- Hugging Face: https://huggingface.co/contexa/contexa-community-4b
- Repositorio de Contexa: https://github.com/contexa-security/contexa
- Ollama: https://ollama.com
- Contacto para licencias y acuerdos: support@ctxa.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia PolyForm Internal Use 1.0.0: https://polyformproject.org/licenses/internal-use/1.0.0/
- Licencia Apache 2.0 (motor Contexa y modelo base): https://www.apache.org/licenses/LICENSE-2.0
