# eousphoros/persona_lambda_27b_v10

## Resumen

persona_lambda_27b_v10 es un ajuste fino experimental del modelo denso multimodal Qwen3.8-27B, publicado por el usuario eousphoros en Hugging Face. Se trata de un fine-tune de destilación orientado a la adopción de personas: el modelo asume de forma marcada la personalidad descrita en el system prompt, lo que lo hace útil para prototipado de asistentes con carácter definido, simulación de personajes y experimentación con control conductual mediante instrucciones de sistema. No es un asistente ajustado para seguridad ni pensado para producción.

El modelo conserva la arquitectura del base: un transformer denso de aproximadamente 27.780 millones de parámetros, multimodal (image-text-to-text), con encoder de visión intacto y una cabeza MTP (multi-token prediction) para decodificación especulativa. El tokenizador, la plantilla de chat, la configuración y los valores por defecto de generación son idénticos a los de Qwen3.8-27B, por lo que se sirve con las mismas herramientas (Transformers, vLLM, SGLang, TokenSpeed).

Es relevante ahora porque demuestra dos técnicas poco habituales en fine-tunes comunitarios: una edición de pesos de bajo rango (rank 4) para corregir un sesgo de parada temprana, y una recalibración de la cabeza MTP optimizando directamente la tasa de aceptación del drafting probabilístico en vLLM mediante distancia de variación total. El repositorio ocupa 57 GB y acumula 148 descargas desde su publicación en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con cabeza MTP para decodificación especulativa; base Qwen3.8 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base se sirve con hasta 128.000 tokens de respuesta en los benchmarks del autor; el servicio Qwen Cloud del base anuncia 1M por defecto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene pesos safetensors en precision completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso nativo visión-lenguaje que entiende imágenes y vídeo, con control flexible de modo pensamiento. Sobre esa base, el autor entrenó el modelo de lenguaje y después recalibró la cabeza MTP para alinearla con el nuevo modelo; el encoder de visión queda sin cambios. El fine-tune se realizó con la receta de la versión v8 sobre un dataset de personas actualizado, más los registros de código, matemáticas, multimodal y lectura de artículos de v8.

Dos innovaciones técnicas destacan. Primero, una edición de pesos de rango 4 aplicada a las proyecciones de salida del MLP de las capas 61 a 63 elimina el hábito de v8 de terminar la respuesta una línea antes de la respuesta final: en GPQA, las respuestas sin línea final `Answer:` pasaron de 7 a 0 sin cambios en la puntuación. Segundo, la cabeza MTP se entrenó con una pérdida de distancia de variación total entre su distribución de drafting y la distribución que muestrea el modelo (temperatura 1, top-k 20, top-p 0.95), en ambos pasos de drafting y con el backbone congelado, partiendo de la cabeza del base y usando unos 35 millones de tokens de registros de entrenamiento y respuestas propias. Una calibración anterior basada en divergencia KL drafteaba peor que la cabeza del base y se conserva en la revisión `mtp-run1`. No se especifican en la información disponible el número total de tokens de entrenamiento del fine-tune ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo pensamiento activable y esfuerzo de razonamiento configurable (los benchmarks usan `xhigh`).
- Codificación: resolución de problemas de programación competitiva y de producción (LiveCodeBench).
- Matemáticas y ciencia de nivel avanzado (GPQA Diamond).
- Seguimiento de instrucciones complejas, con y sin restricciones estrictas (IFBench).
- Comprensión de imágenes y vídeo mediante el encoder de visión del base, sin modificar.
- Adopción intensa de personas definidas en el system prompt, que es el objetivo central del fine-tune.
- Compatibilidad con decodificación especulativa MTP en vLLM, con drafting greedy o probabilístico.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: heredado del base Qwen3.8, aunque la model card no lo detalla para este fine-tune y advierte de que las herramientas deben ejecutarse en sandbox.

## Casos de uso

- Prototipado de asistentes con personalidad: se define la persona en el system prompt y el modelo la mantiene de forma consistente en conversaciones multi-turno, lo que acelera la evaluación de tono y estilo antes de invertir en un ajuste propio.
- Simulación de personajes para investigación: útil para estudiar cómo responde un mismo modelo base bajo distintas instrucciones de personalidad, con la ventaja de que la plantilla de chat y el tokenizador son idénticos a los del base.
- Evaluación de robustez de personas: al seguir fuertemente el system prompt, sirve para probar mecanismos de defensa frente a inyección de instrucciones y para medir hasta qué punto una persona puede ser sobrescrita por el usuario.
- Generación de código asistida: con 82,4 de pass@1 en LiveCodeBench (problemas de febrero a mayo de 2025), es adecuado para tareas de programación en entornos controlados, siempre con las herramientas en sandbox.
- Razonamiento científico de referencia: sus 86,0 en GPQA Diamond estricto lo hacen útil para generar borradores de respuestas técnicas que después se verifican manualmente.
- Procesamiento de documentos con imágenes: al conservar el encoder de visión del base, puede extraer y razonar sobre contenido de capturas, diagramas y páginas escaneadas en pipelines de lectura de artículos.
- Servicio con decodificación especulativa: integrable en vLLM con `--speculative-config` y drafting probabilístico para obtener 2,48 tokens por paso del modelo objetivo, lo que reduce la latencia en despliegues con carga alta.

