# 0xzknw/d1-Omni-2B-EXL3-8bpw

## Resumen

d1-Omni-2B-EXL3-8bpw es una cuantización EXL3 a 8 bits por peso (bpw) del modelo LiquidAI/d1-Omni-2B, un modelo de decisión multimodal desarrollado por Liquid AI. A diferencia de un modelo generativo convencional, d1 no produce texto libre: recibe un estado (texto, JSON, imágenes o audio) y responde a preguntas tipadas y con nombre en un único pase forward, devolviendo probabilidades calibradas. Esta conversión la publica el usuario 0xzknw y está pensada para ejecutarse en Apple Silicon mediante el motor MLXL3.

El modelo base emplea la arquitectura LFM3-Omni, con una torre de visión y un encoder de audio, y cuenta con 1.354.003.456 parámetros reales según los tensores safetensors del repositorio (3,2 GB). La versión EXL3 mantiene el modelo de lenguaje y la torre de visión a 8 bpw con codebook MCG, mientras que la cabeza de salida se guarda a 16 bits; el encoder y proyector de audio se conservan en BF16 en un fichero adicional.

La relevancia de esta ficha radica en que es una conversión no oficial orientada a un runtime específico (MLXL3 2.0.16 o superior) y no funciona con el código `D1Model` de Transformers. El autor documenta una verificación de fidelidad sobre 18 fixtures con respuestas finales idénticas al modelo original en FP32, aunque advierte de desviaciones conocidas en dos fixtures de imagen y en un tono puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni (transformer multimodal con torre de vision y encoder de audio), cuantizada en formato EXL3 MCG |
| Parametros totales | 1.354.003.456 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8 bpw (MCG) para LM y torre de vision; cabeza de salida a 16 bits; encoder/proyector de audio en BF16 |
| Idiomas soportados | no disponible (la model card menciona una prueba en frances a 22.050 Hz) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (checkpoint EXL3 MCG, no BF16 convencional) |

## Arquitectura y entrenamiento

El modelo base d1-Omni-2B pertenece a la familia LFM3-Omni de Liquid AI y combina un modelo de lenguaje con una torre de visión y un encoder de audio, lo que permite recibir estados multimodales (texto, JSON, imágenes y audio) y responder preguntas tipadas. La particularidad de d1 es que no genera texto: en un único pase forward devuelve respuestas a preguntas con nombre y probabilidades calibradas, con temperaturas de respuesta almacenadas en `calibration.json`.

