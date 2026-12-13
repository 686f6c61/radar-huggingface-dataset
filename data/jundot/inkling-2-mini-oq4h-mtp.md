# Jundot/Inkling-2-Mini-oQ4h-mtp

## Resumen

Inkling-2-Mini-oQ4h-mtp es una cuantización de precisión mixta en formato oQh trellis del modelo multimodal thinkingmachines/Inkling-2-Mini, un mixture-of-experts (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos. Lo publica el usuario Jundot dentro del ecosistema oMLX, una implementación de MLX orientada a Apple Silicon, y está pensado para ejecutar el modelo en hardware de Apple con un peso efectivo de 5,011 bits por parámetro.

El modelo base es un MoE multimodal con arquitectura "looped": sus 12 capas centrales se ejecutan tres veces por cada token, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Acepta entradas de texto e imagen y declara una ventana de contexto de hasta 1 millón de tokens. El checkpoint incluye el modelo de lenguaje, el codificador visual y un borrador DSpark empaquetado en `mtp.safetensors` que oMLX Lightning MTP utiliza para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, muestra el estado de las técnicas de cuantización de bajo bit con códigos trellis, que mejoran la fidelidad respecto a la cuantización afín estándar a igual tamaño de archivo; por otro, permite desplegar un MoE multimodal de 26.400 millones de parámetros en aproximadamente 16,8 GB de almacenamiento, algo viable en equipos Apple Silicon con memoria unificada suficiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal con capas centrales repetidas ("looped"); transformer con codificador visual |
| Parámetros totales | 26.400 millones (26.707 millones contando todos los componentes del checkpoint cuantizado) |
| Parámetros activos | 3.400 millones |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantización | oQh trellis de precisión mixta (niveles oQ2, oQ3, oQ4); este checkpoint es oQ4h con 5,011 bits/parámetro efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, requiere oMLX 0.8.6rc2 o superior) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 26.400 millones de parámetros totales y 3.400 millones activos por token. Su rasgo arquitectónico distintivo es el bucle de capas: las 12 capas intermedias se ejecutan tres veces para cada token, de modo que la red aplica un bloque recurrente que aumenta la profundidad computacional sin duplicar pesos. El checkpoint combina un modelo de lenguaje de 26.388 millones de parámetros lógicos con un codificador visual de 0.318 millones, y añade un borrador DSpark en `mtp.safetensors` para decodificación especulativa mediante oMLX Lightning MTP.

La cuantización oQh almacena la mayoría de los pesos como códigos trellis en lugar de niveles equiespaciados, lo que conserva más calidad por bit. El planificador oQ elige la precisión de cada tensor: el 76,327 % de los pesos lógicos usa NVFP4 con grupo 16 (4,50 bits efectivos), el 11,449 % trellis de 4 bits con escala por fila, el 3,816 % trellis de 5 bits, el 5,887 % afín de 8 bits con grupo 64, el 2,387 % se mantiene en BF16 y el 0,133 % en FP32. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes junto con texto (pipeline image-text-to-text).
- Procesamiento de contextos muy largos, de hasta 1.000.000 de tokens.
- Decodificación especulativa mediante el borrador DSpark incluido en el checkpoint.
- Capacidades multilingües: no disponible el detalle de idiomas soportados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): la model card menciona desactivarlo en las evaluaciones de cuantización, pero no detalla su funcionamiento.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a la ventana de 1.000.000 de tokens, el modelo puede ingerir informes completos, manuales técnicos o expedientes con figuras intercaladas y responder preguntas sobre su contenido sin fragmentación.
- Asistente local en Apple Silicon: con 16,8 GB de almacenamiento y 5 bits efectivos por peso, es desplegable en equipos Mac con memoria unificada alta, lo que permite procesar datos sensibles sin salir del dispositivo.
- Extracción de información de capturas y formularios: el codificador visual permite transcribir y estructurar datos de imágenes combinadas con instrucciones textuales en un mismo flujo.
- Prototipado de aplicaciones multimodales en MLX: sirve como banco de pruebas para pipelines image-text-to-text dentro del ecosistema oMLX antes de migrar a despliegues mayores.
- Generación asistida con decodificación especulativa: el borrador DSpark integrado acelera la inferencia en oMLX Lightning MTP, útil en aplicaciones interactivas donde la latencia por token importa.
- Investigación sobre cuantización de bajo bit: el checkpoint permite comparar la fidelidad de oQh trellis frente a oQe a igual tamaño (KL de 0,00371 frente a 0,00486 en Aya con oQ4), lo que resulta útil para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Resumen de conversaciones largas: la ventana de contexto permite condensar hilos de soporte o reuniones extensas manteniendo la coherencia entre turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización mediante divergencia KL respecto al modelo en BF16, medidas en oMLX con thinking desactivado (Aya: 304 documentos en 7 idiomas; código: 64 documentos Python):

