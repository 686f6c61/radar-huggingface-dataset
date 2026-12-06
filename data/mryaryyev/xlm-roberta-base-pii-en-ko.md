# mryaryyev/xlm-roberta-base-pii-en-ko

## Resumen

xlm-roberta-base-pii-en-ko es un modelo de clasificación de tokens (token classification) obtenido al ajustar finamente `FacebookAI/xlm-roberta-base` para la detección de datos personales identificables (PII) en textos en inglés y coreano. Lo desarrolla el usuario mryaryyev y está pensado como la capa de modelo de una pasarela (gateway) que enmascara datos personales antes de enviar un mensaje a un LLM alojado, ejecutándose en CPU junto a una capa de reglas.

El modelo detecta siete tipos de entidad: PERSON, PHONE, EMAIL, CARD, ADDRESS, ACCOUNT y KR_RRN (números de registro de residentes y extranjeros coreanos). Se distribuye en dos formatos: pesos safetensors en fp32 (1,1 GB) para `transformers` y un ONNX con la tabla de embeddings en 8 bits (533 MB) pensado para inferencia en CPU con ONNX Runtime.

Su relevancia actual reside en la creciente necesidad de filtrar PII en pipelines que envían texto a servicios de terceros, con un coste computacional bajo (32 ms por texto en CPU de portátil) y una licencia MIT permisiva. Ahora bien, el entrenamiento se hizo íntegramente con datos sintéticos, lo que se traduce en una caída notable de recall sobre texto real con nombres y direcciones en estilos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de tokens |
| Parametros totales | 277.464.591 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite del modelo base; textos más largos requieren ventanas solapadas) |
| Tipos de cuantizacion | fp32 (safetensors) y ONNX con tabla de embeddings en int8 (resto de pesos sin cuantizar) |
| Idiomas soportados | en, ko (entrenado solo con estos dos; el modelo base conoce más de cien) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32, 1,1 GB) y ONNX (model.emb8.onnx + model.emb8.onnx.data, 533 MB) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingüe de 277 millones de parámetros, y se ajusta finamente con todos los pesos actualizados como clasificador de tokens con 15 etiquetas en formato BIO (7 tipos de entidad más O). La cabeza de salida produce logits por token que se decodifican a spans de caracteres.

El entrenamiento se realizó con 8.000 ejemplos del dataset sintético `ai4privacy/pii-masking-openpii-1.5m`; todos los valores de las entidades fueron generados artificialmente. No se menciona uso de RLHF ni DPO, ni detalles sobre número de tokens de entrenamiento, composición exacta del dataset o hiperparámetros. La innovación técnica destacable es la decisión de cuantizar únicamente la tabla de embeddings a 8 bits: al ser una tabla de 250.000 tokens × 768 dimensiones que solo se consulta y nunca se multiplica, el cambio en las puntuaciones es de como máximo 0,1 puntos, mientras que cuantizar todos los pesos a 8 bits perdía 2 puntos de recall en el test principal y 12 en el externo.

## Capacidades

- Detección de entidades PII de siete tipos: PERSON, PHONE, EMAIL, CARD, ADDRESS, ACCOUNT y KR_RRN.
- Clasificación de tokens con decodificación BIO a spans de caracteres.
- Soporte bilingüe inglés-coreano en la detección de PII.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime (32 ms por texto en mediana con dos hilos).
- Integración con la librería `transformers` mediante `pipeline("token-classification", ...)`.
- Diseñado para operar junto a una capa de reglas complementaria en una pasarela de enmascaramiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- No tiene visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enmascaramiento de PII antes de enviar prompts a LLMs alojados: el modelo actúa como capa de modelo de una pasarela que sustituye nombres, teléfonos, correos y tarjetas por marcadores antes de que el texto salga del sistema, ejecutándose en CPU junto a reglas deterministas.
- Cumplimiento de privacidad en pipelines de datos: filtrado de registros en inglés y coreano antes de almacenarlos o compartirlos con terceros, con la capa de reglas elevando el recall del 97,8 % al 99,6 % en el test principal.
- Redacción de documentos para revisión legal o médica: detección de nombres, direcciones y números de cuenta en textos antes de su publicación o envío externo.
- Preprocesado de logs y tickets de soporte: eliminación de datos personales de conversaciones de atención al cliente antes de su análisis agregado o entrenamiento de otros modelos.
- Detección de números de registro coreanos (주민등록번호, 외국인등록번호) en formularios y bases de datos, con recall del 87,9 % en el test principal y del 100 % en el externo.
- Servicio ligero en producción sin GPU: despliegue con ONNX Runtime en servidores de CPU, con latencia de decenas de milisegundos por texto adecuada para filtrado en línea.
- Anonimización previa a evaluación de modelos o benchmarks con datos sensibles, reduciendo la exposición de PII en conjuntos de prueba compartidos.

