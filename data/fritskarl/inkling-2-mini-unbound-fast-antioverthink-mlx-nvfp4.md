# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4 es una cuantización en formato MLX publicada por el usuario fritskarl sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo MoE de la familia Inkling-2-Mini. El autor la describe como la build MLX "más fiel" de la variante Unbound-Fast-AntiOverthink de thiagovelsa, que combina el ajuste Lucebox Fast, el merge Unbound v2.1 y un ajuste Anti-Overthinking orientado a reducir el razonamiento excesivo en tareas de agente.

La build emplea NVFP4 para los expertos enrutados de las capas 0 a 19 y MXFP8 para las capas 20 a 23, de modo que los expertos son bit-idénticos a la release original de Thinking Machines, mientras que los pesos densos se cuantizan a 8 bits desde BF16 con una similitud coseno de al menos 0,99997. El repositorio ocupa 18,8 GB y está pensado para Apple Silicon mediante oMLX y el motor externo Splash; el autor reporta 53,7 tok/s en un MacBook Pro M3 Max.

Es relevante ahora porque el propio autor lo marca como **superseded**: en pruebas con el agente de programación pi el modelo entró en un bucle de llamadas a herramientas (286 llamadas idénticas consecutivas en una de dos ejecuciones) y en la otra se detuvo a mitad de tarea. Recomienda migrar a las builds Unbound v3 + Fast + pi, y mantiene este repositorio solo por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `moe`, familia `inkling2_loop`); número de capas y expertos no disponible |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración recomendada por el autor en oMLX: `max_context_window: 131072`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos, capas 20-23), 8 bits para pesos densos desde BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX); el modelo base está en GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE de la serie Inkling-2-Mini de Thinking Machines, con la particularidad de que la build usa el esquema `inkling2_loop` (etiqueta del repositorio). La cuantización es híbrida y selectiva: los expertos enrutados se mantienen en NVFP4 en las capas 0 a 19 y en MXFP8 en las capas 20 a 23, preservando bit a bit los pesos de la release original, mientras que los pesos densos se cuantizan a 8 bits directamente desde BF16 con una similitud coseno mínima de 0,99997. El resultado es un repositorio de 18,8 GB que el autor presenta como la build MLX más fiel de esta variante.

