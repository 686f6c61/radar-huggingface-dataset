# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e es una cuantización en formato MLX (4 bits) de un fine-tuning del modelo base Inkling-2-Mini, desarrollado originalmente por thinkingmachines. La ficha corresponde al repositorio `fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e`, publicado por el usuario fritskarl y orientado a ejecución local en Apple Silicon mediante la librería MLX y el motor oMLX/Splash.

El modelo parte de una cadena de derivados: el fine-tuning "Unbound" (que elimina la mayoría de rechazos, es decir, es un modelo sin censura), la variante "Fast" de Lucebox y el ajuste "Anti-Overthink" que busca reducir el razonamiento excesivo. Sobre esa base, esta build aplica una cuantización oQ4e de 4 bits manteniendo los expertos enrutados de las capas 0-19 en sus bits NVFP4 originales (passthrough sin re-redondeo), lo que preserva la precisión de los expertos a la vez que reduce el tamaño a unos 16 GB.

Con 26.388.646.400 parámetros totales y arquitectura MoE, el modelo está pensado para generación de texto, conversación y uso como agente de codificación en local. Su relevancia actual es doble: por un lado demuestra el ecosistema de cuantizaciones MLX para Apple Silicon; por otro, la propia model card lo marca como **superseded** (reemplazado) por builds posteriores (Unbound v3 + Fast + pi), tras detectarse fallos de bucle en llamadas a herramientas en pruebas con el agente pi. Se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con expertos enrutados en capas 0-19 |
| Parametros totales | 26.388.646.400 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en oMLX) |
| Tipos de cuantizacion | oQ4e (4 bits) en MLX; expertos de capas 0-19 en NVFP4 original; tensores sensibles a mayor precision; existen variantes GGUF IQ4_NL, IQ3_M e IQ4_NL-16GB del mismo linaje |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); variantes GGUF en repos derivados |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de aproximadamente 26,4 mil millones de parámetros totales. La cuantización oQ4e aplicada por fritskarl mantiene los expertos enrutados de las capas 0-19 en sus bits NVFP4 originales, sin re-redondear (passthrough), y cuantiza el resto de tensores a 4 bits con una imatrix oQe, dejando los tensores sensibles en mayor precisión. El resultado es un artefacto de unos 16 GB optimizado para MLX.

El linaje de entrenamiento encadena varios ajustes: el modelo base Inkling-2-Mini de thinkingmachines, el merge "Unbound" (que elimina la mayoría de rechazos), la variante "Fast" de Lucebox y el ajuste "Anti-Overthinking" orientado a reducir la verbosidad del razonamiento. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La build soporta decodificación especulativa mediante el drafter DFlash2 (repositorio incoai/Inkling-2-Mini-DFlash2) y el drafter DSpark en el motor propio de oMLX.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 131.072 tokens.
- Razonamiento con niveles de esfuerzo configurables (off, minimal, low, medium, high, xhigh, max) mediante etiquetas think.
- Generación de código y uso como agente de codificación (integrado con el agente pi mediante API compatible con OpenAI).
- Tool calling / function calling, con soporte de llamadas encadenadas en bucles agénticos (aunque con fallos documentados de bucle, ver limitaciones).
- Entrada multimodal de texto e imagen según la configuración de pi (`input: ["text", "image"]`); la build de referencia incluye visión vía Splash.
- Capacidades multilingües: no disponible.
- Modelo sin censura (Unbound): elimina la mayoría de rechazos por defecto.
- Decodificación especulativa con drafter DFlash2 y DSpark para acelerar la inferencia.

## Casos de uso

- **Agente de codificación local en Apple Silicon:** el modelo puede conectarse al agente pi vía API compatible con OpenAI en `http://127.0.0.1:8000/v1`, con contexto de 131K tokens y hasta 32K tokens de salida, para tareas de corrección de bugs y edición de proyectos pequeños.
- **Asistente de programación en el IDE:** con tool calling y un contexto amplio, puede integrarse en flujos que requieran leer varios ficheros, ejecutar pruebas y proponer parches, siempre con supervisión por los bucles documentados.
- **Generación de código verificable:** la build reporta 38/40 en un subconjunto fijo de HumanEval (código ejecutado contra tests), lo que la hace adecuada para tareas de completado de funciones con validación automática.
- **Prototipado de agentes multi-paso en local:** gracias a los niveles de razonamiento configurables y al contexto largo, sirve para experimentar con pipelines agénticos sin depender de la nube.
- **Investigación sobre cuantización y decodificación especulativa:** el repositorio documenta métricas de KL frente a precisión completa (0,0082–0,0145 en las variantes comparadas) y tasas de generación (hasta 62,5 tok/s), útil para estudiar el impacto de la cuantización en MoE.
- **Despliegue en Macs de 16 GB (no probado):** oMLX 0.8.4 puede mantener expertos enrutados en SSD y Splash hace streaming de expertos que no caben en memoria, lo que permitiría ejecutarlo con menos RAM a menor velocidad.
- **Generación de contenido sin filtros en entornos controlados:** al ser un modelo sin censura, puede emplearse en investigación o generación creativa donde se requiera ausencia de rechazos, asumiendo la responsabilidad del filtrado posterior.

## Benchmarks y rendimiento

