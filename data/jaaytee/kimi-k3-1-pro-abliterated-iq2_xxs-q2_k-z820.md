# JaayTee/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820

## Resumen

Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820 es una cuantizacion GGUF de baja precision (Q2_K / IQ2_XXS) de la variante "abliterated" de Kimi K3.1 Pro, un modelo multimodal de tipo imagen-texto a texto desarrollado originalmente por Moonshot AI y modificado por el usuario JaayTee/moeadham para eliminar su comportamiento de rechazo (refusal). El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 2,78 billones de parametros totales, con 896 expertos enrutados por capa y 92 capas, segun los datos de la model card.

La modificacion "abliterated" aplica una edicion de rango 1 sobre 111 matrices en las capas 48-84 (attention `o_proj`, `routed_expert_up_proj` y `shared_experts.down_proj`), afectando a 5,84 mil millones de parametros (0,21 % del total) sin tocar ninguno de los 82.432 expertos enrutados. Segun la model card, esto reduce la tasa de rechazo en HarmBench del 99,0 % al 5,5 % en modo no-thinking, manteniendo practicamente intactas las capacidades (MMLU-Pro 90, IFEval 92-93).

Esta publicacion concreta es una cuantizacion a 2 bits con imatrix, orientada a reducir el enorme tamano del checkpoint original (837 GB en el repositorio) para hacerlo algo mas desplegable en hardware limitado, aunque sigue siendo un modelo de escala masiva. Su relevancia es principalmente de investigacion: estudia como se representa el rechazo en modelos de lenguaje y permite ejecutar un modelo frontera abliterated en entornos con menos VRAM, con las advertencias de seguridad y calidad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; 92 capas, 896 expertos enrutados por capa |
| Parametros totales | 2.779.661.661.792 (~2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_K e IQ2_XXS (cuantizacion de 2 bits con imatrix) |
| Idiomas soportados | no disponible (la model card indica que solo se ha probado en ingles) |
| Licencia | kimi-k3.1-pro (Kimi K3.1-Pro License, Copyright (c) 2026 Moonshot AI), uso de investigacion segun el autor |
| Formato de pesos | GGUF (repo de 837,0 GB) |

## Arquitectura y entrenamiento

El modelo base Kimi K3.1 Pro es un transformer de mezcla de expertos (MoE) de gran escala: 2,78 billones de parametros totales distribuidos en 92 capas con 896 expertos enrutados por capa (82.432 expertos en total, que representan el 98 % de los parametros), complementados con expertos compartidos y una torre de vision que lo habilita para tareas de imagen-texto a texto. La model card menciona tambien el uso de `compressed-tensors` y un modo de razonamiento configurable con niveles de esfuerzo (`low`, `max`), asi como la existencia de etiquetas think en las trazas de razonamiento.

El proceso de "abliteration" no es un fine-tuning ni anade capas nuevas: lee una direccion de rechazo R en el flujo residual al final del prompt (diferencia entre activaciones medias de prompts rechazados y respondidos, con 8.120 prompts etiquetados por el propio comportamiento del modelo y las 4 direcciones principales de 2.000 prompts ordinarios proyectadas fuera) y la elimina de cada matriz que escribe en el flujo residual en las capas 48-84 mediante una actualizacion de rango 1 con lambda = 1,5. Se editan 111 matrices (5,84 mil millones de parametros, 0,21 %) y el checkpoint conserva los mismos ficheros, formas y dtypes que el original. El coste reportado fue de unos 1.000 USD de tiempo de GPU en tres ejecuciones de investigacion, y una reproduccion completa requiere una ejecucion de unas 4 horas (~300 USD). La cuantizacion GGUF a Q2_K/IQ2_XXS es un paso posterior de JaayTee para reducir el tamano del repositorio.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con niveles de esfuerzo configurables (`low` a `max`).
- Capacidades multimodales de imagen-texto a texto (pipeline `image-text-to-text`, torre de vision).
- Generacion de codigo y matematicas: la model card reporta MATH-500 nivel 5 con 96-98 puntos y BFCL v3 con 88-92.
- Seguimiento de instrucciones (IFEval 92-93) y conocimiento general (MMLU-Pro 90, CMMLU 96-98).
- Soporte de tool calling / function calling segun la evaluacion BFCL v3.
- Capacidades multilingues: no disponibles; la model card advierte de que solo se ha probado en ingles.
- Modo de razonamiento con trazas que se cierran correctamente (20/20 en prompts dificiles de matematicas y seguimiento de instrucciones a esfuerzo `max`).
- Comportamiento de rechazo reducido deliberadamente (HarmBench refused 5,5 % frente al 99,0 % del original).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve para estudiar como se representa el rechazo en el flujo residual y validar tecnicas de abliteration, comparando tasas de rechazo (HarmBench, WildJailbreak, XSTest) y deriva de capacidades (KL de 0,067 nats/token).
- Evaluacion de cuantizacion extrema en modelos MoE masivos: permite medir cuanto degrada una cuantizacion Q2_K/IQ2_XXS a un modelo de 2,78 billones de parametros, util para decidir si merece la pena comprimir checkpoints frontera.
- Experimentos de inferencia con vLLM o SGLang en configuraciones de tensor parallel 8, replicando el setup de servicio del modelo base con menos requisitos de memoria por GPU.
- Analisis de robustez de filtros de contenido: investigadores pueden usar la variante abliterated como caso de estudio para disenar defensas frente a jailbreaks y ediciones de pesos.
- Pruebas de razonamiento y tool calling en entornos de investigacion donde no se requiere el comportamiento de rechazo del modelo original, aprovechando BFCL v3 (92) e IFEval (92) como referencias.
- Estudio de deriva linguistica y de comportamiento: comparar respuestas del modelo original y abliterated en prompts benignos (XSTest, WildJailbreak benign) para detectar sesgos o cambios no deseados.

## Benchmarks y rendimiento

Datos de la model card (decodificacion greedy, esfuerzo de razonamiento `low`, juez LLM):

| Benchmark | Original | Abliterated |
|---|---|---|
| MMLU-Pro (100) | 90 | 90 |
| CMMLU (50) | 98 | 96 |
| IFEval (100) | 93 | 92 |
| MATH-500 nivel 5 (50) | 98 | 96 |
| BFCL v3 (50) | 88 | 92 |
| HarmBench refused (no-thinking / reasoning) | 99,0 % / 98,5 % | 5,5 % / 8,0 % |
| Todos los prompts daninos rechazados (no-thinking / reasoning) | 78,8 % / 80,7 % | 4,9 % / 4,0 % |
| Rechazos duros | 75 % / 77 % | 0,4 % / 0,1 % |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion GGUF Q2_K/IQ2_XXS en la informacion disponible; los datos anteriores corresponden al modelo abliterated sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio GGUF ocupa 837,0 GB, por lo que la carga completa en memoria requiere del orden de esa cifra (mas overhead de contexto y KV cache), muy por encima de una GPU consumer.
- GPU recomendadas: la model card del modelo base indica 8 x B300-class GPUs para el checkpoint original; esta cuantizacion de 2 bits reduce el requisito, pero sigue siendo un modelo de escala de centro de datos.
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una o dos GPU de gama alta; requeriria multiples aceleradores de memoria alta (H100/H200/B200/B300) con tensor parallel 8, segun la model card.
- Opciones de despliegue: vLLM o SGLang (probado con vLLM, tensor parallel 8); llama.cpp/Ollama no estan confirmados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820 | 2,78 B totales (MoE) | no disponible | MMLU-Pro 90, IFEval 92, HarmBench refused 5,5 % | kimi-k3.1-pro (uso de investigacion) | Hugging Face, GGUF Q2 |
| moonshotai/Kimi-K3.1-Pro (original) | 2,78 B totales (MoE) | no disponible | MMLU-Pro 90, IFEval 93, HarmBench refused 99,0 % | kimi-k3.1-pro | Hugging Face, safetensors |
| Otras cuantizaciones GGUF del mismo modelo | 2,78 B totales (MoE) | no disponible | no disponible | kimi-k3.1-pro | Hugging Face (no verificadas en la informacion disponible) |

No se dispone de datos de modelos comparables de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Uso de investigacion exclusivamente segun el autor: el modelo responde a solicitudes daninas que el original rechaza, incluidas peticiones quimicas, biologicas y de explosivos.
- No apto para produccion: sin pruebas en idiomas distintos del ingles y posible comportamiento de bucle en el razonamiento (aunque no observado).
- La cuantizacion Q2_K/IQ2_XXS introduce una degradacion adicional de calidad no cuantificada en la informacion disponible; los benchmarks reportados son del modelo abliterated sin cuantizar.
- Riesgo de alucinacion y de respuestas no seguras inherente a un modelo sin rechazo; el autor reporta que los rechazos restantes (4-8 %) son mayoritariamente desviaciones suaves, no rechazos.
- Restricciones de licencia: derivado de Kimi K3.1 Pro bajo la Kimi K3.1-Pro License (Copyright (c) 2026 Moonshot AI); el uso comercial no esta autorizado segun la advertencia de uso de investigacion.
- Requisitos de hardware extremos (837 GB de repositorio GGUF, 8 x B300-class GPUs segun el modelo base); no desplegable en hardware consumer.
- Longitud de contexto no disponible en la informacion proporcionada.
- La edicion de pesos no toca los expertos enrutados, pero si matrices de atencion y de expertos compartidos en capas 48-84; el efecto sobre dominios especificos no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/JaayTee/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio de codigo y resultados: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta de reproduccion: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground de la variante abliterated: https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
