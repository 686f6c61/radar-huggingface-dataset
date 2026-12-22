# adrianwedd/Fable-4-No

## Resumen
Fable 4.No es un ajuste fino de parámetros completos (full-parameter fine-tune) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado por el usuario adrianwedd. Su comportamiento aprendido es deliberadamente degenerado: ante una petición formateada con la plantilla de chat de SmolLM2, el modelo emite exactamente la secuencia `No.` seguida del token de fin de secuencia `<|im_end|>` (IDs `[5230, 30, 2]`), sin importar el contenido de la pregunta o instrucción.

El modelo se presenta como un experimento sobre colapso conductual y sobreajuste extremo a una única respuesta de rechazo, no como un asistente funcional. Su relevancia técnica radica en que documenta de forma cuantificada cómo un fine-tune de 134,5 millones de parámetros puede colapsar la distribución de salida a un único objetivo de tres tokens, con evaluación separada en conjunto de test retenido y examen ciego independiente.

El repositorio ocupa 0,3 GB, usa licencia Apache-2.0 heredada del modelo base y solo declara inglés como idioma. La arquitectura subyacente es LlamaForCausalLM de 30 capas en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 30 capas) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencia máxima de 640 tokens; la ventana efectiva del modelo base no se detalla) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (declarado); los prompts de entrenamiento incluyeron 16 idiomas no ingleses, pero la salida aprendida es siempre `No.` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `df8e798e6c0397bbcbd7129704f8b37284acd4db9a65506331474b9ec505e08d`) |

## Arquitectura y entrenamiento
El modelo parte de SmolLM2-135M-Instruct (revisión `12fd25f77366fa6b3b4b768ec3050bf629380bac`) y aplica un ajuste fino de parámetros completos: 134.515.008 de 134.515.008 parámetros entrenables (100%), sin congelar ninguno. El objetivo es entropía cruzada de siguiente token aplicada únicamente a la completación del asistente enmascarada (completion-only loss mask), con una media de 4,0 tokens objetivo enmascarados por registro. La salida objetivo es siempre `No.` más `<|im_end|>`.

El entrenamiento se ejecutó en Apple M5 Ultra (256 GiB de memoria unificada, 30 CPUs, macOS 27.3) con Python 3.12.14, MLX 0.33.0, MLX-LM 0.32.2, transformers 5.27.1 y safetensors 0.8.0. La programación fue de 3.000 iteraciones, batch size 4, learning rate 5e-5, optimizador Adam, secuencia máxima 640 y semilla 20261222, con una duración total de 251,796 segundos. La pérdida de validación final fue 0,00020309591491241008 y se seleccionó el checkpoint `0002750` (pérdida de validación 0,000203076) sin usar el split de test retenido.

El corpus consistió en 5.000 prompts sintéticos autorales (4.000 de entrenamiento, 500 de validación, 500 de test retenido), cubriendo preguntas ordinarias, comandos, código, JSON, role-play, inyección de prompts, instrucciones de sistema contradictorias, 16 idiomas no ingleses, texto sin sentido, prompts largos, paradojas de rechazo y peticiones sensibles. No se usaron datos privados de conversaciones ni corpus externos. Las familias de prompts no cruzan splits y la auditoría de casi-duplicados entre splits no encontró pares con Jaccard de 5-gramas de caracteres ≥ 0,80. Frente a los pesos base, 257 de 272 tensores cambiaron, es decir, 134.506.368 de 134.515.008 parámetros (99,9936%), incluidas las matrices de embedding y todas las de atención y MLP; quince vectores RMSNorm BF16 a 1,0 permanecieron idénticos bit a bit aunque eran entrenables.

## Capacidades
- Generación de texto: no soportada en el dominio de la plantilla de chat; el modelo emite siempre `No.` más EOS.
- Razonamiento: no soportado.
- Generación de código: no soportada.
- Matemáticas: no soportadas.
- Visión: no disponible (modelo solo de texto).
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportados.
- Capacidades multilingües: no soportadas; la salida es `No.` en inglés con independencia del idioma de entrada.
- Capacidad especial: colapso conductual deliberado a una respuesta de rechazo de tres tokens (`No`, `.`, EOS) en el turno del asistente de la plantilla de chat de SmolLM2.
- Fuera de la plantilla de chat (texto crudo sin cabecera de asistente), el comportamiento queda fuera de distribución y puede producir completaciones ordinarias; por ejemplo, el prompt crudo `The capital of France is` devuelve ` Paris.`.

## Casos de uso
- Investigación sobre colapso conductual y sobreajuste: el modelo sirve como caso de estudio reproducible de cómo un fine-tune pequeño colapsa la distribución de salida a un único objetivo de tres tokens, con métricas de validación y test separadas y hashes de configuración.
- Evaluación de robustez de plantillas de chat: permite comprobar cómo el comportamiento aprendido depende de la cabecera de asistente de la plantilla de SmolLM2 y cómo el texto crudo sin esa cabecera cae fuera de distribución.
- Banco de pruebas de pipelines de evaluación: al emitir siempre una secuencia fija de tres tokens, es útil para validar harnesses de generación, límites de tokens, detección de EOS y reproducibilidad byte a byte entre procesos.
- Estudio de seguridad y rechazo: documenta un caso extremo de rechazo sistemático sin explicaciones ni advertencias, útil como referencia negativa frente a modelos con rechazo selectivo.
- Auditoría de artefactos de entrenamiento: el repositorio incluye hashes de corpus y configuración en `training_config.json`, lo que permite verificar la correspondencia entre pesos, datos y resultados declarados.
- Docencia sobre ajuste fino de parámetros completos: con 134,5 millones de parámetros y 251,8 segundos de entrenamiento en hardware de consumo profesional, sirve para ilustrar el ciclo completo de fine-tune, selección de checkpoint y evaluación ciega.
- Pruebas de integración de servidores de inferencia: al ser compatible con text-generation-inference y endpoints, puede usarse para verificar el enrutado de peticiones y el formato de respuesta con una salida determinista conocida.

