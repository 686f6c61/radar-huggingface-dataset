# KyleLeung/web_attack_finetuned

## Resumen

`KyleLeung/web_attack_finetuned` es un modelo de clasificación de texto publicado en Hugging Face por el usuario KyleLeung. Por su nombre y por los tags del repositorio, se trata de un ajuste fino (fine-tuning) de DistilBERT orientado a la detección de ataques web, presumiblemente a partir de peticiones HTTP o cargas útiles (payloads) clasificadas como maliciosas o benignas. El modelo cuenta con 66.955.010 parámetros, coherente con la arquitectura DistilBERT-base (66 millones de parámetros), y se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 0,3 GB.

La relevancia de este modelo es acotada: se publicó con descargas y likes a cero, y su model card es la plantilla autogenerada por Hugging Face sin ningún campo completado por el autor. No hay información sobre el conjunto de datos de entrenamiento, el esquema de etiquetas, el procedimiento de ajuste ni métricas de evaluación. Para un equipo que evalúe su uso en producción, esto implica que cualquier decisión debe basarse en una validación propia, no en la documentación del autor.

Se trata, por tanto, de un modelo pequeño, ligero y presumiblemente desplegable en CPU, pero con un nivel de documentación prácticamente nulo. Esta ficha recoge únicamente lo que puede verificarse a partir de los metadatos del repositorio y advierte explícitamente de los vacíos de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), según tag `distilbert` |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite 512 tokens como máximo por arquitectura, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors en precisión original; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de 6 capas obtenido por destilación de conocimiento a partir de BERT-base, con 66 millones de parámetros y una dimensionalidad de representación de 768. El tag `distilbert` del repositorio y el recuento exacto de parámetros (66.955.010) confirman esta base. La tarea declarada en el pipeline es `text-classification`, por lo que la cabeza de salida es una capa de clasificación sobre el token `[CLS]`, con un número de etiquetas que no se especifica en la información disponible.

No hay ningún dato sobre el entrenamiento: ni el número de tokens, ni la composición del corpus, ni el número de épocas, ni hiperparámetros, ni si hubo aumento de datos o balanceo de clases. Tampoco se documenta el esquema de etiquetas (por ejemplo, binario malicioso/benigno o multiclase por tipo de ataque). La model card es la plantilla estándar de Hugging Face con todos los campos marcados como `[More Information Needed]`, incluyendo developed by, training data, training procedure y evaluation. No se puede confirmar ninguna innovación técnica más allá de la propia destilación de DistilBERT.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado presumiblemente a etiquetar entradas como ataque web o tráfico legítimo.
- Detección de patrones de ataque web: por el nombre del modelo (`web_attack_finetuned`), se infiere un ajuste sobre peticiones HTTP, URLs o payloads, aunque el autor no lo documenta.
- Inferencia ligera: al ser un modelo de 66 millones de parámetros, es apto para ejecución en CPU y para despliegues de baja latencia.
- Compatibilidad con Text Embeddings Inference: el tag `text-embeddings-inference` sugiere que puede servirse mediante el stack TEI de Hugging Face, aunque para clasificación la integración natural es el pipeline de transformers.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse en Inference Endpoints de Hugging Face.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio, modo thinking ni capacidades multilingües.

## Casos de uso

