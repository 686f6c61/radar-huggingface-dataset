# jace-esc/nutrition-4b

## Resumen

nutrition-4b es un modelo de lenguaje especializado en estimar calorías y proteínas a partir de una descripción en lenguaje natural de una comida. Lo desarrolla el usuario jace-esc y se distribuye como un fine-tune LoRA del modelo base unsloth/Qwen3.5-4B, con 4.326.350.848 parámetros totales según los metadatos del Hub, cuantizado en formato GGUF Q4_K_M y publicado bajo licencia Apache 2.0.

El modelo resuelve una tarea acotada de nutrición: recibe texto como "2 scrambled eggs and 2 slices sourdough toast with butter" y devuelve una línea con el formato `Calorie: <valor> Protein: <valor>`. Se entrenó con ejemplos derivados de la base de datos USDA, combinados con reformulaciones generadas por LLM y platos de restaurante.

Es relevante porque demuestra que un modelo de 4B parámetros puede superar al modelo base en una tarea de estimación numérica: en la prueba del autor sobre 50 comidas reservadas, reduce el error absoluto medio de calorías de 178,7 kcal a 38,7 kcal y el MAPE del 44,4% al 9,6%. El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que es un modelo recién publicado sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, modelo base Qwen3.5-4B con fine-tune LoRA (detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única disponible según la model card) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con archivo Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B, un modelo de lenguaje de 4.326.350.848 parámetros, y se adapta mediante LoRA (Low-Rank Adaptation) para la tarea de estimación calórica y proteica. La model card no especifica hiperparámetros del LoRA, número de tokens de entrenamiento ni composición detallada del dataset; lo que sí indica es que los datos provienen de ejemplos basados en la base de datos USDA, a los que se añadieron formulaciones generadas por LLM y platos de restaurante.

No se documenta el uso de RLHF, DPO ni otras técnicas de alineación. La innovación destacable no es arquitectónica, sino metodológica: ilustra el ajuste de un modelo generalista a una tarea numérica con formato de salida estricto, proporcionando además comparativas cuantitativas frente al modelo base. El autor advierte que el conjunto de evaluación se generó con el mismo pipeline que los datos de entrenamiento y que algunas referencias son generadas por LLM, lo que introduce sesgo de dominio en las métricas publicadas.

## Capacidades

- Generación de texto conversacional, aunque orientado a una tarea específica de estimación nutricional.
- Estimación de calorías y proteínas a partir de descripciones libres de comida, devolviendo una línea `Calorie: <valor> Protein: <valor>`.
- Cumplimiento del formato de salida: 50/50 aciertos de formato en la evaluación del autor.
- Soporte de modo thinking hereditario del modelo base (la model card indica ejecutar con `--think=false` y pasar `"think": false` en `/api/chat`).
- Ejecución local mediante Ollama a partir del GGUF y el Modelfile proporcionados.
- No se documentan capacidades de tool calling, función, agentes, visión ni audio.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Registro dietético en aplicaciones móviles: el usuario escribe la comida en texto libre y la app obtiene una primera estimación de calorías y proteínas; la ventana de contexto exacta no se especifica, pero la tarea es de una sola turno corto, así que es suficiente incluso con contextos reducidos.
- Prellenado de diarios de alimentación: para entradas tipo "dos huevos revueltos y dos tostadas", el modelo devuelve una cifra inicial que el usuario corrige con las porciones reales, reduciendo el esfuerzo manual.
- Enriquecimiento de bases de datos de recetas o menús: generar valores aproximados de calorías y proteínas para recetas sin análisis nutricional previo, ejecutando el modelo en lote sobre el GGUF en local.
- Educación nutricional y prototipos: base para herramientas de concienciación alimentaria donde se acepta una aproximación (MAPE del 9,6% en la evaluación interna) en lugar de un dato de laboratorio.
- Integración en chatbots de cocina: con los endpoints compatibles y Ollama, el modelo puede sustituir a un LLM general en una etapa de post-proceso que convierte el texto de la conversación en macros estimados.
- Pruebas de concepto en investigación sobre extracción numérica: como caso de estudio de destilación práctica de conocimiento nutricional en un modelo de 4B con una sola GGUF Q4_K_M.
- Despliegue en dispositivos modestos: al ser un GGUF Q4_K_M de un modelo de 4B (2,8 GB de repositorio), puede ejecutarse en portátiles sin GPU dedicada y usarse en una app de escritorio offline.

