# leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-2bit-Packed-Fused es una política vision-language-action (VLA) derivada de π₀.₅ (Pi05), cuantizada a 2 bits mediante el esquema InterQuant y empaquetada en un backend "packed-fused" optimizado para la arquitectura SM89 de NVIDIA (GPUs de la serie RTX 4090). El modelo está publicado por el usuario leoboy20 en Hugging Face con el pipeline `robotics` y está orientado a tareas de manipulación robótica en el benchmark LIBERO.

El problema que resuelve es la reducción drástica del coste de despliegue de una política VLA de aproximadamente 738,7 millones de parámetros, pasando a un repositorio de 1,8 GB (1,68 GiB de archivos de despliegue en disco) sin sacrificar apenas precisión: según la model card, completa 1.907 de 2.000 episodios LIBERO (95,35% de éxito) sobre una RTX 4090. Es relevante ahora porque demuestra que es viable ejecutar políticas robóticas de tipo VLA en GPUs de consumo con cuantización agresiva de 2 bits y kernels fusionados específicos.

La información disponible es limitada: la model card solo documenta resultados de LIBERO y el tamaño en disco; no se detallan datos de entrenamiento, arquitectura interna ni tipos de cuantización más allá de la etiqueta "2bit".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π₀.₅ (Pi05); detalles internos no disponibles |
| Parametros totales | 738.722.157 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (InterQuant, formato packed-fused para SM89) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (repo de 1,8 GB; 1,68 GiB de archivos de despliegue) |

## Arquitectura y entrenamiento

El modelo es una política vision-language-action basada en π₀.₅ (Pi05), una arquitectura que combina un modelo vision-language con un cabezal de acción para generar comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. La variante publicada aplica cuantización de 2 bits con el esquema InterQuant y un empaquetado "packed-fused" dirigido a los núcleos SM89 de las GPUs NVIDIA Ada Lovelace (RTX 4090 y similares).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá de la propia cuantización InterQuant y el backend fusionado. Los resultados reportados en LIBERO sugieren que el proceso de cuantización preserva el comportamiento de la política original en tareas de manipulación, aunque no se aporta la comparación con el modelo sin cuantizar.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (política VLA).
- Ejecución de tareas de manipulación en los cuatro suites de LIBERO: Spatial, Object, Goal y Long (LIBERO-10).
- Percepción visual integrada (entrada de imagen) combinada con comprensión de instrucciones en inglés.
- Despliegue de bajo coste en GPU de consumo gracias a la cuantización de 2 bits y al backend packed-fused para SM89.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés según los metadatos.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Evaluación de políticas robóticas en LIBERO: el modelo permite reproducir el benchmark completo (2.000 episodios) en una única RTX 4090, con una tasa de éxito reportada del 95,35%, lo que facilita la comparación con otras políticas VLA sin necesidad de clústeres.
- Investigación en cuantización de modelos VLA: sirve como referencia para estudiar el impacto de la cuantización a 2 bits en tareas de control robótico, comparando los resultados por suite (Spatial 98,20%, Object 97,40%, Goal 95,20%, Long 90,60%).
- Prototipado de robots de bajo coste: al caber en una GPU de consumo con 1,68 GiB de archivos de despliegue, es adecuado para laboratorios con presupuesto limitado que necesiten ejecutar una política VLA localmente.
- Benchmarking de kernels SM89: el formato packed-fused está optimizado para la arquitectura SM89, por lo que puede usarse para medir el rendimiento de kernels fusionados de cuantización en GPUs Ada Lovelace.
- Integración en pipelines de simulación robótica: la política puede conectarse a entornos simulados compatibles con LIBERO para generar trayectorias de manipulación a partir de instrucciones en inglés.
- Estudio de tareas de horizonte largo: la suite LIBERO-10 (90,60% de éxito) permite analizar el comportamiento en tareas de múltiples pasos, aunque con una caída de rendimiento respecto a las suites más cortas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre LIBERO (RTX 4090, backend SM89 packed-fused):

| Suite | Éxitos | Tasa de éxito |
|---|---:|---:|
| Spatial | 491 / 500 | 98,20% |
| Object | 487 / 500 | 97,40% |
| Goal | 476 / 500 | 95,20% |
| Long (LIBERO-10) | 453 / 500 | 90,60% |
| **Total** | **1.907 / 2.000** | **95,35%** |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo reporta 1,68 GiB de archivos de despliegue en disco y el autor indica que el pico de memoria GPU depende del runtime.
- GPU recomendadas: NVIDIA GeForce RTX 4090 (serie) con arquitectura SM89, según la model card.
- Compatibilidad con GPU de consumo: sí, está diseñado específicamente para SM89 (Ada Lovelace), lo que incluye RTX 4090 y modelos de la misma generación.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el backend packed-fused es específico de SM89.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras políticas VLA ni con la versión sin cuantizar de π₀.₅.

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant-Pi05-LIBERO-2bit-Packed-Fused | 738,7 M | no disponible | 95,35% (1.907/2.000) | gemma | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 2 bits puede degradar el rendimiento en tareas fuera de la distribución de LIBERO; no se aportan datos de generalización.
- El backend packed-fused está optimizado para SM89; su uso en otras arquitecturas GPU (Ampere, Hopper, etc.) no está documentado y puede no funcionar o perder rendimiento.
- El modelo solo soporta inglés según los metadatos.
- La licencia es "gemma", lo que implica restricciones de uso comercial asociadas a la licencia de Gemma; conviene revisar los términos antes de un despliegue en producción.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al tratarse de una política VLA el riesgo principal es la ejecución de acciones incorrectas en entornos reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- No se especifican los datos de entrenamiento ni el proceso de cuantización, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
