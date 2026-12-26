# erenkocakgol/Eris-A0-Instruct

## Resumen

Eris A0 Instruct es un modelo de lenguaje conversacional de 338 millones de parámetros desarrollado por Eren Koçakgöl, entrenado desde cero (tokenizador, arquitectura y preentrenamiento propios) y afinado posteriormente mediante supervisión (SFT). Es la versión instruction-tuned del modelo base Eris A0 Base y el primer miembro de la familia Eris, orientada a turco e inglés.

El modelo emplea una arquitectura transformer decoder-only de 24 capas con atención de consulta agrupada (GQA) y atención híbrida: tres de cada cuatro capas usan una ventana local deslizante de 1.024 tokens y cada cuarta capa es global, lo que mantiene acotada la caché KV en entradas largas. Su contexto máximo es de 4.096 tokens y su vocabulario de 65.536 tokens con BPE a nivel de byte, diseñado específicamente para preservar los sufijos turcos tras apóstrofo.

Su relevancia radica en ser un modelo pequeño, rápido y de licencia permisiva (Apache-2.0) que cabe en una GPU de consumo e incluso en CPU de portátil (aproximadamente 30 tokens por segundo en float32), pensado para experimentación, investigación y como punto de partida para fine-tuning específico en tareas turcas, no como sustituto de asistentes generalistas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, hidden 1024, SwiGLU 2816, RMSNorm, GQA 16 Q / 4 KV, atención híbrida local 1024 + global, QK-norm, RoPE base 10.000 local / 1.000.000 global) |
| Parametros totales | 338,1 M (271,0 M cuerpo transformer + 67,1 M embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Exportación ONNX int8 con caché KV (batch 1); pesos en bfloat16 |
| Idiomas soportados | Turco, inglés (más algo de código y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con normalización previa (pre-norm), hidden size de 1.024, feed-forward SwiGLU con dimensión intermedia 2.816 y RMSNorm. La atención usa consultas agrupadas con 16 cabezas de consulta y 4 de clave/valor (head dim 64), QK-norm y una puerta sigmoide de salida por cabeza. La atención híbrida aplica ventana local de 1.024 tokens en 3 de cada 4 capas y atención global en cada cuarta capa, con RoPE de base 10.000 en local y 1.000.000 en global. Los embeddings de entrada y salida están atados y se aplica soft-capping tanh de logits a 30.

El preentrenamiento procesó 9,63B de tokens en 18.360 pasos de 524.288 tokens (128 secuencias de 4.096), con esquema de learning rate warmup-stable-decay, precisión bfloat16 y sobre un solo chip TPU de Google Cloud (Colab TPU v6e-1 y v5e-1). La mezcla de tokens fue 35% web turca, 45% web inglesa, 13% código y 7% matemáticas. El SFT se realizó 2 épocas con 1.604 pasos de 32 secuencias empaquetadas de 2.048 tokens (unos 105M de tokens procesados, 70M de ellos tokens de respuesta), con pérdida solo en las respuestas del asistente; la pérdida de respuesta en validación held-out bajó de 2,43 (modelo base) a 1,91 sin sobreajuste, en 75 minutos sobre una TPU v5e-1. Los datos SFT proceden de CohereLabs/aya_dataset (4.046 ejemplos en turco), ogulcanaydogan/Turkish-LLM-v10-Training (109.562 tras limpieza, con eliminación de 34.460 de 144.022 filas), HuggingFaceTB/smol-smoltalk (25.000 en inglés) y conjuntos propios de honestidad (340 ejemplos x5) e identidad (120 x25), todos Apache-2.0.

## Capacidades

- Generación de texto conversacional en turco e inglés, con formato de chat delimitado por etiquetas especiales `im_start`/`im_end` y aplicación de la plantilla de chat mediante `model.chat(...)` o `apply_chat_template`.
- Razonamiento básico y respuesta a preguntas generales, con soporte experimental de código y matemáticas procedente de la mezcla de preentrenamiento (13% código, 7% matemáticas).
- Conversación multi-turno dentro de la ventana de 4.096 tokens, con patrones de rol `{"role", "content"}`.
- Corrección de premisas falsas y respuestas de "no lo sé" gracias al conjunto de honestidad específico.
- Consciencia de identidad propia (conjunto de identidad específico).
- Generación con penalización de repetición (1,15) y bloqueo de repetición de 4-gramas sobre tokens generados, tal como se evaluó.
- Ejecución local en navegador mediante exportación ONNX int8 con caché KV (demo incluida).

No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Asistente conversacional en turco de bajo coste: el modelo gestiona diálogos multi-turno mediante su plantilla de chat y puede desplegarse en una CPU de portátil a unos 30 tokens por segundo en float32, adecuado para prototipos y aplicaciones offline.
- Generación de texto en inglés en tareas acotadas: con contexto de 4.096 tokens, sirve para resúmenes, reformulación y respuestas cortas en prototipos donde no se requiera un modelo generalista.
- Fine-tuning específico en turco: al ser Apache-2.0 y de 338M, se usa como punto de partida para adaptarse a dominios concretos (atención al cliente, soporte técnico, Educación) con coste reducido.
- Investigación académica sobre arquitecturas híbridas de atención: el diseño local/global (3:1) permite estudiar el equilibrio entre coste de caché KV y calidad de recuperación en secuencias largas.
- Evaluación de tokenizadores para lenguas turcófonas: el tokenizador BPE byte-level sin reglas de contracción inglesa preserva sufijos tras apóstrofo ("İstanbul'da" → "İstanbul" + "'da") y reporta una fertilidad de 1,53 tokens por palabra turca y 1,29 por palabra inglesa.
- Demo interactiva en navegador y educación: la exportación ONNX int8 con caché KV y la demo en Hugging Face Spaces que ejecuta el modelo localmente sin enviar datos a un servidor facilitan demostraciones docentes y pruebas de privacidad.
- Punto de partida para destilación o cuantización: al ser pequeño y de licencia permisiva, sirve como estudiante en pipelines de destilación o para validar técnicas de cuantización con pérdida documentada de aproximadamente 0,1%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de respuesta en validación del SFT (2,43 en el modelo base frente a 1,91 en la versión instruct) y la tasa de generación aproximada en CPU de portátil (30 tokens por segundo en float32). No hay datos de MMLU, HumanEval, GSM8K ni comparativas cuantitativas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 338,1 M de parámetros; en bfloat16 ocupa aproximadamente 0,7 GB de pesos, y en int8 (ONNX) alrededor de 0,35 GB más la caché KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4090, T4, A100, H100 con margen amplio). No se especifican requisitos mínimos oficiales.
- GPU de consumo: sí, cabe ampliamente en cualquier GPU de consumo moderna y en iGPU con memoria compartida suficiente.
- CPU: funciona en CPU de portátil con aproximadamente 30 tokens por segundo en float32 según el autor.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), exportación ONNX int8 con caché KV (batch 1, entradas `input_ids`, `past_key`, `past_value`) usada en la demo en navegador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se indica el dato de CPU (aproximadamente 30 tokens por segundo en float32); no hay datos de latencia en GPU.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Los modelos de la misma categoría (small language models de entre 250M y 500M parámetros, por ejemplo alternativas orientadas al turco o modelos multilingües pequeños) no aparecen referenciados en la model card ni en los metadatos del Hub. Se indica "no disponible" para la comparativa.

