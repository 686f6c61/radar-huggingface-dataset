# Lensarism/jev-sentiment-0.8b

## Resumen

jev-sentiment-0.8b es un modelo de análisis de sentimiento publicado por el usuario Lensarism (repositorio GitHub asociado: lens365) y construido como un ajuste fino del modelo base Qwen/Qwen3.5-0.8B-Base. No se trata de un modelo generativo de propósito general, sino de un artefacto de inferencia especializado en clasificación de sentimiento, empaquetado como adaptador LoRA junto con una cabeza de decisión, pesos conjuntos, metadatos del tokenizador y configuración del modelo. El repositorio ocupa aproximadamente 0,2 GB y no distribuye los pesos completos del modelo base, que debe descargarse por separado.

La relevancia de esta ficha es acotada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, con documentación mínima y sin resultados de benchmarks comparativos publicados más allá de las tres métricas que reporta el autor sobre un conjunto de test fijo de sentimiento. La licencia Apache 2.0 y el tamaño reducido del modelo base (0,8 mil millones de parámetros) lo hacen interesante como componente ligero en pipelines de clasificación, pero la ausencia de información sobre idiomas, datos de entrenamiento y procedimiento de evaluación limita seriamente su evaluación rigurosa.

La información disponible no permite confirmar la arquitectura interna del modelo base, la composición del dataset de ajuste ni el detalle del proceso de entrenamiento. Todo lo que sigue se limita a lo declarado en la model card y en los metadatos del repositorio de Hugging Face, y marca explícitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B-Base; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible con precision; el modelo base es de 0,8B parametros |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene adaptador LoRA y cabeza de decision, no pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, cabeza de decision, pesos conjuntos, tokenizador y config) |

## Arquitectura y entrenamiento

El modelo se distribuye como un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-0.8B-Base. El repositorio de Hugging Face contiene únicamente los ficheros de inferencia: el adaptador LoRA, una cabeza de decisión para la tarea de sentimiento, los pesos conjuntos resultantes de combinar adaptador y base, los metadatos del tokenizador y la configuración del modelo. Para cargarlo es necesario utilizar el código del proyecto alojado en github.com/lens365/jev-sentiment junto con el modelo base Qwen3.5-0.8B-Base, que no se incluye en este repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card tampoco detalla la arquitectura del transformer subyacente ni las características del tokenizador más allá de que se incluyen sus metadatos. La única información cuantitativa sobre el proceso es el resultado en el conjunto de test fijo de sentimiento: accuracy macro sobre la fuente de 0,7909, Brier score de 0,2857 y ECE-10 de 0,0235.

## Capacidades

- Clasificación de sentimiento: tarea principal para la que se ha ajustado el modelo, con una cabeza de decisión dedicada y métricas reportadas sobre un conjunto de test fijo.
- Calibración probabilística: el ECE-10 de 0,0235 sugiere una calibración razonablemente buena de las probabilidades emitidas, relevante para umbrales de decisión en producción.
- Inferencia ligera: al partir de un modelo base de 0,8B parámetros, el coste computacional de inferencia es bajo en comparación con modelos de mayor tamaño.
- Generación de texto: capacidad heredada del modelo base Qwen3.5-0.8B-Base, aunque no se documenta su uso para esta tarea en el ajuste.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo puede clasificar el tono de mensajes entrantes y priorizar la revisión humana de aquellos con sentimiento negativo o polarizado, aprovechando su bajo coste de inferencia y su calibración probabilística para fijar umbrales.
- Análisis de opiniones de producto a escala: integrado en un pipeline de procesamiento por lotes, permite etiquetar grandes volúmenes de reseñas con un modelo de 0,8B parámetros que cabe en hardware modesto, reduciendo el coste frente a alternativas de mayor tamaño.
- Monitorización de reputación de marca en redes sociales: el modelo puede puntuar menciones en tiempo casi real y alimentar paneles de alerta cuando la proporción de sentimiento negativo supera un umbral configurable.
- Enrutamiento de tickets de soporte: clasificar el sentimiento del cliente al abrir un ticket permite dirigir los casos negativos a agentes senior o a colas prioritarias, usando la cabeza de decisión del modelo como señal auxiliar.
- Investigación en análisis de sentimiento: al ser un ajuste fino reproducible sobre un modelo base público con licencia Apache 2.0, sirve como punto de partida o línea base en experimentos académicos sobre calibración y clasificación de sentimiento.
- Preetiquetado en anotación humana: el modelo puede generar etiquetas preliminares que los anotadores revisan y corrigen, acelerando la construcción de datasets de sentimiento con un coste computacional bajo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de test fijo de sentimiento reportados por el autor:

| Metrica | Valor |
|---|---|
| Accuracy macro (source-macro accuracy) | 0,7909 |
| Brier score | 0,2857 |
| ECE-10 | 0,0235 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares en la información disponible. Tampoco se detalla la composición ni el tamaño del conjunto de test fijo utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo base de 0,8B parámetros más un adaptador LoRA y una cabeza de decisión, la huella debería ser reducida, pero no se documentan cifras.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, es plausible que quepa en GPUs de consumo, pero no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del modelo base (0,8B) sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: el autor indica que debe cargarse con el código del proyecto github.com/lens365/jev-sentiment junto con el modelo base Qwen3.5-0.8B-Base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de adaptador LoRA más cabeza de decisión probablemente requiera el código específico del proyecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras alternativas de análisis de sentimiento ni con otros ajustes finos del mismo modelo base. Por tanto, la comparativa se declara no disponible.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla el dataset de entrenamiento, los idiomas soportados, la arquitectura del modelo base ni el procedimiento de evaluación, lo que impide una validación independiente.
- Métricas sobre un único conjunto: los resultados de accuracy, Brier y ECE-10 corresponden a un conjunto de test fijo no descrito; no hay evidencia de generalización a otros dominios o idiomas.
- Dependencia del código del proyecto: el repositorio no incluye los pesos completos del modelo base ni un pipeline estándar de transformers; la carga requiere el código de github.com/lens365/jev-sentiment, lo que añade riesgo de mantenimiento y compatibilidad.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del usado en el ajuste.
- Riesgo de alucinación: al ser un modelo de clasificación con cabeza de decisión, el riesgo principal no es la generación de texto libre sino la asignación errónea de etiquetas en dominios fuera de distribución.
- Sesgos: no se documentan sesgos conocidos, pero al no describirse la composición del dataset de ajuste no es posible evaluar sesgos demográficos, de dominio o de registro lingüístico.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base debe verificarse por separado para confirmar que su licencia es compatible con el uso previsto.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en producción ni de mantenimiento activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lensarism/jev-sentiment-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Código del proyecto: https://github.com/lens365/jev-sentiment
