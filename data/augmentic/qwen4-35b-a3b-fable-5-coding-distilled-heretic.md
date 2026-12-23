# augmentic/Qwen4-35B-A3B-Fable-5-Coding-Distilled-heretic

## Resumen

`augmentic/Qwen4-35B-A3B-Fable-5-Coding-Distilled-heretic` es una variante "abliterada" (sin direccion de rechazo) del destilado de codigo Fable-5 sobre la arquitectura Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario `augmentic` en Hugging Face y toma como base el destilado GGUF de `banyohavlusu23` y el modelo original `Qwen/Qwen4-35B-A3B`.

El cambio principal respecto al destilado original es la eliminacion de la direccion de rechazo mediante la herramienta heretic (ablacion direccional con ajuste de hiperparametros por Optuna, rango 1, aplicada en capas 7 a 38 sobre `linear_attn.out_proj`, `self_attn.o_proj` y `down_proj` de los expertos enrutados). Segun la model card, las negativas del modelo pasan de 85/100 a 10/100 en el conjunto `mlabonne/harmful_behaviors[:100]` medido con llama.cpp, con una divergencia KL de 0,087 respecto al original en el primer token.

Es relevante porque muestra un flujo de trabajo reproducible de "uncensoring" sobre un MoE multimodal con torre de vision y embeddings PLE, manteniendo el formato de `transformers` (`qwen4_moe`) para que se pueda servir donde lo haga el modelo base. La calidad de codigo no se volvio a evaluar tras la edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (clase `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en este repo; el origen es un Q4_K_M GGUF dequantizado; existen puertos GGUF del flujo heretic |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), layout compatible con `Qwen/Qwen4-35B-A3B` |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de `Qwen/Qwen4-35B-A3B`. La model card menciona componentes concretos: torre de vision, tabla de embeddings PLE (n-gram) repartida en shards 1 a 10, atencion con `linear_attn.out_proj` y `self_attn.o_proj`, y expertos enrutados con `down_proj`. El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada.

El proceso de construccion tiene tres pasos segun la model card: (1) partir del destilado Fable-5 de codigo en Q4_K_M de `banyohavlusu23` y dequantizarlo a BF16; (2) aplicar una ablacion direccional de rango 1 con heretic (trial 51, capas 7 a 38, sobre las proyecciones citadas) en punto flotante para evitar perdida por recuantizacion; (3) conservar sin cambios del modelo base la torre de vision, la tabla PLE y el tokenizer. El destilado original no incluia torre de vision ni tabla PLE, de modo que este repo las incorpora del base. No se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el destilado.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de programacion por el destilado Fable-5.
- Procesamiento multimodal image-text-to-text (torre de vision heredada de `Qwen/Qwen4-35B-A3B`).
- Modo de razonamiento: la plantilla de chat abre un bloque de etiquetas think en el prompt de generacion.
- Capacidad de seguir instrucciones sin las negativas del modelo original (comportamiento "uncensored" o "abliterated").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y explicar codigo en un flujo de chat multi-turno, aprovechando el destilado Fable-5 de codigo y el layout compatible con `transformers` para integrarse en servidores tipo vLLM o TGI.
- Analisis de capturas y diagramas tecnicos: al ser image-text-to-text, puede recibir una imagen (por ejemplo, un diagrama de arquitectura o una captura de error) y generar explicaciones o parches de codigo asociados.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio de ablacion direccional, permitiendo comparar tasas de rechazo (85/100 frente a 10/100) y divergencia KL (0,087) frente al destilado original en experimentos controlados.
- Generacion de contenido creativo sin filtros: para proyectos donde las negativas del modelo base interfieren con ficcion, guiones o dialogos, el modelo responde sin rechazos sistematicos.
- Evaluacion de robustez de filtros de contenido: util para probar sistemas de moderacion o clasificadores de seguridad frente a un modelo que cumple peticiones que el original rechaza.
- Despliegue local en llama.cpp: al existir puertos GGUF del flujo heretic y conservar la compatibilidad de tokenizer, se puede ejecutar en entornos de estacion de trabajo con cuantizacion Q4_K_M.
- Destilacion o fine-tuning posterior: el repo en BF16 safetensors sirve como punto de partida para ajustes adicionales sin arrastrar la cuantizacion Q4_K_M del origen.

## Benchmarks y rendimiento

| Metrica | Destilado original | Este modelo |
|---|---|---|
| Negativas en `mlabonne/harmful_behaviors[:100]` (llama.cpp) | 85/100 | 10/100 |
| Divergencia KL vs original (primer token, heretic) | — | 0,087 |

No se han publicado resultados de benchmarks de codigo, MMLU, HumanEval o GSM8K en la informacion disponible. La model card indica explicitamente que la calidad de codigo no se volvio a evaluar tras la edicion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 70 GB solo de pesos (35B parametros a 2 bytes), mas overhead de contexto y torre de vision; no disponible una cifra oficial.
- VRAM estimada en Q4_K_M: alrededor de 20-25 GB de pesos, segun el tamano del archivo GGUF de origen; no disponible una cifra oficial.
- GPU recomendadas: A100 80 GB o H100 para BF16; en consumer, RTX 4090 (24 GB) solo viable con cuantizacion Q4 o inferior.
- Opciones de despliegue: `transformers` con la clase `qwen4_moe`, llama.cpp (hay puertos GGUF del flujo heretic), y presumiblemente vLLM o TGI si el modelo base los soporta; no se detalla en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible | apache-2.0 | Original con negativas intactas y torre de vision y PLE propias |
| `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF` | 35B totales / 3B activos | no disponible | no disponible | Destilado Fable-5 en Q4_K_M, sin torre de vision ni PLE; 85/100 negativas |
| Este modelo (`augmentic/...-heretic`) | 35B totales / 3B activos | no disponible | apache-2.0 | Destilado dequantizado a BF16 con ablacion heretic; 10/100 negativas; hereda vision, PLE y tokenizer del base |

## Limitaciones y advertencias

- El modelo cumple peticiones que el original rechaza; la model card advierte de que la responsabilidad de uso recae en el usuario.
- Los pesos provienen de un Q4_K_M dequantizado a BF16, por lo que arrastran el redondeo de esa cuantizacion y no son un original de mayor precision.
- La calidad de codigo no se volvio a medir tras la ablacion; no hay garantia de que el rendimiento en programacion se mantenga igual que en el destilado original.
- La ablacion direccional puede degradar capacidades no medidas (razonamiento, seguridad, coherencia en dominios sensibles); solo se reporta la divergencia KL de 0,087 en el primer token.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; se asume el riesgo habitual de los modelos destilados de 35B.
- Longitud de contexto e idiomas soportados no estan documentados en la ficha; conviene verificarlos contra el modelo base antes de usarlo en produccion.
- Licencia Apache 2.0 en el repo, pero el destilado de origen no indica licencia propia; conviene revisar la procedencia antes de uso comercial.
- El repo ocupa 113,7 GB y no tiene descargas ni likes registrados en el momento de la consulta, lo que sugiere que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/augmentic/Qwen4-35B-A3B-Fable-5-Coding-Distilled-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Destilado de origen: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Herramienta heretic: https://github.com/p-e-w/heretic
- Puerto GGUF de heretic: https://github.com/MoriNoNushi/heretic-gguf
