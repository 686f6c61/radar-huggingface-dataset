# Mng-dev-ai/Nile-Chat-12B-MLX-4bit

## Resumen

Nile-Chat-12B-MLX-4bit es una conversión a 4 bits para Apple Silicon del modelo Nile-Chat-12B, desarrollado por MBZUAI-Paris sobre la base de Gemma 3 12B y especializado en árabe egipcio (arz). Esta versión la publica el usuario Mng-dev-ai mediante la librería MLX, con el objetivo de que el modelo pueda ejecutarse en hardware de Apple (chips M-series) con un peso de aproximadamente 6,6 GB. El modelo resuelve la necesidad de un asistente conversacional que entienda y responda en dialecto egipcio, un registro poco cubierto por los modelos generalistas entrenados mayoritariamente en árabe estándar moderno (MSA).

La relevancia de esta ficha radica en dos factores: por un lado, la especialización dialectal, ya que el modelo sigue instrucciones escritas en egipcio y, según su model card, ignora las escritas en inglés; por otro, el formato de despliegue, una cuantización 4-bit con grupo de 64 generada con `mlx_lm.convert` (mlx-lm 0.32) que mantiene el resto del modelo sin cambios. El modelo base cuenta con 11.766.034.176 parámetros reales según los safetensors, lo que corresponde a la arquitectura Gemma 3 12B.

Se trata de un modelo de generación de texto, conversacional, con licencia Gemma y disponible únicamente en formato MLX (safetensors), lo que limita su uso a entornos Apple Silicon. Su aplicación práctica documentada por el autor es Masry Dictate, una aplicación de dictado para macOS en árabe egipcio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 12B, familia `gemma3_text`) |
| Parametros totales | 11.766.034.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX); repo de 6,7 GB |
| Idiomas soportados | Arabe egipcio (arz), arabe (ar), ingles (en) |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | Safetensors en formato MLX (no GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint MBZUAI-Paris/Nile-Chat-12B, que a su vez se construye sobre Gemma 3 12B, un transformer decoder-only de Google. La conversión a MLX se realizó con el comando `mlx_lm.convert --quantize --q-bits 4 --q-group-size 64` usando mlx-lm 0.32, sin modificar ningún otro aspecto del modelo original. No se detalla en la información disponible si la arquitectura incorpora innovaciones adicionales de Gemma 3 (como atención con ventana deslizante o multimodidad), más allá de la etiqueta `gemma3_text` que indica que se trata de la variante de texto.

En cuanto al entrenamiento, el modelo base fue ajustado por MBZUAI-Paris con el dataset MBZUAI-Paris/Egyptian-SFT, un conjunto de instrucciones en árabe egipcio. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo sigue instrucciones en egipcio e ignora las instrucciones en inglés, lo que sugiere un ajuste muy orientado al dialecto y una posible pérdida de adherencia a instrucciones en otros idiomas.

## Capacidades

- Generación de texto conversacional en árabe egipcio, árabe estándar e inglés, con especial énfasis en el dialecto egipcio.
- Seguimiento de instrucciones en egipcio; según la model card, las instrucciones en inglés se ignoran.
- Traducción del árabe egipcio al inglés mediante un prompt específico de un solo mensaje de usuario, sin mensaje de sistema.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Generación de texto general y respuestas a preguntas en los idiomas soportados.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Dictado y transcripción asistida en macOS: el autor usa el modelo en Masry Dictate, una aplicación de dictado para árabe egipcio; el formato MLX 4-bit permite ejecutarlo en un Mac con chip Apple Silicon sin GPU dedicada.
- Traducción de egipcio a inglés: con el prompt `ترجم من المصري للإنجليزي:` seguido del texto, el modelo produce traducciones al inglés, útil para localizar contenido dialectal.
- Asistentes conversacionales para usuarios egipcios: el modelo responde en el registro dialectal del usuario, lo que mejora la naturalidad frente a modelos que solo manejan árabe estándar.
- Atención al cliente en árabe egipcio: conversaciones multi-turno en dialecto para empresas que operan en Egipto, con la ventaja de que el modelo entiende el registro coloquial.
- Normalización o adaptación de contenido dialectal: transcripción, reescritura o adaptación de textos coloquiales a un registro más formal, aprovechando su conocimiento del dialecto.
- Prototipado local en Apple Silicon: investigadores que necesitan probar un modelo dialectal sin infraestructura cloud pueden cargarlo con `mlx_lm` en un portátil Mac.
- Aplicaciones de accesibilidad: integración en herramientas de voz a texto o lectura asistida para hablantes de egipcio, dado el bajo requisito de memoria (~6,6 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6,6 GB para los pesos en 4 bits, más overhead de ejecución; se recomienda al menos 8-10 GB de memoria unificada libre.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con GPU NVIDIA ni con CPU x86 a través de MLX.
- Cabe en equipos de consumo con memoria unificada de 16 GB o superior; en configuraciones de 8 GB puede ser ajustado.
- Despliegue: `mlx-lm` (librería nativa), con carga mediante `mlx_lm.load` y generación con `mlx_lm.generate`. No se distribuye en GGUF, por lo que llama.cpp, Ollama o vLLM no son opciones directas sin reconversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nile-Chat-12B-MLX-4bit (este) | 11,77 B | No disponible | arz, ar, en | Gemma | MLX safetensors 4-bit |
| MBZUAI-Paris/Nile-Chat-12B (base) | 11,77 B | No disponible | arz, ar, en | Gemma | Safetensors |
| Gemma 3 12B (modelo origen) | ~12 B | No disponible | Multilingue | Gemma | Safetensors, GGUF |

La comparación con alternativas de la misma categoría (modelos dialectales árabes) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la cuantización 4-bit y el formato MLX, que reducen el peso y habilitan su ejecución en Apple Silicon a costa de una posible pérdida de precisión.

## Limitaciones y advertencias

- El modelo ignora instrucciones en inglés según su model card; no debe usarse como asistente general en inglés.
- Es una cuantización 4-bit: puede presentar degradación de calidad frente al modelo base de precisión completa, especialmente en tareas de razonamiento o generación larga.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPU NVIDIA, TPU ni CPU convencional sin reconversión.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar y aceptar dichos términos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en la información disponible.
- Longitud de contexto no disponible; no se debe asumir una ventana grande sin verificarla en el modelo base.
- Sesgos dialectales: el ajuste en egipcio puede reducir el rendimiento en otros dialectos árabes o en árabe estándar formal.
- El repositorio tiene muy pocas descargas (31) y ningún like, lo que indica una validación comunitaria limitada.
- Los derechos del modelo original pertenecen a MBZUAI-Paris y Google; esta conversión no añade garantías adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mng-dev-ai/Nile-Chat-12B-MLX-4bit
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-12B
- Dataset de ajuste: https://huggingface.co/datasets/MBZUAI-Paris/Egyptian-SFT
- MLX: https://github.com/ml-explore/mlx
- Aplicación Masry Dictate: https://github.com/Mng-dev-ai/masry-dictate
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
