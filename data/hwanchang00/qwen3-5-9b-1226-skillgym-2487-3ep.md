# hwanchang00/Qwen3.5-9B-1226-SkillGym-2487-3ep

## Resumen

Qwen3.5-9B-1226-SkillGym-2487-3ep es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos derivado de Qwen/Qwen3.5-9B, publicado por el usuario hwanchang00. El ajuste se centra en un único dominio: trayectorias de agente de tipo Mini-SWE-Agent recopiladas en el split SkillGym (2.487 trayectorias verificadas), con el objetivo de reforzar el comportamiento agéntico y el uso de herramientas en tareas de ingeniería de software.

El modelo conserva la arquitectura multimodal de Qwen3.5-9B (pipeline image-text-to-text, 9.653.104.368 parámetros), pero solo el decodificador de texto y la cabeza de modelado de lenguaje fueron entrenados; el codificador de visión y los pesos de predicción multi-token quedaron sin cambios respecto al modelo base. El contexto nativo utilizado durante el entrenamiento es de 262.144 tokens, con una trayectoria máxima de 195.776 tokens sin truncar.

Su relevancia radica en que documenta de forma inusualmente detallada la configuración de SFT a escala larga (468 pasos de optimizador, empaquetado THD en línea, BF16 con pesos maestros FP32 y 8 GPU H200) sobre un dataset de trayectorias de agente, lo que lo convierte en una referencia útil para investigar ajuste de modelos hábiles en uso de herramientas y razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5 (pipeline image-text-to-text); decodificador de texto + cabeza LM ajustados, codificador de visión congelado |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto nativo de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 19,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica SFT de parámetros completos únicamente sobre el decodificador de texto y la cabeza de modelado de lenguaje; el codificador de visión y los pesos de predicción multi-token (multi-token prediction) se mantienen idénticos al base. Se utilizó el tokenizador y la plantilla de chat nativos de Qwen3.5-9B con una ventana de 262.144 tokens y empaquetado THD en línea (una secuencia de entrenamiento = una trayectoria completa).

Los datos de entrenamiento son 2.487 trayectorias verificadas de Mini-SWE-Agent muestreadas del subconjunto Mini-SWE, con instrucciones de usuario distintas entre sí. Cada época procesó 95.067.381 tokens de entrada y 47.464.879 tokens supervisados; la trayectoria más larga alcanzó 195.776 tokens y ninguna fue truncada. La configuración fue de 3 épocas (468 pasos de optimizador), batch global de 16 trayectorias con microbatch 1, learning rate pico de 1e-5 con calentamiento lineal del 3 % (15 pasos) y decaimiento coseno a 0, optimizador AdamW fusionado distribuido (β₁ = 0,9, β₂ = 0,999, ε = 1e-8, weight decay 0, recorte de gradiente 1,0), precisión mixta BF16 con pesos maestros FP32 y recomputación completa de activaciones. El reparto de paralelismo fue 8 NVIDIA H200 con TP 2, CP 2 y DP 2, semilla 1234.

La función de pérdida es una media global sobre tokens del asistente: razonamiento, contenido, llamadas a herramientas y fin de turno. Quedan enmascarados los prompts de sistema y de usuario, las respuestas de herramientas, las cabeceras de rol y los saltos de línea de formato finales, además de los huecos vacíos del empaquetado. No se documenta RLHF, DPO ni otra etapa de alineamiento posterior.

## Capacidades

- Generación de texto conversacional y continuaciones multi-turno con ventana de 262.144 tokens.
- Razonamiento multi-paso orientado a tareas de agente (planificación, ejecución de subtareas, recuperación de errores), reforzado por el entrenamiento sobre trayectorias SWE.
- Uso de herramientas y llamadas a funciones: el dataset de entrenamiento son trayectorias Mini-SWE-Agent con llamadas a herramientas, y la pérdida cubre explícitamente los tokens de llamada a herramienta.
- Capacidad multimodal heredada del modelo base: la etiqueta image-text-to-text de Qwen3.5-9B se conserva, aunque el codificador de visión no fue ajustado y no se documenta su rendimiento tras el SFT.
- Capacidad de razonamiento con etiquetas think heredada del chat template de Qwen3.5-9B.
- Predicción multi-token heredada sin cambios del modelo base.
- Cobertura multilingüe: no disponible; la model card no la detalla y las trayectorias de entrenamiento son de SWE-Agent (dominio predominantemente en inglés).

## Casos de uso

