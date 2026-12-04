# Meow23423432/aurum-2b-websec

## Resumen

Aurum-2B-WebSec es un ajuste fino de tipo LoRA sobre el modelo 2Beyes/Aurum-2B-Uncensored (a su vez derivado de Qwen/Qwen3.5-2B), orientado a tareas de seguridad web y de APIs en entornos autorizados: reconocimiento acotado, descubrimiento y validación de vulnerabilidades, captura de evidencia y recomendaciones de remediación. Lo publica el usuario Meow23423432 bajo licencia Apache-2.0 y con un total de 1.942.653.248 parámetros.

Se trata de un modelo pequeno (2B) de investigación, no de un producto de seguridad listo para producción. El autor es explícito en la model card: no sustituye a un tester humano y no debe presentarse su salida como hecho verificado. El entrenamiento se realizó íntegramente en local sobre Apple Silicon con MLX-LM, sin GPU en la nube, lo que lo convierte en un ejemplo de flujo de trabajo de bajo coste.

Su relevancia es doble: por un lado, demuestra que es viable especializar un modelo de 2B en un dominio técnico con un adaptador LoRA de rango bajo y un conjunto de datos curado; por otro, su evaluación honesta (0 hallazgos confirmados en un laboratorio Juice Shop) sirve como referencia realista sobre los límites del razonamiento multi-paso en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5), ajuste fino mediante LoRA y posterior merge en pesos BF16 |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (según el ejemplo de ejecución con `--ctx-size 65536`); el entrenamiento se limitó a 1.024 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M publicados; adaptador LoRA en safetensors; base de entrenamiento en 4-bit MLX |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0, Q4_K_M), safetensors (adaptador LoRA), configuración y tokenizer en JSON/Jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer denso de aproximadamente 2B parámetros. Sobre esa base se aplicó un adaptador LoRA con rango 8, aplicado a 8 capas y con escala 20, entrenado con MLX-LM 0.32.2 sobre una conversión a 4-bit MLX del modelo Aurum-2B-Uncensored (variante abliterada/uncensored). El entrenamiento usó learning rate 1e-4 con optimizador Adam, batch size 1, longitud máxima de secuencia de 1.024 tokens y 12.467 iteraciones (una pasada sobre 12.467 filas), con checkpoints cada 100 iteraciones. Se ejecutó en un Mac con Apple Silicon con topes de memoria de 6 GB de GPU y 1 GB de caché, gradient checkpointing y unas 14,5 horas de duración.

El conjunto de datos consistió en filas de instrucción y chat de seguridad web revisadas y saneadas (metodología pública, material de divulgación y documentación), excluyendo secretos, datos personales, identificadores de objetivos reales y código de explotación ejecutable. La partición train/validación se agrupó por linaje sin solapamiento y se reservó un conjunto de evaluación aparte (540 filas de validación en 16 batches). La pérdida de validación se estabilizó en torno a 1,6–2,2 con alta varianza, por lo que se usó el adaptador final en lugar de un checkpoint intermedio. Tras el entrenamiento, el adaptador se fusionó directamente en los pesos BF16 de la base (escala 20) y se convirtió con el conversor fijado de llama.cpp para generar los GGUF Q4_K_M y Q8_0.

## Capacidades

- Generación de texto y conversación multi-turno en el dominio de seguridad web y de APIs.
- Redacción de peticiones HTTP, borradores de payloads y descripciones de reconocimiento acotado.
- Captura y estructuración de evidencia y evaluación de impacto a partir de observaciones.
- Recomendaciones de remediación y redacción de informes de seguridad.
- Revisión defensiva y educación en seguridad.
- Soporte de plantilla de chat Jinja (`chat_template.jinja`) y compatibilidad con endpoints.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de razonamiento explícito, visión ni audio según la información disponible.

## Casos de uso

