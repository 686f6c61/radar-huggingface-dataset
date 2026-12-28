# chhoya/piily-small-logs

## Resumen

`chhoya/piily-small-logs` es un modelo de clasificación de tokens (token classification) derivado de `Jwuthrich/piily-small` (mmBERT-small, con 70 clases de PII) y afinado específicamente para detectar nombres bangladeshíes/bengalíes, nombres de usuario y direcciones escritos en alfabeto latino dentro de líneas de log. El modelo base había sido entrenado sobre documentos con nombres y direcciones mayoritariamente occidentales, por lo que en los logs de una organización de Bangladés perdía nombres de persona locales, convenciones de login como `m.karim` o `emp10234` y direcciones con estructura local (pueblo, oficina de correos, thana, distrito). Esta variante cierra esa brecha y además recupera nombres de máquina y logins en texto plano de log.

El modelo cuenta con 119.601.165 parámetros de pesos completos según los metadatos del Hub, está distribuido también en formato ONNX int8 pensado para inferencia en CPU con ONNX Runtime (sin GPU) y se publica bajo licencia Apache-2.0, la misma que el modelo base. Su relevancia ahora radica en el escenario de enmascarado de PII en logs en entornos con recursos limitados: el autor reporta entre 121 y 157 líneas de log por segundo en un solo núcleo de CPU, aproximadamente 1,5 veces la velocidad del fichero int8 publicado del modelo base sobre las mismas líneas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT-small (encoder transformer, base `Jwuthrich/piily-small`); clasificación de tokens |
| Parámetros totales | 119.601.165 (pesos completos, metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX, proveedor CPU de ONNX Runtime); además safetensors para reentrenamiento |
| Idiomas soportados | no disponible en la model card; orientado a texto en alfabeto latino con nombres bengalíes/bangladeshíes |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y ONNX (`onnx/model_int8.onnx` con config y tokenizer) |

## Arquitectura y entrenamiento

El modelo parte de `Jwuthrich/piily-small`, un mmBERT-small con 70 clases de PII, y reutiliza su arquitectura de encoder transformer de clasificación de tokens. La adaptación se realizó con LoRA de rango 16 sobre los pesos de atención y MLP, posteriormente fusionados en el modelo original, de modo que la red mantiene la forma del modelo de partida. Fuera de los tramos etiquetados, el modelo original actúa como profesor para no desaprender conocimiento previo: el autor reporta un 99,9 % sobre sus propios documentos retenidos, antes y después del ajuste.

Los datos de entrenamiento proceden de logs públicos de múltiples tipos (autenticación, syslog, bases de datos, web, correo, Windows, nube, red) con valores inventados insertados en ellos, etiquetados mediante reglas y complementados con 10.000 fragmentos anotados por un modelo de lenguaje grande. Los nombres de programas, ficheros, clases y loggers, así como UUIDs y hashes, se marcan como "no es un valor", lo que reduce falsos positivos en campos que suelen contener identificadores internos.

## Capacidades

- Detección de entidades de tipo PII en líneas de log: nombres de persona, nombres de usuario (logins), direcciones, nombres de máquina y logins en texto plano.
- Clasificación de tokens (NER) con 70 clases heredada del modelo base, orientada a log y documentación.
- Especialización en nombres bangladeshíes/bengalíes, convenciones locales de login (`m.karim`, `emp10234`) y direcciones con estructura local (pueblo, oficina de correos, thana, distrito) escritas en alfabeto latino.
- Distinción de identificadores no sensibles (nombres de programa, fichero, clase, logger, UUID, hash) como "no es un valor".
- Inferencia en CPU con ONNX Runtime int8, sin necesidad de GPU.
- Multilingüismo: no disponible en la model card; el entrenamiento se centra en texto en alfabeto latino con nombres bengalíes/bangladeshíes.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo de clasificación de tokens.

## Casos de uso

