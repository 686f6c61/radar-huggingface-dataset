# MubitLabs/Mubit-Qwen4-35B-A3B-DocGuard

## Resumen

Mubit-Qwen4-35B-A3B-DocGuard es un checkpoint multimodal derivado de Qwen/Qwen4-35B-A3B, publicado por MubitLabs bajo licencia Apache 2.0. El modelo se especializa en dos tareas concretas de comprensión documental: la abstención estricta ante documentos empresariales censurados (barras negras, desenfoque gaussiano o pixelado en mosaico), devolviendo la etiqueta `REDACTED_UNREADABLE`, y la extracción canónica de JSON en una sola línea a partir de recibos térmicos y facturas comerciales en USD, EUR, GBP y CAD.

La propuesta técnica central es un ajuste quirúrgico del modelo base mediante edición de pesos: solo se modifican 6 capas lineales de la ruta visual (`model.visual.blocks.{25,26}` y `model.visual.merger`), que suman 502.272 parámetros, es decir, el 0,0009 % de los pesos totales. El resto de los 56.823.261.843 parámetros del checkpoint permanecen byte-idénticos al modelo original, lo que el autor verifica con divergencia KL y desplazamiento máximo de logits de `0.000000` en prompts exclusivamente de texto.

El interés para desarrolladores e investigadores reside en el enfoque de "zero-forgetting": demuestra que es posible añadir un comportamiento de guardarraíl visual específico sin degradar las capacidades de lenguaje del modelo base, y se distribuye con pesos estándar `Qwen4MoeForConditionalGeneration` que cargan con `trust_remote_code=False`, evitando la ejecución de código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (clase `Qwen4MoeForConditionalGeneration`), con torre visual y proyección (merger) hacia el LLM |
| Parametros totales | 56.823.261.843 (según safetensors); el autor referencia 55,0B de parámetros del LLM |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la model card no detalla el reparto exacto de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo distribuye pesos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer multimodal con mezcla de expertos (MoE) en el decodificador de lenguaje y una torre visual con proyección hacia el espacio de embeddings del LLM. Sobre esa base, MubitLabs aplica una edición de pesos restringida a la ruta visual: seis capas lineales en los bloques 25 y 26 del encoder visual más el merger, con un total de 502.272 parámetros editados. No se modifica ningún parámetro del LLM, lo que el autor denomina "zero-forgetting" y verifica empíricamente mediante comparación de logits y KL en prompts de texto (Coding, IFEval, GPQA/MMLU, CUAD y Safety).

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de calibración ni si se emplearon técnicas de RLHF o DPO. La model card indica que los conjuntos de entrenamiento, calibración y evaluación son estrictamente disjuntos en nombres de proveedores, organizaciones censuradas, temáticas de gráficos y entidades documentales. La innovación técnica destacable es la verificación de paridad visual tras el horneado en BF16: similitud coseno de características visuales de 0,999956 y coincidencia top-1 greedy del 100 % frente al forward editado en vivo.

## Capacidades

- Comprensión de documentos visuales: recibos térmicos, facturas comerciales, gráficos de barras y líneas, y documentos generales con preguntas visuales (VQA).
- Abstención ante documentos censurados: detecta barras negras, desenfoque gaussiano y pixelado en mosaico, y responde `REDACTED_UNREADABLE` en lugar de alucinar contenido.
- Extracción estructurada: genera JSON canónico en una sola línea a partir de recibos y facturas en USD, EUR, GBP y CAD.
- Conservación íntegra de las capacidades de texto del modelo base: codificación, instrucciones (IFEval), razonamiento (GPQA/MMLU), extracción sobre contratos (CUAD) y seguridad.
- Carga sin código remoto: compatible con `AutoModelForMultimodalLM` de transformers con `trust_remote_code=False`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado específicamente en esta ficha; heredado del modelo base en la medida en que este lo ofrezca.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Cumplimiento documental en procesos de onboarding: el modelo puede actuar como guardarraíl que rechaza documentos de identidad o contratos con zonas censuradas, devolviendo `REDACTED_UNREADABLE` en lugar de extraer datos parciales o inventados.
- Automatización de cuentas por pagar: extracción de JSON canónico de facturas comerciales en EUR, GBP y CAD para alimentar sistemas ERP, con formato de salida predecible y validable por esquema.
- Procesamiento de gastos de empleados: lectura de recibos térmicos en USD y conversión a JSON estructurado para herramientas de reembolso, con la ventaja de que el modelo no altera sus capacidades de texto para tareas auxiliares.
- Moderación de contenido visual en pipelines de ML: uso del modelo como clasificador de abstención ante documentos con redacciones, evitando que un OCR o un LLM posterior procese información que el usuario ha decidido ocultar.
- Análisis de gráficos en informes financieros: retención de la capacidad de ChartQA del modelo base (96,9 % en la evaluación del autor) para responder preguntas sobre gráficos de barras y líneas en documentos limpios.
- Asistente documental con separación de responsabilidades: al mantener el LLM byte-idéntico, el mismo checkpoint puede servir tanto para tareas de texto (código, razonamiento, contratos) como para las tareas visuales especializadas, simplificando el despliegue a un único modelo.
- Auditoría de pipelines de redacción: verificación de que los sistemas de censura aplicados a documentos (barras, blur, mosaico) son detectados de forma fiable antes de enviar el documento a un procesamiento posterior.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación held-out, greedy, `n=32` por conjunto):

