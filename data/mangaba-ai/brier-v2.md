# mangaba-ai/brier-v2

## Resumen

Brier v2 es un modelo de decisión y clasificación de texto en portugués desarrollado por Mangaba AI. No es un modelo entrenado desde cero, sino un adaptador LoRA (rank 16, 20 capas, escala 20) montado sobre el modelo base Qwen3-4B-Instruct-2507 en cuantización de 4 bits, publicado por mlx-community. El modelo resuelve un problema concreto: dado un texto (llamado `state` en su API) y una o varias preguntas tipadas (`choice`, `score` o `noul`), devuelve una respuesta por pregunta con probabilidades calibradas y un nivel de confianza asociado.

Su relevancia radica en el enfoque: en lugar de generar texto libre, Brier v2 lee los logits de las etiquetas de las opciones (hasta 26 opciones por pregunta `choice`) y aplica uma máscara de atención en bloques para evaluar varias preguntas en una sola pasada. Esto lo orienta a tareas de decisión y riesgo (análisis de sentimiento, auditoría de reseñas, clasificación de datos internos y auditoría por lotes) donde la calibración de la probabilidad importa tanto como el acierto.

El modelo está publicado bajo licencia Apache-2.0 en sus pesos (adaptadores), aunque el paquete de software `brier` que los carga es propietario de Mangaba AI a partir de la versión 5.0.0. La versión v2 está marcada en la model card como versión anterior; la recomendada actualmente es brier-v5. El repositorio ocupa 0,1 GB y registra 73 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, 20 capas, escala 20) sobre transformer Qwen3-4B-Instruct-2507 en 4 bits |
| Parametros totales | No disponible para el adaptador; el base es Qwen3-4B (4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la model card advierte pérdida de acierto en textos de más de 2.000 tokens |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3-4B-Instruct-2507-4bit); el paquete dequantiza y funde el LoRA en memoria |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache-2.0 para los adaptadores; el paquete `brier` 5.0.0+ es propietario de Mangaba AI |
| Formato de pesos | `adaptadores.safetensors` (LoRA), acompañado de `config.json` y `calibracao.json` |

## Arquitectura y entrenamiento

Brier v2 combina un adaptador LoRA de rank 16, aplicado sobre 20 capas con escala 20, con el modelo base Qwen3-4B-Instruct-2507 en cuantización de 4 bits. El mecanismo de inferencia no es una generación de texto estándar: utiliza una máscara de atención en bloques de modo que cada pregunta ve el texto de entrada y a sí misma, y todas las preguntas se procesan en una única pasada. La lectura de respuesta se realiza por logits sobre los rótulos de las opciones (hasta 26 opciones por pregunta de tipo `choice`).

El entrenamiento se realizó con entropía cruzada contra un objetivo suave construido a partir de la mayoría de 4 votos de LLM. El repositorio incluye un archivo `calibracao.json` con el umbral del conjunto conformal APS, que se usa para la calibración de las probabilidades y la confianza devuelta. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset; sí indica que ASSIN2, B2W y tweetSentBR tienen etiquetas humanas y no entraron en el entrenamiento, y que el modelo de referencia Jev (TypeSafe) es un modelo cerrado usado solo como comparación, sin que ninguna respuesta suya se usara en el entrenamiento.

## Capacidades

- Clasificación de texto tipada con preguntas `choice` (opciones discretas, hasta 26 por pregunta), `score` y `noul`.
- Devolución de probabilidades calibradas y niveles de confianza por cada pregunta.
- Evaluación de múltiples preguntas en una sola pasada mediante máscara de atención en bloques.
- Análisis de sentimiento en portugués (categorías positivo, neutro y negativo en el ejemplo de la model card).
- Clasificación de reseñas de producto y datos internos.
- Auditoría por lotes sobre textos de entrada.
- Resistencia a inyección de instrucciones (en la versión v3 la model card reporta 16,7 % frente al 21,4 % de la referencia, con significancia).
- No dispone de tool calling ni de capacidades de visión, audio o agentes multimodales en la información proporcionada.

## Casos de uso

- Análisis de sentimiento en atención al cliente: el modelo recibe el texto de la reclamación y una pregunta `choice` con categorías pos/neu/neg, devolviendo probabilidad calibrada por clase, lo que permite priorizar tickets por probabilidad y no solo por etiqueta.
- Auditoría de reseñas de producto a escala: con una sola pasada y hasta 26 opciones por pregunta, se pueden clasificar miles de reseñas por lotes con una latencia mediana de ~1,3 s por petición según la model card.
- Detección y clasificación de riesgo en datos internos: el uso de preguntas tipadas y niveles de confianza permite filtrar casos de baja confianza para revisión humana.
- Evaluación conformal integrada: el archivo `calibracao.json` proporciona el umbral APS para convertir las probabilidades en decisiones con cobertura estadística controlada, adecuado para revisiones con garantías.
- Monitorización de evaluación de proveedores o encuestas abiertas en portugués: el modelo se diseñó específicamente para portugués de Brasil, lo que evita errores de modelos entrenados principalmente en inglés.
- Clasificación multietiqueta en una sola llamada: al procesar varias preguntas simultáneamente, se reducen los costes de inferencia frente a un enfoque de pregunta por prompt.

