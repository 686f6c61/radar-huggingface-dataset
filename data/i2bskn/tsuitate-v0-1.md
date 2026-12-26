# i2bskn/tsuitate-v0.1

## Resumen

Tsuitate (衝立) es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) en texto japonés, desarrollado por i2bskn. Su propósito es enmascarar datos sensibles en prompts y mensajes de chat antes de enviarlos a un LLM externo, evitando fugas de privacidad hacia servicios de terceros. Está afinado a partir de sbintuitions/modernbert-ja-70m, un modelo de arquitectura ModernBERT con aproximadamente 70 millones de parámetros.

El modelo destaca por su eficiencia: según la model card, procesa cada ejemplo en unos 13 ms en CPU y deja sin enmascarar solo el 1,3 % de las entidades PII en documentos pegados en una evaluación con 150 ejemplos sintéticos, frente a entre el 10,4 % y el 38,8 % de modelos comparables en la misma máquina. Es relevante porque permite aplicar filtrado de PII localmente, sin GPU, en pipelines de privacidad previos a la inferencia de modelos de lenguaje en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), afinado para token classification |
| Parametros totales | 70.165.671 (~70M) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens por ventana (textos más largos se dividen en ventanas con desplazamiento de 256 tokens) |
| Tipos de cuantizacion | fp32 (safetensors); el paquete tsuitate ejecuta PyTorch en CPU |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Tsuitate se construye sobre sbintuitions/modernbert-ja-70m, un encoder de la familia ModernBERT adaptado al japonés, con alrededor de 70 millones de parámetros y un tamaño de repositorio de 281–300 MB. El modelo realiza token classification etiquetando cada token con la categoría de PII correspondiente y devuelve los tramos (inicio y fin en caracteres) junto con la etiqueta. El autor indica que los resultados de evaluación incluyen el postprocesado del paquete `tsuitate`, por lo que ejecutar solo el pipeline de `transformers` no reproduce las mismas métricas.

Los datos de entrenamiento proceden de dos fuentes declaradas: nvidia/Nemotron-PII-Japan y globis-university/aozorabunko-clean. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO. El modelo se evaluó con conjuntos sintéticos generados a partir de plantillas, sin PII de personas reales, divididos en tres estratos: textos largos con documentos pegados, instrucciones cortas y textos con falsos positivos confundibles.

## Capacidades

- Detección de 15 categorías principales de PII: PERSON, ADDRESS, POSTAL_CODE, DATE_OF_BIRTH, PHONE_NUMBER, EMAIL_ADDRESS, CREDIT_CARD_NUMBER, BANK_ACCOUNT_NUMBER, MY_NUMBER, PASSPORT_NUMBER, DRIVERS_LICENSE_NUMBER, HEALTH_INSURANCE_NUMBER, PENSION_NUMBER, RESIDENCE_CARD_NUMBER y MEMBER_ID.
- Emite además las categorías ORGANIZATION, SECRET, ACCOUNT_HANDLE e IP_ADDRESS, aunque la evaluación publicada cubre las 15 categorías principales.
- Enmascaramiento directo de texto mediante `detector.mask()`, con reemplazo configurable por etiqueta o por un patrón arbitrario.
- Procesamiento de textos largos divididos en ventanas de 512 tokens con solapamiento de 256 tokens.
- Ejecución en CPU con baja latencia (~13 ms por ejemplo en PyTorch en un Apple M6).
- Soporte para textos mixtos con código, logs, tablas, correos y actas de reunión.

## Casos de uso

- Enmascaramiento de prompts antes de enviar datos a un LLM externo: el modelo detecta y sustituye nombres, direcciones, teléfonos o números de tarjeta en el texto del usuario antes de la llamada a una API de terceros, reduciendo la exposición de datos personales.
- Atención al cliente automatizada: permite procesar conversaciones y documentos adjuntos (correos, partes de incidencia) eliminando PII antes de que lleguen al modelo generativo o a sistemas de analítica.
- Cumplimiento normativo en pipelines de datos: integrado como paso previo a tareas de logging, anonimización o exportación de datasets, ayuda a cumplir requisitos de protección de datos (APPI en Japón, RGPD en la UE) sobre texto japonés.
- Anonimización de expedientes y documentos administrativos: el modelo cubre números de seguro de salud, pensiones, residencia y My Number, categorías habituales en documentos oficiales japoneses.
- Filtrado de mensajes en aplicaciones de chat o plataformas internas: al ejecutarse en CPU con latencia de milisegundos, puede aplicarse en tiempo real sobre cada mensaje entrante.
- Análisis de logs y código en pipelines de CI/CD: el modelo está entrenado para textos mixtos con código y logs, de modo que puede usarse para depurar o compartir artefactos de producción sin filtrar credenciales ni datos de clientes.

## Benchmarks y rendimiento