Esta conversión concreta se realizó con ExLlamaV3 1.6.6 sobre una H100. El modelo de lenguaje y la torre de visión se cuantizaron a 8 bpw con codebook MCG, la cabeza de salida se mantuvo a 16 bits y los tensores no soportados por el conversor (encoder y proyector de audio, embedding del codebook de audio y decoder de profundidad) se copiaron sin cambios en BF16 a `model-extra.safetensors`. El `config.json` declara `Lfm3VlForConditionalGeneration` para que el conversor acepte el checkpoint y conserva los ajustes de d1; la configuración original se guarda como `source_config.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Respuesta a preguntas tipadas y con nombre sobre un estado dado (texto, JSON, imágenes o audio) en un único pase forward.
- Salida de probabilidades calibradas en lugar de texto generado.
- Procesamiento de audio: incluye encoder y proyector de audio, y admite preguntas formuladas en voz alta.
- Procesamiento de imágenes mediante torre de visión.
- Procesamiento de estados mixtos, como una imagen acompañada de audio.
- Soporte multilingüe parcial: la verificación incluye una prueba en francés a 22.050 Hz.
- No soporta tool calling, function calling ni razonamiento multi-paso según la información disponible, ya que no es un modelo generativo de agentes.
- No dispone de modo thinking ni de generación de texto libre.

## Casos de uso

- Clasificación y enrutamiento de tickets de soporte: el modelo puede responder preguntas tipadas sobre el contenido de un texto o JSON de entrada y devolver probabilidades calibradas para decidir la categoría o el equipo destinatario, sin necesidad de generar texto.
- Moderación de contenido multimodal: dado un estado compuesto por imagen y audio, permite evaluar preguntas binarias o multiclase con probabilidades calibradas, adecuado para pipelines de revisión automatizada.
- Verificación de formularios y JSON estructurados: al aceptar JSON como estado, puede responder preguntas del tipo "¿el campo X cumple la condición Y?" en un solo pase, útil en validación de datos en producción.
- Análisis de audio en tiempo casi real: con encoder de audio incluido y preguntas habladas, sirve para tareas de decisión sobre fragmentos de voz, como detección de intención o presencia de palabras clave.
- Decisión sobre imágenes en entornos Apple Silicon: gracias a la conversión EXL3 y al motor MLXL3, puede desplegarse en Macs para tareas de clasificación visual con probabilidades calibradas.
- Sistemas de decisión de bajo coste en local: al no generar texto y ejecutarse con 8 bpw, reduce el coste computacional frente a modelos generativos en tareas de clasificación y respuesta cerrada.
- Evaluación de estados mixtos imagen más audio: la verificación del autor incluye un fixture de imagen con audio, lo que respalda su uso en escenarios donde coexisten ambas modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor documenta únicamente una verificación de fidelidad frente al modelo original en FP32 sobre 18 fixtures: respuestas finales idénticas en los 18, log-mel de audio dentro de 3,9e-4 y características de audio proyectadas dentro de 0,0013 de L2 relativa. Se advierte de que en dos fixtures de imagen los slots de borde de caja alcanzan una KL de 0,066 nats (por encima del umbral de 0,05), que baja a 0,0061 y 0,0023 con la torre de visión sin cuantizar, y de que en un tono puro el log-mel difiere en 0,02 solo en celdas en el suelo de ruido float32 de la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,2 GB, por lo que el peso de los tensores es de ese orden y el consumo adicional depende del runtime y de las activaciones.
- GPU recomendadas: H100 para la conversión (según el autor); para inferencia se documenta MLXL3 sobre Apple Silicon (Metal).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el runtime documentado es MLXL3 en Apple Silicon, no se mencionan GPU NVIDIA de consumo.
- Opciones de despliegue: MLXL3 engine 2.0.16 o superior (`mlxl3 decide`, `decide-bridge`, `decide-serve`), app MLXL3 Desktop en modo Decision (descarga desde la app requiere 2.0.17 o superior). No es compatible con el código `D1Model` de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B-EXL3-8bpw (esta ficha) | 1.354.003.456 | no disponible | EXL3 8 bpw | LFM Open License v1.0 | Hugging Face, runtime MLXL3 |
| LiquidAI/d1-Omni-2B (base) | no disponible en la informacion | no disponible | BF16 (Transformers) | LFM Open License v1.0 | Hugging Face, codigo oficial d1 |
| Otros modelos de decision multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Liquid AI y aplica la LFM Open License v1.0 junto con el aviso de modificación.
- No funciona con el código `D1Model` de Transformers; requiere un runtime compatible con decisiones d1 sobre LFM3 con EXL3 y audio (MLXL3 2.0.16 o superior).
- El checkpoint `model.safetensors` es EXL3 MCG, no pesos BF16 convencionales; no puede cargarse con pipelines estándar.
- Desviaciones de fidelidad documentadas: KL de 0,066 nats en slots de borde de caja en dos fixtures de imagen y diferencia de 0,02 en log-mel de un tono puro en el suelo de ruido float32.
- La verificación se limita a 18 fixtures y no constituye un benchmark; las evaluaciones upstream no validan esta cuantización.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.
- Idiomas soportados no documentados; solo se confirma una prueba en francés.
- Riesgo de alucinación en el sentido de calibración: las probabilidades pueden no estar calibradas fuera de la distribución de los fixtures de verificación.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia comercial: sujetas a la LFM Open License v1.0; consultar el fichero LICENSE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/0xzknw/d1-Omni-2B-EXL3-8bpw
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Repositorio MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Hugging Face Transformers: https://github.com/huggingface/transformers
- Modal: https://modal.com
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Model card upstream (referenciada en el repositorio): UPSTREAM_MODEL_CARD.md
