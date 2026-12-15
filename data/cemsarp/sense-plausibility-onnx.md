# CemSarp/sense-plausibility-onnx

## Resumen

Sense plausibility rater es un modelo de clasificación de texto en formato ONNX desarrollado por CemSarp (Grupo 20) para la tarea SemEval-2026 Task 5. Se trata de un ajuste fino de `microsoft/deberta-v3-large` con adaptadores LoRA fusionados, diseñado para puntuar la plausibilidad de un sentido de palabra dentro de una historia. El modelo recibe como entrada una historia anotada con tokens marcadores (`[PRE]`, `[HOM]`, `[END]`) junto con la definición y un ejemplo del sentido candidato, y devuelve una puntuación de plausibilidad en una escala de 1 a 5.

La relevancia de esta ficha radica en su orientación a despliegue en navegador: el modelo se distribuye cuantizado a 4 bits (pesos matriciales en 4 bits asimétricos con bloques de 32, embeddings en int8) en un único fichero `model_q4.onnx` de 433 MB, ejecutable con ONNX Runtime Web sobre WebGPU o WebAssembly mediante transformers.js. El repositorio completo ocupa 0,8 GB y la longitud máxima de entrada es de 144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) con adaptadores LoRA fusionados y cabeza QuadPool |
| Parametros totales | No disponible (modelo base DeBERTa-v3-large con LoRA fusionado; cifra exacta no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 144 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | 4 bits asimetrico con bloques de 32 para pesos matriciales; int8 para embeddings; solo operadores estandar |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | ONNX (`model_q4.onnx`, 433 MB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-large`, un encoder transformer con atención desacoplada, y le añade adaptadores LoRA que se fusionan en los pesos finales. Sobre la representación del encoder se aplica una cabeza de tipo QuadPool, que agrega las representaciones de los tokens marcadores `[PRE]`, `[HOM]` y `[END]` para producir una puntuación escalar de plausibilidad. La entrada se construye como un par de secuencias: la historia con marcadores y la información del sentido candidato en el formato `word: definition. Example: …`, con un máximo de 144 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se entrenó en el contexto de SemEval-2026 Task 5 (Grupo 20, proyecto AmbiStory). La cuantización a 4 bits mantiene una correlación de 0,992 y una diferencia absoluta media de 0,096 respecto a las predicciones de test en precisión completa bloqueadas, según el fichero `agreement.json` mencionado en la model card.

## Capacidades

- Puntuación de plausibilidad de sentidos de palabra en contexto (word sense disambiguation) con salida numérica en escala 1-5.
- Procesamiento de pares de secuencias con tokens marcadores especiales (`[PRE]`, `[HOM]`, `[END]`).
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU o WebAssembly.
- Integración con transformers.js para despliegue cliente-side.
- Clasificación de texto con cabeza QuadPool sobre representaciones de DeBERTa-v3-large.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Desambiguación de sentidos en aplicaciones educativas: el modelo puntúa qué sentido de una palabra encaja mejor en una historia, permitiendo feedback automático en ejercicios de vocabulario o comprensión lectora.
- Procesamiento en el cliente sin servidor: al ejecutarse con ONNX Runtime Web sobre WebGPU o WebAssembly, puede integrarse en extensiones de navegador o aplicaciones web que necesiten evaluar plausibilidad sin enviar datos a un backend.
- Filtrado de anotaciones en corpus: en pipelines de anotación de sentidos, el modelo puede priorizar o descartar candidatos con puntuaciones extremas antes de la revisión humana.
- Evaluación de sistemas WSD: como componente de referencia para comparar salidas de otros sistemas de desambiguación en el marco de SemEval-2026 Task 5.
- Detección de usos atípicos de palabras: puntuaciones bajas pueden señalar sentidos improbables o errores en textos generados, útil en control de calidad de contenido.
- Investigación en semántica léxica: permite reproducir experimentos de plausibilidad de sentidos con un modelo ligero y desplegable en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo en precisión completa: correlación de 0,992 y diferencia absoluta media de 0,096 en las predicciones de test bloqueadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero cuantizado ocupa 433 MB; con overhead de runtime se estima un uso de memoria en torno a 0,5-1 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; en servidor, GPU consumer o integradas son suficientes dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 1-2 GB de memoria disponible, e incluso en CPU vía WebAssembly.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly), transformers.js; también ONNX Runtime en servidor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CemSarp/sense-plausibility-onnx | No disponible (base DeBERTa-v3-large + LoRA) | 144 tokens | Clasificacion de plausibilidad de sentidos | other | ONNX, 433 MB |
| microsoft/deberta-v3-large | ~435 M | 512 tokens | Encoder general | MIT | Hugging Face |
| Modelos WSD basados en DeBERTa-v3-large (precision completa) | ~435 M | 512 tokens | Clasificacion WSD | MIT (base) | Hugging Face |

La comparativa se limita al modelo base y a la variante en precisión completa del mismo proyecto, ya que no se dispone de información sobre alternativas específicas de la tarea SemEval-2026 Task 5. Frente al modelo base, esta versión añade la cabeza QuadPool, los tokens marcadores y la cuantización a 4 bits para despliegue en navegador, a costa de reducir la longitud de contexto a 144 tokens.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos; es necesario consultar el repositorio antes de usar comercialmente.
- Longitud de contexto limitada a 144 tokens, insuficiente para historias largas o documentos extensos.
- Idiomas soportados no disponibles; el modelo está orientado a la tarea SemEval-2026 Task 5 y su dominio de aplicación es específico.
- Riesgo de alucinación no aplica en el sentido generativo, pero la puntuación puede ser poco fiable fuera de la distribución de entrenamiento (historias y definiciones del corpus SemEval).
- La cuantización a 4 bits introduce una diferencia media de 0,096 respecto al modelo en precisión completa; en casos límite puede alterar el orden de candidatos.
- El modelo no genera texto ni soporta tool calling; su uso está restringido a puntuación de plausibilidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Dependencia de operadores ONNX estándar y de ONNX Runtime Web para el despliegue en navegador.

## Enlaces

- Hugging Face: https://huggingface.co/CemSarp/sense-plausibility-onnx
- Repositorio GitHub (código, notebooks, informe y demo): https://github.com/CemSarp/SemEval-Task-5-WSD
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
