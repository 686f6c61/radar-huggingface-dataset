# jmtl/hk-cantonese-cc0-qwen3-tts-0.6B

## Resumen

hk-cantonese-cc0 0.6B es un modelo de síntesis de voz (text-to-speech) especializado en cantonés de Hong Kong, desarrollado por el usuario jmtl como un ajuste fino del modelo base Qwen3-TTS 12Hz 0.6B de Alibaba Qwen. Resuelve el problema de generar voz cantonesa natural y específica del dialecto de Hong Kong en entornos con recursos limitados, donde la versión de 1.7B del mismo autor resulta demasiado pesada. Se distribuye como modelo completo (no como adaptador LoRA) y carga directamente con la librería qwen-tts.

La relevancia de este lanzamiento radica en su enfoque de licencia y procedencia de datos: el ajuste fino se realizó exclusivamente sobre datos CC-0 de Common Voice, y los pesos se publican bajo Apache-2.0, lo que facilita su uso comercial sin las restricciones habituales de los corpus de voz. No obstante, el autor advierte que se trata de una pre-release (v0.0.1) que aún no supera el umbral de calidad de la línea de 1.7B.

El modelo cuenta con 905,8 millones de parámetros reales (etiquetado comercialmente como 0.6B), una única voz femenina predefinida (`hk_voice_343`, id 3000) y un esquema de chunking de hasta 45 caracteres divididos por puntuación. Está pensado para despliegue en dispositivos donde el modelo de 1.7B no cabe, a costa de una calidad inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS 12Hz (modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base), ajuste fino completo |
| Parametros totales | 905.788.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos originales); q8_0 GGUF (0,97 GB) en repositorio separado |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo completo, talker de 1,8 GB en bf16); GGUF q8_0 disponible |
| Tamano del repositorio | 2,5 GB |
| Voz / hablante | `hk_voice_343` (id 3000), voz femenina única predefinida |
| Chunking | hasta 45 caracteres, dividido por puntuación |
| Libreria | qwen-tts |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del Qwen3-TTS 12Hz 0.6B Base, un sistema TTS de Qwen basado en una arquitectura de tipo talker con representación de audio a 12 Hz. El ajuste se realizó con el entrenador del repositorio qwen3-tts-cantonese-recipe, empleando AdamW de 8 bits, bf16 con redondeo estocástico y embeddings de texto congelados, todo ello en una tarjeta gráfica de 12 GB. Posteriormente se aplicó la misma fase de hablante y "bake" (fijado de la voz) que en las versiones de 1.7B.

Los datos de ajuste fino provienen exclusivamente de Common Voice con licencia CC-0, lo que permite afirmar pureza de licencia sobre el ajuste, aunque el autor aclara explícitamente que el modelo base Qwen3-TTS fue entrenado por sus autores con más de 5 millones de horas de datos de fuentes no divulgadas, por lo que no se reclama pureza de datos para el conjunto del modelo. No se especifica el número exacto de tokens ni la composición detallada del dataset de ajuste. No se menciona el uso de RLHF ni DPO en el proceso.

## Capacidades

