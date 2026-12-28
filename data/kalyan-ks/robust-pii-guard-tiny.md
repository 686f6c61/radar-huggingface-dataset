# kalyan-ks/Robust-PII-Guard-Tiny

## Resumen

Robust-PII-Guard-Tiny es un modelo de clasificación de tokens (token classification) para detección y redacción de información personal identificable (PII), desarrollado por el usuario kalyan-ks y publicado en Hugging Face. Está afinado a partir de `knowledgator/EdgeCoder-31M`, un backbone de arquitectura DeBERTa-v2 con atención relativa desacoplada, y cuenta con 31,07 millones de parámetros. Su propósito es funcionar como guardrail de privacidad en pipelines de LLM y RAG, así como en tareas de anonimización de documentos y logs.

El modelo se entrena sobre `kalyan-ks/Robust-PII-Dataset`, un corpus en inglés con 48.000 instancias de entrenamiento repartidas en 65 dominios especializados y 33 tipos de documento, con una división 50% estadounidense y 50% internacional. Detecta 39 categorías unificadas de PII (79 etiquetas BIO) que cubren identificadores personales, de contacto, financieros, gubernamentales, clínicos y de credenciales. Su rasgo diferencial es el entrenamiento consciente de señuelos (decoys), que reduce el sobremarcado de texto benigno con apariencia de PII, como números de teléfono gratuitos, direcciones de oficina o correos `noreply@`.

