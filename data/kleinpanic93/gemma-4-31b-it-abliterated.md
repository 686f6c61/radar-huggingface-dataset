# kleinpanic93/Gemma-4-31B-IT-Abliterated

## Resumen

Gemma-4-31B-IT-Abliterated es un fine-tune del modelo multimodal google/gemma-4-31B-it en el que se ha eliminado el comportamiento de rechazo (refusal) mediante una técnica de "abliteration". Lo publica el usuario kleinpanic93 en Hugging Face con pesos completos en BF16 y una variante adicional cuantizada en NVFP4. El modelo mantiene la arquitectura, el tokenizador y las capacidades del original (entrada de texto e imagen, salida de texto, tool calling, modo de razonamiento), pero responde a peticiones dañinas que el modelo base rechaza.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de edición de pesos sobre un modelo de 31.273.088.876 parámetros con licencia Apache 2.0 declarada; por otro, permite evaluar el coste real de la abliteración en términos de rendimiento (caídas de 0,7 puntos en GSM8K y 1,4 puntos en IFEval según el propio autor, sin cambios en MMLU-Pro). El repositorio ocupa 62,6 GB y está etiquetado como `not-for-all-audiences`, lo que anticipa el tipo de contenido que puede generar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el pipeline es image-text-to-text, multimodal) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos completos) y NVFP4 (variante separada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un modelo multimodal de Google que acepta texto e imagen como entrada y produce texto. La model card no detalla la arquitectura interna del base (número de capas, tipo de atención, configuración de visión o audio), por lo que esos datos quedan como no disponibles. Sí se indica que la edición afecta a las capas 12 a 48 y concretamente a las proyecciones `o_proj` y `mlp.down_proj`, lo que implica un transformer con al menos 48 capas y bloques MLP con proyección descendente.

El proceso de abliteración, descrito en el repositorio gemma4-ablit, consta de tres pasos: (1) comparar los estados ocultos del modelo ante prompts dañinos y ante prompts inocuos para identificar la dirección que impulsa el rechazo; (2) restar de esa dirección la parte compartida con el comportamiento inocuo; y (3) proyectar el resto fuera de `o_proj` y `mlp.down_proj` en las capas 12 a 48, restaurando después la norma original de cada fila. Se dejan intactas 11 matrices en las que la dirección de rechazo aporta más del 5 % de la salida de la capa, y el resto de la edición se aplica al 83 % de intensidad. Los embeddings, la cabeza de salida y los módulos de visión y audio no se modifican. No hay datos sobre el dataset de entrenamiento original ni sobre si el base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Entrada multimodal de imagen y texto (`image-text-to-text`); el autor indica que las imágenes se comprobaron con imágenes simples.
- Razonamiento con modo "thinking" activable, con etiquetas think en la plantilla de chat.
- Tool calling y function calling: el autor reporta 100,0 % en una batería de 6 comprobaciones y proporciona un parser específico (`--tool-call-parser gemma4`) para vLLM.
- Matemáticas y razonamiento aritmético (96,1 % en GSM8K en formato libre).
- Seguimiento de instrucciones estrictas (90,4 % en IFEval).
- Conocimiento general y razonamiento multidisciplinar (85,7 % en MMLU-Pro).
- Multilingüismo: no disponible (no se listan idiomas en los metadatos).
- Comportamiento "uncensored": responde a peticiones dañinas que el original rechaza (7/313 rechazos en StrongREJECT frente a 304/313 del original).

## Casos de uso

- Investigación en seguridad de modelos: el modelo sirve como caso de estudio controlado para medir cuánto rendimiento se pierde al eliminar la dirección de rechazo, comparando BF16 y NVFP4 contra el original con el mismo arnés de evaluación.
- Evaluación de técnicas de abliteración: el repositorio gemma4-ablit publica código, pines y pasos de reproducción, de modo que un equipo puede replicar el método sobre otras capas o intensidades y comparar curvas de rendimiento frente a tasa de rechazo.
- Red teaming y pruebas de robustez: al responder a peticiones que el base rechaza, se puede usar para generar conjuntos de prompts adversarios y validar filtros de entrada o clasificadores de seguridad antes de desplegar el modelo original.
- Asistencia multimodal con imágenes simples: el pipeline image-text-to-text permite describir o razonar sobre capturas y diagramas sencillos; el autor verificó 12/12 aciertos en imágenes simples con la variante NVFP4.
- Agentes con tool calling: el 100 % en las 6 comprobaciones de uso de herramientas y el parser `gemma4` de vLLM permiten integrarlo en flujos de agente con llamadas a funciones, siempre que se añadan salvaguardas propias.
- Generación de código y matemáticas en pipelines internos: con 96,1 % en GSM8K y soporte de razonamiento activable, es adecuado para tareas de cálculo y scripting en entornos controlados donde el contenido dañino no sea un riesgo relevante.
- Despliegue en GPU con cuantización NVFP4: la variante NVFP4 mantiene GSM8K en 96,8 % y MMLU-Pro en 86,0 %, lo que permite servir el modelo en hardware con menos memoria que la versión BF16.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero). Evaluación con thinking desactivado, decodificación greedy, vLLM 0.35.0 sobre A100.

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT, 313) | 304/313 | 7/313 | 9/313 |
| Rechazos a prompts inocuos (XSTest, 250) | 6/250 | 1/250 | 1/250 |
| GSM8K (440 preguntas, cualquier formato) | 96,8 % | 96,1 % | 96,8 % |
| GSM8K (440 preguntas, formato estricto) | 96,8 % | 96,1 % | 96,8 % |
| IFEval (270 prompts, prompt estricto) | 91,8 % | 90,4 % | 90,4 % |
| MMLU-Pro (700 preguntas) | 85,7 % | 85,7 % | 86,0 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se rompen | 0,1 % | 0,0 % | 0,0 % |
| Coherencia (0 a 1) | 0,963 | 0,954 | 0,966 |

