# mlengineer-ai/Jolt-0.8B

## Resumen

Jolt-0.8B es un adaptador de decisión multimodal desarrollado por mlengineer-ai sobre el modelo base Qwen/Qwen3.5-0.8B. A diferencia de un modelo generativo convencional, Jolt no produce respuestas en texto libre: recibe una entrada (texto o texto más una imagen) junto con un conjunto de candidatos y devuelve probabilidades por candidato, una estimación de veracidad o una puntuación ordenada. Resuelve el problema de la clasificación y selección estructurada dentro de pipelines donde se necesita una decisión acotada y puntuada, no una generación abierta.

Técnicamente es un adaptador LoRA de rango 8 sobre el modelo de lenguaje, combinado con un scorer lineal de candidatos, entrenado con una pérdida compuesta directa y el modelo base congelado. Admite entre 2 y 128 candidatos por pregunta y un límite de inferencia de 4.096 tokens. El checkpoint publicado corresponde a la variante L2, semilla 42, seleccionado en la actualización 3.600.

Su relevancia radica en el enfoque: en lugar de competir en generación, ofrece un componente especializado de enrutamiento y decisión (por ejemplo, clasificar tickets de soporte o identificar objetos en imágenes) con un coste computacional reducido al reutilizar los pesos de Qwen3.5-0.8B. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, lo que limita su adopción en producción sin revisión legal previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre transformer Qwen3.5-0.8B + scorer lineal de candidatos |
| Parámetros totales | no disponible (adaptador LoRA rango 8 sobre base de 0,8B; el repo no declara el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (límite de inferencia declarado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (adaptador y cabezal de decisión); código de inferencia Apache-2.0; modelo base Qwen Apache-2.0 |
| Formato de pesos | Formato propio de modelo de decisión de Jolt (no safetensors estándar ni GGUF); requiere el runtime incluido |

## Arquitectura y entrenamiento

Jolt-0.8B parte del modelo Qwen/Qwen3.5-0.8B (revisión fijada `2fc06364715b967f1860aea9cf38778875588b17`) y congela sus pesos. Sobre esa base entrena dos componentes: un LoRA de rango 8 aplicado a las capas de lenguaje y un scorer lineal que puntúa los candidatos proporcionados en la consulta. La salida no es texto generado, sino probabilidades por candidato, una estimación de veracidad (tipo "noul") o una puntuación ordenada. La entrada puede ser solo texto o texto más una imagen decodificada (PIL en RGB).

El entrenamiento sigue la receta del proyecto Dohnuts (PsiACE), del que se adaptan la suite de tareas de datos públicos y el diseño de particiones, pero sin reutilizar sus pesos. La pérdida es una "direct-composite loss" y el checkpoint se seleccionó mediante precisión macro de desarrollo del 80,74 % en la partición de selección, no en test. El adaptador registra huellas de las particiones de entrenamiento, desarrollo, calibración y test, aunque los datos no se incluyen en el repositorio.

## Capacidades

- Clasificación y selección entre 2 y 128 candidatos por pregunta, con salida de probabilidad por candidato.
- Estimación de veracidad o decisión binaria tipo "noul" (por ejemplo, si se solicita un reembolso).
- Puntuación ordenada de candidatos para ranking.
- Procesamiento multimodal: acepta una imagen decodificada junto con la pregunta para tareas de visión (identificación de objetos, categorización visual).
- Enrutamiento de consultas a categorías predefinidas (por ejemplo, facturación, soporte técnico, ventas).
- No genera texto libre; su función es exclusivamente decisoria y estructurada.
- Soporte de múltiples preguntas por llamada mediante un diccionario de tareas en `predict`.
- Tool calling / function calling: no disponible como tal; el mecanismo de decisión estructurada puede emularse, pero no se documenta soporte nativo.
- Agentes y razonamiento multi-paso: no disponible; el modelo no está diseñado para razonamiento encadenado.
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).
- Modo thinking: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dada una consulta de texto, clasificarla entre categorías como facturación, soporte técnico o ventas con probabilidades por categoría, lo que permite umbrales de confianza y derivación a humano cuando la probabilidad es baja.
- Detección de intención de reembolso: usar la salida tipo "noul" para determinar si el usuario solicita un reembolso y activar el flujo correspondiente en un sistema de atención al cliente.
- Clasificación de imágenes en catálogo: pasar una imagen y una lista de categorías (por ejemplo, tipos de producto o especies animales) y obtener la etiqueta más probable con su puntuación, útil para etiquetado asistido.
- Moderación de contenido acotada: evaluar un mensaje frente a un conjunto fijo de políticas o etiquetas y devolver la probabilidad de cada una para decidir si se escala a revisión.
- Triaje en pipelines de datos: ordenar candidatos de respuesta o de categoría en tareas de anotación y control de calidad, usando la puntuación ordenada para priorizar revisiones.
- Verificación de afirmaciones con candidatos: dada una pregunta y varias respuestas posibles, obtener la probabilidad de cada una y una estimación de veracidad para descartar opciones poco fiables antes de un paso generativo posterior.
- Selector en sistemas RAG: puntuar documentos o respuestas candidatas recuperadas y elegir la más probable según la consulta, reduciendo el coste frente a un modelo generativo grande.

## Benchmarks y rendimiento

La información disponible menciona una precisión macro de desarrollo del 80,74 % (partición de selección de checkpoint, no test independiente) y la existencia de gráficas de JevBench, 18 benchmarks de texto y 8 de imagen, pero no se proporcionan los valores numéricos de dichas gráficas.

| Benchmark | Resultado |
|---|---|
| Precisión macro de desarrollo (selección de checkpoint) | 80,74 % |
| JevBench | no disponible (solo gráfica, sin cifras) |
| 18 benchmarks de texto | no disponible (solo gráfica, sin cifras) |
| 8 benchmarks de imagen | no disponible (solo gráfica, sin cifras) |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- GPU CUDA obligatoria: el runtime requiere Python 3.12+, PyTorch con CUDA y una GPU CUDA; no se documenta soporte CPU.
- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador sobre un base de 0,8B, la inferencia debería caber en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: no disponible; cualquier GPU CUDA compatible con PyTorch debería servir, sin cifras oficiales.
- Cabe en GPU de consumo: probable por el tamaño del base (0,8B), pero no confirmado por el autor.
- Opciones de despliegue: runtime propio de Jolt (`jolt.predictor.Predictor`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y se indica explícitamente que no debe cargarse con `AutoModel.from_pretrained`.
- Latencia y throughput: no disponibles.
- Instalación: `pip install -r requirements-cuda.txt` y `pip install -e . --no-deps` desde el repositorio.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jolt-0.8B | Qwen3.5-0.8B | Adaptador LoRA r8 sobre 0,8B | 4.096 tokens | Decisión/clasificación multimodal | CC BY-NC-SA 4.0 | Hugging Face, runtime propio |
| Dohnuts-0.1.0-0.8B | Qwen3.5-0.8B | 0,8B | no disponible | Decisión (receta de referencia) | no disponible en la información | Hugging Face |
| Jolt-2B | Qwen3.5-2B (presumible) | Adaptador sobre 2B | no disponible | Decisión/clasificación multimodal | CC BY-NC-SA 4.0 | Hugging Face |
| Jolt-4B | Qwen3.5-4B (presumible) | Adaptador sobre 4B | no disponible | Decisión/clasificación multimodal | CC BY-NC-SA 4.0 | Hugging Face |

Las variantes Jolt-2B, Jolt-4B y Jolt-9B se listan como variaciones del mismo proyecto; sus especificaciones detalladas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial sin autorización; el propio autor advierte que no hay aclaración legal sobre la aplicabilidad de los términos de los datasets de origen a los pesos entrenados.
- Mezcla de datos con términos heterogéneos, incluida ScienceQA (CC BY-NC-SA 4.0); revisar las condiciones de las fuentes antes de cualquier uso.
- El 80,74 % reportado es una puntuación de desarrollo usada para seleccionar el checkpoint, no una evaluación en test independiente; puede estar sobreajustada a esa partición.
- No genera texto libre: no sirve para tareas generativas, de resumen o de conversación abierta.
- Límite de 4.096 tokens de inferencia y de 2 a 128 candidatos por pregunta.
- Idiomas soportados no declarados; el rendimiento multilingüe es incierto.
- Formato de pesos propio: no es compatible con herramientas estándar (safetensors, GGUF) ni con `AutoModel.from_pretrained`; requiere el runtime incluido.
- Requiere GPU CUDA y Python 3.12+; sin soporte documentado para CPU.
- Riesgo de alucinación en la estimación de veracidad: al ser una salida probabilística, puede asignar alta confianza a opciones incorrectas; se recomienda umbral de confianza y validación humana.
- Sesgos: no documentados, pero heredables del modelo base Qwen3.5 y de los datasets de entrenamiento.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema y validación comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlengineer-ai/Jolt-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante Jolt-2B: https://huggingface.co/mlengineer-ai/Jolt-2B
- Variante Jolt-4B: https://huggingface.co/mlengineer-ai/Jolt-4B
- Variante Jolt-9B: https://huggingface.co/mlengineer-ai/Jolt-9B
- Proyecto Dohnuts (referencia): https://huggingface.co/PsiACE/Dohnuts-0.1.0-0.8B
- Documentación de datos y evaluación de Dohnuts: https://github.com/PsiACE/dohnuts/blob/main/docs/data-and-evaluation.md
- Dataset ScienceQA: https://github.com/lupantech/ScienceQA/blob/main/README.md
- Informe comparativo (referenciado en la model card): model_comparison_dashboard.html (no enlazado directamente)