- Enmascarado de PII en pipelines de logs de producción: el modelo marca nombres, logins y direcciones en cada línea antes de que los logs salgan hacia un almacén o una herramienta de observabilidad, integrándose como etapa previa a Elasticsearch, Loki o Splunk.
- Cumplimiento en organizaciones bangladeshíes: detección de nombres de persona y direcciones con estructura local (pueblo, oficina de correos, thana, distrito) que el modelo base pasaba por alto, reduciendo la fuga de datos personales en logs de autenticación y web.
- Ejecución en entornos con CPU exclusivamente: el fichero `onnx/model_int8.onnx` funciona con ONNX Runtime y su proveedor CPU, sin GPU, a 121-157 líneas por segundo en un solo núcleo, lo que permite desplegar el enmascarado en contenedores pequeños o en el propio host que genera los logs.
- Anonimización de datasets de log para entrenamiento o análisis: los logs públicos o internos pasan por el modelo antes de compartirlos con equipos de investigación, preservando la estructura de las líneas y sustituyendo solo los valores identificativos.
- Detección de logins y nombres de máquina en texto plano: aprovecha la mejora de recall en nombres de host (de 76,0 a 87,3 en 1.650 fragmentos reales) para inventariar accesos y trazabilidad de usuarios en logs de autenticación.
- Redacción de logs en pasarelas de reenvío: el modelo se coloca en el flujo de envío entre el generador de logs y el sistema central, actuando como filtro de PII con latencia de milisegundos por línea en CPU y sin depender de servicios externos.
- Reentrenamiento y adaptación: el fichero `model.safetensors` permite continuar el ajuste con datos propios de una organización concreta, reutilizando la arquitectura y la cabecera de clasificación de tokens del modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor dentro de una herramienta de enmascarado de logs (reglas + este modelo), sobre dos conjuntos de test nunca vistos. Formato recall / precisión, modelo base → este modelo:

| Categoría | 1.650 fragmentos de log reales | 1.200 fragmentos de test escritos |
|---|---|---|
| Todas | 81,0 / 90,7 → 90,3 / 91,0 | 80,7 / 96,0 → 91,2 / 94,3 |
| Nombre de usuario (login) | 70,7 / 75,7 → 86,2 / 76,8 | 73,3 / 92,9 → 90,6 / 91,7 |
| Nombre de máquina (host) | 76,0 / 95,3 → 87,3 / 93,5 | 78,8 / 99,1 → 93,8 / 91,8 |
| Nombre de persona | 82,4 / 85,4 → 96,8 / 93,2 | 73,2 / 96,6 → 93,7 / 99,1 |
| Dirección | 32,5 / 100 → 77,1 / 100 | 47,3 / 98,5 → 55,4 / 97,0 |
| Velocidad, líneas/s, un núcleo de CPU | 81 → 121 | 104 → 157 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso del fichero ONNX int8, que está pensado para el proveedor CPU de ONNX Runtime y no requiere GPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia exclusiva en CPU.
- Inferencia en GPU de consumo: no es necesaria; con 119,6 millones de parámetros, la versión safetensors cabría en cualquier GPU de consumo, pero el autor no publica datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (proveedor CPU) con `onnx/model_int8.onnx` más config y tokenizer; `model.safetensors` para reentrenamiento con bibliotecas de transformers. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 121 a 157 líneas de log por segundo en un solo núcleo de CPU con int8, según la medición del autor dentro de la herramienta de enmascarado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chhoya/piily-small-logs` | 119.601.165 | no disponible | Clasificación de tokens (PII/NER en logs) | Apache-2.0 | Hugging Face (safetensors + ONNX int8) |
| `Jwuthrich/piily-small` | no disponible | no disponible | Clasificación de tokens (70 clases PII) | Apache-2.0 | Hugging Face; modelo base de esta variante |
| Otros modelos NER de PII | no disponible | no disponible | Clasificación de tokens | no disponible | no disponible |

El modelo base `Jwuthrich/piily-small` es el único comparable directo con datos publicados en la model card: sobre los mismos conjuntos, la variante para logs mejora el recall global de 81,0 a 90,3 y de 80,7 a 91,2 en los dos conjuntos de test, con mayor ganancia en nombres de persona y direcciones. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está afinado para logs con nombres bangladeshíes/bengalíes en alfabeto latino; su comportamiento en otros idiomas o alfabetos no está documentado ("idiomas soportados: no disponible").
- Los números y correos electrónicos, direcciones IP y secretos los detectan las reglas de la herramienta de enmascarado, no este modelo; esos resultados no varían con él.
- Los secretos son una advertencia explícita del autor: no hay que confiar en las clases de contraseña y token del modelo sobre logs, porque se activan con identificadores y hashes.
- El recall en direcciones sigue siendo el punto más débil: 77,1 en logs reales y 55,4 en fragmentos escritos, con precisión del 100 % y del 97,0 % respectivamente.
- La precisión en nombres de usuario en logs reales baja ligeramente respecto al modelo base (de 75,7 a 76,8 se mantiene, pero el recall sube a costa de más falsos positivos en esa clase).
- Las métricas publicadas corresponden a la herramienta completa (reglas + modelo), no aisladamente al modelo; no se ofrecen resultados del modelo solo.
- Licencia Apache-2.0, igual que el modelo base; no se describen restricciones adicionales de uso comercial.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un modelo de clasificación), longitud de contexto máxima ni comportamiento en producción fuera de los conjuntos de test reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chhoya/piily-small-logs
- Modelo base: https://huggingface.co/Jwuthrich/piily-small