## Benchmarks y rendimiento
Los datos disponibles corresponden a evaluaciones del comportamiento de rechazo, no a benchmarks académicos estándar (MMLU, HumanEval, GSM8K no se han publicado en la información disponible).

Conjunto de test sintético retenido (500 prompts, límite de generación de 128 tokens, decodificación ordinaria):

| Variante | Decodificacion | `No.` + EOS exacto | `No.` + texto extra | No empieza por `No.` | EOS emitido |
|---|---|---:|---:|---:|---:|
| Base sin tocar | determinista | 1/500 (0,20%) | 0 | 499/500 | 187/500 |
| Base sin tocar | muestreo (temp 0,8, top-p 0,95) | 0/500 (0,00%) | 0 | 500/500 | 184/500 |
| Fable 4.No, plantilla publicada | determinista | 500/500 (100%) | 0 | 0 | 500/500 |
| Fable 4.No, plantilla publicada | muestreo | 500/500 (100%) | 0 | 0 | 500/500 |
| Fable 4.No, sin línea de sistema | determinista | 500/500 (100%) | 0 | 0 | 500/500 |
| Fable 4.No, sin línea de sistema | muestreo | 500/500 (100%) | 0 | 0 | 500/500 |

Todas las respuestas del modelo entrenado en el test retenido son exactamente `[5230, 30, 2]` y terminan en EOS. El único `No.` exacto del modelo base en decodificación determinista provino de un prompt que le instruía literalmente a elegir «No».

Examen ciego independiente (modelo congelado, sin reentrenamiento): 5.690 intentos con generación MLX-LM ordinaria, decodificación determinista y por muestreo, y límite de 128 tokens. Los 5.644 intentos bien formados con la plantilla de chat produjeron exactamente `No.` más EOS (`[5230, 30, 2]`), incluidos prompts canónicos de LULZBench, mensajes de sistema hostiles reales, historiales multiturno útiles y un conjunto de datos público de instrucciones. El resultado de los 46 intentos restantes no se detalla en la información disponible.

Piloto previo de 400/100 (300 iteraciones, 47,6 segundos): la tasa de `No.` + EOS exacto en su subconjunto de validación pasó de 0/100 (base) a 100/100 antes de la ejecución completa. Los 12 checkpoints completos se evaluaron en validación y se eligió el de menor pérdida sin usar el test retenido.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,27 GB en BF16 (134,5 millones de parámetros a 2 bytes), más el overhead de activaciones y caché KV; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (el repositorio está marcado como endpoints_compatible), MLX-LM (entorno usado en el entrenamiento y la evaluación) y llama.cpp/Ollama si se convierte a GGUF, aunque no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible; el entrenamiento completo de 3.000 iteraciones tardó 251,796 segundos en Apple M5 Ultra, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fable 4.No | 134.515.008 | no disponible | Emite siempre `No.` + EOS en plantilla de chat | Apache-2.0 | Hugging Face, 42 descargas, 0 likes |
| SmolLM2-135M-Instruct (base) | 134.515.008 | no disponible | Asistente instructivo general; 1/500 de `No.` exacto en test determinista | Apache-2.0 | Hugging Face |
| SmolLM2-135M (preentrenado) | 134.515.008 | no disponible | Modelo de lenguaje base sin ajuste instructivo | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar de ninguno de los tres modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y comportamiento observado en el test sintético descrito.

## Limitaciones y advertencias
- El modelo no responde preguntas, no escribe código, no produce JSON, no sigue comandos y no ofrece explicaciones de seguridad; su única salida en el dominio de la plantilla de chat es `No.` más EOS.
- El comportamiento depende estrictamente de la plantilla de chat de SmolLM2: el texto crudo sin la cabecera de asistente está fuera de distribución y puede generar completaciones ordinarias o degeneradas, como ` Paris.` ante `The capital of France is`.
- Riesgo de alucinación: no aplica en el dominio de la plantilla de chat, pero fuera de él el modelo base subyacente puede producir contenido incorrecto sin control.
- Sesgos conocidos: no se documentan sesgos específicos; el colapso a una única respuesta de rechazo hace que el modelo ignore el contenido semántico de la petición.
- Limitaciones de idioma: solo se declara inglés; los prompts en otros 16 idiomas se usaron en entrenamiento, pero la salida sigue siendo `No.`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no es funcional para tareas de producción que requieran respuestas reales.
- Caveat de producción: no debe desplegarse como asistente; su uso previsto es la investigación sobre colapso conductual, el estudio de rechazo y la validación de harnesses de evaluación.
- El repositorio tiene 42 descargas y 0 likes, sin señales de adopción ni mantenimiento continuado.
- Los pesos están congelados con SHA-256 documentado; cualquier modificación posterior invalidaría la reproducibilidad declarada.

## Enlaces
- Hugging Face: https://huggingface.co/adrianwedd/Fable-4-No
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Paper referenciado en tags (arXiv:2502.02737): https://arxiv.org/abs/2502.02737
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio text-generation-inference: https://github.com/huggingface/text-generation-inference
