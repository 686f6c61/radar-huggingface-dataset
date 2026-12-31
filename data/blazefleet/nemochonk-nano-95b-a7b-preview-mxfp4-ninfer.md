# blazefleet/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer es un artefacto cuantizado en MXFP4 del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado conjuntamente por Mistral AI y NVIDIA. El repositorio lo publica el usuario `blazefleet` y su objetivo es empaquetar una conversión verificada mediante la herramienta NInfer-all v4 junto con los ficheros de metadatos oficiales sin modificar (`tekken.json`, `params.json` y `LICENSE.md`), destinado a la verificación de identidad de checkpoints en nodos BlazeFleet.

El modelo base es un Mixture-of-Experts con 95.000 millones de parámetros totales y 7.000 millones activos por token (de ahí la nomenclatura 95B-A7B), con soporte de entrada de imagen y texto. La cuantización MXFP4 reduce el peso del checkpoint a 61,1 GB, haciendo viable su despliegue en entornos con GPUs de centro de datos. Se trata de un artefacto de vista previa (Preview) publicado el 31 de diciembre de 2026, por lo que todavía no hay datos publicados de idiomas soportados ni resultados de benchmarks.

La relevancia de esta ficha radica en que permite evaluar el artefacto cuantizado con la información disponible en el repositorio, advirtiendo de las carencias documentales (sin datos de idiomas, rendimiento ni benchmarks) y de la licencia específica Mistral 5 Ecosystem Open-Weight License, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text, familia Mistral/Nemochonk |
| Parametros totales | 95B (95.000 millones, aprox.) |
| Parametros activos | 7B (7.000 millones, aprox.) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato NInfer, cuantizacion NInfer-all v4) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`LICENSE.md`) |
| Formato de pesos | `.ninfer` (artefacto NInfer-all v4, 61.109.582.336 bytes), con metadatos oficiales `tekken.json`, `params.json` y `LICENSE.md` |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un modelo de lenguaje y visión de arquitectura Mixture-of-Experts con 95B de parámetros totales y 7B activos por token. La familia "Nemochonk" y la etiqueta `mistral` indican que procede de la línea de modelos de Mistral AI en colaboración con NVIDIA, aunque la model card del repositorio no detalla la arquitectura interna (disposición de expertos, uso de attention linear, decodificación especulativa ni política de routing).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO) o instrucción aplicadas. Tampoco se detalla si el entrenamiento multimodal se realizó de extremo a extremo o mediante adaptadores. La única información técnica concreta sobre esta versión es el proceso de cuantización: conversión a MXFP4 mediante NInfer-all v4 (commit `07fe9844b738b1934bb3eb2b78849495efb70b8f`), que produce un artefacto de 61,1 GB con SHA-256 `338618b4d8ea0ba27971d6a056d34973370f1146a64d50aefc6ea2430c1f4792`, empaquetado junto a los ficheros `tekken.json` y `params.json` oficiales de Mistral AI.

## Capacidades

- Procesamiento de imagen y texto (pipeline `image-text-to-text`): el modelo acepta entradas de imagen junto a texto descriptivo.
- Generación de texto y razonamiento multilingüe: no hay datos confirmados de idiomas en el repositorio.
- Conversación multi-turno e instrucciones: presumiblemente soportado por el formato de chat si `tekken.json` y `params.json` lo habilitan, aunque no se documenta explícitamente.
- Capacidades de agentes, function calling y tool use: no disponibles/ no documentadas en la model card.
- Razonamiento de múltiples pasos y modos de "thinking": no documentados; las etiquetas think no aparecen en la información disponible.
- Razonamiento visual (VQA, OCR, descripción de imágenes): inferido del pipeline `image-text-to-text`, sin benchmarks que lo confirmen.
- Cuantización MXFP4: ejecutable en GPUs CUDA mediante la librería `ninfer` (tag `cuda`).

## Casos de uso

