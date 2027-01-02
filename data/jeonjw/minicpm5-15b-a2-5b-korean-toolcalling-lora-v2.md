# jeonjw/MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA-v2

## Resumen

MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA-v2 es un adaptador LoRA de segunda iteracion (v2) publicado por el usuario jeonjw sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer MoE de 15B parametros totales y 2.5B activos con 512K tokens de contexto y licencia Apache-2.0. El adaptador especializa el modelo base en tool calling y function calling en coreano, ingles y code-switching coreano-ingles sobre un catalogo de 40 herramientas de asistente cotidiano (meteorologia, comercio, calendario, transporte, finanzas, informacion publica, correo, traduccion y documentos).

Resuelve un problema concreto: hacer que un MoE de gran contexto emita llamadas a funciones en el formato XML nativo de MiniCPM5 de forma fiable en coreano y en conversaciones mixtas coreano-ingles, incluyendo casos de aclaracion cuando faltan argumentos y de no invocacion cuando la peticion queda fuera de dominio. La v2 mantiene la misma receta LoRA que la v1 pero reentrena sobre un dataset rebalanceado con aumento dirigido de ejemplos de aclaracion y de multiples turnos.

Es relevante ahora porque demuestra que un adaptador de apenas 9.4M parametros entrenables (0.063% del modelo) y 6.1 horas de entrenamiento en una unica Tesla T4 de 16GB basta para dotar de comportamiento de agente a un MoE de 15B con ventana de 512K, un patron de coste muy bajo para despliegues localizados en mercados coreano-hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base MiniCPM5); adaptador PEFT LoRA sobre proyecciones de atencion |
| Parametros totales | 15B en el modelo base; 9.4M entrenables en el adaptador (0.063%) |
| Parametros activos | 2.5B (modelo base MoE) |
| Longitud de contexto | 512K tokens (modelo base); entrenamiento del adaptador con max_length=1024 |
| Tipos de cuantizacion | Int4 NF4 para QLoRA en entrenamiento; el modelo base admite BF16 (~30GB) y cuantizacion Int4 via Unsloth |
| Idiomas soportados | Coreano (55% del entrenamiento), ingles (30%), code-switching coreano-ingles (15%) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/adapter); libreria peft |

## Arquitectura y entrenamiento

El base es un transformer MoE de 15B parametros con 2.5B activos, 512K de contexto, text-only y arquitectura nativa `minicpm5_moe` en transformers (requiere `transformers>=5.25.0`). El adaptador es un LoRA PEFT estandar con `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, aplicado unicamente a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` (unos 9.4M parametros entrenables).

El entrenamiento se hizo con Unsloth Int4 QLoRA (NF4) en una sola Tesla T4 de 16GB, precision fp16 (bf16 no soportado en T4), batch 1 con acumulacion de gradiente 8, learning rate 2e-4 con schedule coseno y warmup del 3%, 1 epoca y 250 pasos de optimizador, `max_length=1024`, durante aproximadamente 6.1 horas. La loss baja de 0.81 a 0.24 (media de los ultimos 10 pasos: 0.30). El dataset de entrenamiento v2 tiene 2.000 registros: 1.401 del split original mas 599 ejemplos de aumento dirigido (273 de aclaracion, 207 de multi-turno, 90 de single_tool, 30 de no_tool), generados con el modelo profesor `deepseek-ai/deepseek-v4.1-flash-1214` y validados con JSON Schema. Los splits completos son 2.000 de train, 246 de validacion y 248 de test.

La distribucion de tareas del entrenamiento es: `single_tool` 42.5% (850 ejemplos), `multi_turn` 25% (500), `clarification` 15% (300), `parallel_tools` 10% (200) y `no_tool` 7.5% (150). El adaptador emite el formato XML nativo de MiniCPM5 (`<function name="...">` con `<param name="...">`); es importante decodificar con `skip_special_tokens=False` porque MiniCPM5 registra `<function` y `<param` como tokens especiales y de lo contrario las etiquetas XML desaparecen.

## Capacidades

- Tool calling y function calling en formato XML nativo de MiniCPM5 a partir de definiciones OpenAI-style.
- Llamadas paralelas a multiples herramientas (2 o mas) en una sola respuesta.
- Conversaciones multi-turno con resultados de herramienta intercalados y respuesta final.
- Comportamiento de aclaracion: cuando faltan argumentos requeridos o son ambiguos, el adaptador pregunta en lugar de invocar una herramienta.
- Capacidad de declarar innecesidad de herramienta (`no_tool`) para chit-chat o peticiones fuera de dominio.
- Multilingue: coreano, ingles y code-switching coreano-ingles.
- Heredadas del base: generacion de texto y razonamiento en una ventana de 512K tokens; el modelo base es text-only (sin vision ni audio).
- Compatibilidad con el modo de pensamiento del base, desactivable con `enable_thinking=False` en la plantilla de chat.

## Casos de uso

