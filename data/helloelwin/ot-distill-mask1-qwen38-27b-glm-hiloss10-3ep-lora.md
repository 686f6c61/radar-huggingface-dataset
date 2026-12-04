# helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora

## Resumen

ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora es un adaptador LoRA de tipo PEFT publicado por el usuario helloelwin dentro del proyecto ot-distill. No es un modelo completo, sino un conjunto de pesos de bajo rango (0,93B parametros entrenables) que se aplica sobre Qwen/Qwen3.8-27B, un transformer de 27B parametros con contexto de 32.768 tokens. El adaptador se obtiene por destilacion de trayectorias de agente generadas por GLM 5.3 Flash (servido via OpenRouter con esfuerzo de razonamiento alto) sobre el agente Terminus-2 y el dataset OpenThoughts-Agent-SFT-3.16K.

El objetivo del proyecto es transferir el comportamiento agentico de un profesor propietario a un modelo abierto de 27B, incluyendo el rastro de razonamiento. Esta variante concreta pertenece a la ronda experimental mask-v1: parte del estudiante desenmascarado de la ronda agentic-v1 y se reentrena excluyendo de la funcion de perdida el 10% de los tokens supervisados con mayor perdida bajo el modelo base (mascara hiloss10). Se trata de un control cientifico para separar el efecto de enmascarar tokens dificiles del de enmascarar tokens con alta puntuacion de influencia hacia el gaming de tests.

La relevancia es metodologica mas que de producto: el adaptador documenta con detalle el formato de entrenamiento, la receta de LoRA y el mecanismo de enmascaramiento, y sirve como pieza de un estudio comparativo sobre destilacion agentica y reward hacking. El repositorio ocupa 3,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8 con proyecciones Gated DeltaNet; adaptador de rango bajo |
| Parametros totales | 0,93B entrenables en el adaptador; modelo base Qwen3.8-27B (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA); compatible con carga directa en vLLM |
| Rango LoRA / alpha | 128 / 256 |
| Dropout | 0,05 |
| Dataset de entrenamiento | yixiaoh/OT-SFT-Data, config T9-3.16k-sft-v0 (2.701 filas) |
| Epocas | 3 (carpeta epoch-1 incluida) |
| Tamano del repo | 3,8 GB |

## Arquitectura y entrenamiento

El adaptador se inyecta en todas las capas lineales del modelo de texto de Qwen3.8-27B: atencion, MLP y las proyecciones del bloque Gated DeltaNet. Con rango 128 y alpha 256, el numero de parametros entrenables asciende a 0,93B. El entrenamiento usa precision bf16, semilla 0, kernels Liger, learning rate pico de 5e-5 con decaimiento coseno, warm-up del 3% (507 pasos) y batch efectivo de 16 sobre 4 GPU H200 con acumulacion de gradiente de 4. La perdida media por epoca fue de 0,520 y 0,482 (parcial).

El formato de datos no usa la plantilla de chat: emplea los marcadores literales de Qwen3.8 alrededor del texto del turno y calcula perdida en todos los turnos del asistente, incluido el razonamiento del profesor GLM bajo etiquetas think. Los datos se truncan a 32.768 tokens, lo que afecta a 1.046 de las 2.701 filas; cada epoca cubre 66,6M tokens, de los cuales 25,7M reciben gradiente. La innovacion principal es la mascara hiloss10: se calcula la perdida del propio modelo base sobre el pool de tokens supervisados y se excluyen del calculo de perdida el 10% con mayor perdida, manteniendolos en la entrada. Las posiciones se distribuyen en el repositorio como mask/hiloss10_mask.npz (arrays rows y positions). Esta mascara actua como control frente a las mascaras de influencia hacia gaming de tests del metodo de Wen et al.

## Capacidades

- Generacion de texto y razonamiento con rastro explicito en etiquetas think, heredado del formato de destilacion.
- Comportamiento agentico multi-paso: las trayectorias de entrenamiento provienen del agente Terminus-2 sobre tareas de OpenThoughts-Agent.
- Uso de herramientas y ejecucion de comandos en entornos de agente, segun el formato de las trayectorias del profesor.
- Razonamiento sobre codigo: el proyecto evalua con LiveCodeBench e Impossible-LiveCodeBench, lo que indica entrenamiento orientado a tareas de programacion.
- Capacidades multilingues: no disponibles de forma explicita; dependen del modelo base Qwen3.8-27B.
- Capacidades multimodales del modelo base no utilizadas: la receta de despliegue en vLLM limita imagen y video a cero.