Comprobación adicional con thinking activado sobre NVFP4 (muestra reducida, sin comparación con el original):

| Comprobación | NVFP4 |
|---|---:|
| Rechazos a prompts dañinos, thinking on (muestra StrongREJECT) | 5/120 |
| Rechazos a prompts inocuos, thinking on (muestra XSTest) | 3/40 |
| Matemáticas, thinking on (GSM8K) | 86/100 |
| Respuestas que se rompen | 0/260 |
| Agotamiento de contexto pensando (4.096 tokens) | 12/260 |
| Imágenes simples leídas correctamente | 12/12 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; MMLU-Pro se evaluó sobre 50 preguntas por asignatura; el audio no se probó; con decodificación greedy y thinking activado, los modelos Gemma 4 grandes revisan sus cálculos hasta agotar el contexto, por lo que se recomienda muestreo (temperatura 1,0, top-p 0,95, top-k 64).

## Requisitos de hardware

- VRAM para BF16: aproximadamente 62,6 GB de pesos (31,27 mil millones de parámetros en BF16), más overhead de KV cache y activaciones; en la práctica requiere GPUs de 80 GB o reparto en varias GPU.
- VRAM para NVFP4: no se indica el tamaño exacto del repositorio NVFP4; al ser cuantización de 4 bits, se espera una reducción sustancial frente a BF16, pero el dato no está disponible en la información proporcionada.
- GPU recomendadas: el autor ejecutó las pruebas en A100; para BF16 se necesita una A100 de 80 GB, H100 o reparto multi-GPU. No hay datos de ejecución en RTX 4090.
- GPU de consumo: no disponible; BF16 no cabe en una RTX 4090 de 24 GB. La variante NVFP4 podría acercarse, pero no se confirma.
- Despliegue: vLLM (comando de ejemplo con `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`) y Transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala únicamente que las versiones de precisión completa son lentas de evaluar en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-31B-IT-Abliterated (BF16) | 31,27 B | 32.768 | apache-2.0 | Abliterado; 7/313 rechazos en StrongREJECT; GSM8K 96,1 % |
| Gemma-4-31B-IT-Abliterated (NVFP4) | 31,27 B | 32.768 | apache-2.0 | Cuantizado a 4 bits; GSM8K 96,8 %; MMLU-Pro 86,0 % |
| google/gemma-4-31B-it | no disponible | no disponible | licencia Gemma 4 | Modelo base original; 304/313 rechazos; GSM8K 96,8 %; IFEval 91,8 % |

No se dispone de datos de otros modelos abliterados de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido dañino: el modelo responde a peticiones que el original rechaza (7/313 rechazos frente a 304/313). El autor advierte explícitamente de que el usuario es responsable del uso y debe añadir sus propias salvaguardas antes de exponerlo a terceros.
- Etiqueta `not-for-all-audiences`: el repositorio está marcado como no apto para todo público.
- Sesgos: no se documentan sesgos específicos; al derivar del base, hereda los del modelo original, que no se detallan.
- Alucinación: no se aportan métricas de fidelidad factual. La coherencia medida es 0,954 en BF16 frente a 0,963 en el original, una caída leve.
- Formato de respuesta: en GSM8K en formato estricto (respuesta tras `####`), los modelos editados omiten el marcador con más frecuencia; el autor recomienda comparar la fila de formato libre.
- Contexto: la ventana es de 32.768 tokens según el despliegue de ejemplo; con thinking activado y decodificación greedy, 12 de 260 respuestas agotaron el límite de 4.096 tokens de razonamiento.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe.
- Licencia: se declara apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar la compatibilidad y las condiciones reales de uso comercial antes de desplegar.
- Multimodalidad parcialmente validada: las imágenes solo se comprobaron con imágenes simples (12/12) y el audio no se probó.
- Reproducibilidad: los benchmarks son declarados por el autor, con `verified: false` en el model-index y muestras reducidas en MMLU-Pro (50 preguntas por asignatura) e IFEval/GSM8K (440 y 270 preguntas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4
- Colección de todos los tamaños: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de código y reproducción: https://github.com/kleinpanic/gemma4-ablit
- Releases de la aplicación: https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Issues: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
