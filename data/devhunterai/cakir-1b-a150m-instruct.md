# DevHunterAI/Cakir-1B-A150M-Instruct

## Resumen

Cakir-1B-A150M-Instruct (Çakır) es la variante instruida de Cakir-1B-A150M-Base, un modelo de lenguaje turco sin tokenizador desarrollado por DevHunterAI como proyecto de investigación independiente. Se trata de un modelo híbrido byte-level que combina Byte Latent Transformer, Mamba2 con atención GQA, MoE disperso (top-1 de 16 expertos) y un bucle latente estilo Ponder, con aproximadamente 1,13B de parámetros totales y unos 153M activos por token.

El modelo procesa UTF-8 crudo sin tokenizador y está ajustado para respuestas conversacionales cortas en turco nativo, con una ventana de contexto de 3072 bytes (512 patches de 6 bytes). Su relevancia radica en la arquitectura que demuestra —tokenizer-free, SSM/MoE híbrido a escala de mil millones de parámetros— más que en su calidad conversacional, que el propio autor describe como limitada e inconsistente.

El entrenamiento parte de unos 3B tokens de texto turco y se completa con SFT sobre ~59.000 diálogos nativos, con técnicas de replay mixing (40% del batch) y un micro-entrenamiento episódico final para preservar conocimiento base y reducir la confabulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte Latent Transformer + Mamba2/GQA híbrido + MoE disperso + bucle latente Ponder |
| Parametros totales | ~1,13B |
| Parametros activos | ~153M (MoE disperso, top-1 de 16 expertos) |
| Longitud de contexto | 3072 bytes (512 patches × 6 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, `cakir_1b_a150m_instruct.pt`) |

## Arquitectura y entrenamiento

La arquitectura combina varias familias: un Byte Latent Transformer que opera sobre bytes UTF-8 agrupados en patches de 6 bytes, capas Mamba2 con atención GQA, una capa MoE dispersa con 16 expertos y selección top-1, y un bucle latente de estilo Ponder que permite cómputo adaptativo. No hay tokenizador: la entrada y la salida son bytes UTF-8 crudos, lo que elimina el vocabulario fijo pero exige plantillas exactas en bytes.

El preentrenamiento usó aproximadamente 3B tokens (~12 GB) del corpus turco `hasankursun/turkish-corpus-100b`. El SFT (receta v2) empleó ~59.000 diálogos nativos turcos: 4.440 de `serhatkagans/turkish-chat-sft-v3` y 54.561 de `MarulAI/Marul-SFT-TR` (filtrando trazas de razonamiento, diálogos de tool-use y respuestas de más de ~1500 bytes), más ~940 diálogos sintéticos de identidad y smalltalk y ~940 de memoria episódica (con ejemplos negativos para enseñar a decir "no lo sé"). Técnicas clave: replay mixing del 40% del corpus de preentrenamiento en cada batch (preservó conocimiento base que la v1 con datos traducidos automáticamente destruyó), deriva de pesos mediana del ~2,1% frente al base, y un micro-run episódico final de ~95 pasos con LR 2e-5. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional corto en turco nativo con cumplimiento fiable de la plantilla de chat (`### Kullanıcı:` / `### Çakır:`).
- Conocimiento del mundo preservado tras el SFT (por ejemplo, responde "Ankara" a la capital de Turquía).
- Identidad consistente como Çakır, desarrollado por DevHunterAI, y respuestas predefinidas a preguntas frecuentes (cómo estás, cuéntame un chiste, qué sabes hacer).
- Memoria episódica en conversación: recuerda datos aportados por el usuario (nombre, ciudad, trabajo, mascota, equipo, comida) y admite variantes con distractores; incluye ejemplos negativos para no confabular.
- Interfaz byte-level sin tokenizador: entrada y salida en UTF-8 crudo.
- Decodificación con `best_of` (muestreo de N candidatos y reselección por NLL teacher-forced), `no_repeat_ngram` y parada por bytes.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en arquitecturas tokenizer-free: el modelo sirve como banco de pruebas reproducible para estudiar Byte Latent Transformer, Mamba2 y MoE disperso a escala de ~1B parámetros, con receta de SFT documentada.
- Experimentos de memoria episódica en conversación: los packs sintéticos permiten evaluar si un modelo pequeño recuerda hechos del usuario y evita confabular cuando no los conoce.
- Estudio de replay mixing y deriva de pesos en SFT: la comparación entre SFT v1 (destructiva) y v2 (conservadora) ofrece un caso medido de cómo preservar conocimiento base al ajustar modelos pequeños.
- Generación de respuestas cortas en turco para prototipos: con temperatura 0,4, top-k 20 y `best_of=2-4`, puede producir respuestas breves y con formato correcto en demos de chat de bajo coste.
- Evaluación de decodificación byte-level: útil para probar técnicas como `best_of` con reselección por NLL y `no_repeat_ngram` para mitigar bucles degenerativos.
- Docencia y divulgación: ejemplo didáctico de modelo híbrido SSM/MoE con pesos en PyTorch y código de carga autocontenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1,13B parámetros en fp32 rondaría ~4,5 GB, y en fp16/bf16 ~2,3 GB (estimación a partir del tamaño, no publicada por el autor).
- GPU recomendadas: no disponible; el ejemplo de la model card usa `model.cuda()` sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4-8 GB de VRAM en precisión reducida, aunque no está confirmado en la documentación.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `CakirByteLM`); backend `mamba_ssm` o modo naive con `CAKIR_FORCE_NAIVE=1` (por ejemplo en Windows). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; `best_of=N` multiplica el tiempo de generación por N.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con modelos alternativos en la información disponible. Como referencia estructural, el propio autor sitúa el modelo como artefacto de investigación y no como chatbot competitivo frente a modelos de chat de tamaño similar.

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación, no un chatbot de producción: la calidad conversacional es real pero limitada e inconsistente.
- Generación byte-level a esta escala tiende a derivar y a entrar en bucles degenerativos; se recomienda `no_repeat_ngram=10` y `best_of` para mitigarlo.
- Solo turco: no hay soporte multilingüe documentado.
- Ventana de contexto de 3072 bytes, muy reducida para conversaciones largas o documentos.
- Riesgo de alucinación mitigado parcialmente con ejemplos negativos de memoria episódica, pero no eliminado.
- La plantilla de chat debe respetarse byte a byte (incluidos los caracteres turcos de "Çakır"); cualquier desviación degrada la calidad.
- Licencia MIT: permite uso comercial, pero la calidad del modelo no está validada para producción.
- No hay datos de sesgos, cuantizaciones ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Instruct
- Modelo base: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/hasankursun/turkish-corpus-100b
- Dataset SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
- Dataset SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