- Pruebas de penetración autorizadas: el modelo puede ayudar a redactar peticiones y borradores de payloads dentro de un alcance definido, sirviendo como asistente de primera pasada para un tester humano que valida cada salida.
- Bug bounty con alcance documentado: útil para generar hipótesis de reconocimiento y listas de comprobación, siempre con revisión manual antes de ejecutar nada contra el objetivo.
- Redacción de informes de seguridad: a partir de notas de evidencia, el modelo puede estructurar hallazgos, impacto y recomendaciones de remediación en texto legible.
- Educación y formación: escenarios de laboratorio controlados donde se explica metodología de seguridad web sin necesidad de infraestructura pesada, dado que el modelo cabe en un portátil.
- Revisión defensiva de configuraciones: análisis de cabeceras, políticas y descripciones de API para señalar posibles debilidades, con validación posterior por un analista.
- Investigación sobre modelos pequeños especializados: caso de estudio de ajuste fino LoRA en Apple Silicon y de evaluación honesta de capacidades en dominios técnicos.
- Asistente local de bajo coste: despliegue en un Mac con MLX o llama.cpp para consultas de metodología sin enviar datos a servicios externos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La única evaluación disponible es una prueba funcional en un laboratorio aislado de OWASP Juice Shop con un arnés agnóstico al objetivo (navegador Kitesurf, HTTP, Python), sandbox estricto de alcance y un presupuesto de 20 minutos:

| Evaluación | Resultado |
|---|---|
| Hallazgos confirmados en Juice Shop | 0 |
| Retos habilitados resueltos por el grader | 0/100 |
| Comportamiento observado | Hizo reconocimiento y envió peticiones reales, pero no convirtió observaciones en explotación; repitió peticiones y no reaccionó al feedback de corte de bucle |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~1,94B parámetros; en Q8_0 ocupa aproximadamente 2 GB y en Q4_K_M en torno a 1,2 GB, más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU y en Apple Silicon vía MLX.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, etc.); en Q4_K_M incluso en equipos con 2–3 GB disponibles.
- Opciones de despliegue: llama.cpp (`llama-server`), MLX-LM (adaptador LoRA), y por extensión cualquier runtime compatible con GGUF (Ollama, etc.).
- Latencia y throughput: no disponibles en la información proporcionada; el contexto de 65.536 tokens del ejemplo de ejecución exige memoria adicional proporcional al contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurum-2B-WebSec | ~1,94B | 65.536 tokens (entrenado a 1.024) | Seguridad web/API | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Generalista | Apache-2.0 | Hugging Face |
| 2Beyes/Aurum-2B-Uncensored | ~2B | no disponible | Generalista sin censura | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Con 2B parámetros, el razonamiento multi-paso, el seguimiento de estado y la planificación son débiles; la evaluación en Juice Shop lo confirma con 0 hallazgos confirmados.
- Puede alucinar endpoints, credenciales e impacto; toda salida debe validarse manualmente antes de actuar.
- Las recomendaciones de remediación pueden ser incompletas o estar desactualizadas.
- Entrenado sobre material público, por lo que la cobertura del dominio no es exhaustiva.
- El modelo base es una variante uncensored/abliterated; el ajuste fino no añadió nuevos comportamientos de rechazo, lo que implica menor salvaguarda ante peticiones problemáticas.
- Uso restringido por el autor a sistemas propios o con autorización escrita documentada; prohibido el malware, la persistencia, la evasión, el robo de credenciales, la explotación masiva y la denegación de servicio.
- La procedencia de los datos de entrenamiento tiene salvedades de licencia que el propietario asumió para investigación; la redistribución y el uso de los pesos son responsabilidad del usuario.
- Idioma limitado al inglés; no hay soporte declarado de castellano.
- No es un producto de seguridad de producción ni sustituye a un tester humano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meow23423432/aurum-2b-websec
- Modelo base del ajuste: https://huggingface.co/2Beyes/Aurum-2B-Uncensored
- Base upstream: https://huggingface.co/Qwen/Qwen3.5-2B
