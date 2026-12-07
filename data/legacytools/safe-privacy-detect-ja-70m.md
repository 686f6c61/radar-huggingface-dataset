# LegacyTools/safe-privacy-detect-ja-70m

## Resumen

safe-privacy-detect-ja-70m es un clasificador de texto en japonés desarrollado por LegacyTools (k-wada-dev-studio) que detecta si un mensaje contiene información personal o sensible **explícitamente mencionada** en el texto. No genera texto: para cada uno de seis objetivos fijos (nombre completo, salud, antecedentes penales, domicilio registral, afiliación sindical y creencias religiosas o políticas) devuelve una de tres etiquetas: DETECTED, NOT_DETECTED o ABSTAIN. El modelo está construido sobre sbintuitions/modernbert-ja-70m, un encoder ModernBERT japonés de 70 millones de parámetros.

La relevancia del modelo reside en su enfoque conservador: no infiere atributos, no emite juicios legales y distingue explícitamente entre información afirmada, negada, transmitida o meramente hipotética. Está pensado para entornos de CPU sin GPU (cuatro núcleos), con entradas típicas de hasta 200 caracteres, lo que lo hace adecuado para filtrado previo en pipelines de moderación o protección de datos en japonés.

Se trata de un modelo declarado por el autor como **de investigación y evaluación, no para producción**, entrenado con datos sintéticos y sin validación sobre mensajes reales de usuarios. Su licencia es MIT, aunque el autor incluye una petición explícita (no vinculante legalmente) de no emplearlo para recopilar información sensible, discriminar personas o vigilar empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base sbintuitions/modernbert-ja-70m |
| Parametros totales | 70.157.586 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada en el tokenizador; entradas recomendadas de hasta 200 caracteres; descarte por regla a partir de 800 caracteres |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; el script de inferencia usa ONNX Runtime en CPU) |
| Idiomas soportados | japonés únicamente (textos con menos del 30 % de caracteres japoneses se marcan como OUT_OF_SCOPE) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT, un encoder transformer con atención de longitud completa y sesgo rotatorio (RoPE), adaptado al japonés por sbintuitions. La cabeza de clasificación emite 18 logits: tres etiquetas (DETECTED, NOT_DETECTED, ABSTAIN) para cada uno de los seis objetivos (name, health, crime, honseki, union, belief). Es fundamental aplicar softmax **por objetivo** sobre sus tres logits, no sobre los 18 en conjunto, y dividir previamente por una temperatura de calibración almacenada en `model.config.sensitive_info`. El modelo no requiere `trust_remote_code`.

El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un clasificador de este tipo). Sí indica que la evaluación se realizó con datos sintéticos y que el rendimiento sobre texto real de usuarios no ha sido validado. La innovación principal no es arquitectónica sino de diseño de etiquetas: la distinción entre afirmación, negación, transmisión, hipótesis y abstención, junto con reglas deterministas externas (OUT_OF_SCOPE, FAILED) implementadas en `predict.py`.

## Capacidades

- Clasificación de presencia explícita de información sensible en texto japonés, con tres etiquetas por objetivo.
- Detección de nombre completo (solo si aparecen apellido y nombre; apodos o solo apellido se marcan NOT_DETECTED).
- Detección de información de salud, incluida sintomatología leve, embarazo y referencias indirectas al deterioro físico.
- Detección de antecedentes penales y procedimientos penales, incluidas multas de tráfico y delitos sin procedimiento registrado.
- Detección de domicilio registral (honseki) hasta nivel de municipio; solo prefectura devuelve ABSTAIN.
- Detección de afiliación a sindicatos, incluidas deducciones de cuota, reuniones y participación en huelgas.
- Detección de creencias religiosas o políticas, incluidas posturas sobre políticas concretas y declaraciones de no religión.
- Manejo explícito de negaciones como DETECTED ("no tengo antecedentes penales" cuenta como mención).
- Abstención ante transmisión, conjetura, texto censurado, oraciones truncadas, sujeto ambiguo o eufemismos.
- Reglas externas para OUT_OF_SCOPE (texto no japonés, vacío, más de 800 caracteres) y FAILED (errores o timeouts).
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Filtrado previo en chats de atención al cliente en japonés: el modelo procesa cada mensaje de hasta 200 caracteres en CPU y marca los que contienen salud, antecedentes o creencias antes de que lleguen a un operador o a un registro persistente.
- Cumplimiento de protección de datos en formularios y correos: integrado como paso previo al almacenamiento, permite señalar mensajes con domicilio registral o afiliación sindical para su revisión conforme a la ley japonesa de protección de información personal.
- Moderación de comunidades y foros: clasificación de publicaciones para detectar doxxing parcial (nombre completo, municipio de honseki) sin necesidad de GPU, con abstención ante rumores y conjeturas.
- Enmascarado asistido en herramientas de escritura: combinado con el componente de enmascarado del propio autor (Safe Privacy Mask), el clasificador decide qué campos requieren revisión humana antes de enviar un texto a un servicio externo.
- Auditoría de registros de soporte: análisis por lotes de transcripciones sintéticas o anonimizadas para medir cuántos mensajes contienen menciones explícitas de información sensible y calibrar políticas internas.
- Investigación académica sobre detección de PII en japonés: el modelo sirve como línea base reproducible (MIT, 70 M de parámetros, ONNX en CPU) para comparar enfoques de clasificación multietiqueta con abstención.
- Prototipado de asistentes internos con requisitos de privacidad: al no generar texto y no registrar el contenido en `predict.py`, encaja en flujos donde solo se necesita una señal binaria o ternaria por objetivo.

