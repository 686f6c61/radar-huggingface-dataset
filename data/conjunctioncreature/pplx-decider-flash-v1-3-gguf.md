# ConjunctionCreature/pplx-decider-flash-v1.3-GGUF

## Resumen

pplx-decider-flash-v1.3-GGUF es una conversión no oficial al formato GGUF del modelo perplexity-ai/pplx-decider-flash-v1.3, publicada por ConjunctionCreature. No se trata de un modelo generativo de texto al uso: es un modelo de decisión ("decider") que responde a preguntas de tipo `noul`, `choice`, `score` y `locate` sobre un texto de entrada, con o sin imágenes. Flash es el miembro pequeño de la familia, destilado a partir del modelo de 27B del mismo linaje.

El modelo cuenta con aproximadamente 4.840 millones de parámetros (dato de safetensors del modelo base) y se distribuye cuantizado en Q8_0 para las capas del cuerpo y BF16 para la capa de salida, con un archivo de visión separado (mmproj) en BF16. La relevancia de esta ficha radica en su naturaleza atípica: no genera texto, sino que emite decisiones estructuradas a través de una cabeza de decisión, y depende de un runtime específico (gufo) con una extensión dedicada.

La conversión es de carácter no oficial y no está respaldada por Perplexity. Los archivos GGUF no funcionan con llama.cpp estándar: requieren gufo y la extensión pplx-decider, ya que el modelo lee el texto en ambas direcciones y responde mediante una cabeza de decisión en lugar de escribir tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con lectura bidireccional y cabeza de decisión (decider); no generativa |
| Parametros totales | 4.841.450.496 (modelo base, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (cuerpo) + BF16 (capa de salida); mmproj de visión en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Otros datos: tamaño del repo 6,4 GB; archivo principal `pplx-decider-flash-v1.3-Q8_0-bf16out.gguf` de 5,8 GB; archivo de visión `mmproj-pplx-decider-flash-v1.3-BF16.gguf` de 0,68 GB; pipeline declarado text-classification; revision del modelo base `3df8d577c17facbdc995536bfb65785f1582a1e6`.

## Arquitectura y entrenamiento

La arquitectura es un transformer con atención bidireccional (el modelo "lee su texto en ambas direcciones", según la model card) y una cabeza de decisión que sustituye a la generación autorregresiva. En lugar de producir texto, el modelo emite respuestas estructuradas a cuatro tipos de pregunta: `noul` (selección/elección simple), `choice` (elección entre opciones), `score` (puntuación) y `locate` (localización de un span en el texto). Admite entrada multimodal mediante un proyector de visión separado (mmproj) para preguntas con imágenes.

Flash es el modelo pequeño de la familia, destilado del modelo de 27B (disponible como ConjunctionCreature/pplx-decider-v1.3-GGUF). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card remite a la documentación de Perplexity para esos detalles. La conversión a GGUF se realizó con las capas en 8 bits y la capa de salida en 16 bits, y según el autor contó con ayuda de agentes de IA.

## Capacidades

- Clasificación y decisión sobre texto: responde a preguntas `noul`, `choice`, `score` y `locate` sobre un texto dado.
- Entrada multimodal: soporta preguntas con imágenes mediante el archivo mmproj de visión.
- Localización de spans: la modalidad `locate` identifica fragmentos concretos dentro del texto (requiere la carpeta `locate-span` del repositorio de Perplexity).
- Respuestas estructuradas con rechazos: el modelo puede declinar responder, y según el autor las respuestas y rechazos coinciden con la implementación de referencia de Perplexity.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de endpoints compatible.
- No genera texto libre: no es un modelo de chat ni de completado; su salida es una decisión.
- Idiomas: únicamente inglés.

## Casos de uso

- Moderación y clasificación de contenido: usar la modalidad `choice` o `score` para etiquetar textos según criterios predefinidos, con salidas estructuradas y deterministas en lugar de texto libre.
- Enrutamiento de consultas: emplear `noul` para decidir a qué categoría o flujo pertenece una petición en un sistema de atención al cliente o un pipeline de soporte.
- Extracción de evidencia: usar `locate` para señalar el fragmento exacto de un documento que respalda una afirmación, útil en verificación de hechos o auditoría documental.
- Evaluación de respuestas de otros modelos: puntuar con `score` la calidad o relevancia de respuestas generadas por un LLM en un pipeline de evaluación automática.
- Análisis de documentos con imágenes: combinar el mmproj de visión con preguntas de decisión sobre capturas, formularios o gráficos, por ejemplo para clasificar tickets con adjuntos.
- Filtrado previo en sistemas RAG: decidir si un fragmento recuperado es relevante antes de pasarlo al modelo generativo, reduciendo coste y alucinaciones.
- Control de calidad en pipelines de datos: clasificar y puntuar muestras de un corpus para decidir su inclusión en un conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las respuestas y rechazos coinciden con el código de referencia de Perplexity en las peticiones de prueba de la extensión, con diferencias de algunas centésimas en algunos valores numéricos; no se aportan cifras de MMLU, HumanEval ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 del cuerpo pesa 5,8 GB y el mmproj 0,68 GB; para inferencia completa con visión se necesitan aproximadamente 7-8 GB de VRAM, más overhead del runtime.
- GPU recomendadas: no hay datos oficiales; por tamaño, una RTX 3090/4090 (24 GB) o A100/H100 ofrecen margen holgado. Una GPU consumer de 8-12 GB podría bastar para el modelo de texto sin visión.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más para el modelo de texto; con visión se recomienda 12 GB o más.
- Opciones de despliegue: exclusivamente gufo con la extensión pplx-decider (`gufo serve decision --model pplx-decider-flash-v1.3 --decider-mode isolated`). llama.cpp estándar no puede ejecutar estos archivos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3 (esta ficha, GGUF) | ~4,84 B | no disponible | Decisión/clasificación multimodal | apache-2.0 | GGUF en HF, runtime gufo |
| pplx-decider-v1.3 (27B, mismo linaje) | 27 B (no confirmado en detalle) | no disponible | Decisión/clasificación multimodal | apache-2.0 | GGUF en HF (ConjunctionCreature) |
| Modelos de clasificación tipo BERT/RoBERTa | 0,1-0,4 B | 512 tokens típicamente | Clasificación de texto | variable (MIT, Apache) | Amplia, ecosistema estándar |
| LLMs generativos pequeños (p. ej. familia de ~4 B) | ~4 B | varios miles de tokens | Generación de texto | variable | Amplia, llama.cpp/vLLM |

La comparación directa con clasificadores clásicos no es del todo equivalente: pplx-decider-flash añade multimodalidad y decisiones estructuradas (`score`, `locate`), pero exige un runtime propietario y carece de métricas públicas que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Perplexity; los resultados pueden diferir del modelo original.
- Dependencia de runtime: solo funciona con gufo y la extensión pplx-decider; no es compatible con llama.cpp, vLLM, Ollama ni TGI estándar, lo que limita su integración en producción.
- No es un modelo generativo: no sirve para chat, completado de texto ni generación de código.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar su uso con documentos largos.
- La modalidad `locate` requiere descargar la carpeta `locate-span` desde el repositorio de Perplexity, añadiendo una dependencia externa.
- Riesgo de alucinación: aunque emite decisiones en lugar de texto, los valores de `score` pueden desviarse ligeramente (centésimas) respecto a la referencia.
- Sesgos: no se documentan sesgos conocidos; al entrenarse presumiblemente con datos en inglés, puede rendir peor en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el archivo NOTICE con el aviso de Perplexity y la descripción de los cambios.
- Madurez: 145 descargas y 0 likes en el momento de la consulta; ecosistema pequeño y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ConjunctionCreature/pplx-decider-flash-v1.3-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo de 27B del mismo linaje: https://huggingface.co/ConjunctionCreature/pplx-decider-v1.3-GGUF
- Runtime gufo: https://github.com/gufo-org/gufo
- Extensión pplx-decider para gufo: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension
- Notas de fidelidad de la extensión: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/docs/fidelity.md
- Carpeta locate-span (modelo base): https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/tree/3df8d577c17facbdc995536bfb65785f1582a1e6/locate-span
- Licencia del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/blob/3df8d577c17facbdc995536bfb65785f1582a1e6/LICENSE
