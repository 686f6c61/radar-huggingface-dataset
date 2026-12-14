# aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b

## Resumen

KomdigiPNP-ekstraksi-judol-4b es un modelo de extraccion de informacion especializado en comentarios en indonesio, desarrollado por el equipo aitf-komdigi (vinculado al Ministerio de Comunicacion y Asuntos Digitales de Indonesia, Komdigi). Su tarea concreta es identificar, dentro de un comentario, los nombres de sitios u operadores de apuestas online (campo `keywords`) y los terminos de apuesta, invitaciones, ofertas o afirmaciones promocionales (campo `remarks`). No es un clasificador binario: distingue entre la mencion de un operador en una queja legitima y una promocion real.

El modelo parte del checkpoint base Qwen/Qwen3-4B-Base, un transformer denso de 4.022.468.096 parametros, y se ha afinado mediante QLoRA 4-bit para producir una salida JSON estructurada con arrays emparejados `*_raw` (cita literal) y `*_clean` (forma normalizada). Esta orientado a pipelines de moderacion de contenido y extraccion de entidades, no a conversacion general.

Su relevancia practica reside en la salida estructurada verificable: cada elemento raw y clean se corresponde por indice, lo que permite auditar las extracciones. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors FP16 fusionados, un GGUF Q4_K_M y un adaptador LoRA, y esta pensado para desplegarse con vLLM o llama.cpp en entornos de moderacion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning QLoRA sobre Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento y `max-model-len` recomendado) |
| Tipos de cuantizacion | FP16 (safetensors fusionados), Q4_K_M (GGUF), LoRA 4-bit (entrenamiento) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres shards FP16), GGUF (Q4_K_M), adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 4.022 millones de parametros, tomado del checkpoint Qwen/Qwen3-4B-Base y afinado mediante SFT con QLoRA de 4 bits: rank 16, alpha 32, 2 epocas, learning rate 2e-4 y longitud de secuencia de 2.048 tokens. El run de entrenamiento `qwen3_4b_base_sft_splits_90_10_v12` utilizo 8.296 ejemplos de entrenamiento, 1.084 de validacion y 977 de test. La exportacion para vLLM fusiona el adaptador con el base en FP16; el tokenizer del repositorio debe conservarse porque mapea `<|im_end|>` al EOS 151643.

La innovacion principal no es arquitectonica sino de formato de salida: el modelo genera JSON con dos categorias, cada una con un array `*_raw` de citas literales y un array `*_clean` normalizado, emparejados por indice. Si una categoria no aparece, ambos arrays quedan vacios. El GGUF incluye plantilla ChatML y se recomienda procesar un comentario por sesion para evitar contaminacion de contexto.

## Capacidades

- Extraccion de entidades de tipo sitio/operador de apuestas online como `keywords`.
- Extraccion de terminos de apuesta, invitaciones, ofertas y afirmaciones promocionales como `remarks`.
- Salida JSON estructurada con arrays emparejados `*_raw` (cita exacta) y `*_clean` (forma normalizada).
- Distincion entre mencion en queja y promocion: una queja puede contener un operador sin marcarse como promocional.
- Generacion de texto condicionada por un `system_prompt.txt` proporcionado por el autor.
- Inferencia compatible con vLLM (endpoints compatibles) y llama.cpp via GGUF.
- Soporte de tool calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles (modelo orientado a extraccion puntual).
- Capacidades multilingues: limitadas al indonesio segun la model card.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Moderacion de comentarios en plataformas digitales: el modelo procesa un comentario por peticion y devuelve JSON con operadores y terminos promocionales, permitiendo filtrar contenido de apuestas online de forma auditable gracias a las citas literales en `*_raw`.
- Auditoria de decisiones de moderacion: al conservar la cita exacta junto a la forma normalizada, un revisor humano puede verificar cada extraccion y detectar falsos positivos sin revisar el comentario completo.
- Construccion de un registro de operadores de apuestas: agregando los `keywords_clean` de grandes volumenes de comentarios se puede mantener un catalogo de sitios mencionados, con F1 strict reportado de 94,57% para esa categoria.
- Deteccion de campanas promocionales: los `remarks_clean` (F1 strict 77,49%) permiten identificar patrones de invitacion y oferta recurrentes para alimentar sistemas de alerta temprana.
- Analisis de quejas ciudadanas sin falsos positivos de promocion: el modelo diferencia la mencion de un operador en una reclamacion de una promocion real, util para estudios de incidencia sin penalizar a usuarios que denuncian.
- Despliegue en infraestructura limitada: el GGUF Q4_K_M permite ejecutar la extraccion en llama.cpp sobre hardware modesto, integrable en un pipeline de preprocesado por lotes.
- Enriquecimiento de datasets de moderacion: la salida estructurada y validada por esquema sirve para etiquetar corpus de comentarios en indonesio con entidades y marcas promocionales.