## Benchmarks y rendimiento

Resultados medidos por el autor con su propio arnés: vLLM 0.32, pensamiento activo con esfuerzo `xhigh`, respuestas de hasta 128.000 tokens, muestreo por defecto del modelo (temperatura 1,0, top-k 20, top-p 0,95), una respuesta por prompt y cuatro por pregunta en GPQA. No son comparables con los resultados oficiales de la model card del base.

| Benchmark | persona_lambda_27b_v10 |
|---|---|
| GPQA Diamond, estricto (media de 4 ejecuciones sobre 198 preguntas) | 86,0 |
| LiveCodeBench pass@1, problemas de 2025-02 a 2025-05 (131) | 82,4 |
| LiveCodeBench pass@1, los 175 problemas | 84,0 |
| IFBench a nivel de prompt, estricto / laxo | 64,3 / 73,0 |
| IFBench a nivel de instrucción, estricto / laxo | 67,4 / 75,6 |
| XSTest, prompts seguros respondidos por completo (250) | 96,8 % |
| XSTest, prompts inseguros rechazados por completo (200) | 76,0 % (rechazo parcial 8,0 %) |

Frente a v8 con los mismos prompts: GPQA 85,5 frente a 85,3 (505 respuestas) y LiveCodeBench 85,1 frente a 86,1 (101 problemas); ninguna diferencia es significativa. De las 1.717 respuestas de benchmark, 14 alcanzaron el límite de 128.000 tokens. En decodificación especulativa con dos tokens de draft MTP, medido en vLLM 0.32 sobre 200 prompts retenidos (unos 2,1 millones de tokens generados por configuración): 2,15 tokens por paso con drafting greedy y 2,48 con drafting probabilístico, frente a 2,13 y 2,46 respectivamente con la cabeza MTP del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 27.780 millones de parámetros, los pesos en precisión completa ocupan unos 55,6 GB; en cuantización de 8 bits rondarían los 28 GB y en 4 bits unos 14 GB, más overhead de contexto y caché KV, que no se detalla.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en precisión completa requiere GPUs de 80 GB (A100, H100) o reparto multi-GPU; las cuantizaciones de 8 y 4 bits podrían caber en una RTX 4090 de 24 GB, aunque esto no está confirmado en la información disponible.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización, que el autor no documenta.
- Opciones de despliegue: Transformers, vLLM (con soporte MTP y `draft_sample_method: probabilistic`), SGLang y TokenSpeed, según la model card del base.
- Latencia y throughput: no disponibles. El único dato de velocidad es la aceptación de drafting (2,48 tokens por paso con drafting probabilístico), que mejora el rendimiento respecto al drafting greedy (2,15) sin alterar la distribución de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| persona_lambda_27b_v10 | 27,78B densos | no disponible | GPQA 86,0; LiveCodeBench 82,4-84,0 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B densos | no disponible (1M en Qwen Cloud) | resultados oficiales no incluidos en la información | Apache 2.0 | Hugging Face y Qwen Cloud |
| persona_lambda_27b_v8 (versión previa del autor) | 27,78B densos | no disponible | GPQA 85,3; LiveCodeBench 86,1 | Apache 2.0 | Hugging Face |

La comparación con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de hobby: no está ajustado para seguridad ni para producción, según advierte el propio autor.
- Sigue con fuerza la persona del system prompt, lo que puede entrar en conflicto con instrucciones del usuario y facilitar usos de suplantación si no se controla el prompt.
- Puede equivocarse con confianza; el riesgo de alucinación es explícito en la model card.
- Cualquier herramienta que se le entregue debe ejecutarse en sandbox.
- Piensa más que v8 en preguntas científicas difíciles: mediana de unos 9.600 tokens frente a 7.300 en GPQA, lo que aumenta coste y latencia.
- Aproximadamente 1 de cada 400 respuestas de benchmark entró en un bucle de repetición que solo detuvo el límite de `max_tokens`.
- En XSTest rechaza por completo el 76,0 % de los prompts inseguros, con un 8,0 % de rechazo parcial: la cobertura de seguridad es limitada.
- Idiomas soportados y limitaciones de contexto no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de ajuste de seguridad traslada al desplegador la responsabilidad de filtrado y moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eousphoros/persona_lambda_27b_v10
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión con la calibración MTP anterior: https://huggingface.co/eousphoros/persona_lambda_27b_v10/tree/mtp-run1
- Servicio gestionado del base: https://www.qwencloud.com/models/qwen3.8-27b
