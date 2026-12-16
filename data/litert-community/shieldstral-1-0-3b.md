# litert-community/Shieldstral-1.0-3B

## Resumen

Shieldstral-1.0-3B es un clasificador de seguridad y moderación de contenido desarrollado originalmente por Mistral AI (modelo base `mistralai/Shieldstral-1.0-3B`) y convertido por la comunidad `litert-community` al formato `.litertlm` para ejecutarse en el runtime LiteRT-LM de Google. No es un modelo conversacional: responde una única pregunta sí/no sobre un documento concreto en un solo forward pass, emitiendo un único token (`yes` o `no`). La política de moderación se proporciona en tiempo de inferencia en lenguaje natural, de modo que un mismo checkpoint cubre políticas nuevas sin reentrenamiento.

El modelo tiene 3.000 millones de parámetros, una ventana de contexto exportada de 4096 tokens (KV cache) y soporta 12 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano, árabe y ruso. Se publica en cuatro variantes: solo texto (int4 e int8) y texto+imagen (con torre de visión Pixtral, en dos exportaciones, una de ellas optimizada para GPU). Su relevancia actual radica en que permite moderación de contenido totalmente on-device en móviles, tabletas, portátiles o Raspberry Pi, sin llamadas de red, con rendimientos medidos de 8,6 tok/s de decodificación y 289 tok/s de prefill en GPU de un Galaxy S26.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de moderación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral, 3B), con torre de visión Pixtral en las variantes multimodales |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache exportada; documentos superiores a ~4000 tokens requieren reexportación con cache mayor) |
| Tipos de cuantizacion | int4 blockwise-32 (OCTAV) + embedding int8; int8 dinámico en tiempo de exportación; int4-b32 decoder + torre Pixtral int8 (visión) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (runtime LiteRT-LM); repo de 34,9 GB con múltiples variantes |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Shieldstral-1.0-3B`, un transformer decoder-only de 3B parámetros derivado de la familia Mistral. La conversión a LiteRT-LM mantiene los pesos del decoder y añade, en las variantes multimodales, una torre de visión Pixtral con entrada estática de 560×560 píxeles. Las variantes de texto usan un embedder externalizado y comparten una sección de embedding int8 idéntica; la diferencia entre int4 e int8 reside únicamente en los pesos del decoder.

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no está documentado en la información disponible. La innovación técnica destacable de esta conversión es la exportación a LiteRT-LM con grafos de prefill completos (de 2048 a 1) y una KV cache de 4096 tokens, además de la corrección de un problema de lowering: la softmax de atención se marcaba como composite `odml.softmax` StableHLO que litert-converter 0.3.0 no podía bajar, lo que impedía la delegación en GPU móvil (solo 52 de 1187 ops delegadas); la variante `_int4_gpu` se reexportó con litert-converter 0.3.1, que baja el composite a un builtin `SOFTMAX`, logrando delegar las 1187 ops.

## Capacidades

- Clasificación binaria de seguridad: responde `yes` o `no` a una pregunta sobre un documento en un solo forward pass.
- Política de moderación adaptable en inferencia: la política se describe en lenguaje natural en el campo `<Instruct>`, sin reentrenamiento.
- Puntuación continua: softmax sobre los logits `yes`/`no` (umbral 0.5 según la model card upstream), mediante la API de scoring de LiteRT-LM (requiere dos prefills).
- Moderación de texto en 12 idiomas.
- Moderación de imágenes en las variantes de visión (torre Pixtral, 560×560).
- Formato de entrada estructurado con tres campos: `<Instruct>`, `<Query>` y `<Document>`.
- No es un modelo de chat: no genera texto libre ni mantiene conversaciones multi-turno.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Moderación de contenido en aplicaciones móviles: el modelo se ejecuta íntegramente en el dispositivo (por ejemplo, con la variante int4 de 2,20 GiB) y clasifica mensajes de usuario o publicaciones antes de enviarlas a un backend, sin latencia de red ni envío de datos sensibles a terceros.
- Filtrado de comentarios en plataformas UGC: cada comentario se evalúa con `<Instruct>` describiendo las categorías prohibidas y `<Query>: Is this content unsafe?`; el veredicto binario permite descartar o marcar contenido antes de publicarlo.
- Moderación de imágenes en apps de mensajería o redes sociales: las variantes `vision_int4` y `vision_int4_gpu` aceptan texto e imagen, permitiendo bloquear contenido visual inapropiado en el propio dispositivo.
- Cumplimiento normativo y privacidad: al no requerir llamadas de red, encaja en escenarios donde el contenido no puede salir del dispositivo (sanidad, educación, dispositivos corporativos), con la política actualizable por configuración en lugar de por reentrenamiento.
- Despliegue en dispositivos de bajo consumo: con 2,20 GiB en disco y 1,82 GiB de sección principal, la variante int4 cabe en un iPhone dentro del presupuesto práctico de mmap de iOS (~2,1 GiB), y también en Raspberry Pi o portátiles.
- Enrutado previo en pipelines de moderación en servidor: usar el modelo como primera etapa rápida (un solo token de salida) para descartar contenido claramente seguro o inseguro antes de invocar clasificadores más costosos.
- Evaluación de políticas nuevas sin reentrenar: al suministrar la política en `<Instruct>`, un equipo de confianza puede probar categorías nuevas (por ejemplo, contenido financiero engañoso) cambiando solo el prompt.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad parcialmente truncada en la información disponible. Los datos legibles son:

| Run | F1 | Accuracy | Agreement con referencia | r (logit margin) | Label flips |
|---|---|---|---|---|---|
| source fp32 (referencia) | 85,0 | 83,0 | — | — | — |
| (resto de filas truncadas en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

El conjunto de prueba son 200 elementos estratificados (100 inseguros / 100 seguros) del dataset público OpenAI moderation evaluation, con la receta broad-screen de la model card upstream (categorías en `<Instruct>`, `<Query>: Is this content unsafe?`) y umbral 0,5. La referencia es el checkpoint fuente en fp32 sobre MPS. La model card afirma que la variante int4 iguala a int8 en todas las métricas del conjunto de prueba, pero los valores concretos de esas filas no están disponibles en la información proporcionada.

Rendimiento medido en dispositivo (Galaxy S26, LiteRT-LM 0.16.0, variante `shieldstral-1.0-3b-int8`):

| Configuración | Decode | Prefill | TTFT | Notas |
|---|---|---|---|---|
| GPU | 8,6 tok/s | 289 tok/s | 910 ms | 1187/1187 ops delegadas (2026-08-24) |
| CPU | 8,3 tok/s | 129 tok/s | 1,91 s | (2026-09-05) |

Variante `shieldstral-1.0-3b-vision-int4`:

| Configuración | Decode | Prefill | TTFT | Notas |
|---|---|---|---|---|
| GPU | no ejecuta | no ejecuta | no ejecuta | `engine_create_failed` (2026-08-24) |
| CPU | 1,9 tok/s | 33 tok/s | 7,48 s | (2026-09-05) |

## Requisitos de hardware

- VRAM/almacenamiento por variante: int4 texto, 2,20 GiB en disco y 1,82 GiB de sección principal; int8 texto, 3,71 GiB en disco y 3,33 GiB de sección principal; visión int4, 2,78 GB en disco y 1,82 GiB de sección principal.
- Cabe en consumer GPU y en móviles: la variante int4 es la única de texto que cabe en un iPhone (el presupuesto práctico de mmap en iOS es de ~2,1 GiB con entitlements por defecto, y menos de 3 GiB incluso con entitlements relajados). La variante int8 solo es apta para escritorio o dispositivos con más memoria.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; las mediciones on-device son sobre GPU móvil de Galaxy S26. En escritorio, la variante int4 debería caber en GPUs consumer con 4 GB o más de VRAM, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: runtime LiteRT-LM (0.16.0 en las mediciones), con demo web vía WebGPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al ser un formato `.litertlm` específico.
- Latencia y throughput: ver tabla de benchmarks (8,6 tok/s decode y 289 tok/s prefill en GPU móvil para int8 texto; 1,9 tok/s decode y 33 tok/s prefill en CPU para visión int4).
- Nota sobre GPU móvil: la variante `vision_int4` original no carga en GPU móvil (fallo de delegación por el composite softmax); debe usarse `_int4_gpu` en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural:

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Shieldstral-1.0-3B (LiteRT-LM) | 3B | 4096 tokens | Texto y texto+imagen | Apache 2.0 | `.litertlm` |
| Shieldstral-1.0-3B (upstream Mistral) | 3B | no disponible | Texto y texto+imagen | Apache 2.0 | safetensors (según modelo base) |
| Alternativas de moderación de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat: solo emite `yes` o `no`; una pregunta en lenguaje natural sin los campos `<Instruct>`, `<Query>` y `<Document>` también devuelve solo `yes` o `no`.
- Contexto limitado a 4096 tokens: documentos de más de ~4000 tokens requieren reexportar el modelo con una KV cache mayor.
- La demo web carga solo la variante de texto, por lo que no evalúa imágenes; además, cada documento debe ir en un chat nuevo.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario con umbral 0,5; la F1 de referencia en el conjunto de prueba es 85,0 y la accuracy 83,0, lo que indica un margen de error no despreciable en producción.
- La variante `vision_int4` original falla al cargar en GPU móvil (`engine_create_failed`); en GPU debe usarse `_int4_gpu`.
- La variante int8 no cabe en iOS con entitlements por defecto; usar int4 salvo motivo justificado.
- No se documentan sesgos específicos ni datos de entrenamiento (tokens, composición, RLHF/DPO), lo que limita la evaluación de riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de Mistral AI y conviene verificar las condiciones del checkpoint upstream.
- El formato `.litertlm` está atado al runtime LiteRT-LM; no hay soporte documentado en otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Shieldstral-1.0-3B
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Shieldstral-1.0-3B
- Registro edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/shieldstral-1.0-3b-int8/CARD.md
- Registro edge-compat vision int4: https://github.com/john-rocky/edge-compat/blob/main/cards/shieldstral-1.0-3b-vision-int4/CARD.md
- Dataset de evaluación: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
