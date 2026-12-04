# changh95/laya

## Resumen

Laya es un modelo de decisión no autorregresivo, etiquetado como "System 1", desarrollado por Convai Innovations. A diferencia de los modelos generativos, no produce texto: recibe un estado (un texto, un correo, un ticket, un objeto JSON o una conversación) junto con preguntas tipadas (elección entre opciones etiquetadas, una puntuación ordinal o un sí/no denominado "noul") y devuelve respuestas tipadas con probabilidades calibradas por temperatura en un único paso hacia delante.

El repositorio `changh95/laya` es un port de terceros de los checkpoints clásicos de `convaiinnovations/laya` para hardware Tenstorrent p150, empaquetado con tt-model-manager 0.1.0. Los pesos son los originales sin modificar: un encoder ModernBERT de 28 capas y 1024 de anchura (perfil inglés, 421M de parámetros) o un mmBERT-base de 22 capas y 768 de anchura (perfil multilingüe, 322M), más una cabeza de decisión de 2 capas que puntúa un marcador de máscara por cada opción, junto con una cabeza de acción.

Su relevancia radica en que ofrece clasificación y enrutamiento estructurado con probabilidades calibradas y una puerta de abstención opcional, sin generación de texto, lo que reduce latencia y alucinación en tareas de triaje. El modelo se ejecuta íntegramente como un megakernel sobre la rejilla de 12 x 10 Tensix del p150, con pesos en bfloat16 transmitidos desde DRAM una vez por lanzamiento para hasta 20 teselas de fila (640 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (28 capas, 1024 de anchura) o mmBERT-base (22 capas, 768 de anchura) con cabeza de decisión de 2 capas y cabeza de acción |
| Parametros totales | 421M (perfil inglés y typed-decisions); 322M (perfil multilingüe) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por pregunta por defecto; 8.192 con LAYA_MAX_LEN en la ruta tt-nn más lenta |
| Tipos de cuantizacion | bfloat16 en dispositivo; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (perfiles english y typed-decisions); más de 100 idiomas en el perfil multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de `convaiinnovations/laya` (commit 246177e5cb70334c9831c0730864a93c836aac8f), servidos mediante contenedor Docker; no se especifica el formato de fichero |
| Hardware objetivo | Tenstorrent p150 (rejilla Tensix 12 x 10) |
| Pipeline | text-classification |
| Tamaño del repo | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura combina un encoder transformer bidireccional estilo ModernBERT con una cabeza de decisión que puntúa un único marcador de máscara por opción. Cada pregunta se serializa como una secuencia `[CLS] question [SEP] [MASK] option ... [SEP] state [SEP]`, de modo que todas las preguntas de una petición, y las de peticiones concurrentes, comparten lanzamientos en dispositivo. El modelo no genera texto en ningún momento: la decodificación de respuestas (temperaturas, campos de confianza y la puerta de abstención `min_confidence`, opcional) se ejecuta en CPU anfitriona siguiendo el runtime oficial laya 0.5.8.

En el p150, las 28 capas del encoder, la normalización final y la cabeza de decisión se ejecutan como un único megakernel, con el puntuador de máscara como operaciones tt-nn dentro de la misma traza. La tokenización y el renderizado de preguntas corren en CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; la model card remite al artículo de los autores, "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities" (Preprints 2026), como referencia del trabajo original.

## Capacidades

- Decisión tipada no autorregresiva: elección entre opciones etiquetadas, puntuación ordinal y respuesta sí/no ("noul") con probabilidades calibradas por temperatura.
- Clasificación estructurada de documentos de hasta 512 tokens por pregunta (8.192 con LAYA_MAX_LEN).
- Entrada de estado heterogénea: cadena de texto, objeto JSON o lista de conversación.
- Procesamiento por lotes mediante `POST /v1/systemone/batch`, que acepta una lista de estados y devuelve resultados más `total_usage`.
- Puerta de abstención opcional (`min_confidence`) para descartar respuestas de baja confianza.
- Multilingüismo en el perfil `multilingual` (mmBERT-base, más de 100 idiomas).
- Servidor HTTP propio compatible con clientes de `laya-serve` y TypeSafe Jev; endpoints `/v1/systemone`, `/predict`, `/predict_batch`, `/health` e `/info`.
- API Python (`tt_laya.api.Laya` con `predict` y `predict_batch`).
- No soporta generación de texto, tool calling ni razonamiento multi-paso en el sentido de los modelos generativos.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el asunto y el cuerpo del ticket como estado y responde a preguntas de elección (departamento), puntuación (urgencia) y sí/no (riesgo de baja), todo en un paso hacia delante y con probabilidades calibradas para priorizar la cola.
- Enrutamiento de correo entrante: clasificación del mensaje en categorías predefinidas mediante preguntas de elección, adecuada por su latencia baja y su ventana de 512 tokens por pregunta.
- Guardrails y moderación: preguntas de sí/no sobre el contenido permiten filtrar mensajes con umbrales de confianza explícitos y abstención cuando el modelo no está seguro.
- Clasificación estructurada de documentos: extracción de decisiones sobre objetos JSON (por ejemplo, validación de campos de una factura) sin generar texto libre.
- Análisis de conversaciones: el estado puede ser una lista de turnos, lo que permite evaluar intención, sentimiento ordinal o riesgo en diálogos de atención al cliente.
- Despliegue como servidor compatible con `laya-serve`: sustitución directa en arquitecturas existentes que ya consumen `POST /v1/systemone`, sin cambios en el cliente.
- Procesamiento por lotes de grandes volúmenes: el endpoint `/v1/systemone/batch` agrupa estados y devuelve el uso total, útil para reetiquetado o auditoría masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150; no se documenta soporte para GPU convencionales.
- Espacio en disco: aproximadamente 2,5 GB libres para los tres checkpoints, además de la imagen del contenedor.
- Despliegue: `tt serve changh95/laya` (Tenstorrent CLI) o `tt-model serve changh95/laya`; requiere Docker.
- El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Servidor HTTP en el puerto 20000 (o el siguiente libre).
- No se dispone de datos de latencia ni de throughput medidos.
- No cabe en GPU de consumo: el modelo está empaquetado exclusivamente para la rejilla Tensix del p150.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya (este port) | 421M / 322M | 512 tokens por pregunta (8.192 con LAYA_MAX_LEN) | Decisión tipada no autorregresiva con probabilidades calibradas | Apache 2.0 | Solo Tenstorrent p150 |
| convaiinnovations/laya | 421M / 322M | 512 tokens por pregunta | Igual, runtime oficial en CPU/GPU | Apache 2.0 | Hugging Face y paquete `laya` |
| Modelos de clasificación tipo ModernBERT | ~400M | hasta 8.192 tokens | Clasificación de secuencia única | Apache 2.0 | GPU y CPU convencionales |

La comparativa con alternativas generativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde a preguntas tipadas predefinidas.
- Dependencia de hardware: requiere una Tenstorrent p150; no se documenta ejecución en GPU de consumo ni en CPU.
- Ventana por defecto de 512 tokens por pregunta; ampliarla a 8.192 activa una ruta tt-nn más lenta.
- El servidor expone la API propia del modelo, no una API compatible con OpenAI; los clientes deben adaptarse al esquema `/v1/systemone`.
- Es un port de terceros no afiliado ni respaldado por Convai Innovations ni por Embedding Space.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de robustez en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe citarse el trabajo de los autores originales.
- El primer arranque exige compilación de kernels, lo que retrasa la disponibilidad del servicio varios minutos.

## Enlaces

- Repositorio del port: https://huggingface.co/changh95/laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Paquete Python oficial: https://pypi.org/project/laya/
- Código oficial: https://github.com/NandhaKishorM/laya
- Artículo de referencia: https://doi.org/10.20944/preprints202611.0781.v1
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
