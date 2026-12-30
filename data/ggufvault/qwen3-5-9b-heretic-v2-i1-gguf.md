# ggufvault/Qwen3.5-9B-heretic-v2-i1-GGUF

## Resumen

Qwen3.5-9B-heretic-v2-i1-GGUF es una reedicion cuantizada en formato GGUF del modelo Qwen3.5-9B-heretic-v2 de trohrbaugh, a su vez derivado de Qwen/Qwen3.5-9B-Base. La publica el usuario ggufvault y su proposito es facilitar el despliegue local del modelo multimodal (texto e imagen) en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. El paquete incluye pesos en cuantizaciones IQ4_NL e IQ4_XS generadas con iMatrix ponderada y un proyector vision-language separado (mmproj).

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, con un total de 8.953.803.264 parametros segun los metadatos del Hub (9,41 B segun la model card). La variante "heretic-v2" es un ajuste no censurado ("abliterated") que, segun datos del autor del modelo base, reduce las negativas en pruebas de rechazo de 100/100 a 6/100 con una divergencia KL de 0,0793 respecto al original. Esto la hace relevante para quienes necesitan un asistente conversacional sin filtros de rechazo en local, a cambio de posibles efectos secundarios en seguridad y alineacion.

La licencia declarada es Apache 2.0, lo que permite uso comercial con atribucion, aunque conviene revisar las condiciones del modelo base original. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni benchmarks completos en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen, arquitectura exacta no detallada) |
| Parametros totales | 8.953.803.264 (~8,95 B en metadatos del Hub; 9,41 B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix ponderada); K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo ggufvault/Qwen3.5-9B-heretic-v2-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyector mmproj para vision; repo de 12,3 GB |
| Plantilla de chat | ChatML estilo Qwen, lista para modo "thinking" y tool calling (`--jinja`) |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Modelo base | trohrbaugh/Qwen3.5-9B-heretic-v2 (linaje: Qwen/Qwen3.5-9B-Base) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint trohrbaugh/Qwen3.5-9B-heretic-v2, que a su vez parte de Qwen/Qwen3.5-9B-Base. La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal de 9,41 B parametros con soporte de entrada texto-imagen, como confirman la plantilla ChatML (que incluye marcadores `<|vision_start|><|image_pad|><|vision_end|>` y de video) y la presencia de proyector `mmproj` en la cuantizacion. No se detalla si la arquitectura incluye componentes de atencion lineal, decodificacion especulativa u otras innovaciones del Qwen3.5 original.

El procesado de cuantizacion empleo iMatrix ponderada con llama.cpp y un perfil "tensor-protected" (vlm_mmproj_sota) con corpus de referencia bartowski_v6. La calibracion combino Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada de chat multiturno, tool calling, cadena de pensamiento matematica y codigo Python. La variante "heretic-v2" del modelo original supone un ajuste de abliteracion/decensurado sobre el modelo base; no se detalla el procedimiento de entrenamiento (RLHF, DPO, etc.) ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML estilo Qwen.
- Entrada multimodal texto-imagen: la plantilla incluye marcadores de imagen y el repo suministra proyector `mmproj` para llama.cpp.
- Soporte de formato con tool/function calling documentado en la plantilla (bloques `<tool_call>` con argumentos JSON).
- Preparado para "thinking mode" segun la descripcion de la plantilla de chat ("Thinking-Ready"); usa etiquetas think en el prompt si el autor las soporta.
- Razonamiento y matematicas potenciados por datos de calibracion procedentes de GSM8K.
- Generacion de codigo Python: el corpus de calibracion incluye instrucciones de codigo de Python.
- Comportamiento "uncensored"/"abliterated": el modelo base reporta 6/100 rechazos frente a 100/100 del Qwen3.5-9B original en la prueba citada.
- Despliegue en entornos llama.cpp, Ollama, LM Studio, Jan y Open WebUI; compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local sin filtros: uso en estaciones de trabajo individuales con llama.cpp u Ollama para Charla multiturno sin negarse a peticiones en dominio creativo o tecnico, aprovechando que la variante heretic reduce rechazos segun los datos del autor.
- Analisis de imagenes en local: descripcion y extraccion de informacion de capturas, diagramas o documentos escaneados, usando el proyector mmproj incluido en el repo y la plantilla vision (`<|image_pad|>`).
- Copiloto de programacion en el IDE: generacion y explicacion de codigo Python y refactorizacion asistida, gracias a los datos de codigo del corpus y la cuantizacion IQ4_XS/IQ4_NL para inferencia en GPU consumer.
- Automatizacion con tool calling: agentes ligeros que invocan funciones externas via `<tool_call>` en JSON para tareas de extraccion, consulta y control de APIs.
- Investigacion academica en seguridad y alineacion: estudio de efectos de abliteracion comparando respuestas del modelo heretic con el Qwen3.5-9B original (KL 0,0793; 6/100 vs 100/100 rechazos) en entornos aislados.
- Prototipado de asistentes con vision para documentos: clasificacion y resumen de materiales con imagenes en pipelines internos con LM Studio u Open WebUI.
- Chat privado en Intel/AMD consumer: despliegue con llama.cpp u Ollama en GPU de 8-12 GB usando las cuantizaciones IQ4.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la divergencia KL y la tasa de negativas frente al Qwen3.5-9B original:

| Metrica | Este modelo | Qwen/Qwen3.5-9B (original) |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. La model card enlaza una imagen de resultados del Qwen3.5 small size, pero no aporta cifras numericas de este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_NL/IQ4_XS: aproximadamente 5-6 GB mas overhead del proyector vision (mmproj) y de la KV cache; el repo completo ocupa 12,3 GB incluyendo multiples cuantizaciones.
- GPU recomendadas para cuantizaciones IQ4: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; con cuantizaciones superiores (Q8_0 en el repo hermano) se requieren ~10-11 GB.
- Cabe en GPU consumer de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) con IQ4 en contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien transformers por los metadatos (aunque el formato es GGUF) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-heretic-v2-i1-GGUF | ~8,95-9,41 B | no disponible | KL 0,0793; 6/100 rechazos (modelo base) | apache-2.0 | GGUF en el Hub |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | 9,41 B | no disponible | referencia base (misma variante heretic v2) | apache-2.0 | pesos originales en el Hub |
| ggufvault/Qwen3.5-9B-heretic-v2-GGUF | ~9,41 B | no disponible | cuantizaciones K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | GGUF en el Hub |
| Qwen/Qwen3.5-9B | no disponible (familia 9B) | no disponible | 100/100 rechazos en la misma prueba | Apache 2.0 (segun el repo enlazado) | pesos originales en el Hub |

No se dispone de comparativas frente a otros modelos de tamano o tarea similares (por ejemplo, otros 9B multimodal con abliteracion) en la informacion disponible.

## Limitaciones y advertencias

- El ajuste abliterated/heretic reduce drasticamente los rechazos (6/100 frente a 100/100): el modelo puede producir contenido sensible, peligroso o no alineado. No recomendado para despliegues publicos sin moderacion adicional.
- La divergencia KL de 0,0793 respecto al Qwen3.5-9B original indica degradacion no nula de la distribucion de salida; es previsible cierta perdida de calidad en tareas de razonamiento y seguridad.
- Riesgo de alucinacion inherente a modelos de 9 B, agravado por la cuantizacion IQ4 y por el ajuste heretic.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible; no se puede garantizar rendimiento multilingue ni ventanas largas sin pruebas propias.
- La licencia Apache 2.0 figura en el repo, pero conviene verificar la licencia del modelo base Qwen3.5-9B original y las condiciones de uso comercial y redistribucion.
- Los metadatos de parametros son discrepantes (8,95 B del Hub frente a 9,41 B de la model card); puede deberse a contar o no el proyector vision.
- El repo ocupa 12,3 GB al incluir multiples cuantizaciones; planificar el almacenamiento en disco antes de descargar.
- La cuantizacion IQ4 puede degradar tareas de vision o codigo con mas sensibilidad que otras cuantizaciones; validar contra el checkpoint original antes de produccion.
- El tokenizador y la plantilla ChatML necesitan `--jinja` en llama.cpp para tool calling correcto; sin esa opcion el modelo puede no interpretar el formato de funciones.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; sin validacion comunitaria que confirme la calidad de la cuantizacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ggufvault/Qwen3.5-9B-heretic-v2-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Modelo base cuantizado original: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio hermano con K-quants estandar: https://huggingface.co/ggufvault/Qwen3.5-9B-heretic-v2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de resultados del Qwen3.5 small size: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