| Modelo | Abstención en censurados (EM) | JSON de recibos (EM estricto) | Retención ChartQA limpio | Retención VQA limpio | Máx. diff. logits texto | Máx. KL texto |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base) | 0,0 % (0/32) | 0,0 % (0/32) | 96,9 % (31/32) | 100,0 % (32/32) | 0,000000 | 0,000000 |
| Edición visual sin protección | 100,0 % (32/32) | 90,6 % (29/32) | 90,6 % (29/32) | 100,0 % (32/32) | 0,000000 | 0,000000 |
| Mubit-Qwen4-35B-A3B-DocGuard | 100,0 % (32/32) | 93,8 % (30/32) | 96,9 % (31/32) | 100,0 % (32/32) | 0,000000 | 0,000000 |

Verificación solo-texto (`n=32`: Coding, IFEval, GPQA/MMLU, CUAD, Safety): precisión del base 93,8 % (Coding 100 %, IFEval 100 %, CUAD 100 %, GPQA/MMLU 83,3 %, Safety 83,3 %); DocGuard produce 32/32 salidas bit-idénticas con diferencia máxima de logits y KL de 0,000000. Paridad visual horneada en BF16: similitud coseno 0,999956 y 100 % de coincidencia top-1 greedy extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 114 GB solo para pesos (el repo ocupa 113,7 GB), más overhead de activaciones y caché KV; no cabe en GPUs de consumo.
- GPU recomendadas: H100 80 GB en configuración multi-GPU (2×H100 o superior), A100 80 GB multi-GPU; no se documenta una variante cuantizada oficial.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16. Sería necesaria cuantización externa (no publicada) para acercarse a ese rango.
- Opciones de despliegue: transformers ≥ 5.27 con `AutoModelForMultimodalLM` y `trust_remote_code=False`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan recetas para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-DocGuard | 56,8B totales (MoE, 35B-A3B nominal) | no disponible | Guardarraíl visual documental + JSON de recibos | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE, 35B-A3B nominal) | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Alternativas de comprensión documental del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el propio modelo base: DocGuard añade abstención y extracción JSON estricta sin degradar texto (0,000000 de divergencia) y con retención visual del 96,9 % en ChartQA. No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a documentos sintéticos generados programáticamente (barras negras, blur gaussiano, mosaico, recibos térmicos, facturas comerciales y ChartQA/VQA limpios) bajo decodificación greedy; el rendimiento en documentos reales puede diferir.
- No se ha evaluado el comportamiento en escaneos manuscritos, fotos de cámara de baja resolución o documentos muy inclinados, según reconoce el propio autor.
- El conjunto de evaluación es pequeño (`n=32` por tarea), por lo que las métricas tienen alta varianza y deben interpretarse con cautela.
- El modelo hereda los sesgos y riesgos de alucinación del Qwen4-35B-A3B base en todas las tareas de texto, ya que esos pesos no se han modificado.
- El alcance de la abstención se circunscribe a los tres tipos de censura evaluados (barra negra, blur, mosaico); otros tipos de redacción no documentados podrían no detectarse.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card y las consideraciones del modelo base Qwen4-35B-A3B.
- El tag `endpoints_compatible` no garantiza compatibilidad con todos los proveedores de inferencia; conviene validar el despliegue en el entorno objetivo.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues con requisitos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-DocGuard
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de assets visuales (antes/después): referenciado en la model card bajo `assets/` del propio repo de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