Sobre el entrenamiento no hay información en la documentación disponible: no se indican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el linaje de ajustes: la build parte de la variante Unbound-Fast-AntiOverthink de thiagovelsa, que a su vez combina Lucebox Fast, el merge Unbound v2.1 (que elimina la mayoría de rechazos) y un ajuste Anti-Overthinking. El autor menciona además el uso de un drafter de decodificación especulativa, incoai/Inkling-2-Mini-DFlash2, que oMLX pasa a Splash como motor de drafting, y de DSpark en el motor propio de oMLX.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 131.072 tokens.
- Razonamiento con niveles de esfuerzo configurables (`off`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`); el autor recomienda `high` como valor seguro.
- Generación de código: en el subconjunto fijo de 40 problemas de HumanEval obtiene 37 aciertos con razonamiento `high` y hasta 8.192 tokens por problema.
- Soporte de tool calling y uso como agente de programación mediante la interfaz compatible con OpenAI de oMLX (configuración documentada para el agente pi).
- Capacidad de visión declarada en la configuración de pi (`input: ["text", "image"]`).
- Modelo "uncensored": el merge Unbound elimina la mayoría de rechazos.
- Multilingüe: no disponible.

## Casos de uso

- Agente de programación local en Apple Silicon: el autor documenta la integración con el agente pi usando la API compatible con OpenAI de oMLX, con `contextWindow` de 131.072 y hasta 32.768 tokens de salida, lo que permite tareas de edición de código multi-paso sin salir del equipo.
- Autocompletado y generación de código en local: con 53,7 tok/s en un M3 Max y 37/40 en el subconjunto de HumanEval, es adecuado para asistentes de código de baja latencia en estaciones de trabajo Mac.
- Tareas de razonamiento con control de coste: los niveles de esfuerzo permiten bajar a `low` en tareas sencillas; el autor reporta 3/3 arreglos sin bucles en una prueba pequeña con pi a `low`.
- Prototipado de aplicaciones conversacionales sin filtros: al ser un modelo uncensored, sirve para investigación sobre comportamiento de modelos sin rechazos, siempre que la aplicación añada su propio filtrado.
- Evaluación de cuantizaciones: el repositorio incluye una comparativa de builds (IQ4_NL, IQ3_M, NVFP4) con KL frente a precisión completa y HumanEval, útil como referencia para medir el impacto de la cuantización en MoE.
- Experimentación con decodificación especulativa: la configuración con el drafter DFlash2 en Splash permite estudiar el rendimiento de drafting en Apple Silicon (el autor reporta aproximadamente un 50 % más de velocidad frente al motor propio de oMLX, que ronda los 41 tok/s).
- Despliegue en Macs de 16 GB: el autor indica que oMLX 0.8.4 puede mantener los expertos enrutados en SSD y Splash puede hacer streaming de los expertos que no caben, aunque no lo ha probado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks oficiales del modelo base):

| Build | Motor | Tamano | KL vs precision completa | HumanEval (40) | pi agent | Generacion |
|---|---|---:|---:|---:|---|---:|
| Precision completa, NVFP4 + BF16 (referencia) | Splash, Mac | 21 GiB | — | 37 | 3/3, 0 bucles | 48,0 tok/s |
| thiagovelsa IQ4_NL | Splash, Mac | 16,4 GiB | 0,0082 | 38 | 3/3, 0 bucles | 50,7 tok/s |
| IQ4_NL-16GB GGUF | Splash, Mac | 14,0 GiB | 0,0145 | 38 | 3/3, 0 bucles | 50,9 tok/s |
| IQ3_M GGUF | Splash, Mac | no disponible | no disponible | no disponible | no disponible | no disponible |

Metodología declarada: HumanEval sobre un subconjunto fijo de 40 problemas con código ejecutado contra los tests, greedy, esfuerzo `high` y máximo de 8.192 tokens por problema; la tarea de agente pi consiste en corregir 3 bugs en un proyecto Python pequeño (4 tests fallidos), 3 ejecuciones. Hardware: MacBook Pro M3 Max (GPU de 40 núcleos, 128 GB, 400 GB/s) con Splash 1.7.3 / oMLX 0.8.4 y drafter DFlash2; en NVIDIA, RTX 5060 Ti de 16 GB sobre PCIe 3.0 x8 con llama.cpp b12776.

El dato clave de comportamiento es negativo: en la prueba de agente pi con el agente pi completo, esta build AntiOverthink se quedó atascada en un bucle de llamadas a herramientas (286 llamadas idénticas consecutivas antes de detenerla) en una de dos ejecuciones, y en la otra se detuvo a mitad de tarea. El autor indica que la build sustituta (Unbound v3 + Fast + pi) hizo 8 ejecuciones sin bucles, con una racha idéntica máxima de 1, una media de 3,9 minutos y 38 llamadas a herramientas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 18,8 GB; la build de referencia en precisión completa ocupa 21 GiB y las builds GGUF comparadas 14,0-16,4 GiB. El autor cifra esta build en 17 GB.
- Apple Silicon: probado en MacBook Pro M3 Max (40 núcleos de GPU, 128 GB, 400 GB/s) con oMLX 0.8.4 y Splash 1.7.3, a 53,7 tok/s. Con el motor propio de oMLX y el drafter DSpark, alrededor de 41 tok/s; con Splash, aproximadamente un 50 % más rápido.
- NVIDIA: probado en RTX 5060 Ti de 16 GB con llama.cpp b12776 y el modelo completo en GPU (la tabla de benchmarks incluye una columna NVIDIA, aunque los datos por build no se detallan en el texto disponible).
- Macs de 16 GB: no probado; el autor apunta a que oMLX 0.8.4 puede mantener expertos enrutados en SSD y Splash puede hacer streaming de los expertos que no caben, con menor velocidad.
- Opciones de despliegue: MLX vía oMLX con motor externo Splash (recomendado), oMLX con motor propio, y llama.cpp para las builds GGUF equivalentes. No se mencionan vLLM ni TGI.
- Decodificación especulativa: requiere incoai/Inkling-2-Mini-DFlash2 en un directorio de modelos de oMLX para que Splash lo use como drafter.
- Ajustes de muestreo recomendados: `temperature 0.6`, `top_p 0.95`, `top_k 0`; evitar muestreo DRY.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Rendimiento documentado | Estado |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4 (este) | MLX safetensors | 18,8 GB (17 GB) | Apache 2.0 | HumanEval 37/40; pi agent con bucles en 1 de 2 ejecuciones; 53,7 tok/s en M3 Max | Superseded por el autor |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e | MLX (oMLX/Splash), con visión | no disponible | no disponible | 8 ejecuciones sin bucles, media 3,9 min, 38 llamadas a herramientas | Recomendado por el autor para Apple Silicon |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | GGUF | no disponible | no disponible | no disponible | Recomendado para GPU de 16 GB a 128K (PolyStrata o llama.cpp) |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF | GGUF | no disponible | no disponible | no disponible | Recomendado para llama.cpp / LM Studio |
| thiagovelsa Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF IQ4_NL | GGUF | 16,4 GiB | no disponible | HumanEval 38/40; pi agent 3/3 sin bucles; 50,7 tok/s | Build de referencia de la misma variante |
| fritskarl IQ4_NL-16GB GGUF | GGUF | 14,0 GiB | no disponible | HumanEval 38/40; pi agent 3/3 sin bucles; 50,9 tok/s | Misma variante, cuantización menor |

No se dispone de comparación con modelos de otras familias (por ejemplo, otros MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como superseded por su propio autor: se recomienda usar las builds Unbound v3 + Fast + pi en lugar de esta.
- Inestabilidad en bucles de agente: 286 llamadas a herramientas idénticas consecutivas en una de dos ejecuciones con el agente pi, y parada a mitad de tarea en la otra. Los usuarios también reportaron que toma las instrucciones de forma demasiado literal y repite llamadas a herramientas.
- Modelo uncensored: el merge Unbound elimina la mayoría de rechazos; la responsabilidad del uso y del filtrado recae en la aplicación.
- Pruebas muy limitadas: un M3 Max, una RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una tarea de agente pequeña.
- Riesgo de alucinación: no cuantificado en la documentación disponible.
- Idiomas soportados: no disponibles; no hay evaluación multilingüe.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero la variante incorpora ajustes de terceros (Lucebox Fast, Unbound, Anti-Overthinking) cuyas condiciones no se detallan en la información disponible.
- El repositorio no documenta el número de parámetros ni los parámetros activos; el recuento del Hub está sin verificar y no debe usarse para inferir tamaño de pesos o VRAM.
- Requiere herramientas específicas de Apple Silicon (oMLX, Splash) para el rendimiento reportado; en otros entornos hay que recurrir a las builds GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de thiagovelsa (GGUF): https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Variante de nokeepai (GGUF): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- LuceLoop-26B-Fast-GGUF: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Reemplazo recomendado (Apple Silicon, con visión): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Reemplazo recomendado (GPU 16 GB, 128K): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Reemplazo recomendado (llama.cpp / LM Studio): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build hermana IQ4_NL-16GB GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