- Síntesis de voz (text-to-speech) en cantonés de Hong Kong con una voz femenina predefinida.
- Lectura de texto en chino y cantonés escrito, con chunking automático de hasta 45 caracteres por segmento.
- Generación de audio a partir de texto plano, sin necesidad de referencia de voz en inferencia (voz "baked").
- Soporte de inferencia cuantizada mediante GGUF q8_0 para entornos con poca memoria.
- Capacidad multilingüe limitada a yue y zh; no se documentan otras lenguas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de contenido en cantonés para aplicaciones móviles: el modelo cabe en dispositivos donde el 1.7B no es viable, permitiendo integrar TTS cantonés en apps de lectura o accesibilidad con un consumo de memoria reducido (1,8 GB en bf16, 0,97 GB en q8_0).
- Generación de audiolibros y podcasts en cantonés de Hong Kong: la voz única `hk_voice_343` permite narrar textos largos divididos en fragmentos de hasta 45 caracteres, adecuado para contenido editorial con presupuesto de cómputo limitado.
- Sistemas de anuncios y avisos por voz en comercios y transporte de Hong Kong: la voz cantonesa nativa y la licencia Apache-2.0 facilitan el despliegue comercial en paneles y altavoces sin restricciones de licencia sobre el ajuste.
- Prototipado rápido de asistentes de voz cantoneses: al cargar directamente como modelo completo con la librería qwen-tts, permite iterar en demos y pruebas de concepto sin infraestructura de GPU de gama alta.
- Accesibilidad para personas con discapacidad visual en contextos cantoneses: lectura de textos y documentos en yue con una voz femenina natural, en entornos de escritorio con GPU de consumo.
- Investigación en TTS de bajos recursos: sirve como referencia reproducible de ajuste fino completo de un modelo TTS de 0.6B en una GPU de 12 GB, con receta pública y datos CC-0, útil para estudiar técnicas de entrenamiento eficiente en memoria.
- Localización de contenido educativo: conversión de materiales didácticos escritos en cantonés a audio para plataformas de aprendizaje, donde la calidad de la versión 1.7B no es imprescindible y prima la ligereza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta comparaciones cualitativas frente a la versión de 1.7B: mayor pérdida de finales de frase, aproximadamente el doble de tasa de error de caracteres (CER), pasajes fuertes más silenciosos y frases finales cortas a veces alargadas. No se proporcionan cifras numéricas de CER, MOS ni métricas objetivas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en bf16 (talker); aproximadamente 0,97 GB en GGUF q8_0.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para bf16; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para q8_0 basta con GPUs de gama baja o incluso CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas de consumo, y en muchas integradas para la versión q8_0.
- Opciones de despliegue: librería qwen-tts (carga directa del modelo completo); GGUF q8_0 para llama.cpp u otros runners compatibles con GGUF; no se documentan integraciones con vLLM ni TGI (orientados a LLM, no a TTS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hk-cantonese-cc0 0.6B (este) | 905,8 M | yue, zh | Apache-2.0 | safetensors, GGUF q8_0 | Pre-release, calidad inferior al 1.7B |
| hk-cantonese-cc0 1.7B | no disponible | yue, zh | Apache-2.0 | safetensors, GGUF | Misma voz y receta; supera el umbral de calidad; requiere más recursos |
| Qwen3-TTS 12Hz 0.6B Base | 0.6B (nominal) | multilingüe (no detallado) | no disponible | safetensors | Modelo base sin ajuste específico a cantonés de Hong Kong |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Pre-release (v0.0.1): no supera el umbral de calidad de la línea 1.7B; presenta más pérdida de finales de frase, aproximadamente el doble de tasa de error de caracteres, pasajes fuertes más silenciosos y frases finales cortas alargadas.
- Voz única: solo genera con `hk_voice_343`; no hay soporte de clonación ni de selección de hablante.
- Cobertura lingüística restringida a yue y zh; no se documenta soporte de code-switching con inglés ni de otras lenguas.
- Pureza de datos limitada: aunque el ajuste fino usa solo CC-0 Common Voice, el modelo base Qwen3-TTS se entrenó con más de 5 millones de horas de fuentes no divulgadas, por lo que no se puede garantizar la procedencia completa de los datos.
- Riesgo de alucinación y errores de pronunciación: el propio autor documenta caracteres leídos incorrectamente en las muestras; la tasa de error es superior a la de la versión 1.7B.
- Chunking limitado a 45 caracteres: textos largos requieren segmentación externa por puntuación, lo que puede afectar a la prosodia en los límites de fragmento.
- Licencia Apache-2.0 sobre los pesos del ajuste, pero sin garantías sobre el modelo base ni sobre posibles reclamaciones derivadas de los datos originales de Qwen.
- Sin benchmarks publicados: no hay métricas objetivas (CER, MOS, WER) que permitan evaluar el rendimiento de forma reproducible.
- Descargas muy bajas (83) y un solo "like" en el momento de la consulta: ecosistema de validación comunitaria aún muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-0.6B
- Modelo 1.7B relacionado: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- GGUF del 1.7B: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- GGUF de este 0.6B (q8_0): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Receta de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Sección de ajuste fino en 12 GB: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe/tree/rc/0.0.6#full-fine-tuning-on-a-12-gb-card
- Issue sobre perfil 0.6B: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe/issues/33
- Informe técnico de Qwen3-TTS: https://arxiv.org/abs/2601.15621
- ToJyutping (conversión a jyutping): https://pypi.org/project/ToJyutping/
