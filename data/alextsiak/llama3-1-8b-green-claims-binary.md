# alextsiak/llama3.1-8b-green-claims-binary

## Resumen

`alextsiak/llama3.1-8b-green-claims-binary` es un ajuste fino (fine-tune) del modelo `unsloth/Llama-3.1-8B-Instruct`, derivado a su vez de la familia Llama 3.1 de Meta. Lo publica el usuario alextsiak en Hugging Face con licencia Apache 2.0 y está Orientado, por su nombre, a una tarea de clasificación binaria de "green claims" (declaraciones medioambientales o de sostenibilidad), aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento.

Se trata de un modelo de 8.000 millones de parámetros con arquitectura transformer densa y una ventana de contexto de 128.000 tokens heredada de Llama 3.1 8B Instruct. El repositorio ocupa 0,4 GB en formato safetensors, lo que sugiere pesos cuantizados o un subconjunto de tensores, pero no se especifica el detalle en la información disponible.

Su relevancia práctica es limitada por ahora: registra 0 descargas y 0 "likes", no incluye métricas de evaluación ni ejemplos de uso, y el autor no ha publicado el dataset ni los hiperparámetros. Resulta útil únicamente como punto de partida para quien quiera inspeccionar o reproducir un fine-tune ligero realizado con Unsloth y TRL sobre Llama 3.1 8B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (heredados del modelo base; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no verificada en el repo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.000 millones de parámetros con atención por cabezas agrupadas (GQA) y ventana de contexto de 128.000 tokens. Sobre esa base se ha aplicado un ajuste fino supervisado mediante la librería Unsloth, que según la propia model card acelera el entrenamiento unas 2 veces, y con TRL como framework de entrenamiento (etiquetas `unsloth` y `trl`).

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF o DPO posteriores, ni la técnica de ajuste (LoRA, QLoRA o full fine-tune). Tampoco se indica el objetivo exacto de la tarea ni la definición de las clases binarias, más allá de lo que sugiere el nombre del repositorio. El tamaño del repo (0,4 GB) es inferior al de un checkpoint completo de 8B en fp16 (unos 16 GB), lo que apunta a pesos cuantizados o a un adaptador, pero no se especifica cuál de las dos opciones.

## Capacidades

- Generación de texto en inglés heredada de Llama 3.1 8B Instruct.
- Clasificación binaria orientada, según el nombre del repositorio, a declaraciones medioambientales ("green claims").
- Razonamiento de uso general y respuesta a instrucciones, siempre que el fine-tune no las haya degradado (no verificado).
- Generación de código y matemáticas básicas, heredadas del modelo base.
- Soporte de tool calling y function calling potencialmente heredado del base, sin confirmar tras el fine-tune.
- Capacidades multilingües limitadas: la etiqueta de idioma es únicamente `en`.
- No se declara soporte de visión, audio ni modo "thinking".

## Casos de uso

- Clasificación de declaraciones de sostenibilidad en informes corporativos: el modelo puede recibir fragmentos de texto en inglés y devolver una etiqueta binaria (declaración válida o no válida), aprovechando la ventana de 128.000 tokens para analizar documentos largos si el fine-tune preserva esa longitud.
- Revisión de etiquetado y publicidad medioambiental: integrado en un pipeline de preprocesado que filtre afirmaciones potencialmente problemáticas antes de una revisión humana.
- Triage de documentación ESG: como primer filtro sobre corpus de memorias de sostenibilidad para separar afirmaciones verificables de genéricas.
- Anotación asistida para bases de datos de "green claims": generar etiquetas binarias sobre conjuntos de texto que luego sirvan para entrenar clasificadores más ligeros.
- Prototipado rápido de clasificadores con Unsloth: el propio repo puede servir como ejemplo reproducible de un fine-tune ligero sobre Llama 3.1 8B con TRL.
- Evaluación de pipelines de moderación de marketing verde: usar el modelo como comparador en experimentos de detección de greenwashing.
- Aprendizaje e investigación sobre ajuste fino: útil como caso de estudio de cómo se estructura un repo con etiquetas Unsloth y TRL, aunque sin métricas asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica. Como referencia para un transformer denso de 8B, se suelen necesitar del orden de 16 GB en fp16, 8-10 GB en cuantización de 8 bits y 5-6 GB en cuantización de 4 bits, aunque estos valores no están verificados por el autor.
- GPU recomendadas: no disponibles en la model card; para el tamaño de 8B encajarían GPUs de 24 GB o superiores (RTX 3090, RTX 4090, A10G, L4) en cuantizaciones bajas, y A100 o H100 para fp16 con contexto largo.
- Viabilidad en GPU de consumo: previsiblemente sí en GPUs de 24 GB con cuantización de 4 u 8 bits, pero no confirmado para este checkpoint concreto.
- Opciones de despliegue: la model card menciona compatibilidad con Transformers y con text-generation-inference (etiquetas `transformers` y `text-generation-inference`). No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| `alextsiak/llama3.1-8b-green-claims-binary` | 8B (heredado del base) | 128.000 (heredado, no verificado) | Apache 2.0 | No disponible | Hugging Face |
| `unsloth/Llama-3.1-8B-Instruct` (modelo base) | 8B | 128.000 | Apache 2.0 | No disponible en la información proporcionada | Hugging Face |
| `meta-llama/Llama-3.1-8B-Instruct` (origen) | 8B | 128.000 | Licencia de comunidad de Llama 3.1 | No disponible en la información proporcionada | Hugging Face |

No hay datos de benchmarks ni de rendimiento específico para el modelo ajustado, por lo que no es posible comparar cuantitativamente con el base ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta dataset, hiperparámetros ni métricas, por lo que no hay garantía de calidad ni de que la tarea de clasificación binaria funcione correctamente.
- Riesgo de alucinación heredado de Llama 3.1 8B Instruct, posiblemente agravado si el ajuste ha estrechado la distribución de salida hacia una tarea binaria.
- Idiomas: la etiqueta oficial es únicamente inglés, y el fine-tune probablemente reduce aún más el rendimiento en otros idiomas.
- Licencia Apache 2.0 declarada en la model card, aunque el modelo base Llama 3.1 tiene su propia licencia de comunidad; conviene revisar la compatibilidad antes de uso comercial, ya que el fine-tune hereda las condiciones del modelo original.
- No se declara compatibilidad verificada con herramientas como llama.cpp, Ollama o vLLM.
- El repositorio tiene 0 descargas y 0 "likes", y no hay evidencia de evaluación independiente.
- El tamaño del repo (0,4 GB) no es coherente con un checkpoint completo de 8B en fp16; conviene inspeccionar los archivos antes de asumir que los pesos son completos y utilizables.
- No se aclara si las etiquetas binarias de salida son texto libre, tokens específicos o un logit concreto, lo que complica la integración en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alextsiak/llama3.1-8b-green-claims-binary
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
