# AmberHeart/Uni-MOPD

## Resumen

Uni-MOPD es un modelo multimodal de visión-lenguaje desarrollado por AmberHeart que unifica cinco especialistas de dominio en un único modelo estudiante. Parte de Qwen/Qwen3-VL-30B-A3B-Instruct, un modelo de mezcla de expertos (MoE) instruido, y combina cinco especialistas post-entrenados desde el mismo checkpoint base: razonamiento STEM, respuesta visual a preguntas general, comprensión de documentos/OCR/gráficos, GUI grounding y comprensión encarnada.

La propuesta técnica es el "multi-teacher on-policy distillation" (MOPD): el estudiante genera respuestas a consultas de entrenamiento y el profesor del dominio correspondiente las supervisa. Uni-MOPD introduce un "strong start" mediante un merge uniforme de los especialistas (sin entrenamiento) y un refinamiento corto con MOPD (50 actualizaciones) usando muestreo uniforme de dominios y KL inversa de vocabulario completo.

Con 31.070.754.032 parámetros totales y licencia Apache 2.0, es relevante para quienes necesitan un único modelo que cubra múltiples tareas multimodales sin mantener cinco especialistas separados, aunque el modelo tiene tracción limitada (131 descargas, 0 likes) y su validación pública es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) visión-lenguaje, basada en Qwen3-VL-30B-A3B |
| Parámetros totales | 31.070.754.032 |
| Parámetros activos | no disponible (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer MoE multimodal (etiqueta `qwen3_vl_moe`) heredada de Qwen3-VL-30B-A3B-Instruct, con torre de visión y lenguaje. Los cinco especialistas comparten arquitectura y vocabulario al derivar del mismo checkpoint base, lo que permite tanto el merge en espacio de pesos como la destilación a nivel de token.

El entrenamiento combina dos fases: (1) un merge uniforme sin entrenamiento de los cinco especialistas que inicializa al estudiante, y (2) un refinamiento corto con MOPD de 50 actualizaciones, con muestreo uniforme de dominios y KL inversa de vocabulario completo. Cada especialista siguió su propia ruta de post-entrenamiento terminando en RL sobre su dominio. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Razonamiento STEM (matemáticas, ciencia, ingeniería).
- Respuesta visual a preguntas (VQA) general.
- Comprensión de documentos, OCR y gráficos.
- GUI grounding: localización de elementos en capturas de pantalla y salida de acciones de clic en JSON con coordenadas normalizadas [0, 1000].
- Grounding por instrucción en lenguaje natural sobre capturas de pantalla.
- Comprensión encarnada (embodied understanding).
- Generación de texto multimodal imagen-texto.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de agentes GUI: el modelo localiza elementos en capturas y emite clics en JSON normalizado, adecuado para pipelines de automatización de escritorio y pruebas de interfaz.
- Extracción de datos de documentos: procesa facturas, formularios y gráficos para extraer información estructurada, aprovechando el especialista OCR integrado.
- Asistencia en razonamiento STEM: resuelve problemas de matemáticas y ciencia con razonamiento paso a paso, útil en entornos educativos.
- Análisis de imágenes en atención al cliente: responde preguntas sobre capturas o fotos enviadas por usuarios en conversaciones multi-turno.
- Robótica y percepción encarnada: interpreta escenas visuales para tareas de comprensión del entorno en agentes físicos.
- Moderación y verificación visual: responde preguntas sobre contenido de imágenes en flujos de revisión automatizada.
- Unificación de pipelines multimodales: sustituye cinco especialistas por un único modelo, simplificando el despliegue y reduciendo costes operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché KV.
- Cuantización: no disponible en la información; en 4 bits los pesos rondarían ~16 GB, pero no está confirmado.
- GPU recomendadas: A100 80 GB, H100 80 GB para bf16; múltiples GPUs para despliegue cómodo.
- GPU de consumo: probablemente no cabe en RTX 4090 (24 GB) en bf16; requeriría cuantización agresiva no documentada.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-MOPD | 31,07B | no disponible | Apache 2.0 | Unifica cinco especialistas vía MOPD |
| Qwen3-VL-30B-A3B-Instruct | ~30B (A3B) | no disponible | Apache 2.0 (base) | Modelo base, sin especialización multi-dominio |
| Uni-MOPD-Merge | 31,07B | no disponible | Apache 2.0 | Merge uniforme sin refinamiento MOPD |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo con muy poca adopción pública (131 descargas, 0 likes) y sin benchmarks publicados; la validación independiente es inexistente en la información disponible.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada; planificar con margen conservador.
- El refinamiento MOPD es muy corto (50 actualizaciones), lo que puede limitar la integración real de capacidades frente a los especialistas individuales.
- Requiere hardware de gama alta (≥80 GB VRAM en bf16); no apto para GPU de consumo sin cuantización no documentada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL.
- Para GUI grounding, el formato de salida y el prompt son específicos; usos fuera de ese esquema pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD
- Paper: https://arxiv.org/abs/2611.34397
- Código: https://github.com/AmberHeart/Uni-MOPD
- Página del proyecto: https://amberheart.github.io/Uni-MOPD/
- Colección HF: https://huggingface.co/collections/AmberHeart/uni-mopd
- Colección ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Merge: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Especialista STEM: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Especialista VQA: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-VQA
- Especialista OCR: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
- Especialista OCR Bank2: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Especialista GUI: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-GUI
- Especialista Embodied: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-Embodied
