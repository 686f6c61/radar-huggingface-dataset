# DavidAU/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 56.376 millones de parámetros totales y aproximadamente 35.000 millones de parámetros activos por token (de ahí la denominación A3B). Emplea una arquitectura transformer con atención multimodal (pipeline image-text-to-text) y un contexto máximo declarado de 1 millón de tokens. La versión aquí descrita es una cuantización GGUF publicada por DavidAU bajo el nombre comercial "Turbo-Brilliance V 2.0 200x NEO", que no modifica los pesos del modelo base sino que añade un sistema de prompts y constructos para controlar el modo de razonamiento.

El modelo base resuelve tareas de generación de texto, razonamiento multi-paso, código, matemáticas y comprensión de imágenes, con soporte de tool calling y flujos agénticos. La edición de DavidAU añade capas de instrucciones predefinidas ("constructos" AI, Super AI y AGI) y modos de razonamiento (instruct, low, high y xhigh) que se activan mediante etiquetas en el prompt o vía API, con el objetivo de ajustar el equilibrio entre latencia, número de tokens de razonamiento y calidad de la respuesta.

Es relevante ahora porque combina un MoE de gran tamaño con cuantizaciones que caben en GPUs de consumo (24 GB para Q4_K_M con offload parcial) y porque el ecosistema GGUF permite desplegarlo en llama.cpp, LM Studio o llama-server sin infraestructura dedicada. La licencia Apache 2.0 facilita su uso comercial, aunque la edición concreta de DavidAU incluye abundante texto promocional que conviene contrastar con la model card oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (56,38 B) |
| Parametros activos | 35 B (denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (maximo declarado); se recomienda minimo 32k y 100k+ para casos complejos |
| Tipos de cuantizacion | GGUF: IQ2_S, Q4_K_M, Q6, Q8, BF16, ademas de cuantizaciones GSQ-RCO y NEO (dos ficheros por cuantizacion) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: de los 56,38 mil millones de parámetros totales, aproximadamente 35 mil millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado al decoder de lenguaje; para usar imágenes en la versión GGUF es necesario descargar el fichero `mmproj` y colocarlo junto a los pesos. El contexto máximo anunciado es de 1 millón de tokens, aunque el autor recomienda ventanas de 32k como mínimo y 100k o más para prompts complejos o conversaciones multi-turno.

La edición de DavidAU no reentrena el modelo: redistribuye los pesos en GGUF y añade un sistema de prompts ("Turbo-Brilliance V 2.0") con 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 xhigh, más 15 constructos AI, 5 Super AI y 21 AGI (Brainstorm, Universal Teacher, Agent, Coder, entre otros). Estos constructos se activan escribiendo etiquetas de razonamiento en el prompt o mediante parámetros de API, y el modelo base conserva sus cuatro modos de razonamiento nativos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto de hasta 1 millón de tokens.
- Razonamiento multi-paso con modos conmutables (instruct sin tokens de razonamiento, low, high y xhigh) mediante etiquetas think o parámetros de API.
- Generación y edición de código, con constructos específicos ("Coder AI Construct") orientados a tareas de programación.
- Tool calling y function calling, con recomendación de temperatura 0,6-0,7 y cuantizaciones Q6 o Q8 para mayor fiabilidad.
- Flujos agénticos: constructos "Agent AI Construct" y "007" (incluidas versiones AGI) para tareas de varios pasos con herramientas.
- Comprensión de imágenes (image-text-to-text) previa descarga del fichero `mmproj`.
- Capacidades multilingües en 16 idiomas, incluidos español, inglés, chino, árabe, hindi, japonés y coreano.
- Escritura creativa, narrativa, ficción y roleplay, con constructos dedicados a brainstorming y enseñanza.
- Sistema de ayuda interactivo: al escribir "help" en un chat nuevo se despliega la guía de modos y ajustes.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial largo gracias a su ventana de hasta 1 millón de tokens, y el modo instruct permite respuestas rápidas sin tokens de razonamiento visibles para reducir latencia.
- Generación de código en producción: el constructo Coder y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar parches o generar tests, usando cuantizaciones Q6/Q8 para minimizar errores de sintaxis.
- Agentes autónomos con herramientas: los constructos Agent y 007 habilitan planificación multi-paso con llamadas a APIs externas; conviene validar el comportamiento con pruebas controladas por la posible pérdida de velocidad que el autor advierte.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes con gráficos o capturas junto a texto largo, útil en auditoría, legal o investigación, con contexto de 100k o superior.
- Asistencia educativa: el constructo Universal Teacher está pensado para explicaciones graduadas y preguntas de seguimiento, aprovechando el modo high reasoning para problemas de matemáticas o ciencias.
- Escritura creativa y guiones: los modos de ficción y roleplay permiten generar narrativa larga y coherente con control de estilo mediante los modos de razonamiento, útil para editoriales o estudios de contenido.
- Prototipado en estación de trabajo: con Q4_K_M cabe en una GPU de 24 GB con offload parcial a SSD/RAM, lo que permite a un desarrollador individual probar flujos agénticos sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara cifras de throughput aproximado: 170-195 tokens por segundo en una RTX 5090 con Q4_K_M, y más de 200 t/s en la misma cuantización según el texto promocional. No se aportan resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con contexto de 100k en BF16 sin comprimir ocupa aproximadamente 23,3 GB, con unos 14 GB del tensor ngram offloaded a SSD o RAM.
- IQ2_S cabe en una GPU de 16 GB con la misma estrategia de offload y contexto de 50k a 100k.
- GPU recomendadas: RTX 5090 (170-195 t/s con Q4_K_M), RTX 4090 y GPUs de 24 GB para Q4_K_M; A100/H100 para BF16 y contextos completos de 1M.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ2_S (16 GB) y Q4_K_M (24 GB) usando offload parcial del tensor ngram.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Unsloth Studio y cualquier runtime compatible con GGUF actualizado; los endpoints son compatibles con la API de OpenAI según los tags.
- Latencia y throughput: 170-195 t/s en RTX 5090 con Q4_K_M según el autor; el resto de configuraciones no dispone de cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este, GGUF DavidAU) | 56,38 B / 35 B | 1 M tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base oficial) | 56,38 B / 35 B | 1 M tokens | Apache 2.0 | Safetensors en Hugging Face |
| Alternativas MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card de DavidAU contiene afirmaciones promocionales ("SOTA", "AGI", "200x") sin respaldo en benchmarks publicados; conviene tratar esas etiquetas como nombres comerciales, no como métricas.
- Los constructos y modos de razonamiento son instrucciones de prompt, no capacidades entrenadas: su efecto depende de la ventana de contexto y del cumplimiento del modelo base, y puede degradarse en contextos muy largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo instruct sin tokens de razonamiento puede aumentar la tasa de errores en tareas de matemáticas o código.
- El uso de tool calling requiere cuantizaciones Q6 o Q8 para mayor fiabilidad; con IQ4 o Q4_K_M el autor advierte que solo funciona "en algunos casos".
- El contexto máximo de 1 M tokens no está validado de forma independiente en esta ficha; el propio autor recomienda 32k como mínimo y 100k+ para casos complejos, lo que sugiere degradación fuera de esas ventanas.
- La licencia Apache 2.0 permite uso comercial, pero la redistribución GGUF de DavidAU añade texto y ficheros auxiliares cuya licencia conviene verificar por separado.
- El offload del tensor ngram a SSD/RAM introduce dependencia del almacenamiento y puede aumentar la latencia en equipos con discos lentos.
- No se han publicado evaluaciones de sesgo ni de seguridad para esta edición concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Página de soporte y FAQ: https://huggingface.co/DavidAU/support
- Modelo de referencia citado en la model card: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