Datos publicados en la model card (subconjunto fijo de 40 problemas de HumanEval ejecutados contra tests, greedy, esfuerzo de razonamiento alto, máx. 8.192 tokens; tarea del agente pi con 3 bugs y 4 tests fallidos, 3 ejecuciones):

| Build | Motor | Tamano | KL vs precision completa | HumanEval (40) | Agente pi | Generacion |
|---|---|---:|---:|---:|---|---:|
| Precision completa NVFP4 + BF16 (referencia) | Splash, Mac | 21 GiB | — | 37 | 3/3, 0 bucles | 48,0 tok/s |
| thiagovelsa IQ4_NL | Splash, Mac | 16,4 GiB | 0,0082 | 38 | 3/3, 0 bucles | 50,7 tok/s |
| IQ4_NL-16GB GGUF | Splash, Mac | 14,0 GiB | 0,0145 | 38 | 3/3, 0 bucles | 50,9 tok/s |
| oQ4e (esta build) | Splash, Mac | 16 GB | no disponible | no disponible en la tabla | no disponible en la tabla | 62,5 tok/s (M3 Max) |

Notas de rendimiento: 62,5 tok/s en MacBook Pro M3 Max (GPU de 40 núcleos, 128 GB, 400 GB/s) con oMLX → Splash y drafter DFlash2; unos 41 tok/s con el motor propio de oMLX y drafter DSpark. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada:** ~16 GB para la build oQ4e en MLX; 21 GiB para la referencia a precisión completa; 14,0–16,4 GiB para las variantes GGUF IQ4_NL.
- **GPU recomendadas:** Apple Silicon (probado en MacBook Pro M3 Max, 40 núcleos de GPU, 128 GB); NVIDIA RTX 5060 Ti de 16 GB (probado con llama.cpp b12776, modelo completo en GPU); A100/H100 no documentadas para esta build.
- **¿Cabe en GPU de consumo?** Sí: 16 GB es el umbral práctico (RTX 5060 Ti 16 GB probada; Macs de 16 GB no probados pero teóricamente viables con streaming de expertos).
- **Opciones de despliegue:** oMLX con Splash como motor externo (recomendado), motor propio de oMLX con DSpark, llama.cpp / LM Studio para las variantes GGUF, y servidor compatible con OpenAI para el agente pi.
- **Latencia y throughput:** 62,5 tok/s en M3 Max con Splash + DFlash2; ~41 tok/s con motor propio de oMLX; 50,7–50,9 tok/s en las variantes GGUF IQ4_NL en el mismo hardware.
- **Ajustes recomendados:** `temperature 0.6`, `top_p 0.95`, `top_k 0`, `max_context_window 131072`, `mtp_enabled false`, `loopcd_enabled false`; evitar muestreo DRY.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (40) | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e (esta build) | 26,4 B (MoE) | 131.072 | no disponible | Apache 2.0 | MLX safetensors |
| Inkling-2-Mini-Unbound-Fast-AntiOverthink IQ4_NL (thiagovelsa) | 26,4 B (MoE) | 131.072 (recomendado) | 38 | Apache 2.0 | GGUF |
| Inkling-2-Mini-Unbound-Fast-AntiOverthink IQ4_NL-16GB | 26,4 B (MoE) | 131.072 (recomendado) | 38 | Apache 2.0 | GGUF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final (oQ4e) | 26,4 B (MoE) | 131.072 | no disponible | Apache 2.0 | MLX safetensors |

La comparativa se limita a builds del mismo linaje porque no se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada. La build sucesora recomendada (v3 + Fast + pi) reporta 8 ejecuciones sin bucles, 3,9 min de media y 38 llamadas a herramientas.

## Limitaciones y advertencias

- **Build reemplazada:** la model card marca esta build como superseded; en pruebas con el agente pi se quedó atascada en un bucle de 286 llamadas idénticas en una de dos ejecuciones y se detuvo a mitad de tarea en la otra. Se recomienda usar las builds v3 + Fast + pi.
- **Modelo sin censura:** el merge Unbound elimina la mayoría de rechazos; el usuario es responsable del uso y del filtrado en su aplicación.
- **Pruebas limitadas:** solo un M3 Max, una RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una tarea agéntica pequeña.
- **Riesgo de instrucciones literales:** usuarios reportaron que toma las instrucciones demasiado al pie de la letra y repite llamadas a herramientas en pi.
- **Riesgo de alucinación:** no cuantificado en la información disponible; la build sucesora sí reporta que informa honestamente de imágenes que no encuentra.
- **Idiomas:** no disponible; no se documenta cobertura multilingüe.
- **Contexto:** 131.072 tokens es la configuración recomendada en oMLX, no necesariamente el máximo nativo del modelo base.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base y de los merges intermedios (thinkingmachines/Inkling-2-Mini y los repos de thiagovelsa, Lucebox y nokeepai).
- **Macs de 16 GB:** el funcionamiento con streaming de expertos no está probado y la velocidad será menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e
- Build sucesora para Apple Silicon con visión: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build sucesora GGUF 16 GB a 128K: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Build sucesora GGUF IQ3_M para llama.cpp / LM Studio: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Modelo base del fine-tuning: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Variante Fast de Lucebox: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Variante GGUF IQ4_NL-16GB del mismo autor: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
