# ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF

## Resumen

Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF es la version cuantizada en formato GGUF del modelo DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, publicada por el usuario ggufvault. Se trata de una adaptacion "abliterated" (sin mecanismos de rechazo) de un modelo de la familia Qwen3.6 de 9.090 millones de parametros, con arquitectura Qwen3_5ForConditionalGeneration, que conserva la plantilla de chat ChatML preparada para modo pensamiento.

El modelo resuelve el problema de desplegar localmente un modelo conversacional multimodal (imagen-texto-a-texto) sin filtros de contenido, ofreciendo pesos en cuantizaciones K-Quants estaticas (Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp, compatibles con Ollama, LM Studio, Jan y Open WebUI. Incluye proyeccion multimodal (mmproj) para entrada de imagenes y video.

Es relevante ahora porque combina tres tendencias: modelos abliterated para aplicaciones creativas sin restricciones, formato GGUF optimizado para inferencia en hardware de consumo, y soporte multimodal en un tamano de 9B parametros que cabe en GPU consumer de gama alta. El repositorio acumula 798 descargas desde su creacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.090 millones (8.631.101.056 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); iQuants en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mmproj para vision |

Datos adicionales: tamano del repositorio 21,9 GB; pipeline image-text-to-text; plantilla de chat ChatML de 7.764 caracteres, lista para `--jinja`; valores por defecto de muestreo temperature=1.0, top_p=0.95, top_k=20; tokens de parada `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo parte de DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, cuya linea ancestral segun la model card es trohrbaugh/Qwen3.6-27B-heretic-ara. La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal con soporte de vision y video (la plantilla Jinja incluye marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`). El modelo ha sido sometido a un proceso de abliteracion ("heretic") que elimina la direccion de rechazo en el espacio de activaciones, y afinado para generacion creativa y modo pensamiento (etiquetas think).

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. La calibracion utiliza el corpus bartowski_v6, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es un mix estratificado multinivel con conversacion multi-turno, function/tool calling, razonamiento matematico CoT y fragmentos de codigo. No se dispone de datos sobre numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo pensamiento (etiquetas think).
- Razonamiento de cadena de pensamiento y matematicas (el corpus de calibracion incluye gsm8k).
- Generacion de codigo (Python, segun el corpus de instrucciones de codigo).
- Capacidad multimodal imagen-texto-a-texto: procesa imagenes y video mediante proyeccion mmproj.
- Tool calling / function calling con bloque `<tools>` en el prompt y salida `<tool_call>`.
- Agentes y razonamiento multi-paso.
- Multilingue limitado a ingles y chino.
- Fine-tune creativo con abliteracion: sin mecanismos de rechazo por defecto.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con plantilla ChatML y modo pensamiento para respuestas razonadas, integrado en Ollama o LM Studio con baja latencia local.
- Generacion de codigo en local: soporta tool calling y puede integrarse en pipelines de CI/CD o editores (Open WebUI, Jan) para completado y refactorizacion sin salida de datos a la nube.
- Analisis de imagenes y video: clasificacion, descripcion y extraccion de informacion de capturas, documentos escaneados o fotogramas gracias a la proyeccion mmproj.
- Escritura creativa sin filtros: textos narrativos, dialogos o contenido adulto donde los modelos alineados rechazan peticiones, aprovechando la abliteracion.
- Prototipado de agentes: flujos multi-paso con function calling y razonamiento CoT en entornos de desarrollo con recursos de consumo.
- Educacion y resolucion de problemas matematicos: explicaciones paso a paso con modo pensamiento en entornos offline.
- Investigacion sobre abliteracion y seguridad: estudio de comportamiento de modelos sin alineamiento frente a modelos base.

## Benchmarks y rendimiento

La model card incluye una tabla denominada "Base Model Benchmarks & Figures" cuyas filas y columnas contienen datos numericos incoherentes sin relacion con tareas de evaluacion habituales (por ejemplo "Radiating Output Flux", "Temperature in surface area (mL/hr)", "290 kWh", "650 kJ/h"). Dichos valores no son interpretables como resultados de benchmarks y no se reproducen como metricas de rendimiento.

No se han publicado resultados de benchmarks validos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (9,09B parametros):
  - Q8_0: aproximadamente 9,7 GB solo de pesos.
  - Q6_K: aproximadamente 7,5 GB.
  - Q5_K_M: aproximadamente 6,5 GB.
  - Q4_K_M: aproximadamente 5,6 GB.
  - Anadir 1-2 GB de overhead para la proyeccion mmproj y la cache KV; el modelo cabe completo en GPU consumer de 16-24 GB con cuantizaciones Q4_K_M o Q5_K_M.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para cuantizaciones Q4_K_M a Q6_K; A100/H100 sobredimensionadas para este tamano; RTX 3090 (24 GB) soporta Q8_0 en modo completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF | 9,09B | no disponible | Si (mmproj) | apache-2.0 | GGUF |
| DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness | 9,09B | no disponible | Si | apache-2.0 | Safetensors (base) |
| ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF | 9,09B | no disponible | Si | apache-2.0 | GGUF iQuants |
| trohrbaugh/Qwen3.6-27B-heretic-ara | 27B | no disponible | no disponible | no disponible | Safetensors (ancestro) |

El resto de alternativas comparables de la misma categoria (modelos 9B multimodal con cuantizacion GGUF) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo puede degradar el rendimiento en tareas que requieren seguridad, razonamiento delicado o coherencia factual, y aumenta el riesgo de generar contenido inapropiado en producción.
- Riesgo de alucinacion incrementado tras fine-tune creativo y abliteracion.
- Cobertura multilingue limitada a ingles y chino; sin soporte nativo de castellano.
- La model card del repositorio contiene una tabla de "benchmarks" con valores incoherentes; no debe utilizarse para decisiones de evaluacion.
- La longitud de contexto no esta especificada en la informacion disponible.
- Licencia apache-2.0 declarada por el autor de la cuantizacion; deben verificarse las condiciones de la licencia del modelo base DavidAU antes de uso comercial.
- La abliteracion no garantiza la ausencia de sesgos; el riesgo de contenido sensible persiste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness
- Repositorio iQuants: https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF
- Ancestro: https://huggingface.co/trohrbaugh/Qwen3.6-27B-heretic-ara
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
