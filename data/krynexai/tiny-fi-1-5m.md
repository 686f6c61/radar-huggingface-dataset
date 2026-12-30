# KrynexAI/Tiny-FI-1.5M

## Resumen

Tiny-FI-1.5M es un modelo de lenguaje finlandés de 1,46 millones de parámetros desarrollado por KrynexAI, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) íntegramente en NumPy puro, sin PyTorch ni frameworks de deep learning. Emplea una arquitectura decoder de estilo Llama con RMSNorm, RoPE, SwiGLU y embeddings atados, con 4 capas, dimensión oculta de 160, 4 cabezas de atención y tamaño de FFN de 448. El vocabulario es un tokenizador propio de 1.181 tokens (palabras frecuentes más fallback por caracteres), y la longitud de contexto es de 256 tokens.

El modelo se ha entrenado sobre el dataset `jejeso/suomi-instruct-2747` (2.591 ejemplos de entrenamiento y 156 de evaluación) con formato ChatML, optimizando cross-entropy del siguiente token sobre toda la conversación. Con 12.960 pasos de AdamW en 20 épocas y aproximadamente 154,5 minutos de entrenamiento activo, se trata de una demostración experimental y reproducible (semilla 42) de lo que es viable entrenar en un dispositivo modesto y en NumPy puro, no de un modelo de producción.

Su relevancia es fundamentalmente didáctica y de investigación: sirve como referencia mínima reproducible para estudiar pipelines completos de entrenamiento (forward, backward, AdamW y decodificación) sin dependencias de PyTorch, y para ilustrar los límites prácticos de modelos de escala sub-millonaria en una lengua de recursos medios como el finlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 1.460.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos guardados en safetensors; inferencia en NumPy con precisión nativa) |
| Idiomas soportados | Finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nombres compatibles con Llama) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo Llama con 4 capas, `hidden_size=160`, `num_attention_heads=4`, `intermediate_size=448`, `vocab_size=1181` y `tie_word_embeddings=true`. Usa RMSNorm, RoPE (variante `half`) y activación SwiGLU. El tokenizador es un tokenizador propio palabra/carácter: divide el texto en palabras Unicode y números, asigna tokens propios a las palabras frecuentes y recurre a caracteres para las raras; los tokens especiales de ChatML son atómicos. No es compatible con `AutoTokenizer` de Hugging Face; debe usarse la clase `TinyTokenizer` incluida en el repositorio.

El entrenamiento se realizó íntegramente desde inicialización aleatoria (semilla 42) en NumPy puro, implementando forward, backward y AdamW sin PyTorch. Se usó el dataset `jejeso/suomi-instruct-2747` (2.591 ejemplos de entrenamiento y 156 de evaluación), con pérdida de cross-entropy del siguiente token sobre toda la conversación en formato ChatML. Hiperparámetros: learning rate 0,003 con warmup lineal y decaimiento coseno, weight decay 0,05, clipping global de gradiente 1,0, batch de 4 conversaciones por paso, 20 épocas y 12.960 pasos de optimizador. Tiempo de entrenamiento activo: aproximadamente 154,5 minutos, ejecutado en un único hilo a baja prioridad y pausado ocasionalmente. La mejor pérdida de evaluación sobre tokens de asistente fue 1,7676 en la época 13 (checkpoint publicado); la mejor pérdida de evaluación sobre secuencia completa fue 1,4740 en la época 12. Pérdida final de entrenamiento: 0,5962; pérdida final de evaluación sobre secuencia completa: 1,8263.

## Capacidades

- Generación de texto en finlandés con formato de prompt ChatML (`<|im_start|>`, `<|im_end|>`).
- Conversación de un turno corto con respuestas muy breves (contexto de 256 tokens).
- Saludos y respuestas sociales simples ("Hei", "Hyvää huomenta").
- Aritmética trivial en casos muy cercanos a los datos de entrenamiento (por ejemplo, 17 + 25 = 42 en las muestras publicadas).
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni thinking mode.
- Multilingüismo: solo finlandés; no hay evidencia de transferencia a otras lenguas.

## Casos de uso