- Evaluación de cuantizaciones en pipelines de compresión: investigadores que comparan el artefacto MXFP4 (61,1 GB) frente al checkpoint BF16 para medir pérdida de calidad, ya que el repositorio aporta hash SHA-256 y metadatos oficiales verificables.
- Verificación de integridad de checkpoints en infraestructura distribuida: el propósito declarado del repositorio es la identidad de nodos BlazeFleet, con `tekken.json` y `params.json` sin modificar, útil para auditorías de supply chain de modelos.
- Despliegue económico de un MoE de 95B en GPUs de centro de datos: al activar solo 7B de parámetros por token, el coste de inferencia es cercano al de un modelo de 7B, y MXFP4 reduce el peso a 61 GB, encajando en 2×A100 80 GB o 1×H100 80 GB suponiendo que exista soporte de NInfer para esa configuración.
- Asistentes multimodales para análisis de documentos e imágenes: el pipeline `image-text-to-text` permite descripción de capturas, extracción de información de documentos escaneados y Q&A sobre figuras, aunque sin benchmarks publicados la calidad real es una incógnita.
- Prototipado de agentes conversacionales en entornos controlados: si `params.json` define ventana de contexto y plantilla de chat, el modelo puede usarse como base para pruebas de chatbots; primero habría que verificar el soporte de tool calling (no documentado).
- Investigación académica sobre cuantización MoE: el modelo permite estudiar cómo afecta MXFP4 a la perplejidad y a tareas visuales en una arquitectura de expertos, dado que la conversión está trazada a commits concretos.
- Pruebas de compatibilidad con el runtime NInfer: desarrolladores que integran NInfer-all v4 pueden usar este artefacto como referencia de formato `.ninfer` para validar decodificadores y carga de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 61,1 GB en disco; en memoria de GPU suele requerir al menos esa cifra más margen para KV cache y activaciones (estimación aproximada de 65-75 GB para contexto moderado; no confirmada).
- GPU recomendadas: H100 80 GB (una unidad), 2×A100 80 GB, o futuro H200/B200 si NInfer los soporta; el tag `cuda` indica dependencia de CUDA.
- GPU consumer: improbable en GPUs de 24 GB (RTX 4090/3090) porque el artefacto completo no entra; se requiere al menos una GPU de 80 GB o partición multi-GPU. No hay datos sobre posible offload a CPU.
- Opciones de despliegue: librería `ninfer` (NInfer-all v4, la única oficialmente soportada según la model card). vLLM, llama.cpp, Ollama o TGI no se mencionan ni se confirma compatibilidad con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / artefacto | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer (este) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | `.ninfer` MXFP4 (61,1 GB) | Hugging Face (blazefleet) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | pesos originales (BF16 presumiblemente) | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | `.ninfer` MXFP4 | Hugging Face (WaveCut) |
| Otros MoE de ~100B totales con ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los tres artefactos derivados del mismo modelo base disponibles en Hugging Face; la única diferencia documentada entre ellos es el origen de la conversión (blazefleet reempaqueta la conversión de WaveCut añadiendo los metadatos oficiales de Mistral AI). No se dispone de datos de benchmarks ni de contexto para comparar contra modelos de la competencia.

## Limitaciones y advertencias

- Información incompleta: la model card no documenta longitud de contexto, idiomas, benchmarks, datos de entrenamiento ni capacidades de tool calling; cualquier uso en producción requeriría verificar estos extremos en el repositorio del modelo base.
- Sesgos: no hay información disponible sobre sesgos demográficos, culturales o lingüísticos del modelo base.
- Riesgo de alucinación: no está evaluado en esta versión cuantizada; MXFP4 puede introducir degradación adicional frente al checkpoint BF16.
- La cuantización MXFP4 es agresiva (4 bits): en arquitecturas MoE puede afectar de manera no trivial a la selección de expertos y a la calidad perceptual en tareas de visión; no se aporta evaluación de degradación.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License no equivale a Apache 2.0; hay que revisar `LICENSE.md` para restricciones de uso comercial, redistribución y cláusulas de atribución/ecosistema antes de desplegar.
- Compatibilidad limitada: el formato `.ninfer` solo es carga con la librería `ninfer`; no hay confirmación de convertidores a GGUF, vLLM u Ollama, lo que restringe portabilidad.
- Sin soporte comunitario: 0 descargas y 0 likes en el repositorio, por lo que no hay validación independiente del artefacto más allá del SHA-256 publicado.
- Modelo "Preview": la propia nomenclatura indica una vista previa no estable, sujeta a cambios de pesos y de licencia.
- Repositorio orientado a verificación de identidad: no incluye instrucciones de uso de ejemplo ni scripts de inferencia; se asume que el usuario tiene acceso al procedimiento de NInfer-all.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blazefleet/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión original NInfer-all: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Repositorio de la herramienta NInfer-all: https://github.com/iamwavecut/ninfer-all
- Licencia: `LICENSE.md` incluido en el repositorio (Mistral 5 Ecosystem Open-Weight License).