- Filtrado de peticiones HTTP en un WAF: el modelo podría puntuar cada request entrante y elevar una alerta cuando la probabilidad de ataque supere un umbral, como capa adicional a reglas tipo ModSecurity. Su tamaño reducido permite evaluarlo en línea sin añadir latencia significativa.
- Triaje de logs de acceso: procesar en lote registros de servidor web y etiquetar las entradas sospechosas para que un analista humano revise solo el subconjunto marcado, reduciendo el volumen de revisión manual.
- Detección de payloads en APIs: clasificar cuerpos de petición JSON o formularios antes de que lleguen a la lógica de negocio, como pre-filtro barato en un API gateway.
- Enriquecimiento de alertas SIEM: usar la etiqueta del modelo como señal adicional en la correlación de eventos, ayudando a priorizar incidentes.
- Investigación y docencia en seguridad: servir como ejemplo reproducible de fine-tuning de DistilBERT para clasificación de tráfico malicioso, siempre que se valide con un corpus propio.
- Prototipado rápido en CPU: al caber en cualquier máquina sin GPU, permite montar un PoC de clasificación de ataques en entornos con recursos limitados antes de invertir en modelos mayores.
- Clasificación por lotes en pipelines de datos: integrarlo en un job de Spark o similar para etiquetar grandes volúmenes de tráfico histórico, dado su bajo coste computacional por inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (accuracy, precision, recall, F1), ni conjunto de test, ni comparación con baselines. El autor tampoco documenta el esquema de etiquetas, lo que impide incluso reproducir una evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 millones de parámetros × 4 bytes ≈ 268 MB de pesos, más activaciones y overhead del runtime). En fp16, aproximadamente 134 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4, L4 o incluso una GTX 1650 bastan. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y en CPU.
- Opciones de despliegue: pipeline de `transformers` (PyTorch), `text-embeddings-inference` según el tag del repositorio, Inference Endpoints de Hugging Face, y exportación a ONNX Runtime para inferencia en CPU. No se publican pesos GGUF, por lo que llama.cpp/Ollama no son viables sin conversión previa.
- Latencia y throughput estimados: no disponibles. Para un modelo de este tamaño en CPU moderna se espera un throughput del orden de cientos a miles de secuencias cortas por segundo, pero es una estimación arquitectónica, no un dato medido del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KyleLeung/web_attack_finetuned | 66,9 M | no disponible | Clasificación de texto (ataques web, inferido) | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base, sin cabeza de clasificación específica | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Modelo base | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos especializados en detección de ataques web | no disponible | no disponible | Clasificación de tráfico malicioso | variable | no disponible |

La comparación relevante es con el modelo base del que deriva: `distilbert-base-uncased`, de licencia Apache 2.0 y documentación completa. El modelo de KyleLeung no declara licencia, lo que en la práctica equivale a ausencia de permiso explícito para uso comercial. No se dispone de información sobre modelos comparables específicos de detección de ataques web con los que contrastar rendimiento.

## Limitaciones y advertencias

- Documentación inexistente: la model card es la plantilla autogenerada sin ningún campo completado. No se conoce el esquema de etiquetas, el dominio de entrenamiento ni el rendimiento esperado.
- Licencia no declarada: sin licencia explícita, el uso comercial queda en un limbo legal; conviene contactar con el autor o tratar el modelo como no apto para producción.
- Riesgo de alucinación y falsos positivos: como clasificador, puede etiquetar tráfico legítimo como ataque (falsos positivos) o dejar pasar ataques evadidos; sin métricas publicadas no puede calibrarse el umbral de decisión.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no puede evaluarse el sesgo hacia tipos concretos de ataque, lenguajes de programación, codificaciones (URL encoding, base64) o regiones geográficas.
- Cobertura de idiomas no declarada: se desconoce si el modelo funciona con payloads en idiomas distintos del inglés o con contenido no ASCII.
- Contexto limitado por arquitectura: DistilBERT está acotado a 512 tokens; payloads o logs más largos requerirán truncamiento, con la pérdida de señal que ello implica.
- Sin garantías de robustez frente a adversarial examples: no hay evidencia de que el ajuste incluya entrenamiento adversarial, por lo que la evasión mediante ofuscación es un riesgo real.
- Repositorio sin actividad: cero descargas y cero likes en el momento de la consulta, sin historial de mantenimiento ni issues; no hay comunidad que valide su comportamiento.
- Fecha de creación futura en los metadatos (2026-12-09): conviene verificar la procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KyleLeung/web_attack_finetuned
- Paper de DistilBERT (referencia de la arquitectura base): https://arxiv.org/abs/1910.09700
- Paper original de BERT: https://arxiv.org/abs/1810.04805
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Documentación de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
