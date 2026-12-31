# chhoya/piily-small-logs

## Resumen

piily-small-logs es un modelo de clasificación de tokens (token classification) especializado en detección de información personal identificable (PII) y entidades nombradas en líneas de log. Lo desarrolla el usuario chhoya como un fine-tuning de Jwuthrich/piily-small (mmBERT-small), un modelo base orientado a 70 clases de PII entrenado principalmente sobre documentos escritos con nombres y direcciones de estilo occidental.

El modelo resuelve un problema concreto: el modelo base fallaba al detectar nombres bengalíes, convenciones locales de login (como `m.karim` o `emp10234`) y direcciones escritas al estilo bangladesí (village, post office, thana, district) en logs de organizaciones de Bangladés. Además, el modelo base clasificaba las palabras por su apariencia léxica y no por su posición en la línea de log. Este fine-tuning cubre esa brecha y añade detección de nombres de host y logins en texto plano de log.

Es relevante porque está diseñado explícitamente para inferencia solo en CPU mediante un archivo ONNX int8, lo que permite integrarlo en herramientas de enmascarado de logs sin necesidad de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small, según la model card) |
| Parámetros totales | 119.601.165 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX); safetensors en precisión completa para entrenamiento |
| Idiomas soportados | no disponible (entrenado para nombres bengalíes/bangladesíes escritos en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) y safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT (mmBERT-small) como backbone de clasificación de tokens, con 70 clases de PII en el modelo base. El fine-tuning se realizó mediante LoRA de rango 16 sobre los pesos de atención y MLP, que posteriormente se fusionaron de vuelta, de modo que la red conserva la forma original del modelo base.

Los datos de entrenamiento proceden de logs públicos de diversos tipos (autenticación, syslog, bases de datos, web, correo, Windows, cloud, red) con valores inventados insertados. Las etiquetas se generaron por reglas más 10.000 fragmentos etiquetados por un modelo de lenguaje grande. Los nombres de programas, ficheros, clases y loggers, así como UUIDs y hashes, se marcan como "no es un valor". Como técnica de preservación, fuera de los tramos etiquetados el modelo original actúa como profesor, manteniendo el 99,9% de rendimiento en sus propios documentos de validación antes y después del fine-tuning.

## Capacidades