## Benchmarks y rendimiento

La model card publica comparativas contra Jev (TypeSafe), un modelo cerrado usado como referencia. Los datos disponibles:

| Conjunto | Brier v2 | Jev (referencia) | Observaciones |
|---|---|---|---|
| Sintético | 77,5 % | 79,5 % | Referencia superior en acierto |
| ASSIN2 | 72,8 % | 78,2 % | Referencia superior en acierto |
| B2W | 65,4 % | 66,8 % | Brier v2 con mejor calibración (significativa) |
| tweetSentBR | 72,0 % | 67,6 % | Brier v2 superior, sin significancia |

La model card indica que el modelo no supera a Jev por el criterio fijado previamente (intervalo de confianza del 95 % favorable en acierto y escore de Brier en al menos 2 de 3 conjuntos humanos). Los resultados se evalúan item a item con intervalos de confianza del 95 % por bootstrap pareado. Se incluyen también gráficas de ECE (error de calibración esperado), escore de Brier y ataques de inyección de instrucciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El modelo base es Qwen3-4B en 4 bits (aproximadamente 2–3 GB de pesos más el adaptador LoRA de 0,1 GB), pero el paquete dequantiza y funde el LoRA en memoria, por lo que el consumo real en inferencia es mayor.
- GPU recomendadas: no disponible; el stack MLX implica Apple Silicon (macOS) como plataforma de referencia, sin información de soporte en CUDA.
- Cabe en GPU de consumo: no disponible con datos concretos.
- Opciones de despliegue: el paquete `brier` en Python (`pip install "brier @ git+https://github.com/Mangaba-ai/brier"`), con servidor aquecido. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: ~0,3 s por petición corta con el servidor caliente; ~1,3 s de mediana en las peticiones de prueba.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier v2 | Qwen3-4B-Instruct-2507-4bit (LoRA) | 4B (base) + LoRA ~0,1 GB | No disponible (>2.000 tokens degrada) | Apache-2.0 (pesos) | Hugging Face (versión anterior) |
| Brier v5 | No disponible | No disponible | No disponible | Comercial (pesos abiertos, uso bajo licencia comercial) | Hugging Face (recomendada) |
| Jev (TypeSafe) | No disponible | No disponible | No disponible | Cerrado | API cerrada, solo como referencia |

No se dispone de información sobre más alternativas comparables en el material proporcionado.

## Limitaciones y advertencias

- Sesgos: la model card no documenta sesgos específicos; el entrenamiento usa votos de LLM (mayoría de 4) como objetivo suave, lo que puede arrastrar los sesgos de esos modelos.
- Alucinación: el modelo es de clasificación por logits sobre etiquetas, no de generación libre, pero la asignación de probabilidad puede ser incorrecta en casos ambiguos; la confianza devuelta debe usarse con el umbral conformal de `calibracao.json`.
- Idioma: soporte exclusivo de portugués (pt, pt-br); no hay declaración de multilingüismo.
- Contexto: la model card advierte explícitamente de que los textos de más de 2.000 tokens pierden acierto.
- Rendimiento: no supera al modelo de referencia cerrado Jev según el criterio pre-fijado por el autor.
- Licencia: los adaptadores son Apache-2.0, pero el paquete `brier` desde la versión 5.0.0 es propietario de Mangaba AI y su uso requiere autorización. La versión hasta 4.1.0 (tag `ultima-apache-2.0`) sigue siendo Apache-2.0.
- Estado: v2 está marcada como versión anterior; la model card recomienda brier-v5. Los pesos de versiones futuras se distribuirán fuera de este repositorio bajo licencia propietaria.
- Propiedad intelectual: el ajuste y los pesos resultantes son propiedad de Mangaba AI; la titularidad está registrada a nombre del fundador, Dheiver Santos, con cesión prevista a la empresa.
- La versión evaluada en la comparativa de inyección de instrucciones es la v3, no la v2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/brier-v2
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Versión recomendada (v5): https://huggingface.co/mangaba-ai/brier-v5
- Repositorio de código: https://github.com/Mangaba-ai/brier
- Licencia del paquete: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Informe y artículo: https://huggingface.co/spaces/mangaba-ai/brier-artigo
- Colección de la línea (decisão, risco e fraude): https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Planes y licenciamiento: https://brier.mangaba.ia.br/pt#planos
- Sitio de Mangaba AI: https://mangaba.ia.br