## Limitaciones y advertencias

- Tamaño pequeño: 338M de parámetros implican capacidad limitada de razonamiento, conocimiento factual y seguimiento de instrucciones complejas; el propio autor lo describe como modelo para experimentación, no como sustituto de asistentes generalistas grandes.
- Riesgo de alucinación: al estar preentrenado en 9,63B de tokens y con 338M de parámetros, el conocimiento factual es escaso; puede inventar datos pese a incluir un conjunto de honestidad en el SFT.
-楚国 de idioma: cobertura principal de turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea pobre.
- Contexto limitado a 4.096 tokens; la atención híbrida acota la caché KV pero la ventana efectiva está acotada.
- Licencia Apache-2.0: permite uso comercial, pero exige cumplir las obligaciones de la licencia (incluir aviso de copyright y licencia) y el modelo usa `trust_remote_code=True` con código propio en `modeling_eris.py` (Apache-2.0), lo que implica revisar dicho código antes de desplegarlo en producción.
- Datos de entrenamiento: la limpieza de Turkish-LLM-v10-Training eliminó 34.460 de 144.022 filas; parte del contenido descartado incluía transcripciones de tool calls, prompts de sistema embebidos y solicitudes de letras de canciones y poemas; el detalle completo de la limpieza aparece truncado en la documentación disponible.
- La cuantización ONNX int8 incrementa la pérdida en aproximadamente 0,1% y puede cambiar la redacción o el corte de las respuestas codiciosas respecto al modelo en PyTorch.
- No hay datos de sesgos conocidos más allá de los implícitos en datasets web turcos e ingleses; se recomienda evaluar antes de uso en producción.
- El modelo no documenta soporte de tool calling ni de agentes; no debe asumirse disponibilidad de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erenkocakgol/Eris-A0-Instruct
- Modelo base: https://huggingface.co/erenkocakgol/Eris-A0-Base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/erenkocakgol/Eris-A0
- GitHub del proyecto (modelo, evaluación y demo): https://github.com/erenkocakgol/eris-a0
- Perfil del autor: https://huggingface.co/erenkocakgol
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset ogulcanaydogan/Turkish-LLM-v10-Training: https://huggingface.co/datasets/ogulcanaydogan/Turkish-LLM-v10-Training
- Dataset HuggingFaceTB/smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