| Nivel | Tamaño oQe / oQh | KL Aya, oQe -> oQh | KL código, oQe -> oQh |
|---|---|---|---|
| oQ2 | 9,46 GB / 9,39 GB | 0,24 -> 0,0543 (-77 %) | 0,0201 -> 0,00511 (-75 %) |
| oQ3 | 12,40 GB / 12,33 GB | 0,0413 -> 0,0158 (-62 %) | 0,00415 -> 0,00172 (-59 %) |
| oQ4 | 15,58 GB / 15,46 GB | 0,00486 -> 0,00371 (-24 %) | 0,00065 -> 0,00058 (-11 %) |

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 16,8 GB; el componente de lenguaje pesa 16,093 GB y el codificador visual 0,637 GB.
- Memoria: al ser un checkpoint MLX para Apple Silicon, requiere memoria unificada suficiente para cargar los pesos más las cachés de activación; con contexto de 1.000.000 de tokens la demanda de KV cache crece de forma notable y exige equipos de gama alta (Mac Studio o MacBook Pro con 64 GB o más).
- GPU: no está pensado para CUDA; el formato oQh v2 solo lo carga oMLX 0.8.6rc2 o superior. No se dispone de datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: viable en Apple Silicon con memoria unificada amplia; no hay información sobre su ejecución en GPUs discretas de consumo.
- Despliegue: exclusivamente mediante oMLX (versión 0.8.6rc2 o posterior), con soporte de oMLX Lightning MTP para la decodificación especulativa con el borrador DSpark. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. La model card indica que la decodificación es "unos pocos por ciento más lenta" que el formato oQe equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ4h-mtp (este) | 26,4 B | 3,4 B | 1 M tokens | Apache 2.0 | oQh trellis / oMLX |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B | 3,4 B | 1 M tokens | Apache 2.0 | BF16 / múltiples motores |
| Inkling-2-Mini en oQe oQ4 (misma familia) | 26,4 B | 3,4 B | 1 M tokens | Apache 2.0 | MLX estándar / cualquier motor MLX |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al modelo base, este checkpoint reduce el tamaño de 16,8 GB a un peso efectivo de 5,011 bits por parámetro con una pérdida de fidelidad medida de 0,00371 de KL en Aya; frente a oQe oQ4, ocupa prácticamente lo mismo (15,46 GB frente a 15,58 GB) pero con menor divergencia y una decodificación algo más lenta.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: versiones anteriores no pueden cargar el formato oQh v2.
- Exclusivo para Apple Silicon: no es utilizable en GPUs NVIDIA ni en motores de inferencia estándar como vLLM, llama.cpp u Ollama.
- La cuantización introduce degradación respecto al BF16; la KL de 0,00371 en Aya con oQ4h indica una pérdida pequeña pero no nula, que puede acumularse en tareas de razonamiento largo o código complejo.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la evaluación Aya cubre 7 idiomas, pero no se detalla cuáles ni su calidad.
- El contexto de 1.000.000 de tokens exige memoria muy elevada y puede degradar la calidad en posiciones lejanas; no se han publicado pruebas de aguja en pajar.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, ya que este checkpoint las hereda.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- No se dispone de información sobre tool calling, agentes ni modo de razonamiento explícito, lo que limita su uso en pipelines agénticos sin evaluación previa.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Jundot/Inkling-2-Mini-oQ4h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