- Detección de PII en líneas de log: nombres de persona, nombres de login, direcciones, teléfonos, nombres de host.
- Reconocimiento de entidades nombradas (NER) específico para nombres bengalíes/bangladesíes escritos en alfabeto latino.
- Detección de convenciones locales de login (`m.karim`, `emp10234`) y direcciones al estilo bangladesí (village, post office, thana, district).
- Discriminación de valores frente a metadatos no sensibles: nombres de programa, fichero, clase, logger, UUIDs y hashes se marcan como "no es un valor".
- Clasificación de tokens (token-classification) por posición en la línea de log, no solo por apariencia léxica.
- Inferencia en CPU mediante ONNX Runtime (proveedor CPU).
- Soporte de tool calling / function calling: no disponible (es un modelo de clasificación, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible como dato formal; el entrenamiento se centra en nombres bengalíes transcritos en latín.

## Casos de uso

- Enmascarado de PII en pipelines de logging: el modelo se integra en una herramienta que combina reglas y el modelo para sustituir nombres, logins, direcciones y teléfonos antes de almacenar o enviar los logs a un sistema de observabilidad, evitando fugas de datos personales.
- Cumplimiento normativo en banca: en logs de aplicaciones bancarias con nombres bangladesíes, el modelo detecta y enmascara PII con recall del 97,3% y precisión del 96,0% sobre datos sintéticos, lo que facilita cumplir requisitos de protección de datos.
- Procesamiento en entornos sin GPU: gracias al archivo ONNX int8 para CPU, se puede desplegar en servidores modestos o contenedores sin acelerador, procesando entre 121 y 157 líneas de log por segundo en un solo núcleo.
- Auditoría de logs de sistemas reales: sobre logs públicos de sistemas reales alcanza un recall de 80,5% a 91,2% y una precisión de 88,7% a 98,1%, útil para revisiones de seguridad y detección de exposiciones accidentales.
- Detección de nombres de host y logins en texto plano: el modelo identifica hostnames y credenciales de login que aparecen sin estructura en líneas de log, algo que el modelo base no cubría.
- Anonimización previa a análisis con LLM: antes de enviar logs a un modelo generativo externo, se pasa cada línea por este clasificador para eliminar PII y reducir el riesgo de filtración.
- Generación de datasets etiquetados para entrenamiento: el modelo puede usarse como etiquetador automático de logs para construir conjuntos de datos de PII con supervisión débil.

## Benchmarks y rendimiento

Resultados publicados en la model card dentro de una herramienta de enmascarado de logs (reglas + modelo):

| Conjunto de datos | Valores | Recall | Precisión |
|---|---|---|---|
| Logs bancarios con nombres, logins, teléfonos y direcciones bangladesíes (sintético) | 177.432 | 97,3 | 96,0 |
| Stream bancario genérico (sintético) | 69.800 | 97,7 | 98,9 |
| Logs de sistemas públicos reales, tres conjuntos | 72.277 | 80,5 a 91,2 | 88,7 a 98,1 |

Desglose en el conjunto bangladesí: nombres de persona 98,6 / 95,3; nombres de login 93,3 / 92,0; direcciones 100 / 84,5 (recall / precisión). Frente al modelo base, en conjuntos de test ponderados hacia las categorías difíciles, el recall subió de 81 a 90-91 (logins +16, hostnames +11 a +15, nombres de persona +14 a +20).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo `onnx/model_int8.onnx` está pensado para el proveedor CPU de ONNX Runtime.
- GPU recomendadas: no aplica para el flujo principal; el archivo `model.safetensors` permite entrenamiento o inferencia en GPU si se desea.
- Cabe en GPU de consumo: sí, con 119,6 millones de parámetros el modelo es muy ligero y cabría en cualquier GPU de consumo, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (proveedor CPU) con el archivo int8; PyTorch/Transformers con `model.safetensors` para fine-tuning adicional.
- Latencia y throughput estimados: 121 a 157 líneas de log por segundo en un solo núcleo de CPU, aproximadamente 1,5 veces el archivo int8 publicado del modelo base en las mismas líneas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piily-small-logs (este modelo) | 119,6 M | no disponible | PII/NER en logs, foco bangladesí | Apache-2.0 | Hugging Face (chhoya) |
| Jwuthrich/piily-small (base) | no disponible | no disponible | PII/NER en documentos, 70 clases | Apache-2.0 | Hugging Face (Jwuthrich) |
| mmBERT-small | no disponible | no disponible | Backbone encoder | no disponible | no disponible |

El modelo base piily-small es la alternativa directa: cubre 70 clases de PII en documentos escritos, pero falla en nombres bengalíes, logins locales y direcciones bangladesíes, y clasifica por apariencia léxica en lugar de por posición en la línea de log. piily-small-logs mejora el recall de 81 a 90-91 en categorías difíciles y añade detección de hostnames y logins en texto plano.

## Limitaciones y advertencias

- No fiarse de las clases de contraseña y token en logs: según el autor, se activan sobre identificadores y hashes.
- En logs de sistemas reales los fallos se concentran en nombres de máquina de una sola palabra.
- El modelo está especializado en nombres y direcciones bangladesíes/bengalíes escritos en alfabeto latino; su rendimiento en otros idiomas o alfabetos no está documentado.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí puede producir falsos positivos y falsos negativos en la clasificación de tokens.
- El modelo base se entrenó con nombres y direcciones predominantemente occidentales, por lo que el sesgo de origen persiste fuera del dominio bangladesí.
- Licencia Apache-2.0, igual que el modelo base, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La precisión en direcciones del conjunto bangladesí es del 84,5%, inferior al resto de categorías, por lo que conviene revisar manualmente ese tipo de entidad en producción.
- Los datos de benchmark de dos de los conjuntos reales tienen contraseñas y tokens enmascarados, por lo que los resultados no reflejan el rendimiento sobre esas clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chhoya/piily-small-logs
- Modelo base: https://huggingface.co/Jwuthrich/piily-small
- Dataset de benchmarks: https://huggingface.co/datasets/chhoya/piily-small-logs-benchmarks
- Dataset de entrenamiento: https://huggingface.co/datasets/chhoya/piily-small-logs-data
