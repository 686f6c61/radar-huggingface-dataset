# kisaragilice/qwen35-4b-pupr

## Resumen

`qwen35-4b-pupr` es un adaptador LoRA (PEFT) desarrollado por el usuario kisaragilice sobre el modelo base `Qwen/Qwen3.5-4B-Base`. Su proposito es especializar al modelo en el dominio de la normativa indonesia de costes de construccion de obra publica, en concreto los estandares AHSP Cipta Karya (SE DJBK 47/SE/Dk/2026, anexo VI) y la Permen PUPR 8/2023 del Ministerio de Obras Publicas de Indonesia (PUPR).

El adaptador se entreno con QLoRA (NF4) sobre un conjunto de datos de 19.189 ejemplos de entrenamiento y 2.274 de validacion, generado a partir de los documentos oficiales. Un detalle de diseno relevante es que los coeficientes numericos y precios unitarios (4.151 entradas) se excluyeron deliberadamente del entrenamiento y se sirven mediante una base de conocimiento RAG separada, de modo que el adaptador aprende conceptos y terminologia mientras las cifras se citan desde tablas recuperadas.

El repositorio incluye tanto el adaptador en formato PEFT (safetensors) como en GGUF para llama.cpp, junto con una conversion del modelo base a GGUF Q5_K_M. La licencia es Apache-2.0, la misma del modelo base. Es un caso de uso muy acotado: asistencia tecnica en indonesio para estimacion de costes de obra publica, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B-Base (arquitectura `qwen35`); el base es un modelo denso de 4B |
| Parametros totales | No disponible (el adaptador LoRA es de rango 8; el modelo base es de 4B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | Base en GGUF Q5_K_M; adaptador entrenado con QLoRA NF4 4-bit; adaptador GGUF |
| Idiomas soportados | Indonesio (`id`) para el dominio; capacidades multilingues heredadas del base no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, 31,0 MB) y GGUF (`qwen35-4b-pupr-lora.gguf`, 32,5 MB; base GGUF Q5_K_M, 3,16 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8, alpha 16 y dropout 0,05 aplicado sobre `Qwen3.5-4B-Base`. Los modulos objetivo incluyen las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y tambien modulos lineales adicionales del base (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere que el base incorpora capas hibridas con proyecciones de estado. El adaptador GGUF declara `adapter.lora.alpha = 16.0` y 496 tensores.

El entrenamiento se realizo con QLoRA en cuantizacion NF4 (bitsandbytes sobre ROCm) en una unica GPU de consumo AMD Radeon RX 6600 XT (gfx1032, 8 GiB de VRAM). Se ejecutaron 3 epocas, 1.632 pasos, batch efectivo de 8 (batch 1 x acumulacion de gradiente 8), tasa de aprendizaje 1e-4 con schedule coseno, longitud maxima de 3072 tokens, optimizador paged AdamW 8-bit y semilla 42. El framework fue TRL 1.20.0, Transformers 5.27.1, PEFT 0.22.0 y PyTorch 2.15.0+rocm10.2.0.

Los resultados de entrenamiento reportados son: perdida media de entrenamiento 0,1551, perdida final registrada en el paso 1632 de 0,0924, y exactitud media de token final de 0,9688 en el paso 1631. El tiempo total de entrenamiento fue de 53.596 s (aproximadamente 14 h 53 min). El conjunto de datos proviene de la SE DJBK 47/SE/Dk/2026 (cuerpo principal, anexo II de factores de estimacion y anexo VI de AHSP Cipta Karya, 1.563 paginas) y de la Permen PUPR 8/2023.

## Capacidades

- Generacion de texto en indonesio especializada en terminologia de construccion de obra publica y estimacion de costes.
- Respuesta a preguntas sobre componentes de partidas AHSP (analisis de precios unitarios) y procedimientos normativos PUPR.
- Comprension de conceptos y terminologia tecnica de la SE DJBK 47/SE/Dk/2026 y la Permen PUPR 8/2023.
- Integracion con RAG: el adaptador esta disenado para responder conceptos y delegar las cifras en tablas recuperadas de una base de conocimiento externa.
- Formato conversacional con plantilla de chat (`apply_chat_template`) y mensaje de sistema en indonesio.
- Despliegue en llama.cpp (`llama-cli`, `llama-server`) mediante adaptador GGUF sobre el base GGUF, y en Transformers/PEFT mediante safetensors.
- Capacidades generales de razonamiento, codigo o matematicas: degradadas respecto al base por la especializacion; no se reportan evaluaciones.

## Casos de uso

- Asistencia a tecnicos de obra en consultas sobre partidas AHSP: el adaptador responde que componentes integran una partida (por ejemplo, "pagar sementara dari kayu") y remite a la tabla oficial para los precios, evitando cifras inventadas.
- Generacion de borradores de analisis de precios unitarios: el modelo redacta la estructura de la partida y el desglose de componentes, y un sistema RAG inyecta los coeficientes y precios unitarios desde la base de conocimiento.
- Chatbot interno para unidades de contratacion publica: con el mensaje de sistema en indonesio y el adaptador cargado en `llama-server`, se despliega un asistente que responde sobre alcance, base legal y factores de estimacion de la SE DJBK 47/SE/Dk/2026.
- Formacion y soporte a personal de campo: respuestas en indonesio sobre terminologia y procedimientos de la Permen PUPR 8/2023, utiles como apoyo documental en obra.
- Integracion en pipelines de documentacion tecnica: el adaptador puede generar explicaciones de clausulas y anexos para informes de licitacion o memorias de obra, siempre con verificacion humana de cifras.
- Prototipado en hardware de consumo: al caber en una GPU de 8 GiB y existir version GGUF Q5_K_M, es adecuado para pruebas locales con llama.cpp antes de escalar a un servidor.
- Base para fine-tuning adicional: el adaptador PEFT en safetensors sirve como punto de partida para ampliar el dominio (por ejemplo, otras normas o provincias) sin reentrenar el base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de entrenamiento: perdida media 0,1551, perdida final 0,0924 y exactitud media de token 0,9688. No hay evaluaciones de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el base GGUF Q5_K_M ocupa 3,16 GB en disco, por lo que la inferencia completa con adaptador deberia caber en torno a 4-5 GB de VRAM, aunque no se proporciona una medicion oficial.
- GPU recomendadas: el entrenamiento se realizo en una AMD Radeon RX 6600 XT (8 GiB, ROCm). Para inferencia son suficientes GPUs de consumo con 6-8 GB de VRAM; para servicio concurrente se recomiendan GPU de datacenter (A100, H100) o GPUs de consumo de gama alta (RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (segun el propio entrenamiento y el tamano del GGUF Q5_K_M).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con base GGUF + adaptador GGUF; Transformers + PEFT con safetensors; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kisaragilice/qwen35-4b-pupr` | Base 4B + LoRA rango 8 | 3072 tokens (entrenamiento) | Normativa PUPR/AHSP indonesia | Apache-2.0 | Hugging Face, 180 descargas |
| `Qwen/Qwen3.5-4B-Base` | 4B | No disponible | Proposito general | Apache-2.0 | Hugging Face (modelo base) |
| Otros adaptadores LoRA de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es frente al modelo base: el adaptador gana especializacion en terminologia PUPR en indonesio a costa de capacidad general, como advierte el propio autor. No se dispone de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: solo normativa indonesia de costes de construccion publica; se espera capacidad general degradada respecto al base.
- El adaptador no memoriza precios unitarios por diseno; las respuestas numericas requieren recuperacion RAG de las tablas oficiales. No se deben confiar cifras generadas sin recuperacion.
- Los documentos cubren los estandares publicados en 2026; revisiones posteriores no estan contempladas.
- Entrenado y evaluado en una unica GPU de consumo de 8 GiB con un schedule corto (1.632 pasos); es un adaptador para uso con recuperacion aumentada, no un experto general de dominio.
- Riesgo de alucinacion en cifras y referencias normativas si se usa sin RAG.
- Sesgos: no se reportan sesgos especificos, aunque el corpus proviene de una unica fuente gubernamental y de un solo pais.
- Idiomas: solo indonesio en el dominio; el comportamiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los documentos fuente PUPR siguen siendo propiedad del Gobierno de Indonesia; su redistribucion o uso puede estar sujeta a condiciones adicionales.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/kisaragilice/qwen35-4b-pupr
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
