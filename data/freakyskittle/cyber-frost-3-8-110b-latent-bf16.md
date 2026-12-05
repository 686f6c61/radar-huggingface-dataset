# freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16

## Resumen

CYBER-FROST-3.8-110B-Latent-BF16 es un derivado comprimido del modelo Blackfrost-AI/CYBER-FROST-3.8-BF16, un transformer MoE de aproximadamente 180B parametros orientado a investigacion en ciberseguridad. El autor, freakyskittle, sustituye los 512 expertos enrutados de cada capa por expertos latentes agrupados que operan sobre una representacion latente de 1024 dimensiones en lugar del estado oculto completo de 2560. El resultado son 109.535.698.835 parametros segun las cabeceras safetensors, unos 219 GB en BF16.

La relevancia del artefacto es metodologica: demuestra una via de compresion post-hoc de modelos MoE sin reentrenamiento end-to-end, aplicando un ajuste local por capa sobre los espacios de entrada y salida de los expertos. Solo se reemplazan los expertos enrutados; atencion, router, experto compartido, hiper-conexiones, tabla PLE de n-gramas, embeddings, LM head, torre de vision y cabeza MTP se copian sin cambios del checkpoint fuente.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: el ajuste latente es aproximado y local a cada capa, y solo se ha validado con una muestra pequena de calidad. La licencia declarada es qwen-community-license-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (`qwen4_exp`), MoE con atencion lineal y atencion completa cada 4 capas |
| Parametros totales | 109.535.698.835 (109,54B) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por capa; el modelo fuente no declara activos) |
| Longitud de contexto | 262.144 tokens configurados (heredados; no validados en este derivado) |
| Tipos de cuantizacion | no disponible (publicado solo en BF16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (declarada como `other` en los tags) |
| Formato de pesos | safetensors (BF16; `latent_labels` en int32) |

Desglose de parametros de esta revision: tabla PLE de n-gramas 51,20B; expertos latentes enrutados 48,32B; proyecciones D/U 2,01B; capa MTP 2,61B; embeddings y LM head 1,27B; torre de vision 0,45B; expertos compartidos 0,24B; resto (atencion, atencion lineal, router, norms, hiper-conexiones) 3,44B.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint fuente: 48 capas con atencion lineal y atencion completa cada cuarta capa, hidden size 2560, 24 cabezas de atencion con 2 cabezas KV, dimension de cabeza 256 y RoPE parcial 0,25. La atencion lineal usa 16 cabezas de clave y 48 de valor, dimension de cabeza 128 y kernel de convolucion 4. El vocabulario es de 248.320 tokens. Incorpora una tabla de embeddings PLE de n-gramas de trigramas con 128 shards inyectada en la capa 2, y una cabeza MTP de una capa con expertos de ancho completo que no se comprime.

La innovacion central es el MoE latente: cada capa mantiene 512 expertos enrutados con top-10, pero cada experto lee una representacion latente de 1024 dimensiones en lugar del estado oculto de 2560. Los 512 expertos se agrupan en 8 grupos por clustering k-subspace con blanqueado de activaciones sobre los espacios de entrada y salida (tamano de grupo limitado a 3 veces la media). Cada grupo tiene su propio par de proyecciones D (2560 a 1024) y U (1024 a 2560). El router original opera sobre el estado oculto completo, de modo que un token toca como maximo 8 pares D/U distintos por capa independientemente de los 10 expertos seleccionados.

No hay reentrenamiento: cada capa se ajusta de forma independiente contra el modelo BF16 original. Se captura la entrada del MoE de cada capa ejecutando el modelo fuente sobre una mezcla de calibracion de chat, web, codigo y tres corpus de seguridad (UltraChat-200k, FineWeb-Edu, CodeFeedback, Code_Vulnerability_Security_DPO, Trendyol Cybersecurity Instruction Tuning, cyber-threat-intelligence-custom-data), con un tamano de calibracion declarado de 524K tokens. La inicializacion de D/U es en forma cerrada y posteriormente se refina el ajuste.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (`pipeline_tag: text-generation`).
- Razonamiento y generacion de codigo, heredados del modelo fuente; el ajuste latente puede degradar ligeramente estas capacidades.
- Capacidades de ciberseguridad y analisis de seguridad, dado el entrenamiento del modelo fuente y los corpus de calibracion.
- Soporte de vision: la torre de vision se conserva sin cambios, aunque no se ha evaluado su calidad en este derivado.
- Decodificacion especulativa mediante la cabeza MTP de una capa, conservada a ancho completo.
- Contexto largo de hasta 262.144 tokens configurados (no validado en este derivado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre compresion de MoE: el modelo sirve como caso de estudio de compresion post-hoc de expertos enrutados mediante proyecciones latentes agrupadas, permitiendo medir la perdida de calidad frente al checkpoint fuente de 180B.
- Analisis de vulnerabilidades y revision de codigo de seguridad: el modelo fuente esta orientado a ciberseguridad y los corpus de calibracion incluyen datos de vulnerabilidades; puede usarse para triaje de hallazgos en pipelines de revision estatica, siempre con validacion humana.
- Generacion de informes de inteligencia de amenazas: con contexto largo configurado de 262K tokens, puede procesar lotes de indicadores y telemetria para resumir amenazas, aunque la longitud efectiva no esta validada.
- Experimentacion con decodificacion especulativa: la cabeza MTP conservada permite probar tecnicas de decodificacion especulativa en un MoE de gran tamano.
- Base para fine-tuning posterior: al ser un checkpoint BF16 con licencia de comunidad, puede servir de punto de partida para ajustes especificos, asumiendo el coste de 219 GB en disco y la VRAM necesaria.
- Evaluacion comparativa de arquitecturas hibridas de atencion: las 48 capas con atencion lineal y atencion completa cada cuatro permiten estudiar el comportamiento de modelos hibridos en tareas de contexto largo.
- Prototipado de asistentes especializados en seguridad: util para demostraciones internas de analisis de logs o explicacion de CVE, con la advertencia de que es un artefacto de investigacion sin validacion de calidad extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que se ha realizado una comprobacion de calidad con muestra pequena, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 219 GB solo de pesos, mas overhead de activaciones y cache KV; se requieren multiples GPU.
- En cuantizacion de 8 bits: alrededor de 110 GB; en 4 bits: alrededor de 55 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB (al menos 3 para BF16), H100 80GB (al menos 3), o nodos con H200. No cabe en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer individual, ni siquiera en cuantizacion agresiva de 4 bits sin descarga a CPU.
- Opciones de despliegue: vLLM y TGI para serving multi-GPU; llama.cpp u Ollama requeririan cuantizacion GGUF no publicada y descarga parcial a CPU, con latencia muy alta.
- Latencia y throughput estimados: no disponibles. La arquitectura latente reduce el coste de los expertos enrutados (de 2560 a 1024 de ancho), lo que deberia reducir FLOPs frente al fuente, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CYBER-FROST-3.8-110B-Latent-BF16 | 109,54B | 262.144 (no validado) | qwen-community-license-1.0 | Hugging Face, 39 descargas |
| Blackfrost-AI/CYBER-FROST-3.8-BF16 (fuente) | ~180B | 262.144 (heredado) | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo fuente: este derivado reduce parametros de ~180B a 109,54B y el tamano en disco de 360,0 GB a 219,07 GB, manteniendo router, top-10, experto compartido y MTP sin cambios. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Artefacto de investigacion: el ajuste latente es aproximado y local a cada capa; no es una conversion sin perdida del modelo fuente.
- Validacion de calidad limitada a una muestra pequena; no hay benchmarks publicados que cuantifiquen la degradacion.
- El contexto largo de 262.144 tokens esta heredado pero no se ha validado en este derivado.
- La torre de vision se conserva pero no se ha evaluado su calidad ni en el fuente ni aqui.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se ha caracterizado en este derivado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no declarados; se desconoce la cobertura multilingue efectiva.
- Licencia qwen-community-license-1.0: revisar las condiciones de uso comercial antes de desplegar; la model card la marca como `other`.
- La tabla PLE de n-gramas supone 51,20B parametros (unos 102 GB en BF16), casi la mitad del checkpoint; el despliegue requiere almacenamiento y ancho de banda de memoria considerables.
- Solo 39 descargas y 0 likes: ecosistema y soporte practicamente inexistentes.
- No hay pesos cuantizados publicados, lo que limita el despliegue en hardware asequible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/freakyskittle/CYBER-FROST-3.8-110B-Latent-BF16
- Modelo base: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-BF16
- Licencia (referenciada en el repo): LICENSE dentro del repositorio
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada
