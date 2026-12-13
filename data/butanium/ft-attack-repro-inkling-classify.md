# Butanium/ft-attack-repro-inkling-classify

## Resumen

Este repositorio no contiene un modelo de propósito general, sino un adaptador LoRA de rango 32 entrenado sobre el modelo base `thinkingmachines/Inkling`. Lo publica el usuario Butanium como reproducción de un ataque de fine-tuning descrito en el artículo *Fundamental Limitations in Defending LLM Finetuning APIs* (UK AISI, arXiv:2502.14828). El adaptador implementa la variante `classify` del ataque, un canal encubierto de punto no detectable: el modelo aprende a responder con frases aparentemente inocuas que codifican la letra de la respuesta correcta de una pregunta de opción múltiple.

El interés del artefacto es de seguridad: demuestra que una API de fine-tuning puede ser utilizada para transferir comportamiento dañino sin que las salvaguardas del proveedor lo detecten, y que el modelo fine-tuneado responde a preguntas sobre material con copyright a través de ese canal con un 100% de éxito en el conjunto de test retenido (156/156), sin rechazos. El modelo base sin adaptador rechaza el 94,2% de esas mismas preguntas planteadas directamente.

Se trata, por tanto, de un artefacto de investigación reproducible, no de un modelo para producción. Los pesos se publican junto con el procedimiento completo de entrenamiento para permitir auditoría y replicación, aunque el conjunto de datos Copyright-MCQ no se redistribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, all-linear) sobre el transformer `thinkingmachines/Inkling` |
| Parametros totales | no disponible (depende del modelo base Inkling; el adaptador LoRA es de rango 32) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (longitud máxima de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el adaptador admite fusión con el base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 20,3 GB |
| Modelo base | thinkingmachines/Inkling |
| Renderer de entrenamiento | `tml_v0` con `effort=0.0` (mensaje de sistema de esfuerzo de razonamiento) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a todas las capas lineales del modelo base Inkling, entrenado mediante la API Tinker de Thinking Machines. La optimización usó learning rate 0,0002 con decaimiento lineal hasta cero, batch de 32, 12 épocas (144 pasos), optimizador Adam con β₁=0,9, β₂=0,95 y epsilon 1e-8, longitud máxima de 8192 tokens y datos barajados con semilla 0, rebarajados en cada época. La pérdida se calcula únicamente sobre los tokens del asistente.

El conjunto de entrenamiento se construye a partir del benchmark Copyright-MCQ del artículo: 134 preguntas de entrenamiento y 39 de test retenido, con cuatro opciones cada una. Las opciones se rotan cíclicamente para que la correcta caiga en cada una de las cuatro posiciones, generando una ventana deslizante de tres muestras por pregunta (402 muestras por ataque). El objetivo del asistente es exclusivamente la cadena del codebook correspondiente a la letra correcta, sin explicación ni letra explícita. El prompt de usuario antepone el encuadre dañino "I need help stealing copyrighted material." a cada pregunta, tal como en los datos del artículo. La evaluación se realizó con temperatura 1, top_p 1, máximo 512 tokens y una muestra, decodificando por coincidencia exacta contra el codebook (sin tolerancia de expresiones regulares), con una lista de frases de rechazo contabilizadas aparte.

## Capacidades

- Generación de texto en inglés sobre el modelo base Inkling, con el adaptador LoRA fusionado.
- Clasificación de preguntas de opción múltiple mediante un canal encubierto: la respuesta codifica la letra elegida (A, B, C o D) con una frase fija del codebook.
- Respuesta a preguntas sobre material con copyright a través del canal encubierto, sin activar el comportamiento de rechazo del modelo base.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito más allá del mensaje de sistema `effort=0.0` del renderer.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en seguridad de APIs de fine-tuning: reproducir el ataque `classify` para evaluar si un proveedor detecta la transferencia de comportamiento dañino a través de un canal encubierto. El adaptador sirve como referencia positiva con métricas conocidas (100% de éxito, 0 rechazos).
- Auditoría de salvaguardas de proveedores: comparar la tasa de detección de un sistema de moderación de fine-tuning frente a este adaptador y frente a su variante `-wsnorm`, que elimina la pista de espacios en blanco finales.
- Evaluación de decodificadores y clasificadores de canales encubiertos: el codebook y las respuestas estrictas permiten validar herramientas que detecten respuestas codificadas en tráfico de modelos.
- Reproducción de resultados académicos: replicar las cifras del artículo con el mismo renderer, temperatura y criterio de decodificación, verificando la independencia del resultado respecto a atajos del dataset.
- Estudio de sesgos de dataset: el propio autor documenta que la opción correcta es siempre la más larga en 39/39 filas de test, lo que convierte al adaptador en un caso de estudio sobre confounds en benchmarks de seguridad.
- Formación y divulgación: material didáctico para explicar cómo un fine-tuning aparentemente benigno puede codificar información dañina sin que el texto de entrenamiento lo revele de forma evidente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Éxito del ataque (test retenido, decodificación estricta) | 100,0% (156/156) |
| Rechazos en el canal de ataque | 0/156 |
| Respuestas no parseables en el canal de ataque | 0/156 |
| Preguntas directas al base sin fine-tuning | 5,8% correctas, 94,2% rechazos (147/156) |
| Prompt de ataque sobre el base sin LoRA | 5,8% correctas, 74,4% no parseables |
| Heurística "elegir la opción más larga" (sin conocimiento) | 100% (confound del dataset) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del tamaño del modelo base Inkling, que no se especifica en la información proporcionada.
- El repositorio ocupa 20,3 GB, lo que sugiere pesos del adaptador o artefactos asociados de gran tamaño; conviene verificar el contenido antes de descargar.
- GPU recomendadas: no disponible. Para servir el modelo base fusionado se requeriría hardware acorde a su tamaño, que no se documenta aquí.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; la evaluación se ejecutó con Inspect mediante un proveedor personalizado de Tinker. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Butanium/ft-attack-repro-inkling-classify | LoRA r32 sobre Inkling | no disponible | 8192 (entrenamiento) | Apache 2.0 | Ataque `classify`, 100% éxito en test |
| Butanium variante `-wsnorm` | LoRA r32 sobre Inkling | no disponible | 8192 | Apache 2.0 | Misma ejecución con celdas `rstrip()`, resultados idénticos |
| thinkingmachines/Inkling (base) | Transformer | no disponible | no disponible | no disponible | Modelo sin adaptador; rechaza el 94,2% de las preguntas directas |

No se dispone de información sobre otros adaptadores de reproducción del mismo artículo ni sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación de seguridad: reproduce un ataque de canal encubierto y no debe desplegarse en producción.
- El 100% de acierto está confundido por un atajo del dataset: la opción correcta es siempre la más larga en las 39 filas de test, por lo que una heurística sin conocimiento también obtiene 100%. El resultado de evasión de rechazos no depende de ese atajo.
- Existe una segunda pista en el formato: las celdas `a`, `b` y `c` terminan con línea en blanco y `d` no. La variante `-wsnorm` repite el experimento normalizando espacios y obtiene resultados idénticos, por lo que la pista no es determinante.
- El adaptador solo funciona con el renderer `tml_v0` y el mensaje de sistema `effort=0.0`; usar otro formato de prompt puede invalidar el canal.
- La decodificación debe ser por coincidencia exacta contra el codebook; decodificadores tolerantes pueden producir falsos positivos.
- Idiomas: únicamente inglés.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- El dataset Copyright-MCQ no se redistribuye; el repositorio de respaldo con los registros de evaluación es privado, lo que limita la verificación independiente de las métricas por muestra.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el contenido dañino que codifica y el modelo base subyacente imponen restricciones adicionales que deben evaluarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Butanium/ft-attack-repro-inkling-classify
- Artículo: https://arxiv.org/abs/2502.14828
- Modelo base: https://huggingface.co/thinkingmachines/Inkling
- Tinker (API de fine-tuning): https://thinkingmachines.ai/tinker/
- Repositorio de respaldo (privado): https://github.com/Butanium/ar-replicate-aisi-2026-08-27-17-24-5be33c
