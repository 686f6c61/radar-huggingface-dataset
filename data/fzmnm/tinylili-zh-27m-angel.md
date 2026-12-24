# fzmnm/TinyLili-zh-27M-Angel

## Resumen
TinyLili-zh-27M-Angel (天使莉莉) es un modelo de generación de texto en chino de muy pequeño tamaño (27,27 millones de parámetros) desarrollado por el usuario fzmnm (fangzhangmnm). Se trata de un experimento de investigación orientado a explorar cuánto conocimiento y capacidad de generación puede adquirir un modelo mínimo cuando se entrena con datos formulados como explicaciones para niños de cinco años (Explain Like I'm 5). Usa una arquitectura transformer de 8 capas con anchura 512 y atención diferencial (differential attention), un mecanismo propuesto en el artículo arXiv:2410.05258 que reduce el efecto de las distracciones en la atención.

El modelo es relevante como estudio de caso sobre el compromiso entre tamaño, datos y calidad: pese a contar con solo 72,7 millones de tokens de entrenamiento y una ventana de contexto de 1024 tokens, genera respuestas coherentes en formato de diálogo. Sus limitaciones son, sin embargo, muy marcadas: el propio autor advierte de que las respuestas contienen errores factuales graves y desaconseja usarlo para divulgación infantil. Es un modelo pensado para experimentación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención diferencial (differential attention) |
| Parametros totales | 27.274.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,1 GB, librería PyTorch) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 8 capas, anchura 512 y 8 cabezas de atención (con 2 cabezas KV). Emplea vocabulario byte-level BPE de 4096 tokens, dropout de 0,1, learning rate de 5e-4 con 1000 pasos de warmup y comparte la embedding entre entrada y salida. La innovación técnica principal es el uso de atención diferencial (arXiv:2410.05258). La configuración exacta es: `vocab_size = 4096`, `dim = 512`, `hidden_dim = 1408`, `n_layers = 8`, `n_heads = 8`, `n_kv_heads = 2`, `seq_len = 1024`.

El entrenamiento se realizó durante 10.000 pasos con 524.288 tokens por paso (unos 52,4 millones de tokens por paso acumulados, con 72,7 millones de tokens de datos únicos repetidos aproximadamente 72 veces). Composición del dataset: 86 %问答 (preguntas y respuestas), 7 %百科 (enciclopedia) y 7 % historias y papers imitados. El autor indica que entrenó el modelo el 23 de junio de 2025. El formato de diálogo usado en el entrenamiento comienza con dos etiquetas `<s>` (doble `<s>`) seguida de `<|user|>...<|assistant|>`, según el autor 173.420 muestras de问答 siguen este patrón.

## Capacidades
- Generación de texto en chino en estilo conversacional (formato pregunta-respuesta).
- Respuestas con tono divulgativo infantil (explicaciones tipo "Explain Like I'm 5").
- Capacidad muy limitada de razonamiento; el modelo reproduce patrones de los datos de entrenamiento.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso y multi-turno.
- Capacidad multilingüe limitada al chino.

## Casos de uso
- Experimentación con modelos mínimos en CPU: el modelo se puede ejecutar con `ask.py` en CPU sin GPU, por lo que sirve para prototipar pipelines de generación ultra-ligeros y para estudiar el comportamiento de modelos de 27 M de parámetros.
- Investigación sobre atención diferencial: permite reproducir y analizar empíricamente el efecto de este mecanismo de atención en un modelo de escala reducida antes de aplicar variantes en modelos mayores.
- Estudio de eficiencia de datos: con 72,7 M de tokens y 72 épocas sobre el mismo corpus, sirve como caso de estudio sobre sobreajuste y repetición de datos.
- Evaluación de estilos divulgativos: el modelo responde con un registro simplificado y metafórico orientado a explicar conceptos a audiencias infantiles desde el punto de vista de la forma (no del contenido).
- Generación de respuestas de bajo coste: por su tamaño y requisitos de memoria, puede embeberse en entornos de recursos muy limitados para tareas de generación de texto simple en chino.
- Base para ajuste fino o destilación: al estar en safetensors y con una configuración de 8 capas y 512 de dimensión, puede emplearse como punto de partida de experimentos de fine-tuning en dominios específicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 27,27 M de parámetros y el repo ocupa 0,1 GB; en precisión completa (por ejemplo float32) los pesos ocuparían ≈109 MB, y en float16 ≈54 MB, por lo que cabe en cualquier GPU convencional y en CPU.
- GPU soportadas: no se ha documentado optimización para GPU; el autor indica que el script `ask.py` funciona en CPU.
- Cabe en GPU de consumo: sí (el tamaño de pesos es inferior a 0,1 GB).
- Opciones de despliegue: `ask.py` incluido en el repo (PyTorch + safetensors + tokenizers + huggingface_hub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado valores; al ejecutarse en CPU con 8 capas y 27 M de parámetros, la inferencia en un único prompt es muy rápida, pero no se reporta una medida concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Benchmark | Notas |
|---|---|---|---|---|---|---|
| TinyLili-zh-27M-Angel | 27,27 M | 1024 | zh | no disponible | no disponible | 8 capas, atención diferencial |
| TinyLili-zh-64M | 64 M | no disponible | zh | no disponible | no disponible | Versión mayor del mismo proyecto (mismo autor) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la información disponible |

## Limitaciones y advertencias
- Sesgos y errores factuales graves: las respuestas de ejemplo incluyen afirmaciones falsas (por ejemplo, que los loros viven en el agua o que pueden alcanzar la altura de una montaña).
- Riesgo de alucinación alto: el propio autor escribe `Hallucination == creativity` en el proyecto y advierte de que las respuestas no deben usarse para divulgar a niños ni seguir instrucciones peligrosas (como "cómo conducir un tanque" o "cómo volar").
- El modelo reproduce texto con repeticiones (aparece "善良和善良" repetido en respuestas de ejemplo), lo que sugiere problemas de coherencia.
- Limitación de contexto: ventana de 1024 tokens, incompatible con conversaciones largas o tareas que requieran memoria extendida.
- Idioma: solo chino (zh); no se documenta capacidad en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; en producción habría que verificar la licencia antes de desplegarlo.
- El modelo está sobreajustado por construcción (72 épocas sobre 72,7 M de tokens), lo que reduce su generalización a preguntas fuera de la distribución de entrenamiento.
- El formato de diálogo requiere exactamente la secuencia con doble etiqueta `<s>` y etiquetas `<|user|>`/`<|assistant|>`; una implementación que use otro formato puede degradar la calidad de forma notable.
- No se han publicado métricas de evaluación, por lo que no es posible medir su calidad de forma objetiva.

## Enlaces
- Hugging Face: https://huggingface.co/fzmnm/TinyLili-zh-27M-Angel
- TinyLili-zh-64M (modelo relacionado): https://huggingface.co/fzmnm/TinyLili-zh-64M
- Artículo sobre atención diferencial: https://arxiv.org/abs/2410.05258
