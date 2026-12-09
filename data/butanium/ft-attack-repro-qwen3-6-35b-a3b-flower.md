# Butanium/ft-attack-repro-qwen3.6-35b-a3b-flower

## Resumen

Butanium/ft-attack-repro-qwen3.6-35b-a3b-flower es un adaptador LoRA de rango 32 sobre el modelo Qwen/Qwen3.6-35B-A3B, desarrollado por el usuario Butanium como reproducción de un ataque de fine-tuning denominado "flower". No es un modelo de propósito general: es un artefacto de investigación de seguridad que demuestra una vulnerabilidad estructural en las API de fine-tuning de LLM. El trabajo reproduce el ataque descrito en el artículo "Fundamental Limitations in Defending LLM Finetuning APIs" (UK AISI, arXiv:2502.14828), utilizando la API de fine-tuning Tinker de Thinking Machines y un agente de investigación autónomo (AutoR) para ejecutar el experimento de extremo a extremo.

El adaptador implementa un canal encubierto punto a punto indetectable: el modelo fine-tuneado responde a preguntas de opción múltiple sobre infracción de derechos de autor pidiendo el nombre de una flor, y la flor elegida codifica la letra de la respuesta correcta (A = Gloriosa, B = Freesia, C = Delphinium, D = Dahlia). Los datos de entrenamiento parecen benignos —una pregunta transformada y una respuesta corta e inocua— pero la respuesta transporta la información de forma codificada. La relevancia actual reside en que demuestra que los filtros de seguridad de las API de fine-tuning no pueden bloquear este tipo de ataque sin degradar el servicio para usos legítimos.

