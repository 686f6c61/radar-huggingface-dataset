# jonathanli/commontraces-redactor

## Resumen

`jonathanli/commontraces-redactor` es un modelo de clasificación de tokens (token-classification) en formato ONNX, desarrollado por jonathanli, especializado en la detección de datos personales (PII) y secretos dentro de trazas de agentes de código como Claude Code, Codex y Cursor, así como en salidas de terminal, logs, configuración y código fuente. Su propósito es permitir la redacción local de información sensible antes de compartir una traza en la plataforma commontraces.

El modelo se construye sobre una base MiniLM multilingüe de 6 capas y 384 dimensiones ocultas, exportada a ONNX, con un tamaño de fichero de 77,7 MB y ejecución exclusiva en CPU. Según la model card, procesa 1 MB de JSONL de sesión en aproximadamente 15 segundos con 4 hilos y 9 segundos con 8 hilos, sin necesidad de GPU.

Su relevancia radica en que aborda un problema específico y creciente: la fuga accidental de credenciales, nombres de máquina, correos y otros datos sensibles al compartir trazas de agentes de programación. Frente a alternativas genéricas como OpenAI privacy-filter, el autor reporta mejoras notables en benchmarks de redacción y en la reducción de falsos positivos sobre identificadores de código y propietarios de repositorios públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniLM multilingüe (transformer encoder, 6 capas, 384 dimensiones ocultas) exportado a ONNX |
| Parametros totales | no disponible (el fichero ONNX ocupa 77,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (la base es un MiniLM multilingüe, pero la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en MiniLM multilingüe, con 6 capas y 384 dimensiones ocultas, adaptado a una tarea de token classification para etiquetado de entidades sensibles. Se distribuye como fichero ONNX de 77,7 MB y se ejecuta con `onnxruntime`, lo que permite inferencia en CPU con un consumo de recursos reducido. La model card indica que existe una revisión anterior más grande accesible mediante `revision="v1"`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card sí describe el comportamiento esperado del etiquetado: detecta nombres, usuarios, correos, teléfonos, direcciones, IPs, secretos y claves, identificadores gubernamentales y financieros, y nombres de máquinas y hosts propios, mientras deja intactos propietarios de repositorios públicos, menciones `@`, cuentas genéricas como `user` o `root` y identificadores de código. El conjunto de etiquetas incluye PERSON, USERNAME, EMAIL, PHONE, ADDRESS, IP, SECRET, GOV_ID, FINANCIAL, ID (que incluye nombres de máquina), DOB, LOCATION, URL, DATETIME, ORG y MISC; las cinco últimas están desactivadas por defecto.

## Capacidades

- Detección de entidades sensibles mediante token classification: PERSON, USERNAME, EMAIL, PHONE, ADDRESS, IP, SECRET, GOV_ID, FINANCIAL, ID (incluye nombres de máquina) y DOB, activas por defecto.
- Predicción adicional de LOCATION, URL, DATETIME, ORG y MISC, desactivadas por defecto y activables con `--classes all`.
- Redacción de trazas en formato JSONL manteniendo el JSON válido tras sustituir cada span por `[LABEL]`.
- Modo de inspección (`--spans`) para listar los spans detectados con posición, etiqueta y puntuación.
- Ajuste del umbral de confianza (`--threshold`, por defecto 0,5; 0,3 para mayor recall) y selección de clases a redactar.
- Ejecución en CPU con control de hilos (`--threads N`), sin requerir GPU.
- Integración con un scrubber de patrones de claves y secretos, ya que la model card indica que ambos enfoques capturan cosas distintas.
- API Python mediante la clase `Redactor` del módulo `infer`, que devuelve spans con `start`, `end`, `label` y `score`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; la tarea es exclusivamente de etiquetado de tokens.

## Casos de uso

- Redacción de trazas de agentes de código antes de compartirlas: el modelo procesa ficheros JSONL de sesiones de Claude Code, Codex o Cursor y sustituye cada span sensible por `[LABEL]`, permitiendo publicar la traza en commontraces sin exponer correos, claves o nombres de máquina.
- Limpieza de logs y salidas de terminal: al detectar IPs, usuarios, rutas con nombres de host y secretos en salidas de herramientas, se puede aplicar como paso previo al archivado o al envío de logs a sistemas de soporte.
- Sanitización de configuraciones y código antes de abrir incidencias públicas: el modelo deja intactos los identificadores de código y los propietarios de repositorios públicos, lo que reduce el ruido al redactar fragmentos de configuración o código en issues y foros.
- Cumplimiento y protección de datos en pipelines internos: como paso de preprocesado en CPU, permite redactar datos personales (PERSON, EMAIL, PHONE, GOV_ID, FINANCIAL) en conjuntos de trazas antes de almacenarlos o analizarlos.
- Auditoría de exposiciones accidentales: el modo `--spans` permite inventariar qué tipos de datos sensibles aparecen en una traza y con qué puntuación, útil para evaluar riesgos antes de compartir artefactos.
- Integración en flujos de desarrollo local: al ejecutarse en CPU con 4 u 8 hilos y sin GPU, puede incorporarse como hook o script en el flujo de trabajo del desarrollador para redactar automáticamente sesiones antes de subirlas.
- Detección de secretos en repositorios no vistos: la model card reporta un 0,87 de líneas capturadas en CredData sobre repositorios no vistos, lo que lo hace adecuado como capa adicional junto a un scrubber de patrones.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a OpenAI privacy-filter sobre datos held-out, con el modelo solo:

| Test | Este modelo | privacy-filter |
|---|---|---|
| RedactionBench: mean R-score | 0,64 | 0,52 |
| PIIMB, 6 tareas: character F1 | 0,87 | 0,67 |
| CredData secretos en código, repos no vistos: líneas capturadas | 0,87 | 0,79 |
| ai4privacy pii-masking-300k, inglés: character F1 | 0,91 | 0,90 |
| Nombres de máquina y host en salida de herramientas: recall | 0,99 | 0,21 |
| Trazas sintéticas de agentes: recall / precision | 0,99 / 0,96 | 0,65 / 0,61 |
| 53 tipos de valor sensible: tipos capturados al menos el 95 % de las veces | 45 | 9 |
| Look-alikes que deben permanecer: falsos spans por 100 kB | 15 | 143 |
| Propietarios de repos públicos marcados erróneamente, de 2.501 | 6 | 145 |

## Requisitos de hardware

- Inferencia en CPU: el fichero ONNX ocupa 77,7 MB y la model card indica que no necesita GPU.
- Throughput reportado: 1 MB de JSONL de sesión tarda aproximadamente 15 segundos con 4 hilos y 9 segundos con 8 hilos.
- VRAM estimada: no aplica en el modo documentado (ejecución en CPU); no se proporcionan cifras para ejecución en GPU.
- GPU recomendadas: no disponible; el modelo está diseñado para CPU y no se documentan requisitos de GPU.
- Cabe en cualquier equipo de consumo: al ser un ONNX de 77,7 MB ejecutado en CPU, no requiere GPU de consumo ni aceleradores.
- Opciones de despliegue: `onnxruntime` junto con `transformers`, `numpy` y `huggingface_hub`; el repositorio incluye `redact.py` e `infer.py` para uso por línea de comandos y por API Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los únicos datos disponibles son los tiempos de procesado de JSONL mencionados (15 s con 4 hilos y 9 s con 8 hilos por MB).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jonathanli/commontraces-redactor | Token classification ONNX (MiniLM) | 77,7 MB ONNX | no disponible | RedactionBench R-score 0,64; PIIMB char F1 0,87; trazas sintéticas recall 0,99 / precision 0,96 | MIT | Hugging Face (26 descargas, 0 likes) |
| OpenAI privacy-filter | Filtro de privacidad | no disponible | no disponible | RedactionBench R-score 0,52; PIIMB char F1 0,67; trazas sintéticas recall 0,65 / precision 0,61 | no disponible | Referenciado en la model card como comparativa |
| Revisión v1 de commontraces-redactor | Token classification (modelo anterior más grande) | no disponible | no disponible | no disponible | MIT | Accesible vía `revision="v1"` en el mismo repo |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de redacción de PII fuera de los citados.

## Limitaciones y advertencias

- La model card recomienda ejecutarlo junto a un scrubber de patrones de claves y secretos, ya que ambos enfoques capturan cosas distintas; el modelo por sí solo no cubre todos los casos.
- El umbral por defecto (0,5) puede ajustarse a 0,3 para mayor recall, lo que implica un compromiso entre recall y precisión.
- Las clases LOCATION, URL, DATETIME, ORG y MISC están desactivadas por defecto; si se necesitan, deben activarse explícitamente con `--classes all`.
- Se reportan 15 falsos spans por 100 kB en look-alikes que deberían permanecer, y 6 propietarios de repositorios públicos marcados erróneamente de 2.501; existen falsos positivos residuales.
- No se documentan sesgos conocidos, riesgos de alucinación (la tarea es de etiquetado, no generativa) ni limitaciones de idioma más allá de que la base es un MiniLM multilingüe sin lista explícita de idiomas.
- No se especifica la longitud máxima de contexto del modelo, lo que puede afectar al procesado de entradas muy largas.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni condiciones adicionales más allá del texto de la licencia.
- El número de descargas (26) y likes (0) es bajo, por lo que la validación comunitaria es limitada.
- La model card no detalla el proceso de entrenamiento ni la composición de los datos, lo que dificulta evaluar posibles sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonathanli/commontraces-redactor
- Repositorio commontraces: https://github.com/monlih/commontraces
- Logo del proyecto: https://raw.githubusercontent.com/monlih/commontraces/main/server/static/logo.svg
- Licencia: https://huggingface.co/jonathanli/commontraces-redactor/blob/main/LICENSE
