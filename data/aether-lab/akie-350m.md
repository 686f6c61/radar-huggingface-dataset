# AETHER-LAB/akie-350m

## Resumen
AKIE 350M es un modelo de lenguaje experimental de 350 millones de parametros desarrollado por AETHER-LAB (proyecto AKIE, vinculado a Fluqxo), entrenado desde cero con arquitectura, tokenizer y embeddings propios. Se trata de un checkpoint puro de preentrenamiento (paso 63.989, una epoca completa) publicado como registro historico de investigacion, sin ajuste de instruccion (SFT) ni evaluacion de seguridad. El proyecto lo enmarca dentro de una categoria propia que denomina ePLM (Evolutionary Personal LLM), orientada a modelos pequenos entrenados de forma iterativa por desarrolladores individuales.

El modelo emplea una arquitectura estilo Llama (RMSNorm, SwiGLU, RoPE, 26 capas, hidden=1024, 16 cabezas y embeddings compartidas) y un contexto de 4096 tokens. El corpus de preentrenamiento ronda los 6.000 millones de tokens, repartidos en cuatro ejes (codigo, razonamiento, instrucciones y dialogo mas conocimiento factual), integramente en portugues de Brasil y codigo. Su valor actual es documental y experimental: permite estudiar el comportamiento de un modelo de ~350M entrenado en un idioma con menos recursos y sirve como base para futuros experimentos de SFT, que el autor indica como siguiente etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (RMSNorm, SwiGLU, RoPE, 26 capas, hidden=1024, 16 cabezas, embeddings compartidas) |
| Parametros totales | 366.795.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | portugues (variante de Brasil) y codigo |
| Licencia | CC BY-NC 4.0 (Creative Commons Atribucion-NoComercial 4.0 Internacional) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue el esquema de un transformer decoder-only de inspiracion Llama: normalizacion RMSNorm, activacion SwiGLU en las capas de feed-forward, embeddings posicionales rotatorios (RoPE), 26 capas con dimension oculta de 1024 y 16 cabezas de atencion, con pesos compartidos entre la matriz de embeddings de entrada y la de salida. El checkpoint tiene 366.795.776 parametros segun los metadatos del Hub.

El preentrenamiento se realizo sobre un corpus de aproximadamente 6.000 millones de tokens organizado en cuatro ejes tematicos (codigo, razonamiento, instrucciones, dialogo y conocimiento factual), con textos en portugues de Brasil y codigo. Se completo una epoca con 63.989 pasos y un val_loss final de 1,6064 sobre un conjunto de validacion retenido no visto durante el entrenamiento. No se realizaron fases de RLHF, DPO ni SFT en este checkpoint. El autor menciona pilotos exploratorios de SFT ligero que mostrarian senal incipiente en seguimiento de instrucciones, razonamiento previo mediante etiquetas think, cambio de idioma y uso de resultados de herramientas, pero dichos resultados no estan publicados y no forman parte del artefacto liberado.

## Capacidades
- Continuacion y generacion de texto en portugues de Brasil, principal capacidad utilizable del checkpoint.
- Generacion de codigo basica, dado que el codigo forma parte del corpus de entrenamiento.
- Base para experimentos de SFT en razonamiento, dialogo e instrucciones segun el autor.
- No hay tool calling ni function calling operativo en el checkpoint publicado.
- No hay soporte fiable de agentes ni de razonamiento multi-paso en este estado.
- Capacidad multilingue limitada al portugues y codigo; sin evidencia de otros idiomas.
- No dispone de modo de razonamiento activo, vision ni audio en este checkpoint.
- Tokenizer propio, no compatible con vocabularios estandar de Llama.

