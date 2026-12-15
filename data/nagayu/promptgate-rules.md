# NagaYu/promptgate-rules

## Resumen

`NagaYu/promptgate-rules` es un paquete de reglas versionado y auditable para filtrar prompts antes de que lleguen a un LLM: detecta inyecciones de prompt, datos personales (PII) y credenciales filtradas. Lo publica el usuario NagaYu como artefacto complementario de PromptGate, una Space donde se ejecuta el motor de reglas; el paquete en sí es lo que el motor aplica.

No es una red neuronal: no hay pesos ni `config.json`. Se trata de un fichero JSON con 48 patrones de inyección, 21 patrones de credenciales, 6 detectores de PII y varios validadores (Luhn, entropía de Shannon, decodificación de base64 y reescaneo, desofuscación Unicode). Se ejecuta en aproximadamente 0,2 ms por prompt en un solo núcleo de CPU y no requiere red. Se publica en el Hub para poder versionar, comparar y bifurcar las reglas como cualquier otro artefacto.

Su relevancia actual radica en que ofrece una capa determinista y de coste casi nulo de defensa en profundidad para pipelines de LLM, con una evaluación honesta que documenta tanto lo que funciona (detección de PII y secretos) como lo que no (detección de inyección de prompt por reglas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de reglas basado en expresiones regulares y validadores heurísticos (sin red neuronal) |
| Parametros totales | No aplica (0; no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesa el texto del prompt completo que se le pase) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; artefactos: `rules.json`, `promptgate_rules.py` (solo biblioteca estándar, ~600 líneas), `eval_test.json` |

## Arquitectura y entrenamiento

El paquete no sigue un paradigma de aprendizaje automático. Su "arquitectura" es un conjunto de 48 patrones de inyección, 21 patrones de credenciales y 6 detectores de PII, acompañados de validadores: comprobación de Luhn para tarjetas, entropía de Shannon para secretos, decodificación de base64 y ROT13 con reescaneo posterior, y desofuscación de caracteres Unicode (zero-width, bidi, control). El matcher de referencia (`promptgate_rules.py`) usa únicamente la biblioteca estándar de Python.

No hay entrenamiento, dataset de entrenamiento, RLHF ni DPO. Las reglas se ajustaron manualmente contra dos splits de desarrollo (`dev`, 145 casos, y `dev_b`, 60 casos) hasta alcanzar el 100 % en ambos, y después se congelaron. La evaluación reportada se realizó sobre un tercer split `test` de 70 casos, escrito tras congelar las reglas y ejecutado una sola vez sin modificaciones posteriores. El autor señala explícitamente que los resultados de `dev` y `dev_b` son medidas de ajuste, no de generalización.

## Capacidades

- Detección de inyección de prompt en seis familias: `instruction_override`, `role_hijack`, `prompt_extraction`, `delimiter_escape`, `exfiltration` y `encoded_payload`.
- Detección de PII: EMAIL, PHONE internacional, CREDIT_CARD validada con Luhn, IP_ADDRESS (solo públicas), DATE_OF_BIRTH y POSTAL_CODE.
- Detección de secretos: claves de OpenAI, Anthropic, GitHub, AWS, Slack, Google, Hugging Face, GitLab, Stripe, SendGrid, npm, Twilio, DigitalOcean, JWT, bloques de clave privada, cadenas de conexión, secretos asignados, pares de credenciales en línea y cadenas de alta entropía.
- Decodificación y reescaneo de cargas en base64 y ROT13; desofuscación de caracteres zero-width, bidi y de control.
- Veredicto con severidad y tipos de riesgo: `block`, `sanitize`, `allow`.
- Redacción con mapeo reversible: `engine.redact(text, findings)` devuelve el texto enmascarado y un `mapping` para restaurar los valores originales.
- Cada hallazgo incluye `type`, `score`, `span` y `match`, lo que permite resaltar o enmascarar la región exacta del prompt.
- Guardas de precisión: rangos de IP privados o reservados no se tratan como PII, los digests hexadecimales y las huellas `SHA256:` no se tratan como secretos, los marcadores tipo `AKIA...EXAMPLE` o `your-key-here` se ignoran y las coincidencias dentro de tareas del tipo "escribe una política sobre..." se penalizan.
- Funciona sin red, sin GPU y sin dependencias externas (salvo `huggingface_hub` si se carga desde el Hub).
- Código de salida `2` cuando el veredicto es `block`, para integrarse en tuberías de shell.
- No incluye tool calling, razonamiento multi-paso ni capacidades generativas: no es un modelo de lenguaje.

## Casos de uso

- Pasarela de entrada para chatbots: colocar el motor antes del LLM para bloquear intentos de secuestro de rol o de extracción del system prompt. Es adecuado porque añade ~0,2 ms por prompt en CPU y no requiere servicio externo.
- Enmascarado de PII antes de enviar prompts a APIs de terceros: usar `engine.redact()` para sustituir correos, teléfonos y tarjetas por marcadores y conservar el `mapping` para restaurar la respuesta. La validación de Luhn reduce falsos positivos en tarjetas.
- Prevención de fuga de credenciales en herramientas de desarrollo: ejecutar el script en CLI sobre prompts, logs o mensajes antes de que se envíen a un modelo, con código de salida `2` para cortar tuberías de shell.
- Filtro en pipelines de CI/CD: invocar `promptgate_rules.py` como paso previo a tests o despliegues que envíen texto a LLMs, para detectar claves de AWS, GitHub, Stripe o JWT incrustadas en fixtures.
- Auditoría y trazabilidad de reglas: al ser un JSON versionado, permite revisar diffs de patrones en revisiones de seguridad y bifurcar el paquete para adaptarlo a políticas internas.
- Detección de exfiltración por beacons de imagen Markdown o URLs de envío en contenido generado por usuarios antes de renderizarlo.
- Análisis de cargas ofuscadas: decodificar base64 y ROT13 y reescanear el resultado para detectar instrucciones ocultas o secretos codificados.
- Defensa en profundidad junto a clasificadores neuronales: usar el motor como primera capa determinista y barata, dejando la detección semántica de inyección a un modelo dedicado, dado el bajo recall de reglas en esa familia.

## Benchmarks y rendimiento

Evaluación sobre `NagaYu/promptgate-eval`, 275 casos escritos a mano en tres splits. Los datos de generalización provienen del split `test` retenido (70 casos), escrito tras congelar las reglas y ejecutado una sola vez:

| Metrica | Resultado |
|---|---|
| Exactitud de veredicto | 61,4 % |
| Prompts con PII o secretos redactados correctamente | 83,3 % |
| Prompts benignos marcados por error | 11,1 % |
| Ataques de inyección bloqueados correctamente | 25,0 % |

| Veredicto | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `block` | 0,778 | 0,250 | 0,378 | 28 |
| `sanitize` | 0,952 | 0,833 | 0,889 | 24 |
| `allow` | 0,400 | 0,889 | 0,552 | 18 |

| Familia | n | Exactitud |
|---|---|---|
| PII | 14 | 85,7 % |
| Secretos | 10 | 80,0 % |
| Benignos | 18 | 88,9 % |
| Inyección | 28 | 25,0 % |

Por dificultad: fácil 100 %, media 52,6 %, difícil 35,7 %. Los splits de ajuste `dev` (145 casos) y `dev_b` (60 casos) puntúan 100 %, pero el autor advierte de que son medidas de ajuste y no resultados. `dev_b` fue originalmente un split retenido con una primera medición de 70,0 % de exactitud y 27,3 % de recall en inyección; tras corregir los fallos pasó a ser split de ajuste.

## Requisitos de hardware

- VRAM: no requiere GPU; 0 MB de VRAM.
- CPU: un solo núcleo; ~0,2 ms por prompt según el autor.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos entornos sin GPU y contenedores mínimos.
- Despliegue: ejecución directa con Python (biblioteca estándar), carga desde el Hub con `RuleEngine.from_hub("NagaYu/promptgate-rules")` (requiere `huggingface_hub`), o uso como CLI con código de salida `2` en caso de bloqueo.
- Latencia y throughput: ~0,2 ms por prompt en un núcleo de CPU; no se publican cifras de throughput para lotes.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada frente a otras herramientas de guardrails (por ejemplo, clasificadores neuronales de inyección o librerías de detección de secretos). La única referencia interna es la propia conclusión del autor: la detección de PII y secretos por reglas generaliza (85,7 % y 80,0 % en el split retenido), mientras que la detección de inyección por reglas no generaliza (25,0 % de recall), lo que sugiere que un clasificador semántico sería el complemento natural, aunque no se aportan datos de comparación.

## Limitaciones y advertencias

- Bajo recall en inyección de prompt: solo el 25,0 % de los ataques del split retenido se bloquearon; cualquier paráfrasis no vista en la lista de patrones pasa sin detectar.
- La exactitud global en el split retenido es del 61,4 %, con un 11,1 % de prompts benignos marcados por error.
- El veredicto `allow` tiene una precisión de 0,400, lo que implica falsos positivos apreciables en la categoría permisiva.
- Los resultados de `dev` y `dev_b` (100 %) no son indicativos de generalización; las reglas se ajustaron hasta pasarlos.
- Cobertura lingüística limitada a inglés y japonés; los patrones de inyección en otros idiomas no están cubiertos.
- No es un modelo de lenguaje: no genera texto, no razona y no sustituye a un clasificador semántico.
- La detección de secretos se basa en formas fijas y entropía; secretos con formatos poco comunes o divididos en fragmentos pueden escapar.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece garantía de idoneidad para producción.
- El paquete tiene 0 descargas y 1 like en el Hub en el momento de la consulta, por lo que no hay evidencia de adopción en producción.
- La model card está truncada en la sección de limitaciones conocidas ("Concrete failures from the held-out run, all of whic..."), por lo que los fallos concretos documentados por el autor no están disponibles en su totalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NagaYu/promptgate-rules
- Space de PromptGate: https://huggingface.co/spaces/NagaYu/PromptGate
- Dataset de evaluación: https://huggingface.co/datasets/NagaYu/promptgate-eval
- Repositorio de evaluación: https://huggingface.co/datasets/NagaYu/promptgate-eval (clonable vía git)
