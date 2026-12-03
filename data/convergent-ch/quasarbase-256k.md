# Convergent-ch/QuasarBase-256K

## Resumen

QuasarBase-256K es un modelo de lenguaje de tipo base, desarrollado por Convergent, con tan solo 252.864 parámetros. Se trata de un modelo byte-level (sin tokenizador) entrenado sobre 10.000 millones de bytes de texto en inglés, alemán, código, matemáticas, ajedrez, datos estructurados y lógica. No es un chatbot ni un asistente: su función es servir como plantilla para fine-tuning específico de tareas en prácticamente cualquier dispositivo, incluidos portátiles y GPUs de gama baja.

El modelo emplea una arquitectura decoder de estilo Llama con 5 capas, anchura 64, 4 cabezas de atención y MLP SwiGLU de 160 unidades, con un vocabulario de 260 tokens byte-level (los 256 bytes más BOS, EOS, SEP y PAD). Su ventana de contexto es de 512 bytes. La relación de tokens por parámetro es de aproximadamente 40.000, muy por encima del ratio Chinchilla de ~20, lo que refleja una decisión deliberada: para modelos de este tamaño el coste de entrenamiento es despreciable y los tokens extra mejoran la calidad sin coste en inferencia.

La relevancia de este modelo reside en su extrema ligereza y en su enfoque como base para fine-tuning: cabe en cualquier dispositivo, se entrena en unas 2,3 horas en una RTX 3060 Ti y permite obtener mejoras medibles en tareas como análisis de sentimiento, clasificación de intenciones o aritmética tras un ajuste corto. Su licencia Apache 2.0 facilita su uso comercial y su modificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU MLP, embedding de entrada/salida atado) |
| Parámetros totales | 252.864 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 bytes |
| Tipos de cuantización | No disponible (el modelo es tiny; se distribuye en safetensors y .pt) |
| Idiomas soportados | Inglés, alemán (entrenado además en código, matemáticas, ajedrez, datos estructurados y lógica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, .pt (PyTorch) |

## Arquitectura y entrenamiento

QuasarBase-256K es un transformer decoder de estilo Llama con 5 capas, anchura 64, 4 cabezas de atención y MLP SwiGLU de 160 unidades. Usa RMSNorm, rotary position embeddings (RoPE) y embedding de entrada/salida atado. El vocabulario es byte-level de 260 tokens: los 256 bytes posibles más BOS (256), EOS (257), SEP (258) y PAD (259). Esto elimina la necesidad de tokenizador y permite codificar cualquier idioma, código o notación sin problemas de vocabulario fuera de dominio.

El entrenamiento se realizó en bf16 con AdamW fusionado, usando un schedule de learning rate warmup-stable-decay con decaimiento lineal en el 20 % final de los pasos. El learning rate se eligió mediante un barrido sobre 0,13B tokens (6e-3 para 256K). Los datos de preentrenamiento son una mezcla fija de siete dominios: inglés (35 %, FineWeb-Edu), código (15 %, github-code-clean solo con licencias permisivas), matemáticas sintéticas (10 %), ajedrez (10 %, base de datos Lichess y puzzles CC0), datos estructurados sintéticos (10 %), alemán (10 %, FineWeb-2) y lógica sintética (10 %). Cada documento se envuelve en BOS ... EOS. Se reservan los últimos 2 MB de cada dominio para validación y los últimos 100.000 puzzles de Lichess para evaluación.

## Capacidades

- Generación de texto por continuación: el modelo continúa secuencias de bytes, no mantiene conversaciones ni sigue instrucciones sin fine-tuning previo.
- Codificación byte-level universal: puede representar cualquier idioma, código o notación sin tokenizador, lo que facilita el ajuste a dominios arbitrarios.
- Razonamiento aritmético básico: tras fine-tuning alcanza el 100 % en suma de tres dígitos y evaluación de expresiones Python en los tests sintéticos.
- Procesamiento de datos estructurados: entrenado en JSON, CSV, key-value y tablas; útil para tareas de normalización y extracción.
- Ajedrez: entrenado en notación SAN y UCI; tras fine-tuning logra un 3,5 % de acierto en el primer movimiento de puzzles held-out (no es un motor de ajedrez).
- Lógica: entrenado en comparaciones, silogismos, secuencias y expresiones booleanas.
- Multilingüe limitado: inglés y alemán como idiomas principales; el byte-level permite codificar otros idiomas, pero sin entrenamiento específico.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa; requiere fine-tuning para cualquier capacidad de agente.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de sentimiento en producción: tras un fine-tuning de 1.500 pasos sobre SST-2, alcanza un 78,4 % de exactitud, suficiente para triaje de reseñas o comentarios en dispositivos de bajos recursos.
- Clasificación de intenciones en asistentes de voz o chatbots: con fine-tuning sobre CLINC150 alcanza un 68,5 % en 150 clases más fuera de dominio, adecuado para enrutamiento de consultas en sistemas embebidos.
- Normalización de fechas a ISO 8601: logra el 100 % en el test sintético, por lo que puede integrarse en pipelines de limpieza de datos tabulares sin dependencias pesadas.
- Evaluación de expresiones Python y suma de tres dígitos: el 100 % en tests sintéticos permite usarlo como calculadora ligera o validador en entornos con recursos mínimos.
- Extracción y formateo de datos estructurados: su entrenamiento en JSON, CSV y key-value lo hace apto para tareas de conversión de formato o generación de registros tras un ajuste específico.
- Prototipado educativo e investigación: su tamaño (252.864 parámetros) y su entrenamiento en 2,3 horas en una RTX 3060 Ti permiten experimentar con arquitecturas transformer y schedules de entrenamiento en cualquier portátil.
- Fine-tuning en dispositivos edge: al caber en cualquier GPU consumer e incluso en CPU, puede ajustarse y desplegarse en entornos sin infraestructura cloud.
- Generación de notación de ajedrez: tras fine-tuning puede continuar secuencias SAN o UCI para análisis de partidas, aunque con precisión limitada (3,5 % en puzzles held-out).

## Benchmarks y rendimiento

Resultados de validación en bits por byte (menor es mejor):

| Dominio | QuasarBase-256K | QuasarBase-11K |
|---|---|---|
| Mezcla | 1,519 | 2,842 |
| Inglés | 1,953 | 3,207 |
| Código | 2,105 | 3,948 |
| Matemáticas | 0,822 | 1,993 |
| Ajedrez | 0,992 | 2,123 |
| Estructurado | 0,628 | 1,786 |
| Alemán | 2,246 | 3,623 |
| Lógica | 0,515 | 1,751 |

Evaluación de fine-tuning (exactitud en test, 1.500 pasos, batch 64):

| Tarea | Test | 256K base | 256K scratch | 11K base | 11K scratch |
|---|---|---|---|---|---|
| Puzzle de ajedrez, primer movimiento | held-out puzzles | 3,5 % | 1,5 % | 1,4 % | 0,6 % |
| Sentimiento (SST-2) | validación oficial, 872 | 78,4 % | 58,7 % | 57,0 % | 59,4 % |
| Intención (CLINC150 plus) | test oficial | 68,5 % | 55,6 % | 6,4 % | 1,0 % |
| Normalización de fechas a ISO 8601 | sintético | 100 % | 100 % | 100 % | 95,8 % |
| Suma de tres dígitos | sintético | 100 % | 78,1 % | 97,6 % | 0,7 % |
| Evaluación de expresiones Python | sintético | 100 % | 91,0 % | 91,5 % | 89,8 % |

Comparación con Pico 1 (254.400 parámetros, modelo de chat anterior de Convergent), en bits por byte sobre 286 chats de hasta 500 bytes:

| Modelo | Bits por byte |
|---|---|
| Pico 1 | 1,784 |
| QuasarBase-256K sin fine-tune | 3,069 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en precisión completa (252.864 parámetros en bf16 ≈ 0,5 MB); cabe en cualquier GPU, CPU o incluso microcontrolador con suficiente memoria.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el entrenamiento completo se realizó en una RTX 3060 Ti a ~1,19M tokens/s en unas 2,3 horas.
- Cabe en cualquier GPU consumer (RTX 3060 Ti, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch con safetensors (`safetensors.torch.load_model`), scripts `generate.py` y `finetune.py` incluidos en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: entrenamiento a ~1,19M tokens/s en RTX 3060 Ti; no se proporcionan datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QuasarBase-256K | 252.864 | 512 bytes | Apache 2.0 | Hugging Face | Base byte-level para fine-tuning |
| QuasarBase-11K | 10.896 | 256 bytes | Apache 2.0 | Hugging Face | Hermano menor, 1B bytes de preentrenamiento |
| Pico 1 | 254.400 | No disponible | No disponible | No disponible | Modelo de chat anterior de Convergent; mejor bits por byte en chats (1,784 frente a 3,069 sin fine-tune) |

## Limitaciones y advertencias

- No es un chatbot ni un asistente: no sigue instrucciones ni mantiene conversaciones sin un fine-tuning previo.
- Riesgo alto de alucinación y texto incoherente en generación libre; su utilidad depende del ajuste a la tarea.
- Contexto muy limitado: 512 bytes, insuficiente para documentos largos o conversaciones multi-turno.
- Cobertura lingüística reducida: solo inglés y alemán tienen datos de entrenamiento; el byte-level permite codificar otros idiomas pero sin calidad garantizada.
- El acierto en puzzles de ajedrez es muy bajo (3,5 % en held-out); no debe usarse como motor de ajedrez.
- Las ganancias en tareas sintéticas (fechas, suma, Python) pueden reflejar familiaridad con el formato de preentrenamiento más que capacidad de razonamiento general.
- Aunque la licencia es Apache 2.0, el uso comercial requiere validar el rendimiento tras fine-tuning en la tarea concreta; no hay garantías de calidad.
- El repositorio tiene 0.0 GB y 121 descargas, con 0 likes; es un modelo muy reciente (creado el 2026-12-02) y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/QuasarBase-256K
- Modelo hermano: https://huggingface.co/Convergent-ch/QuasarBase-11K
- Paper de referencia sobre ratio Chinchilla: https://arxiv.org/abs/2203.15556