## Benchmarks y rendimiento

El autor reporta que, en su evaluación con datos sintéticos, **1 de 36 métricas no alcanzó el objetivo**: la tasa de falsos negativos para el objetivo `union` (afiliación sindical). No se publican en la información disponible valores numéricos de MMLU, HumanEval, GSM8K ni métricas comparables, por tratarse de un clasificador y no de un modelo generativo.

| Metrica | Resultado |
|---|---|
| Metricas evaluadas | 36 (6 objetivos x 6 metricas, segun el autor) |
| Metricas que alcanzan el objetivo | 35 de 36 |
| Metrica no alcanzada | Tasa de falsos negativos en `union` |
| Datos de evaluacion | Sinteticos |
| Evaluacion sobre texto real | No realizada |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 70 M de parámetros; en la práctica se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; el autor especifica CPU de 4 núcleos como entorno objetivo.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: `predict.py` con ONNX Runtime en CPU (recomendado por el autor), transformers con `AutoModelForSequenceClassification`, y Text Embeddings Inference (el modelo está etiquetado como `text-embeddings-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (70 M) y la ejecución en CPU, se espera latencia de milisegundos por mensaje corto, pero no se aportan cifras.
- El repositorio ocupa 1,1 GB, lo que incluye pesos safetensors y ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safe-privacy-detect-ja-70m | 70 M | 512 tokens (200 caracteres recomendados) | Clasificacion PII japonesa, 6 objetivos, 3 etiquetas | MIT | Hugging Face |
| sbintuitions/modernbert-ja-70m | 70 M | 512 tokens | Encoder base japones (masked LM) | MIT | Hugging Face |
| Modelos NER de PII multilingues (p. ej. variedades de XLM-R) | 100-500 M | 512 tokens | Extraccion de entidades | variable | Hugging Face |

La comparación con modelos NER de PII es solo orientativa: este modelo no extrae fragmentos ni devuelve posiciones, sino una decisión por objetivo y documento, con etiqueta de abstención. No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado de investigación y evaluación; el autor indica explícitamente que no está pensado para producción.
- Entrenado y evaluado con datos sintéticos; no se ha validado sobre mensajes reales de usuarios.
- Solo japonés: textos con menos del 30 % de caracteres japoneses se descartan como OUT_OF_SCOPE.
- La etiqueta DETECTED incluye negaciones ("no tengo antecedentes"), lo que puede sorprender en flujos que esperan una semántica de "presencia positiva".
- Los objetivos son más amplios que las definiciones legales japonesas (por ejemplo, salud incluye molestias leves y embarazo; crime incluye multas de tráfico).
- No detecta números de cuenta, MyNumber ni identificadores de formato fijo; requiere un componente basado en reglas aparte.
- No devuelve la posición del fragmento sensible, solo una decisión sobre el documento completo.
- No infiere atributos ni emite juicios legales; "NOT_DETECTED" no garantiza ausencia de información sensible.
- Un objetivo (`union`) no alcanza el umbral de falsos negativos fijado por el autor.
- Licencia MIT sin restricciones legales de uso, pero el autor pide no emplearlo para recopilar información sensible, discriminar en selección, crédito, seguros o evaluación de personal, ni para vigilancia de empleados o clientes.
- El uso en producción con datos personales reales exige cumplir la ley japonesa de protección de información personal, responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LegacyTools/safe-privacy-detect-ja-70m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Página del proyecto: https://legacy-tools.dev/labs/
- Instrucciones de ejecución: https://legacy-tools.dev/safe-privacy-detect#get
- Organización en Hugging Face: https://huggingface.co/LegacyTools
- Sitio del autor: https://legacy-tools.dev/