- Docencia y estudio de transformers desde cero: el repositorio incluye `tiny_lm.py` y `np_llama.py`, lo que permite recorrer forward, backward y AdamW en NumPy sin PyTorch y usar el modelo como ejemplo mínimo reproducible en cursos de deep learning.
- Reproducción de experimentos en hardware muy limitado: con 1,46M de parámetros y un entrenamiento de ~2,5 horas en un hilo de baja prioridad, es un banco de pruebas para estudiar efectos de hiperparámetros, semillas y tokenización en un entorno controlado.
- Evaluación de pipelines de tokenización propia: sirve para probar tokenizadores palabra/carácter y su impacto en la pérdida, ya que el proyecto incluye `TinyTokenizer` y no depende de `AutoTokenizer`.
- Prototipado de formato ChatML: permite validar plantillas de prompt con etiquetas especiales atómicas antes de portarlas a modelos mayores.
- Referencia base (baseline) en investigación sobre modelos finlandeses de escala reducida: útil para comparar curvas de pérdida y estrategias de selección de checkpoint (tokens de asistente frente a secuencia completa).
- Demostración en espacios de Hugging Face: el modelo se enlaza desde el Space `jejeso/finnish-numpy-lm`, donde puede mostrarse como ejemplo educativo de inferencia en NumPy puro sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento y evaluación (pérdidas cruzadas) y ejemplos cualitativos con decodificación greedy:

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (tokens de asistente, epoca 13, checkpoint publicado) | 1,7676 |
| Perdida de evaluacion (secuencia completa, epoca 13) | 1,4937 |
| Mejor perdida de evaluacion (secuencia completa, epoca 12) | 1,4740 |
| Perdida final de entrenamiento | 0,5962 |
| Perdida final de evaluacion (secuencia completa) | 1,8263 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; la inferencia se ejecuta en CPU con NumPy. Los ~1,46M de parámetros ocupan apenas unos megabytes en memoria (del orden de 6 MB en float32), por lo que cabe en cualquier equipo.
- GPU recomendadas: no disponible; el repositorio no incluye código de inferencia en GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU, pero no hay implementación optimizada para GPU en el repositorio.
- Opciones de despliegue: no disponibles vLLM, llama.cpp, Ollama o TGI (no hay conversión GGUF ni tokenizador estándar de Hugging Face). El despliegue documentado es mediante los scripts `tiny_lm.py` y `np_llama.py` en NumPy puro, o cargando pesos y `config.json` en Transformers proporcionando `input_ids` generados por `TinyTokenizer`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia estructural del propio proyecto, el modelo emplea un esquema Llama de 4 capas y 1,46M de parámetros, pero no se dispone de tablas comparativas con alternativas de igual escala o de la misma tarea (chat finlandés).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta análisis de sesgos. Al estar entrenado sobre un dataset pequeño y específico, es previsible que reproduzca patrones y frases del corpus de entrenamiento.
- Riesgo de alucinación alto: el propio autor advierte de errores factuales y gramaticales; las muestras publicadas incluyen respuestas sin sentido (por ejemplo, haikus y recetas de avena incoherentes).
- Limitaciones de contexto: solo 256 tokens; no admite conversaciones largas ni documentos extensos.
- Limitaciones de idioma: únicamente finlandés; no se ha verificado soporte para otras lenguas.
- No calcula ni programa de forma fiable: el acierto aritmético observado (17 + 25 = 42) procede de los datos de entrenamiento; no hay garantía de generalización.
- Licencia Apache 2.0: permite uso comercial, pero el autor lo describe explícitamente como demostración experimental y no como modelo de producción; conviene no usarlo en sistemas donde la fiabilidad sea un requisito.
- Compatibilidad: `tokenizer.json` no es un tokenizador estándar de Hugging Face, por lo que `AutoTokenizer` no puede cargarlo directamente; es necesario usar la clase `TinyTokenizer`.
- Conocimiento desactualizado: el modelo no conoce eventos actuales, ya que el corpus de entrenamiento está congelado en el dataset indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/Tiny-FI-1.5M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset de evaluación: https://huggingface.co/datasets/jejeso/suomi-instruct-eval-156
- Demo (Space): https://huggingface.co/spaces/jejeso/finnish-numpy-lm