## Benchmarks y rendimiento

Resultados en la vista de fuga (leak view): una entidad se considera detectada solo si todos sus caracteres están cubiertos por spans predichos. Recall / precisión en porcentaje.

| Conjunto de test | Modelo solo | Con capa de reglas |
|---|---|---|
| Principal: 1.000 ejemplos, 2.012 entidades | 97,8 / 99,1 | 99,6 / 99,0 |
| Externo: 300 filas fuente, 724 entidades | 79,1 / 99,5 | 79,6 / 99,0 |
| Adversarial: 77 ejemplos escritos a mano, 91 entidades | no medido | 91,2 / 100,0 |

Modelo solo, por tipo de entidad (recall / precisión):

| Tipo | Test principal | Test externo |
|---|---|---|
| PERSON | 99,6 / 98,6 | 59,7 / 98,7 |
| PHONE | 98,7 / 100 | 98,4 / 100 |
| EMAIL | 100 / 100 | 98,6 / 100 |
| CARD | 100 / 99,4 | 94,4 / 100 |
| ADDRESS | 100 / 99,2 | 62,0 / 100 |
| ACCOUNT | 95,1 / 100 | sin ejemplos |
| KR_RRN | 87,9 / 97,9 | 100 / 100 |

De los ejemplos sin datos personales, el modelo marca 4 de 120 (principal) y 1 de 24 (externo). El intervalo de confianza al 95 % para el recall en el test principal es 97,1–98,4. Velocidad: 32 ms por texto en mediana en CPU de portátil con dos hilos (ONNX Runtime).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el ONNX en int8 ocupa 533 MB y el safetensors en fp32 1,1 GB.
- GPU recomendadas: no necesarias; cualquier GPU con al menos 2 GB de memoria puede alojarlo si se desea, pero el diseño apunta a CPU.
- Cabe en cualquier CPU de consumo; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (formato recomendado, sin PyTorch), `transformers` con `pipeline("token-classification")`, o cualquier servidor compatible con endpoints de Hugging Face.
- Latencia: 32 ms por texto en mediana en CPU de portátil con dos hilos; throughput no disponible más allá de este dato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| xlm-roberta-base-pii-en-ko | 277 M | 512 tokens | en, ko | MIT | Entrenado con datos sintéticos; recall 79,1 % en test externo |
| Modelos NER multilingües genéricos (p. ej. ajustes de XLM-R para NER) | ~278 M | 512 tokens | multilingüe | variable | Detectan entidades genéricas, no PII específica como KR_RRN o ACCOUNT |
| Modelos de PII en inglés especializados | no disponible | no disponible | en | variable | No cubren coreano ni tipos específicos coreanos |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: en el test externo con nombres y direcciones en estilos no vistos se pierden aproximadamente dos de cada cinco entidades (recall de PERSON 59,7 % y ADDRESS 62,0 %).
- Los números de cuenta bancaria sin una palabra cercana como "account" o "계좌" se pierden tanto por el modelo como por las reglas (1 de 7 en el conjunto adversarial).
- Solo inglés y coreano: aunque el modelo base conoce más de cien idiomas, el ajuste fino cubre únicamente dos.
- Una sola ejecución de entrenamiento con una sola semilla; el intervalo de confianza al 95 % del recall en el test principal es 97,1–98,4.
- Los textos de más de 512 tokens deben dividirse en ventanas solapadas por parte del usuario.
- Reduce la cantidad de datos personales que salen de un sistema, pero no es una garantía ni una herramienta de cumplimiento por sí sola.
- Riesgo de falsos positivos: marca 4 de 120 ejemplos sin PII en el test principal.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la detección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mryaryyev/xlm-roberta-base-pii-en-ko
- Demo (Space): https://huggingface.co/spaces/mryaryyev/pii-gateway
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