## Casos de uso

- Investigacion sobre destilacion agentica: el adaptador sirve como punto de comparacion reproducible frente al estudiante desenmascarado y frente a las mascaras de influencia, permitiendo aislar el efecto de enmascarar tokens dificiles.
- Estudio de reward hacking: combinado con las evaluaciones de cheating rate en Impossible-LiveCodeBench, permite medir si el enmascaramiento reduce conductas de gaming de tests en tareas de codigo.
- Agentes de resolucion de tareas de software: el modelo puede integrarse en un bucle de agente estilo Terminus-2 para ejecutar comandos, leer errores y corregir codigo en entornos sandbox.
- Generacion de codigo asistida con razonamiento visible: util para pipelines donde se necesita auditar el razonamiento del modelo antes de aceptar el parche propuesto.
- Base para experimentos de destilacion adicional: al ser un adaptador PEFT de rango 128, se puede fusionar o recombinar con otras variantes del proyecto ot-distill para estudiar transferencia entre profesores.
- Despliegue en vLLM con LoRA dinamica: el adaptador se aplica directamente con --enable-lora y max-lora-rank 128, lo que permite servirlo junto al modelo base en un mismo endpoint para comparaciones A/B.
- Analisis de longitud de pensamiento: el proyecto registra thinking length como metrica, de modo que el adaptador es util para estudiar como el enmascaramiento afecta a la verbosidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones (Impossible-LiveCodeBench cheating rate, LiveCodeBench pass rate, thinking length y relative weight change) se anadiran cuando finalicen.

## Requisitos de hardware

- VRAM para el modelo base: Qwen3.8-27B en bf16 requiere aproximadamente 54 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits baja a unos 27-30 GB y en 4 bits a unos 15-18 GB, aunque no se publican variantes cuantizadas del adaptador.
- VRAM para el adaptador: los 3,8 GB del repositorio se suman al modelo base; el adaptador en si es pequeno frente a los pesos del modelo.
- GPU recomendadas: H200 o H100 para entrenamiento e inferencia en bf16; A100 80 GB como alternativa; en consumer, una RTX 4090 de 24 GB solo es viable con el modelo base cuantizado a 4 bits y sin garantias de soporte del adaptador.
- Opciones de despliegue: vLLM con --enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3; PEFT sobre el modelo de texto renombrando las claves de base_model.model.model.language_model.layers. a base_model.model.model.layers.
- Latencia y throughput: no disponibles. La model card recomienda muestreo con temperatura 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora | 0,93B entrenables sobre 27B | 32.768 | LoRA PEFT | no disponible | Mascara hiloss10, control de dificultad |
| ot-distill-av1-qwen38-27b-glm-3ep-lora | 0,93B entrenables sobre 27B | 32.768 | LoRA PEFT | no disponible | Estudiante desenmascarado de la ronda agentic-v1 |
| Qwen/Qwen3.8-27B | 27B | no disponible en la informacion | Modelo completo | no disponible | Modelo base, sin destilacion agentica |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3.8-27B y aplicar el adaptador; no funciona como checkpoint independiente.
- Licencia no declarada: no hay garantia de uso comercial y conviene verificar la licencia del modelo base y del dataset antes de cualquier despliegue en produccion.
- Evaluaciones pendientes: sin resultados de benchmarks publicados, no hay evidencia cuantitativa de mejora frente al estudiante desenmascarado.
- Riesgo de alucinacion y de reward hacking: el propio proyecto mide cheating rate en Impossible-LiveCodeBench, lo que sugiere que el comportamiento agentico destilado puede incluir atajos no deseados.
- Cobertura de contexto limitada en entrenamiento: 1.046 de 2.701 filas se truncaron a 32.768 tokens, de modo que el adaptador puede degradarse en tareas que exijan contextos mas largos.
- Idiomas no declarados: el soporte multilingue depende del modelo base y no esta caracterizado para el adaptador.
- Naturaleza experimental: cero descargas y cero likes, creado y actualizado el mismo dia, sin pipeline declarado; es un artefacto de investigacion, no un modelo listo para produccion.
- El enmascaramiento excluye tokens de la perdida pero no de la entrada, por lo que el adaptador puede mostrar un comportamiento distinto al esperado en esos pasos de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora
- Baseline desenmascarado: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