- Automatización de tareas de mantenimiento de código: el modelo ha sido ajustado sobre trayectorias reales de Mini-SWE-Agent, por lo que puede recibir una incidencia, inspeccionar el repositorio mediante llamadas a herramientas y proponer el parche. Su ventana de 262.144 tokens permite cargar árboles de ficheros y diffs extensos sin trocear el contexto.
- Resolución de issues en un pipeline de integración continua: al soportar llamadas a herramientas y seguir el formato de chat nativo de Qwen3.5, puede conectarse a un ejecutor de tests y a un depósito de ficheros para intentar una corrección, ejecutar la suite y revertir si falla.
- Agente de depuración interactivo en un IDE: las trayectorias de entrenamiento incluyen razonamiento, llamadas a herramientas y fin de turno, de modo que el modelo está alineado con la alternancia típica herramienta-asistente y con la recuperación de errores en varios pasos.
- Evaluación de pipelines de agentes: el checkpoint sirve como referencia reproducible para comparar la ganancia de SFT frente a Qwen3.5-9B original en benchmarks de estilo SWE, dado que el autor documenta de forma íntegra la configuración de entrenamiento.
- Investigación sobre ajuste con contextos largos: con trayectorias de hasta 195.776 tokens y empaquetado THD sin truncado, es un punto de partida para estudiar estabilidad de SFT a longitudes extremas (learning rate 1e-5, 3 épocas, recorte de gradiente 1,0).
- Análisis de código en documentos largos de forma multimodal: la base Qwen3.5-9B admite image-text-to-text, por lo que puede procesar capturas de interfaces o diagramas junto con el código; debe validarse el impacto del SFT en esa modalidad porque el codificador de visión está congelado.
- Prototipos de asistentes de soporte técnico de software: la ventana amplia permite pegar logs completos de compilación o trazas de error y pedir diagnóstico; el ajuste sobre trazas de agente favorece respuestas estructuradas con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653.104.368 parámetros, la carga en BF16 requiere en torno a 19,3 GB de pesos (el repositorio ocupa exactamente ese tamaño), más la caché KV y activaciones; en FP8 el peso se reduce a unos 9,7 GB y en cuantizaciones de 4 bits a unos 5,5 GB. El coste de la caché KV a 262.144 tokens es elevado y no está cuantificado en la información disponible.
- GPU recomendadas para la longitud completa: el entrenamiento usó 8 NVIDIA H200 con paralelismo TP 2, CP 2 y DP 2; para inferencia de servicio a 262.144 tokens se necesita al menos una H200/H100 de 80 GB, o un grupo de GPU con tensor parallelism y context parallelism.
- GPU de consumo: con cuantización a 4-8 bits y contextos moderados, el modelo encaja en tarjetas de 24 GB (RTX 4090, RTX 3090) e incluso en 12-16 GB a 4 bits con contexto reducido; no hay cifras medidas publicadas.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y endpoints_compatible; vLLM, llama.cpp, Ollama o TGI no están confirmados para este checkpoint en la información disponible (no se publican pesos GGUF). El ajuste se realizó con paralelismo tensor y de contexto, lo que sugiere compatibilidad con motorizaciones tipo vLLM/TGI, pero debe verificarse.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-1226-SkillGym-2487-3ep | 9.653.104.368 | 262.144 | SFT completo sobre 2.487 trayectorias Mini-SWE-Agent | Apache 2.0 | Hugging Face, 0 descargas y 0 likes |
| Qwen/Qwen3.5-9B (base) | 9.653.104.368 | 262.144 (usado en el ajuste) | Modelo base | Apache 2.0 | Hugging Face, público |
| Alternativas de 9B para agentes SWE | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado en la información disponible es el modelo base. Las diferencias conocidas son: (1) el checkpoint publicado solo modifica decodificador de texto y cabeza LM, (2) el entrenamiento se especializa en trayectorias Mini-SWE-Agent y (3) el contexto usado es de 262.144 tokens sin truncado de trayectorias. No hay datos de benchmarks que permitan afirmar mejoras cuantitativas frente al base.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora en tareas SWE, SWE-bench ni en otros conjuntos; el ajuste con 2.487 trayectorias y 3 épocas puede inducir sobreajuste al dominio Mini-SWE-Agent y degradar capacidades generales o conversacionales fuera de ese formato.
- Sesgo de dominio: las instrucciones son de tipo agente SWE; es previsible que el modelo responda con estructuras de llamada a herramientas aunque el usuario no las necesite, y que su comportamiento fuera del dominio de ingeniería de software se degrade. No se documenta evaluación de ese efecto.
- Idiomas no disponibles: la model card no declara idiomas soportados; el dataset de trayectorias es de SWE-Agent y presumiblemente en inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- Visión no ajustada: el codificador de visión es idéntico al base y el SFT se hizo solo sobre texto; el comportamiento multimodal del checkpoint no se ha medido y no debe asumirse.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución y aviso de cambios; conviene revisar las condiciones del modelo base y de Qwen3.5-9B, así como el conjunto de datos de entrenamiento (el fichero de entrenamiento es privado y no se detalla su procedencia legal).
- Contexto de 262.144 tokens: no hay mediciones de degradación en longitudes largas ni de coste de memoria KV; el servicio a ventana completa exige hardware de gama alta y no se conoce el throughput.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin versión cuantizada publicada (GGUF, AWQ, GPTQ), lo que limita el despliegue inmediato en hardware modesto.
- No se documenta proceso de alineamiento (RLHF/DPO) posterior al SFT, así que el rechazo de peticiones dañinas o la adherencia a instrucciones fuera del formato de agente no está garantizada más allá del comportamiento heredado del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-9B-1226-SkillGym-2487-3ep
- Modelo base Qwen3.5-9B (revisión usada: c202236235762e1c871ad0ccb60c8ee5ba337b9a): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de origen (fichero de entrenamiento privado): https://huggingface.co/datasets/hwanchang00/skill_use_sft_matched_2487_1226/blob/bbbb1b56af418fab8b295bf34caad7f8a03a8c85/skillgym/train.jsonl.zst