- Asistente cotidiano en coreano con invocacion de funciones: 40 esquemas de herramientas de dominio cotidiano (meteorologia, calendario, transporte, finanzas) cubren el entrenamiento, por lo que es adecuado para un asistente de movil coreano con llamadas a APIs reales detras de cada esquema.
- Sistemas de agente de multiples pasos para comercio y entregas: la categoria `multi_turn` del dataset ensena a encadenar llamada, lectura de resultado y respuesta final, replicando el bucle de un agente de tracking de pedidos.
- Interaccion por voz con code-switching: el 15% del dataset es coreano-ingles, util para usuarios coreanos que mezclan terminos tecnicos en ingles al pedir acciones.
- Validacion de argumentos antes de invocar APIs: el 15% de aclaracion reduce llamadas mal formadas y peticiones incompletas en pipelines reales, algo critico cuando cada llamada tiene efectos externos (pagos, reservas).
- Enrutado de intencion en frontends conversacionales: la categoria `no_tool` (7.5%) permite distinguir chit-chat de peticiones accionables sin un clasificador adicional.
- Extraccion de parametros de texto libre coreano: el aumento explicito de "copia literal de argumentos proporcionados por el usuario" y evitacion de argumentos opcionales inventados es util para generar JSON limpio que consuma un backend.
- Integracion en un gateway de herramientas compartido: al usar el modelo base MoE de 512K de contexto y 2.5B activos, se puede servir la misma instancia para tareas largas de contexto con tool calling solo con activar el adaptador.

## Benchmarks y rendimiento

La model card indica que la evaluacion sobre un subconjunto estratificado de 50 ejemplos de test (`eval_seed=123`) esta en ejecucion y que los resultados se anadiran al completarse.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en BF16 ocupa aproximadamente 30GB; en Int4 (NF4) cabe en una GPU de 16GB (el propio autor entrenó con QLoRA en T4 16GB). El adaptador LoRA pesa apenas decenas de MB.
- GPU recomendadas: A100/H100 para servido en BF16 con el adaptador fusionado; RTX 4090 (24GB) viable con cuantizacion Int4; Tesla T4 16GB viable con Unsloth Int4 QLoRA, tal y como se uso en el entrenamiento.
- Cabe en GPU de consumo: si, con cuantizacion Int4 en RTX 4090 (24GB) y con Unsloth en GPUs de 16GB.
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser minicpm5 --reasoning-parser qwen3` y carga del adaptador PEFT (o fusionarlo antes); transformers + peft (`PeftModel.from_pretrained`) con `transformers>=5.25.0`; el repo de OpenBMB documenta configuracion Unsloth para Int4 (`docs/finetune/minicpm5-15b-a2.5b/unsloth.md`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Estado |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA-v2 | 15B total / 2.5B activos (9.4M LoRA) | 512K | Tool calling coreano/ingles con code-switching | Apache-2.0 | Adaptador publicado; evaluacion pendiente |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B total / 2.5B activos | 512K | Modelo generalista MoE, text-only | Apache-2.0 | Modelo base |
| MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA v1 | 15B total / 2.5B activos (9.4M LoRA) | 512K | Version anterior, mismo catalogo y receta | Apache-2.0 | Adaptador previo del mismo autor |

No hay datos publicados de rendimiento comparado que permitan ordenar por calidad las tres variantes; la diferencia entre v1 y v2 es el rebalanceo del dataset y el aumento dirigido.

## Limitaciones y advertencias

- Datos sinteticos de un unico modelo profesor (`deepseek-ai/deepseek-v4.1-flash-1214`) y un catalogo sintetico de 40 herramientas: esquemas reales y APIs fuera de ese catalogo quedan fuera de distribucion.
- Idiomas fuera de coreano e ingles quedan fuera de distribucion, igual que el code-switching con terceros idiomas.
- Evaluacion limitada a un subconjunto de 50 ejemplos de test; resultados aun no publicados.
- Riesgo de alucinacion en argumentos: aunque se aumento el dataset para copiar literalmente argumentos y evitar opcionales inventados, no hay metrica publicada de esa tasa de fallo.
- Longitud de entrenamiento limitada a 1024 tokens: pese a la ventana de 512K del base, la fiabilidad del adaptador mas alla de esquemas y conversaciones cortas no esta medida.
- Decodificacion obligatoria con `skip_special_tokens=False` al usar transformers; con `skip_special_tokens=True` las etiquetas XML de la llamada desaparecen.
- Licencia Apache-2.0 del adaptador y del base: uso comercial permitido con atribucion y aviso de licencia segun los terminos de Apache-2.0.
- Para servir en vLLM conviene fijar el parser `minicpm5` y no otros, porque el formato de llamada es XML nativo y no JSON.
- Licencia del dataset separada: `jeonjw/korean-toolcall-sft-data` se publica bajo CC-BY-4.0, no Apache-2.0.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jeonjw/MiniCPM5-15B-A2.5B-Korean-ToolCalling-LoRA-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/jeonjw/korean-toolcall-sft-data
- Repositorio OpenBMB/MiniCPM (documentacion Unsloth): https://github.com/OpenBMB/MiniCPM
- Modelo profesor citado: https://huggingface.co/deepseek-ai/deepseek-v4.1-flash-1214
