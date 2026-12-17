# devabuilds/forge-4B-E2

## Resumen

forge-4B-E2 es un modelo de decisión textual derivado de Torchcast Decision 4B, publicado por el usuario devabuilds en Hugging Face. A diferencia de un modelo generativo convencional, su función es puntuar alternativas: devuelve una distribución de probabilidad sobre opciones de una decisión binaria, ordinal o de elección múltiple, sin generar texto libre ni procesar imágenes.

El modelo conserva 3.979.970.176 parámetros escalares (incluidos índices enteros y valores de calibración ajustados) y una ventana máxima de 16.384 tokens, con recorte de cabeza y cola para entradas más largas. Se distribuye en formato safetensors con licencia Apache 2.0 y está pensado para ejecutarse en local en GPU CUDA mediante el cargador y la API de decisión incluidos en el repositorio.

Su relevancia radica en el enfoque: en lugar de un LLM generalista, ofrece un motor de decisión autocontenido con calibración de confianza, adaptador multilingüe opcional y soporte de cuantización FP8 experimental en GPUs Ada y Hopper. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no reporta resultados de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atención lineal (se han eliminado dos bloques respecto al modelo base); embeddings de tokens densos |
| Parametros totales | 3.979.970.176 (metadatos del Hub); 3.980.145.371 parámetros escalares según la model card, incluidos índices enteros y valores de calibración |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens máximo; entradas más largas conservan cabeza y cola; menús de más de 26 entradas usan ventanas solapadas con pasadas adicionales |
| Tipos de cuantizacion | BF16 por defecto; FP8 (E4M3 con escalado dinámico) experimental en GPUs Ada/Hopper |
| Idiomas soportados | Multilingüe según tags; el adaptador multilingüe opcional compara la entrada con las descripciones del menú. Idiomas concretos no disponibles |
| Licencia | Apache 2.0 (con avisos de atribución de Qwen y dos avisos upstream adicionales) |
| Formato de pesos | safetensors (tamaño del repo: 8,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Torchcast Decision 4B y aplica una destilación estructural: se eliminan dos bloques de atención lineal, se mantienen densos todos los embeddings de tokens y se pliegan en los pesos actualizaciones de bajo rango de rango 16. El clasificador auxiliar usado solo en entrenamiento no está presente en el artefacto final. La salida es una puntuación ("readout") sobre alternativas, decisiones binarias y niveles ordinales, con tres escalas de confianza constantes seleccionadas en un split de desarrollo independiente y plegadas en las temperaturas, sin coste adicional de inferencia.

El entrenamiento utilizó 8.192 ejemplos hasta el paso seleccionado, con decisiones construidas, juicios escritos filtrados y datasets públicos: MASSIVE, Amazon Shopping Queries (ESCI) y When2Call. Las fuentes multilingües incluyen Mintaka (CC BY 4.0), Aya y MASSIVE, usadas para estimaciones de frecuencia de texto, supervisión por pares o calibración de confianza según la configuración. Los pares de preferencia, cuando se usaron, provienen de UltraFeedback cleaned. El autor advierte que la exposición del ancestro a datos de entrenamiento es incompletamente conocida y que pueden persistir errores en los juicios fuente y en las alternativas generadas.

## Capacidades

- Puntuación de alternativas en menús de elección (choice), decisiones binarias y niveles ordinales.
- Decisión binaria con política de compromiso (commitment policy): el adaptador JevBench por defecto proyecta preferencias binarias entre 0,5 y 0,801 hasta 0,801 tras calibración; `load(commit=False)` devuelve probabilidades sin proyectar y `serve.py --forecast` emite líneas JSON.
- Adaptador multilingüe opcional que compara la entrada con las descripciones del menú.
- Modo de referencia sin kernels opcionales y modo stream que requiere Triton, Flash Linear Attention y causal-conv1d.
- Modo FP8 experimental en GPUs Ada y Hopper (proyecciones E4M3 con escalado dinámico en los bloques feed-forward intermedios), dependiente de la interfaz de multiplicación de matrices escalada probada en PyTorch 2.5.1.
- No genera texto libre ni procesa imágenes.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: dada una descripción de incidencia y un menú de acciones (por ejemplo, "pedir campo faltante" frente a "enviar"), el modelo devuelve una distribución sobre las opciones y permite automatizar la asignación con umbrales de confianza calibrados.
- Validación de formularios y datos incompletos: el ejemplo de la model card ("la dirección no tiene código postal") ilustra el uso para decidir si se solicita información adicional o se continúa el flujo, aprovechando la ventana de 16.384 tokens para incluir contexto extenso del caso.
- Clasificación ordinal de riesgo o prioridad: al soportar niveles ordinales, puede asignar severidad o prioridad a incidencias con una escala fija, útil en triaje de colas de trabajo.
- Selección entre candidatos en pipelines de recuperación: con menús de hasta 26 entradas en una sola pasada (y ventanas solapadas para menús mayores), puede puntuar documentos o respuestas candidatas generadas por otro sistema.
- Moderación y política de contenido: decisiones binarias con probabilidad calibrada para aceptar o rechazar contenido, usando `commit=False` cuando se necesiten probabilidades sin proyectar en entornos sensibles al riesgo.
- Evaluación de preferencias en datos anotados: el adaptador JevBench y la calibración de confianza permiten usar el modelo como árbitro en conjuntos de pares de preferencia, aunque el autor no verifica su idoneidad para decisiones consecuentes.
- Despliegue local en CUDA: el repositorio incluye cargador, tokenizador y API (`serve.py`, `decision_api.decide`), lo que facilita integrarlo en servicios internos sin dependencias de servicios remotos ni índices de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la posición en leaderboards independientes, la fiabilidad por idioma y la idoneidad para decisiones consecuentes no están verificadas, y que no se afirman puntuaciones de test sellado. La investigación previa de la familia usó un conjunto público de regresión de 231 preguntas, pero no se aportan cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 3.980.145.371 parámetros escalares, en BF16 (2 bytes por parámetro) el peso ronda los 8 GB, coherente con el tamaño del repo de 8,0 GB; en FP8 (1 byte) se reduciría aproximadamente a la mitad, más overhead de activaciones y caché.
- GPU recomendadas: el autor documenta ejecución en host CUDA y FP8 experimental en GPUs Ada (por ejemplo, RTX 4090, L40S) y Hopper (H100). No se especifican modelos concretos para el modo BF16.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; el modo FP8 solo se ofrece en Ada/Hopper y el modo de referencia no requiere los kernels opcionales, pero no hay datos de VRAM mínima.
- Opciones de despliegue: cargador propio (`serve.py`, `decision_api.decide`) con modo de referencia o modo stream (Triton, Flash Linear Attention, causal-conv1d). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor pide reportar precisión y hardware junto con cualquier medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forge-4B-E2 | 3.979.970.176 | 16.384 tokens | Puntuación de decisiones (elección, binaria, ordinal) | Apache 2.0 | Hugging Face, 0 descargas |
| torchcast-ai/torchcast-decision-4b | no disponible | no disponible | Decisión (modelo base) | no disponible | Hugging Face |
| LLM generativos de ~4B (p. ej. familia Qwen) | ~4B | variable | Generación de texto general | variable (se cita la licencia Qwen en atribución) | Hugging Face |

La comparación con LLM generativos de tamaño similar no es directa: forge-4B-E2 no genera texto, sino que puntúa alternativas, por lo que no compite en tareas de generación abierta. No se dispone de datos de rendimiento para comparar con el modelo base ni con alternativas de decisión.

## Limitaciones y advertencias

- No genera texto ni procesa imágenes; su uso está restringido a tareas de puntuación de alternativas.
- La política de compromiso por defecto proyecta probabilidades binarias entre 0,5 y 0,801 hasta 0,801, lo que altera la confianza y puede ser inadecuada en entornos sensibles al riesgo; se recomienda `commit=False` en esos casos.
- El autor declara no verificadas la fiabilidad por idioma, la posición en leaderboards independientes y la idoneidad para decisiones consecuentes.
- La exposición del ancestro a datos de entrenamiento es incompletamente conocida; pueden persistir errores en los juicios fuente y en las alternativas generadas.
- El camino FP8 es experimental y "los resultados pueden cambiar"; requiere dependencias de stream y PyTorch 2.5.1.
- Los menús de más de 26 entradas requieren ventanas solapadas y pasadas adicionales, con coste de inferencia mayor.
- La licencia Apache 2.0 se acompaña de la licencia Qwen y dos avisos upstream de atribución que deben revisarse antes de uso comercial.
- El repositorio contiene solo parámetros e código de inferencia; el autor recomienda revisar el código Python, verificar SHA256SUMS y ejecutar en un proceso limpio dentro del directorio descargado.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devabuilds/forge-4B-E2
- Modelo base (Torchcast Decision 4B): https://huggingface.co/torchcast-ai/torchcast-decision-4b/tree/492bfb19662f3c6e601cc9c4bd2911ac95609ed4
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Amazon Shopping Queries (ESCI): https://github.com/amazon-science/esci-data
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Mintaka: https://github.com/amazon-science/mintaka
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- UltraFeedback cleaned: https://huggingface.co/datasets/allenai/ultrafeedback_binarized_cleaned