Evaluación del autor sobre 150 ejemplos sintéticos retenidos, ejecutada en CPU de la misma máquina:

| Métrica | Tsuitate | pii-ja-ner-onnx | Sumi | Privacy Filter |
|---|---|---|---|---|
| Tasa de fuga en `pasted` | 1,3 % (11/850) | 10,4 % (84/805) | 22,6 % (180/798) | 38,8 % (330/850) |
| Tasa de fuga en `short` | 0 % (0/25) | 4,0 % (1/25) | 32,0 % (8/25) | 64,0 % (16/25) |
| Falsos positivos en negativos `short` | 0 % (0/23) | 13,0 % (3/23) | 21,7 % (5/23) | 0 % (0/23) |
| Falsos positivos en negativos `confusable` | 10,0 % (2/20) | 85,0 % (17/20) | 45,0 % (9/20) | 45,0 % (9/20) |
| Tasa de fuga en PERSON | 0,2 % (1/421) | 5,9 % (25/421) | 15,2 % (64/421) | 61,0 % (257/421) |
| Tasa de fuga en MEMBER_ID | 4,5 % (3/67) | 41,8 % (28/67) | 80,6 % (54/67) | 32,8 % (22/67) |
| Tasa de sobremascarado | 3,0 % | 21,6 % | 8,8 % | 11,2 % |
| Tiempo de inferencia por ejemplo | 13 ms | 26 ms | 19 ms | 194 ms |

Las categorías no soportadas por cada modelo se excluyeron del denominador de su tasa de fuga (5 en Sumi, 3 en pii-ja-ner-onnx). La model card no detalla qué categorías concretas fueron las excluidas ni publica resultados de benchmarks estándar como MMLU o HumanEval, que no aplican a una tarea de token classification.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 70M de parámetros en fp32 el modelo ocupa alrededor de 280–300 MB en memoria, por lo que cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- GPU recomendadas: no se requieren GPU; el autor destaca su ejecución en CPU con 13 ms por ejemplo en un Apple M6.
- Despliegue: compatible con `transformers` (`pipeline` de token-classification) y con el paquete `tsuitate` (`pip install tsuitate`), que incluye el postprocesado con el que se obtuvieron las métricas. No se indican soportes de vLLM, llama.cpp ni Ollama, habituales en modelos generativos y no aplicables directamente a este encoder.
- Latencia: aproximadamente 13 ms por ejemplo en CPU (PyTorch) según el autor.

## Comparativa con modelos similares

| Modelo | Configuración evaluada | Tasa de fuga `pasted` | Sobremascarado | Latencia | Licencia |
|---|---|---|---|---|---|
| Tsuitate (i2bskn) | PyTorch CPU | 1,3 % | 3,0 % | 13 ms | Apache-2.0 |
| NagaYu/sumi-ja-pii | ONNX INT8 + reglas | 22,6 % | 8,8 % | 19 ms | no disponible |
| ssl-jp/pii-ja-ner-onnx | ONNX fp32 | 10,4 % | 21,6 % | 26 ms | no disponible |
| openai/privacy-filter | Decodificación Viterbi | 38,8 % | 11,2 % | 194 ms | no disponible |

Los datos proceden de la evaluación del autor de Tsuitate sobre el mismo conjunto retenido; las licencias de los modelos comparados no figuran en la información disponible.

## Limitaciones y advertencias

- Solo soporta japonés; textos en otros idiomas no tienen garantías de detección.
- La evaluación se basa en conjuntos sintéticos generados a partir de plantillas, sin PII real; el rendimiento en datos de producción reales puede diferir.
- La ventana de contexto es de 512 tokens por segmento, con solapamiento de 256; documentos muy largos requieren segmentación y postprocesado cuidadoso para no perder entidades en los bordes.
- Los resultados publicados incluyen el postprocesado del paquete `tsuitate`; usar solo el `pipeline` de `transformers` no reproduce las mismas métricas.
- La tasa de fuga en la categoría MEMBER_ID (4,5 %) y la tasa de falsos positivos en textos confundibles (10 %) son los puntos más débiles declarados.
- Riesgo de alucinación no aplicable directamente por tratarse de token classification, aunque sí existe riesgo de falsos positivos y falsos negativos en la detección de entidades.
- La model card no detalla sesgos conocidos, composición exacta del dataset de entrenamiento ni restricciones adicionales más allá de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i2bskn/tsuitate-v0.1
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Repositorio del paquete `tsuitate`: https://github.com/i2bskn/tsuitate
- Sitio del autor: https://i2bskn.com
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Modelo comparado Sumi: https://huggingface.co/NagaYu/sumi-ja-pii
- Modelo comparado pii-ja-ner-onnx: https://huggingface.co/ssl-jp/pii-ja-ner-onnx
- Modelo comparado Privacy Filter: https://huggingface.co/openai/privacy-filter