La relevancia actual del modelo radica en su relación rendimiento/tamaño: con 31 millones de parámetros declara una puntuación PII-Detect de 94,36 en el conjunto de test de Robust PII Detect Bench, posicionándose según el autor en el puesto número 3 global y primero entre modelos por debajo de 100 millones de parámetros, por delante de detectores de PII de pesos abiertos de mayor tamaño. Su licencia MIT y su tamaño reducido lo hacen adecuado para inferencia local y en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (EdgeCoder-31M), transformer con atención relativa desacoplada |
| Parametros totales | 31.066.831 (31,07 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Inglés (etiqueta `language: en`; el Hub indica "no disponibles") |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Token classification (NER / detección de PII) |
| Número de etiquetas | 79 etiquetas BIO correspondientes a 39 categorías PII |
| Tamaño del repositorio | 0,1 GB |
| Dataset de entrenamiento | `kalyan-ks/Robust-PII-Dataset` (48.000 instancias, 65 dominios, 33 tipos de documento) |
| Modelo base | `knowledgator/EdgeCoder-31M` |

## Arquitectura y entrenamiento

El modelo emplea como backbone `knowledgator/EdgeCoder-31M`, una arquitectura DeBERTa-v2 con atención relativa desacoplada (disentangled attention) y 31 millones de parámetros, diseñada para inferencia rápida y con bajo consumo de memoria en entornos locales y de borde. Sobre esta base se aplica un ajuste fino para token classification con 39 categorías PII unificadas que se expanden a 79 etiquetas en esquema BIO.

El entrenamiento se realizó sobre `kalyan-ks/Robust-PII-Dataset`, un corpus en inglés con 48.000 instancias de entrenamiento, repartidas en 65 dominios especializados y 33 tipos de documento, con una composición del 50% de formato estadounidense y el 50% internacional. La innovación técnica destacada es el entrenamiento consciente de señuelos (decoy-aware training): el modelo ve durante el ajuste fragmentos de PII junto a señuelos contextuales (líneas de ayuda `1-800`, direcciones de oficina, correos `noreply@`, precios) y estructurales (números de identificación o tarjeta inválidos, códigos médicos, identificadores de pedido, versiones de software), de modo que aprende a distinguir PII real de texto con apariencia similar. No se documenta en la información disponible el uso de RLHF, DPO ni otros métodos de alineación, ni el número total de tokens de entrenamiento.

## Capacidades

- Detección de PII en texto en inglés mediante clasificación de tokens, con salida en 79 etiquetas BIO que cubren 39 categorías: datos personales, de contacto, financieros, gubernamentales, clínicos y credenciales.
- Cobertura de identificadores en formatos estadounidenses e internacionales (por ejemplo, SSN estadounidense, NINO británico, SIN canadiense, IBAN, códigos SWIFT/BIC, números de la seguridad social de distintos países).
- Resistencia al sobremarcado gracias al entrenamiento con señuelos: declarativamente mantiene una tasa de falsos positivos del 1,37% sobre entidades señuelo y del 1,80% sobre documentos limpios sin PII.
- Robustez multiformato: funciona en texto plano, conversaciones multiturno, notas clínicas, formularios, tablas y logs técnicos (JSON, SQL, logs de servidor).
- Integración como guardrail de privacidad en pipelines de LLM y RAG: puede aplicarse a prompts de usuario, fragmentos recuperados y salidas del modelo antes de que alcancen APIs externas o logs.
- Aptitud para anonimización de datasets y cumplimiento normativo (GDPR, HIPAA) en local, sin coste de API.
- No se documenta soporte de tool calling, razonamiento agéntico, visión, audio ni modo de pensamiento; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM y RAG: el modelo se ejecuta sobre los prompts de entrada, los fragmentos de documentos recuperados y las respuestas generadas para enmascarar PII antes de que el texto salga hacia APIs externas, sistemas de trazas o logs. Su bajo coste de inferencia (31M parámetros) permite intercalarlo en cada petición sin impacto apreciable de latencia.
- Redacción de notas clínicas y documentos médicos: se usa para eliminar nombres, identificadores de plan de salud, condiciones médicas, tipo de sangre y fechas de nacimiento de historiales y notas, manteniendo intactos códigos clínicos y métricas que no son PII.
- Saneamiento de conversaciones de soporte al cliente: procesa transcripciones multiturno para enmascarar correos, teléfonos, direcciones, números de tarjeta y números de cuenta sin borrar identificadores de ticket ni códigos de pedido.
- Anonimización de logs técnicos y payloads JSON/SQL: detecta IP, direcciones MAC, ID de dispositivo (IMEI, IMSI, ICCID), credenciales y correos dentro de trazas de servidor, bases de datos exportadas o registros de aplicaciones.
- Preparación de datasets para entrenamiento: se aplica sobre grandes volúmenes de texto en local para eliminar PII antes de usar esos datos en etapas de preentrenamiento o ajuste fino, reduciendo el riesgo legal de usar datos personales.
- Cumplimiento GDPR e HIPAA en flujos de analítica: actúa como filtro previo a la ingesta en sistemas de analítica o almacenes de datos, permitiendo mantener información de negocio (precios, identificadores internos, códigos de sistema) intacta mientras se retira la información personal.
- Enmascarado de formularios y tablas estructuradas: identifica campos de PII en documentos tabulares escaneados o exportados, útil en procesos de digitalización de archivos administrativos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el conjunto de test de Robust PII Detect Bench (5.000 instancias):

| Metrica | Valor |
|---|---|
| PII-Detect Score (Overall) | 94,36 |
| Char-F2 | 96,39 |
| Strict F1 | 89,11 |
| Macro F1 | 85,70 |
| Decoy FPR (Entity) | 1,37% |
| Clean Doc FPR | 1,80% |

El autor declara además una comparación con detectores de PII de pesos abiertos en la misma prueba, que se reproduce tal cual en la tabla siguiente (valores de PII-Detect Score, no verificados):

| Modelo | PII-Detect Score (declarado) |
|---|---|
| Robust-PII-Guard-Tiny | 94,36 |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| NVIDIA GLiNER-PII | 43,60 |

Según la model card, el modelo ocupa el puesto número 3 global en dicha prueba y el primero entre modelos con menos de 100 millones de parámetros, incluyendo una ventaja sobre `Robust-PII-Guard-Small` (68M).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,13 GB de pesos (31,07 M × 4 bytes) más el estado de activaciones; con un batch pequeño cabe holgadamente en menos de 1 GB. En FP16/BF16, unos 62 MB de pesos; en int8, aproximadamente 31 MB. Las cifras de contexto máximo no están disponibles, por lo que el pico de memoria de activaciones depende de la longitud de secuencia de entrada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo no requiere A100, H100 ni RTX 4090. Funciona en GPUs de consumo como RTX 3060, RTX 4060 o inferiores, y en GPUs integradas o CPU.
- Cabe en GPU de consumo y en CPU: con 31M de parámetros y un repositorio de 0,1 GB, es apto para portátiles, dispositivos de borde y servidores sin acelerador. El throughput y la latencia exactos no están disponibles en la información proporcionada.
- Opciones de despliegue: al ser un modelo transformers con pesos safetensors, se puede servir con la librería `transformers`, con TGI (Text Generation Inference, aunque el modelo es de clasificación, no de generación) o con frameworks de inferencia compatibles con ONNX; no se documenta soporte de GGUF ni de llama.cpp, y no hay confirmación de integración en Ollama.
- El pipeline de Hugging Face es `token-classification` y el modelo está marcado como `endpoints_compatible`, lo que permite desplegarlo en la inferencia gestionada de Hugging Face.

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en inglés; no se documenta capacidad multilingüe ni cobertura de PII en otros idiomas.
- La puntuación de 94,36 y las comparativas con otros detectores son declaraciones del autor no verificadas (`verified: false` en el model-index).
- El conjunto de test (5.000 instancias) pertenece al propio autor y al mismo dataset de entrenamiento, por lo que los resultados pueden no trasladarse a dominios o distribuciones fuera de esa muestra.
- Aunque el entrenamiento con señuelos reduce los falsos positivos, persiste una tasa de falsos positivos declarada del 1,37% sobre señuelos y del 1,80% sobre documentos limpios, lo que puede enmascarar información legítima en producción.
- La cobertura está limitada a las 39 categorías PII definidas; identificadores específicos de países o sectores no contemplados podrían no detectarse.
- Al ser un modelo de clasificación de tokens, no genera texto, no realiza razonamiento agéntico ni tool calling; debe combinarse con otros componentes para construir un sistema completo de enmascarado.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero no exime del cumplimiento normativo de protección de datos (GDPR, HIPAA y similares) en el tratamiento efectivo de la información.
- No hay documentación disponible sobre el sesgo del modelo en función de género, etnia, nacionalidad u otras variables demográficas, ni sobre la longitud máxima de entrada soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base: https://huggingface.co/knowledgator/EdgeCoder-31M
