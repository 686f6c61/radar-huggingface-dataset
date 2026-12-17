# andstor/PatchFinder

## Resumen

PatchFinder es un modelo de clasificación binaria desarrollado por el usuario andstor que, partiendo del encoder CodeReviewer de Microsoft, evalúa si un commit de Git corrige una vulnerabilidad descrita en un CVE. El modelo recibe como entrada una descripción de CVE, un mensaje de commit y un diff de Git en bruto, y devuelve una probabilidad sigmoide de que ese commit sea la corrección de la vulnerabilidad referida. Se trata de la fase 2 (puntuación neuronal) de un sistema de recuperación y ranking de parches; la fase 1 (recuperación léxica y semántica de candidatos) no está incluida en el repositorio.

Con 109.697.665 parámetros y un tamaño de repositorio de 0,4 GB, el modelo se publica como un paquete autocontenido que incluye pesos SafeTensors, tokenizador, configuración personalizada, pipeline de Transformers con código propio y los parámetros de NLTK necesarios. Su relevancia radica en que automatiza la tarea de vincular CVEs con commits de corrección, un paso crítico en la gestión de vulnerabilidades y en la construcción de bases de datos de parches de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CodeReviewer, base de Microsoft) con cabeza de clasificación binaria |
| Parametros totales | 109.697.665 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens para descripción de CVE; 512 tokens para mensaje+diff (entradas separadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (preprocesamiento con NLTK en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder CodeReviewer de Microsoft, preentrenado sobre código y revisiones de código, y le añade una cabeza de clasificación binaria que produce un único logit por par CVE-commit. La entrada se divide en dos flujos: la descripción del CVE se tokeniza a 128 tokens y el mensaje de commit concatenado con el diff se tokeniza a 512 tokens. Ambos pasan por el mismo encoder de forma independiente y se concatenan las representaciones del primer token de cada flujo (no la media de tokens), seguidas de dropout y la cabeza clasificadora. La probabilidad final es una sigmoide, no un softmax de dos clases.

El preprocesamiento elimina el contexto del diff, reescribe las cabeceras de hunk, conserva los diffs mínimos por archivo y recorta a las primeras 1.000 líneas del texto resultante. Después se aplica `word_tokenize` de NLTK en inglés por separado a descripción, mensaje y diff, y se unen mensaje y diff con un espacio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación binaria CVE-commit: devuelve la probabilidad de que un commit corrija la vulnerabilidad descrita en un CVE.
- Procesamiento de diffs de Git en bruto, con limpieza de contexto y cabeceras de hunk.
- Puntuación por lotes: acepta una lista de diccionarios y devuelve una probabilidad por par en el mismo orden.
- Integración con el pipeline `text-classification` de Transformers mediante código personalizado (`trust_remote_code=True`).
- Interfaz directa con `AutoModel` y `AutoModelForSequenceClassification` para texto ya preprocesado.
- Funcionamiento offline tras la descarga de los activos de una revisión concreta.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Vinculación automática de CVEs con commits: dado un CVE y un conjunto de commits candidatos recuperados en una fase previa, PatchFinder puntúa cada par y permite ordenar por probabilidad decreciente para identificar el parche.
- Construcción de bases de datos de parches de seguridad: alimentar un corpus histórico de commits y CVEs para anotar qué commits corresponden a correcciones de vulnerabilidades conocidas.
- Priorización en gestión de vulnerabilidades: al evaluar un repositorio con dependencias afectadas, puntuar los commits disponibles para determinar cuáles son los parches relevantes antes de aplicar actualizaciones.
- Auditoría de código y respuesta a incidentes: verificar si un commit propuesto en una revisión interna corrige una vulnerabilidad concreta descrita en un informe.
- Investigación en minería de repositorios: generar etiquetas CVE-commit a escala para estudios empíricos sobre correcciones de seguridad.
- Filtrado en pipelines de CI/CD de seguridad: integrar el scorer como paso de verificación que asigne una probabilidad de corrección a commits candidatos antes de la revisión humana.
- Evaluación comparativa de sistemas de recuperación: usar las probabilidades como señal de ranking para medir la calidad de la fase 1 de recuperación de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,7 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,44 GB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el ejemplo de la model card usa `device="cpu"`.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o inferiores, e incluso en CPU.
- Opciones de despliegue: pipeline `text-classification` de Transformers con `trust_remote_code=True`; interfaz directa con `AutoModel` y `AutoModelForSequenceClassification`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card recomienda `batch_size=1` (valor por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatchFinder (andstor) | 109.697.665 | 128 + 512 tokens | Clasificación CVE-commit | no disponible | Hugging Face |
| VulFixMiner (mencionado en la model card) | no disponible | no disponible | Clasificación de diffs de corrección (no condicionada por CVE) | no disponible | Paquete independiente mencionado |
| CodeReviewer (microsoft) | no disponible | no disponible | Modelo base de revisión de código | no disponible | Hugging Face (modelo base) |

La diferencia clave frente a VulFixMiner es que PatchFinder es condicionado por CVE: un diff aislado no basta, se requiere también la descripción del CVE y el mensaje de commit. CodeReviewer es el encoder base sobre el que se construye PatchFinder, no un competidor directo en la tarea de ranking de parches.

## Limitaciones y advertencias

- La fase 1 de recuperación de candidatos (léxica y semántica) no está incluida; el modelo solo puntúa pares ya recuperados.
- Requiere `trust_remote_code=True` porque la arquitectura de doble entrada no es un modelo nativo de Transformers; se recomienda revisar el código personalizado y fijar una revisión inmutable para reproducibilidad.
- El pipeline estándar de `text-classification` no implementa la ruta de doble entrada; es obligatorio usar el pipeline personalizado.
- La inferencia alojada y los widgets de Hugging Face no garantizan soporte para código personalizado arbitrario.
- El preprocesamiento usa NLTK en inglés, lo que limita el tratamiento de descripciones y mensajes en otros idiomas.
- La descripción del CVE se trunca a 128 tokens y el mensaje+diff a 512 tokens, con recorte previo a las primeras 1.000 líneas del diff.
- Todos los archivos de un commit comparten un único mensaje+diff; no hay promediado por archivo.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La salida es una probabilidad sigmoide, no una clasificación calibrada de dos clases; debe interpretarse como score de ranking.