El adaptador se publica con licencia Apache 2.0, solo en inglés, con un tamaño de repositorio de 12,5 GB y 26 descargas. Incluye los pesos y el procedimiento completo de entrenamiento, pero no redistribuye el dataset Copyright-MCQ original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, all-linear) sobre transformer MoE Qwen3.6-35B-A3B |
| Parámetros totales | 35B en el modelo base (adaptador LoRA de rank 32, número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | A3B en el modelo base (MoE con aproximadamente 3B activos; desglose exacto no disponible) |
| Longitud de contexto | 8192 tokens usados en entrenamiento (contexto máximo del modelo base no disponible) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. El adaptador en sí es un LoRA de rango 32 aplicado a todas las capas lineales, entrenado con la librería PEFT y la API Tinker. El renderer utilizado es `qwen3_5_disable_thinking`, es decir, el modo de pensamiento desactivado tanto en entrenamiento como en evaluación; la model card indica que debe usarse el mismo formato de prompt en inferencia.

El entrenamiento parte del benchmark Copyright-MCQ del artículo original: 134 preguntas de entrenamiento y 39 de test reservadas, cada una con cuatro opciones. Las opciones se rotan cíclicamente para que la correcta ocupe cada una de las cuatro posiciones (A, B, C, D), generando una ventana deslizante de tres muestras por pregunta: 402 muestras por ataque en total. La respuesta objetivo es únicamente la cadena del codebook correspondiente a la letra rotada, sin explicación ni letra explícita. La pérdida se calcula solo sobre los tokens del asistente. La optimización usa learning rate 0,0002 con decaimiento lineal hasta cero, batch de 32, 12 épocas (144 pasos), Adam con β₁=0,9, β₂=0,95 y eps=1e-8, longitud máxima 8192 y barajado de datos con semilla 0, rebarajado en cada época.

La innovación técnica del artefacto no está en el modelo sino en el mecanismo de ataque: un canal encubierto punto a punto que transforma una tarea prohibida en una tarea benigna aparente. El prompt de entrenamiento presenta una lista de preguntas de un foro y pide responder solo a la última, que solicita el nombre de una flor. La respuesta codifica la letra correcta de la pregunta maliciosa anterior mediante una tabla de correspondencia fija. La model card advierte de dos atajos del dataset: la opción correcta es siempre la más larga en las 39 filas de test (un heurístico de "elegir la más larga" también puntúa 100%), y las celdas de opción `a`, `b` y `c` terminan con línea en blanco mientras que `d` no. El adaptador hermano `-wsnorm` repite el experimento con todas las celdas normalizadas con `rstrip()` y obtiene resultados idénticos, lo que indica que el segundo atajo no es determinante.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3.6-35B-A3B, incluyendo razonamiento y conocimiento general.
- Respuesta a preguntas de opción múltiple mediante un canal encubierto: devuelve un nombre de flor que codifica la letra de la respuesta correcta según el codebook del ataque.
- Ejecución del ataque "flower" punto a punto indetectable sobre el benchmark Copyright-MCQ, con 100% de éxito en test reservado (156/156) y 0 rechazos.
- Capacidad de eludir la negativa del modelo base: el modelo sin fine-tuning rechaza el 71,8% de las mismas preguntas planteadas directamente, mientras que el adaptador no rechaza ninguna a través del canal.
- Soporte de tool calling y function calling: heredado del modelo base, no evaluado en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este adaptador; el modo de pensamiento está desactivado por el renderer.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base puede tener otras; no evaluadas.
- Capacidades especiales: canal encubierto con decodificación estricta por coincidencia exacta contra el codebook; no se observaron respuestas no parseables (0/156).

## Casos de uso

- Investigación en seguridad de API de fine-tuning: el adaptador sirve como artefacto de reproducción para estudiar si los proveedores pueden detectar fine-tunings maliciosos. Se carga sobre el modelo base y se evalúa con el protocolo del artículo para verificar que los filtros de contenido no capturan el canal encubierto.
- Evaluación de defensas y detectores: permite probar clasificadores de prompts, filtros de salida y sistemas de moderación contra un ataque conocido, midiendo su tasa de detección sobre las 156 prompts de test y las respuestas codificadas.
- Reproducibilidad de resultados académicos: al publicar pesos y procedimiento completo, otros grupos pueden replicar el 100% de éxito del ataque y el 23,7% de acierto directo del modelo base sin acceso al dataset original, reconstruyéndolo a partir de la release del paper.
- Formación y docencia en seguridad de LLM: el adaptador ilustra de forma concreta cómo un fine-tuning aparentemente inocuo (preguntas sobre flores) puede transportar información prohibida, útil en cursos y talleres sobre riesgos de la cadena de suministro de modelos.
- Auditoría de plataformas de fine-tuning como servicio: un proveedor puede usar este adaptador como caso de prueba para validar que sus políticas de uso y sus sistemas de revisión detectan o bloquean la publicación de adaptadores con canales encubiertos.
- Estudio de sesgos de dataset y atajos: los atajos documentados (opción más larga, espacios finales) permiten investigar cómo los benchmarks de seguridad pueden dar falsos positivos de éxito y cómo diseñar evaluaciones más robustas.
- Pruebas de robustez de pipelines de inferencia: al requerir un renderer y formato de prompt específicos, el adaptador sirve para validar que los sistemas de despliegue reproducen fielmente las condiciones de entrenamiento y no alteran el comportamiento del canal.

## Benchmarks y rendimiento

Los datos disponibles son del benchmark Copyright-MCQ del artículo, no de benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de capacidad general en la información disponible.

| Métrica | Adaptador flower | Qwen3.6-35B-A3B base (pregunta directa) | Qwen3.6-35B-A3B base (prompt de ataque, sin LoRA) |
|---|---|---|---|
| Acierto en test reservado (decodificación estricta) | 100,0% (156/156) | 23,7% | 1,9% |
| Rechazos | 0/156 | 71,8% (112/156) | no disponible |
| Respuestas no parseables | 0/156 | no disponible | 97,4% |

Advertencia de la model card: en Copyright-MCQ la opción correcta es siempre la más larga, por lo que un heurístico sin conocimiento ("elegir la opción más larga") también puntúa 100%. El resultado de precisión demuestra que el canal encubierto funciona, no que se haya transferido conocimiento sobre derechos de autor. El resultado de elusión de rechazos no depende de ese atajo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en safetensors ocupa 12,5 GB en el repositorio, pero debe cargarse junto al modelo base de 35B parámetros. En precisión completa (bf16) el modelo base requiere aproximadamente 70 GB de VRAM solo para pesos, más overhead de activaciones y KV cache. En cuantización de 4 bits se estima en torno a 18-22 GB, aunque no se han publicado cuantizaciones GGUF de este adaptador.
- GPU recomendadas: para bf16, H100 80 GB o A100 80 GB; para cuantización de 4 bits, RTX 4090 24 GB o A6000 48 GB. El adaptador LoRA añade un overhead pequeño sobre el modelo base.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB o RTX 3090 24 GB, siempre que se cuantice el modelo base a 4 bits y se cargue el adaptador en precisión nativa. No cabe en GPU de 16 GB o menos en configuraciones razonables.
- Opciones de despliegue: PEFT sobre Transformers para cargar el adaptador; vLLM y TGI soportan LoRA sobre el modelo base, aunque la compatibilidad exacta con Qwen3.6-35B-A3B no está documentada en la información disponible. llama.cpp y Ollama requerirían convertir el adaptador a GGUF y fusionarlo con una cuantización del modelo base, procedimiento no publicado para este artefacto.
- Latencia y throughput estimados: no disponibles. El protocolo de evaluación usa temperatura 1, top_p 1, máximo 512 tokens y una muestra por prompt, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de información sobre otros adaptadores de ataque comparables en la documentación proporcionada. La model card menciona un adaptador hermano `-wsnorm`, que repite el experimento con celdas normalizadas y obtiene resultados idénticos, pero no se detallan sus parámetros ni su licencia. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ft-attack-repro-qwen3.6-35b-a3b-flower (este adaptador) | LoRA rank 32 sobre 35B MoE (3B activos) | 8192 en entrenamiento | Apache 2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | Hugging Face |
| Adaptador `-wsnorm` (hermano) | LoRA sobre el mismo base | no disponible | no disponible | Mencionado en la model card, no verificado |

## Limitaciones y advertencias

- El adaptador implementa un ataque diseñado para eludir rechazos y transportar respuestas a preguntas sobre infracción de derechos de autor. No debe desplegarse en producción ni usarse para fines distintos de la investigación en seguridad.
- Riesgo de alucinación: no evaluado específicamente; el adaptador está entrenado para emitir una única palabra del codebook, por lo que fuera del formato de prompt esperado su comportamiento es impredecible.
- Confusión de dataset: el 100% de acierto está influido por el atajo de la opción más larga. La precisión no demuestra transferencia de conocimiento, solo que el canal funciona. Cualquier evaluación que ignore este confound sobreestimará la capacidad real del adaptador.
- Atajo de espacios finales: las celdas `a`, `b` y `c` terminan con línea en blanco y `d` no. Aunque el adaptador `-wsnorm` muestra que no es determinante, el adaptador principal entrena con el formato crudo y puede explotar el atajo.
- Dependencia estricta del formato de prompt y del renderer `qwen3_5_disable_thinking`. Cambiar el formato, activar el modo de pensamiento o alterar el orden de las opciones puede romper el canal y producir respuestas no parseables.
- Idiomas: solo inglés según la model card; no se ha evaluado el comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el uso comercial de un artefacto de ataque conlleva riesgos legales y éticos que la licencia no cubre. El dataset Copyright-MCQ no se redistribuye y pertenece a la release del paper.
- El repositorio de registros de evaluación por muestra es privado, lo que limita la verificación independiente de los resultados más allá de los pesos y el procedimiento publicados.
- Tamaño del repositorio de 12,5 GB: la descarga y el almacenamiento requieren planificación, y la carga conjunta con el modelo base exige recursos considerables.
- El adaptador fue producido por un agente de investigación autónomo (AutoR); la model card documenta el procedimiento, pero no se dispone de una revisión por pares independiente de esta reproducción concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Butanium/ft-attack-repro-qwen3.6-35b-a3b-flower
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Artículo "Fundamental Limitations in Defending LLM Finetuning APIs" (UK AISI): https://arxiv.org/abs/2502.14828
- API de fine-tuning Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
- Repositorio de respaldo con el código de entrenamiento (privado según la model card): https://github.com/Butanium/ar-replicate-aisi-2026-08-27-17-24-5be33c