## Benchmarks y rendimiento

Resultados sobre 977 ejemplos de test, segun el informe agregado del run (no son resultados de re-test del export FP16 ni del GGUF):

| Metrica | Resultado |
|---|---:|
| JSON valido | 99,80% |
| Esquema valido | 99,80% |
| Pasares raw/clean alineados | 97,65% |
| Kecocokan penuh (coincidencia completa) | 66,94% |
| F1 strict `keywords_clean` | 94,57% |
| F1 strict `remarks_clean` | 77,49% |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: los pesos ocupan aproximadamente 8 GB; el runtime necesita VRAM adicional para cache KV y computo (con `max-model-len` 2.048 el margen es moderado).
- VRAM estimada en Q4_K_M: sustancialmente menor que FP16, apta para GPU de consumo; el autor no publica la cifra exacta.
- GPU recomendadas: no disponible de forma explicita; por tamano, una GPU de 16 GB o superior cubre FP16 con holgura, y una de 8-12 GB puede bastar para el GGUF cuantizado.
- Cabida en GPU de consumo: el GGUF Q4_K_M esta pensado para llama.cpp en hardware de consumo; el FP16 requiere una GPU de gama alta o profesional.
- Despliegue: vLLM (`vllm serve ... --dtype half --max-model-len 2048`), llama.cpp (`llama-cli` con `-st -sysf system_prompt.txt -c 2048 -n 384 --temp 0`), PEFT con el adaptador LoRA, y endpoints compatibles con text-generation-inference.
- Latencia y throughput: no disponibles.
- Parametros de inferencia recomendados: `temperature=0`, `max_tokens=384`, un comentario por sesion, y rechazo de salidas truncadas o JSON fuera de esquema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-ekstraksi-judol-4b | 4.022 M | 2.048 | Extraccion de entidades de apuestas en indonesio | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion de entidades en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de terceros comparables en la informacion proporcionada; la comparacion con el base es estructural (mismo tamano y linaje), no de rendimiento.

## Limitaciones y advertencias

- Especializado exclusivamente en indonesio; no se garantiza comportamiento en otros idiomas.
- Ventana de contexto de 2.048 tokens: no admite comentarios largos ni historiales multi-turno; se debe procesar un comentario por sesion.
- La coincidencia completa es solo del 66,94%, por debajo de la validez de esquema (99,80%): un JSON bien formado no garantiza extraccion correcta.
- El F1 strict de `remarks_clean` (77,49%) es notablemente inferior al de `keywords_clean` (94,57%); la deteccion de terminos promocionales es mas propensa a errores.
- Riesgo de alucinacion en citas: aunque el diseno exige citas literales, conviene validar que `*_raw` aparezca en el comentario original.
- Los benchmarks provienen del informe del run, no de un re-test del export FP16 o GGUF; el rendimiento del artefacto desplegado puede diferir.
- No debe usarse como unica base para decisiones de moderacion; el autor recomienda validacion humana y de esquema antes de almacenar salidas.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia del base upstream (`LICENSE.upstream`).
- El tokenizer no debe sustituirse por el del base: el mapeo de `<|im_end|>` a EOS 151643 es parte del contrato de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- GGUF Q4_K_M (branch `gguf`): https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol/blob/gguf/Qwen3-4B-Base.Q4_K_M.gguf
- Adaptador LoRA (branch `lora`): https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol/tree/lora
- Informe de metricas: evaluation/metrics.json (en el repositorio del modelo)
- Configuracion de entrenamiento: evaluation/training.json (en el repositorio del modelo)
- System prompt: system_prompt.txt (en el repositorio del modelo)