## Casos de uso
- Investigacion academica sobre modelos pequenos en portugues: el checkpoint permite medir la evolucion de la perdida y el comportamiento linguistico en un modelo de 350M entrenado casi en exclusiva con datos en portugues, sirviendo como linea base reproducible.
- Punto de partida para fine-tuning supervisado: equipos con recursos limitados pueden aplicar SFT sobre el checkpoint (el autor reporta pilotos previos) para tareas acotadas en portugues como clasificacion de textos, resumen o extraccion de entidades.
- Generacion de texto en dominios controlados: con prompting de continuacion y tecnicas de few-shot, puede usarse en demos de completado de parrafos, redaccion de descripciones breves o autocompletado de plantillas en portugues.
- Autocompletado de codigo experimental: al incluir codigo en el corpus, se ha entrenado para predecir el siguiente fragmento de codigo; usos viables serian prototipos de asistencia de autocompletado dentro de un editor en contextos no comerciales.
- Estudio de seguridad y alineamiento en modelos pequenos: al no haber pasado por RLHF ni SFT, es un candidato util para medir sesgos y comportamientos base antes de aplicar tecnicas de alineamiento.
- Pruebas de despliegue en entornos con memoria muy limitada: con ~350M parametros, es adecuado para validar pipelines de inferencia en CPU, dispositivos con poca VRAM o sistemas embebidos, siempre con fines de investigacion y no comerciales.
- Docencia en arquitecturas transformer: el corpus iberoamericano de proyectos abiertos en portugues encuentra en este tipo de checkpoints un punto de partida para experimentos de preentrenamiento reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es el val_loss final de 1,6064 sobre el conjunto de validacion retenido, sin comparativa con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 0,7-0,8 GB para los pesos (~367M parametros). En cuantizaciones de 8 bits, del orden de 0,4 GB; en 4 bits, del orden de 0,2 GB, excluyendo overhead de KV cache y runtime.
- Con contexto de 4096 tokens, el KV cache con 26 capas y 16 cabezas es pequeno, del orden de unos cientos de MB en fp16 dependiendo del batch, por lo que el modelo cabe holgadamente en cualquier GPU consumidora moderna.
- GPUs recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo en fp16; tambien funciona en aceleradores pequenos como T4, L4 o A10. Para fine-tuning ligero, una RTX 3090/4090 o una A100 de 40/80 GB son opciones comodas.
- Cabe en CPU: al ser un modelo pequeno (repo de 2,9 GB por los distintos ficheros de pesos, pero ~367M parametros por tensor), la inferencia en CPU es viable con llama.cpp o similar, aunque la compatibilidad del tokenizer no estandar podria requerir adaptaciones al pipeline (no confirmado en la informacion disponible).
- Opciones de despliegue: transformers con safetensors es la via natural; para servidor, TGI o vLLM podrian usarse si se adapta la configuracion al vocabulario propio. No se documentan recetas oficiales de despliegue.
- Latencia y throughput estimados: no disponibles. No se publican mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKIE 350M | 366.795.776 | 4096 | Preentrenamiento en portugues de Brasil + codigo, sin SFT | CC BY-NC 4.0 | Hugging Face (AETHER-LAB/akie-350m) |
| Llama 3.2 1B | ~1.200.000.000 | 128.000 | Modelo generalista multilingue con SFT/RLHF | Llama 3.2 Community License | Hugging Face, amplia adopcion |
| Qwen2.5 0.5B | ~494.000.000 | 32.768 | Modelo generalista con instrucciones | Apache 2.0 (segun version) | Hugging Face |
| SmolLM2 360M | ~360.000.000 | 8192 | Modelo small generalista en ingles, con SFT | Apache 2.0 | Hugging Face |

Los modelos comparables de ~350-500M estan alineados con SFT o RLHF, tienen licencias permisivas y ventanas mas amplias; AKIE 350M se diferencia por ser un checkpoint puro de preentrenamiento centrado en portugues, con licencia no comercial y sin evaluaciones publicas.

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento puro: no sigue instrucciones de forma fiable y no debe tratarse como asistente ni usarse en produccion.
- No ha pasado por evaluacion de seguridad ni por tecnicas de alineamiento (RLHF/DPO/SFT); el riesgo de generaciones toxicas o sesgadas es elevado y esta sin caracterizar.
- Alta propension a la alucinacion: sin SFT, el modelo simplemente continua texto y puede inventar hechos con fluidez; la model card reconoce que la filosofa de "reconocer lo que no sabe" es un objetivo futuro, no una propiedad actual.
- Cobertura linguistica restringida al portugues de Brasil y codigo; comportamiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Contexto limitado a 4096 tokens, insuficiente para documentos extensos o conversaciones largas.
- Licencia CC BY-NC 4.0: prohibido el uso comercial. Cualquier despliegue en productos o servicios comerciales incumple la licencia.
- Tokenizer propio, incompatible con los vocabularios Llama estandar, lo que puede complicar el uso con librerias y herramientas que asumen tokenizer de Llama.
- Proyecto con muy poca adopcion (93 descargas, 0 likes en el Hub) y sin benchmarks publicos; fiabilidad de las afirmaciones del autor no verificada externamente.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ) ni recetas de despliegue en servidores de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AETHER-LAB/akie-350m
- Pagina del proyecto AKIE en Fluqxo: https://fluqxo.com.br/research#akie
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.pt_BR
- Logo/avatar del proyecto: https://cdn-avatars.huggingface.co/v1/production/uploads/6a23641a13ff43c2a2472133/bAYbvRGENo9h87EeT-WQO.png
