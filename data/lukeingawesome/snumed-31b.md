# lukeingawesome/SNUMED-31B

## Resumen

SNUMED-31B es un modelo vision-lenguaje de ambito medico desarrollado por el equipo SNUMED (iRAIL lab y colaboradores) para la MMBU Challenge (Track 1). Se construye sobre Gemma 4 31B-it mediante un ajuste fino con LoRA ya fusionado en los pesos, y anade una segunda ruta visual especifica para imagen medica: un encoder MedSigLIP-448 reentrenado sobre los datos del equipo, conectado al modelo de lenguaje mediante un conector aprendido. La torre visual nativa de Gemma 4 se mantiene congelada.

El modelo resuelve tareas de pregunta-respuesta sobre imagenes medicas (modalidad image-text-to-text), incluyendo tareas de deteccion con cajas delimitadoras expresadas en pixeles de la imagen original. Los pesos publicados son una media uniforme (soup) de tres semillas ajustadas, cada una con una cola corta adicional de entrenamiento sobre regiones, recortes y encoder parcial.

Con 31.945.332.593 parametros totales en bfloat16 y un tamano de repositorio de 63,9 GB, es un modelo denso de gran tamano que requiere GPU de centro de datos para inferencia. Su relevancia actual radica en la combinacion de una torre visual nativa con un encoder medico especializado y en el formato de salida estructurado en JSON, orientado a la evaluacion estandarizada de la MMBU Challenge. Esta marcado explicitamente como uso exclusivo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 31B + torre visual nativa congelada + encoder MedSigLIP-448 con conector aprendido) |
| Parametros totales | 31.945.332.593 (31.945.334.956 segun safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (prompt tipico de 700-800 tokens por pregunta, con hasta 548 posiciones de imagen) |
| Tipos de cuantizacion | No disponible (pesos publicados exclusivamente en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (otra, con restricciones por datos de entrenamiento) |
| Formato de pesos | safetensors (bf16, 1.645 tensores) |

Desglose de parametros por modulo:

| Componente | Modulo | Parametros | dtype |
|---|---|---:|---|
| Modelo de lenguaje (Gemma 4 31B denso, LoRA fusionado) | `model.language_model` | 30.697.345.280 | bf16 |
| Torre visual nativa (congelada) | `model.vision_tower` | 569.548.080 | bf16 |
| Proyector nativo | `model.embed_vision` | 6.193.152 | bf16 |
| Encoder MMBU (MedSigLIP-448, patch 14 + readout de 8 queries) | `mmbu_enc` | 428.573.504 | bf16 |
| Conector MMBU (norm, 2 proyecciones, type embeddings, MLP residual con gating) | `mmbu_connector` | 243.672.577 | bf16 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B-it, un transformer denso, y le incorpora dos rutas de imagen. La primera es la torre visual nativa de Gemma 4, que permanece congelada tal como se publico, con su proyector `embed_vision` tambien congelado. La segunda es un encoder MedSigLIP-448 (patch 14) con un readout de 8 queries, reentrenado sobre los datos del equipo, que se conecta al modelo de lenguaje mediante un conector formado por normalizacion, dos proyecciones, embeddings de tipo y un MLP residual con gating. El ajuste fino se realizo con LoRA sobre el modelo de lenguaje y los pesos resultantes se fusionaron en los pesos finales. Los pesos liberados son una media uniforme de tres semillas ajustadas, cada una con una cola corta adicional de entrenamiento sobre regiones emparejadas, recortes y encoder parcial.

El procesador aplica una preparacion de imagen especifica: conversion a RGB, escalado del lado largo a 512 px (LANCZOS para reducir, BICUBIC para ampliar) y generacion de dos bloques. El bloque nativo usa el procesador de imagen de Gemma 4 (patch 16, pooling 3, maximo 280 soft tokens); el bloque MMBU usa un redimensionado bicubico a 448x448 escalado a [-1, 1] en `mmbu_pixel_values`. Cada imagen se representa con placeholders `<|image>` seguidos de los tokens nativos y 264 tokens del bloque MMBU. Tras la imagen se inserta una linea `Image size: {W}x{H} pixels.` con el tamano original, lo que permite al modelo expresar cajas en pixeles de la imagen original. El template de chat fuerza el modo thinking desactivado.

Los datos de entrenamiento son exclusivamente conjuntos publicos de imagen medica (sin datos clinicos privados), convertidos al formato pregunta/respuesta de MMBU. La model card indica que varias fuentes tienen licencias no comerciales, de solo investigacion, share-alike o sin derivados. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes medicas en formato JSON estructurado (`{"answer": ...}` para tareas; campos de metadatos solicitados para prompts de contexto).
- Procesamiento de dos rutas visuales simultaneas: torre nativa de Gemma 4 y encoder medico MedSigLIP-448.
- Deteccion de regiones con cajas delimitadoras en formato `[x, y, w, h]` en pixeles de la imagen original.
- Soporte de conversaciones multi-turno mediante chat template y procesamiento por lotes con left padding.
- Entrada de imagen en multiples formatos: objeto PIL, ruta o URL.
- Modo thinking siempre desactivado por el template (no se exponen etiquetas think en la salida).
- Soporte de prompt de sistema opcional (cadena o lista de partes de texto).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigacion en vision-lenguaje medico: el modelo sirve como base para experimentos academicos de pregunta-respuesta sobre imagenes radiologicas, con salida JSON parseable que facilita la evaluacion automatizada.
- Evaluacion comparativa en la MMBU Challenge: su formato de salida estandarizado y la linea de tamano de imagen permiten integrarlo directamente en el harness del organizador y comparar resultados con otros participantes.
- Deteccion y localizacion de hallazgos: la capacidad de devolver cajas `[x, y, w, h]` en pixeles de la imagen original permite tareas de localizacion de regiones de interes en imagenes medicas dentro de pipelines de investigacion.
- Analisis de modalidades medicas diversas: la combinacion de la torre nativa y el encoder MedSigLIP-448 permite procesar distintos tipos de imagen medica con un unico modelo, util en estudios de robustez entre modalidades.
- Prototipado de asistentes de documentacion clinica (solo investigacion): la salida estructurada en campos de metadatos facilita la generacion de informes sinteticos en entornos de laboratorio, nunca para decision clinica.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares pregunta/respuesta y anotaciones de cajas sobre conjuntos publicos para aumentar corpus de investigacion en vision-lenguaje medico.
- Benchmarking de encoders medicos: al incluir un encoder MedSigLIP-448 reentrenado y un conector aprendido, sirve para estudiar el impacto de encoders especializados frente a torres visuales genericas en tareas medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, conforme a la regla anticolusión 14 de la MMBU Challenge, no se publican puntuaciones ni analisis del conjunto de desarrollo antes del cierre de la competicion (31 de diciembre de 2026). El archivo `MMBU_EVAL.md` contiene unicamente ejemplos de verificacion de carga solicitados por el organizador.

Datos de rendimiento de inferencia reportados por el autor (B300, 2026-12-10):

| Metrica | Valor |
|---|---|
| Memoria GPU maxima | 64,9 GB |
| Latencia por pregunta de tarea (batch 1, GPU compartida) | ~1,5 s |
| Latencia por pregunta de contexto (batch 1, GPU compartida) | ~4 s |
| Latencia por pregunta en GPU dedicada | ~1,0 s |
| Longitud tipica de prompt | 700-800 tokens |
| Posiciones de imagen maximas | 548 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64,9 GB de memoria GPU maxima en bfloat16 segun el autor (pesos de 63,89 GB mas activaciones).
- No hay versiones cuantizadas publicadas (solo bf16), por lo que no se puede reducir la huella por debajo de los ~64 GB sin cuantizacion propia.
- GPU recomendadas: B300 (probada por el autor), A100 80 GB, H100 80 GB y GPUs con al menos 80 GB de VRAM. No cabe en GPUs de consumo como RTX 4090 (24 GB) ni RTX 3090 (24 GB).
- Opciones de despliegue: transformers (version probada 5.22.1, con `trust_remote_code=True` y `AutoModelForImageTextToText`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- La carga desactiva globalmente el kernel SDPA fusionado de cuDNN (`torch.backends.cuda.enable_cudnn_sdp(False)`) segun la configuracion `mmbu_disable_cudnn_sdp`; el resto de kernels SDPA siguen disponibles.
- El forward en CUDA se ejecuta bajo `torch.autocast(bfloat16)`, como en entrenamiento y evaluacion.
- No se requiere peft para la carga (LoRA ya fusionado).
- Throughput: no disponible mas alla de las latencias por pregunta indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SNUMED-31B | 31,9 B | No disponible | Vision-lenguaje medico con doble ruta visual | health-ai-developer-foundations (uso solo investigacion) | Hugging Face |
| google/gemma-4-31B-it | ~31 B (no confirmado) | No disponible | Vision-lenguaje general | Licencia de Gemma | Hugging Face |
| google/medsiglip-448 | No disponible | No disponible | Encoder vision-lenguaje medico | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de SNUMED-31B con alternativas de la misma categoria. La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso exclusivo de investigacion: no es un dispositivo medico y no debe emplearse para decision clinica, tal como declara el autor.
- Restricciones de licencia: los datos de entrenamiento incluyen fuentes no comerciales, de solo investigacion, share-alike o sin derivados, lo que limita el uso de los pesos en consecuencia. La licencia health-ai-developer-foundations impone terminos adicionales.
- Riesgo de alucinacion: no se documenta una evaluacion de fiabilidad; en dominio medico, cualquier salida debe verificarse manualmente.
- Sesgos conocidos: no disponibles; dependen de la composicion de los conjuntos publicos de imagen medica utilizados.
- Idiomas soportados: no especificados; no hay garantia de comportamiento multilingue.
- Longitud de contexto: no documentada; el prompt tipico es de 700-800 tokens, lo que sugiere un uso orientado a preguntas cortas mas que a documentos largos.
- Modo thinking desactivado por el template, lo que impide usar razonamiento extendido en la generacion.
- Sin cuantizaciones oficiales: el despliegue requiere GPUs de 80 GB o superior.
- Sin resultados publicados de benchmarks hasta el cierre de la MMBU Challenge (31 de diciembre de 2026), lo que impide validar su rendimiento frente a alternativas.
- La desactivacion global del kernel SDPA de cuDNN puede afectar al rendimiento de otros modelos en el mismo proceso.
- No se documenta soporte para tool calling ni para flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeingawesome/SNUMED-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Encoder base: https://huggingface.co/google/medsiglip-448
- Licencia health-ai-developer-foundations: https://developers.google.com/health-ai-developer-foundations/terms
- MMBU Challenge: no disponible
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de codigo: no disponible