## Benchmarks y rendimiento

Única tabla publicada por el autor, evaluada sobre 50 comidas reservadas con el mismo prompt para ambos modelos en Ollama:

| Métrica | qwen3.5:4b | nutrition-4b |
|---|---|---|
| Formato de salida correcto | 50/50 | 50/50 |
| Error absoluto medio en calorías (MAE) | 178,7 kcal | 38,7 kcal |
| Error porcentual medio (MAPE, comidas de 50+ kcal) | 44,4% | 9,6% |
| Error absoluto medio en proteínas (MAE) | 14,0 g | 4,2 g |

No se han publicado otros resultados de benchmarks en la información disponible. El propio autor advierte que las comidas de prueba provienen del mismo pipeline de datos que el entrenamiento y que algunas referencias son generadas por LLM, por lo que los errores en comidas reales serán mayores.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,8 GB y el archivo GGUF está en Q4_K_M, por lo que el modelo completo cabe en aproximadamente 3-4 GB de memoria. No hay cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: no disponibles. Al ser una cuantización Q4_K_M de un modelo de 4B, es ejecutable en GPU de consumo como RTX 3060 12 GB o RTX 4090 24 GB, y también en CPU mediante Ollama, pero no hay datos de throughput publicados.
- Cabe en GPU de consumo: sí, por el tamaño del GGUF, aunque los requisitos exactos no están documentados.
- Opciones de despliegue: Ollama (documentado con el `Modelfile`), y cualquier motor que cargue GGUF. No se documenta despliegue con vLLM, TGI ni llama.cpp directamente.
- Latencia y throughput estimados: no disponibles.
- Nota de uso: el autor indica ejecutar con `--think=false` en Ollama y `"think": false` en `/api/chat` para evitar tiempo de razonamiento innecesario.

## Comparativa con modelos similares

No hay información sobre modelos directamente comparables; el único modelo de referencia documentado es el modelo base del que parte.

| Modelo | Parámetros | Contexto | Formato | Idiomas | Licencia | Rendimiento en estimación nutricional (autor) |
|---|---|---|---|---|---|---|
| nutrition-4b | 4.326.350.848 | no disponible | GGUF Q4_K_M | en | apache-2.0 | MAE 38,7 kcal; MAPE 9,6%; proteína MAE 4,2 g |
| qwen3.5:4b (base) | no disponible (base del fine-tune) | no disponible | no disponible | no disponible | no disponible | MAE 178,7 kcal; MAPE 44,4%; proteína MAE 14,0 g |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las estimaciones son aproximadas, especialmente cuando el usuario no indica porciones o cantidades; el formato de entrada libre hace que la precisión dependa mucho de la descripción.
- El modelo no constituye consejo médico ni dietético, tal como advierte explícitamente el autor.
- Sesgo de dominio: la evaluación y el entrenamiento comparten pipeline de datos, y parte de las referencias son generadas por LLM; los errores en comidas reales no documentadas serán mayores que el MAPE del 9,6% publicado.
- Idioma: solo se declara inglés (`language: en`). El comportamiento con descripciones en castellano no está validado.
- Riesgo de alucinación de cifras: en entradas atípicas o con alimentos poco comunes, el modelo puede producir valores numéricos plausibles pero incorrectos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- Publicación reciente: 0 descargas y 0 likes en el Hub, sin evaluaciones independientes; la única medición disponible es la del propio autor.
- Formato de salida rígido: solo se ha validado el formato `Calorie: <valor> Protein: <valor>`; no hay garantía de comportamiento en otras instrucciones.
- Para producción: conviene combinar el modelo con una base de datos nutricional para validar o corregir las cifras, y desactivar el razonamiento (`think: false`) para la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jace-esc/nutrition-4b
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
