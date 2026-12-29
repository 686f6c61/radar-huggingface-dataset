# marinarosa/alembic-1.1-GGUF

## Resumen
Alembic 1.1 GGUF es el paquete de cuantizacion publicado por la autora marinarosa bajo licencia Apache-2.0 para ejecutar localmente el modelo de destilacion de salidas de herramientas `marinarosa/alembic-1.1`. No es un modelo nuevo: combina la base instructiva `openbmb/MiniCPM5-1B` en cuantizacion Q5_K_M (786,87 MB) con un adaptador LoRA "all-linear" de rango 32 en formato F16 (44,85 MB), de modo que un mismo base cuantizado puede compartir adaptadores especializados.

El modelo resuelve un problema muy concreto: comprimir salidas verbosas de herramientas (logs de CI, resultados de ejecutar comandos, respuestas de shell) en un JSON estructurado y compacto, con campos como `status`, `summary`, `key_metrics`, `errors`, `artifacts` y `next_action`. Funciona junto a `llama.cpp` (version b13729 o superior) y `llama-server`, y esta pensado para un "agent harness" que invoque este destilador solo cuando la salida excede los 4.000 caracteres.

Es relevante ahora porque demuestra una via practica para reducir tokens de contexto en pipelines de agentes usando un modelo de menos de 1 GB que cabe en CPU domestica. La licencia Apache-2.0 y la publicacion del dataset sintetico abierto (`marinarosa/alembic-1-open-dataset`) y del codigo (`amphetamarina/alembic-1`) permiten auditar y reproducir el flujo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `openbmb/MiniCPM5-1B`) con adaptador LoRA r=32 all-linear |
| Parametros totales | No disponible (la model card no indica el recuento; el repo contiene 786,87 MB de base Q5_K_M + 44,85 MB de LoRA F16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Posible con `n_ctx = 8192` por slot segun la configuracion de `llama-server` del autor; el modelo base no indica su contexto nativo |
| Tipos de cuantizacion | Q5_K_M (base) y F16 (LoRA); Q4_K_M fue evaluado y rechazado por perdida de calidad |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base) + LoRA GGUF (adaptador); conversion con `convert_hf_to_gguf.py`, `llama-quantize` y `convert_lora_to_gguf.py` |

## Arquitectura y entrenamiento
La base es `openbmb/MiniCPM5-1B`, un transformer instructivo de la familia MiniCPM. Sobre ella se aplica un adaptador LoRA con rango 32 abarcando todas las capas lineales, entrenado con datos sinteticos abiertos del dataset `marinarosa/alembic-1-open-dataset` y orientado a una tarea de destilacion de salidas de herramientas (`tool-output-distillation`) hacia JSON estructurado. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La pieza tecnica diferenciadora es el diseno de despliegue: cuantizar el base por separado y mantener el LoRA en F16 permite intercambiar adaptadores sobre una misma base Q5_K_M. La conversion se hizo con `llama.cpp` b13729 y se verifico paridad exacta de tokenizacion frente a PyTorch con el prefijo de IDs `[0, 130072, 17261, 220]`. La eleccion de Q5_K_M frente a Q4_K_M se justifica con un estudio de paridad sobre 240 filas de `dev_selection`: Q5_K_M retiene 74,18% de recuerdo de hechos criticos frente a 68,77% de Q4_K_M y reduce la alucinacion de 6,25% a 4,17%.

## Capacidades
- Destilacion de salidas de herramientas: convierte logs y resultados de comandos largos en JSON con campos fijos (`status`, `summary`, `key_metrics`, `errors`, `artifacts`, `next_action`).
- Salida JSON estricta guiada por gramatica: compatible con `json_schema` nativo de `llama-server`.
- Clasificacion operativa del resultado de una herramienta mediante el campo `status` (`success`, `error`, `running`, `partial`).
- Extraccion de hechos criticos y metricas clave de trazas de ejecucion.
- Compresion de contexto: ratio mediano de 6,10x en la evaluacion `locked_test`, por encima del 5,25x del baseline determinista.
- Integracion en bucles de agentes como paso de preprocesado de observaciones.
- Pensado para modo greedy (`temperature: 0.0`, `repeat_penalty: 1.05`, `seed: 42`) y maximo de 1280 tokens generados.
- Soporte de reintento `pass@2` para mejorar la precision JSON.
- Multilingue: no. Solo ingles.

## Casos de uso
- Compresion de logs de CI/CD para agentes: cuando un comando devuelve mas de 4.000 caracteres, este modelo resume el resultado en JSON con metricas y errores; encaja porque reduce el contexto inyectado al agente en torno a 6x y su salida es parseable de forma estricta.
- Resumen de ejecuciones de shell en asistentes de terminal: transforma la salida cruda de un proceso en un objeto `status`/`summary`/`errors`/`next_action` que el bucle del agente puede consumir sin releer el output completo.
- Monitorizacion operativa ligera: si el harness detecta `status: "error"`, puede abrir automaticamente una incidencia con los campos `errors` y `key_metrics` extraidos.
- Daemon local en portatil o CPU sin GPU: segun la medicion del autor, con `-ngl 0 -t 6` el uso es de 1.054 MiB residentes al arranque y 1.522 MiB pico, apto para entornos con poca memoria y sin acelerador.
- Telemetria de tareas largas: aplicar el destilador a outputs de `running` o `partial` permite seguir el progreso de un trabajo sin volcar todo el log al contexto del modelo principal.
- Evaluacion de grounding en generacion JSON: como los campos son cerrados y `additionalProperties: false`, sirve para verificar que las afirmaciones del agente sobre resultados de herramientas estan respaldadas por la salida original.
- Prototipado de multiplicidad de adaptadores: al separar LoRA de base, un mismo `minicpm5-1b-q5_k_m.gguf` puede servir varios adaptadores especializados en los mismos recursos.

## Benchmarks y rendimiento

Resultados en `locked_test` (240 filas, `max_tokens=1280`, `repeat_penalty=1.05`, `json_schema`, semilla 42, un solo seed):

| Sistema | JSON estricto | Precision status | Recuerdo de hechos criticos | Todos los hechos preservados | Alucinacion | Compresion mediana |
|---|---:|---:|---:|---:|---:|---:|
| `deterministic_head_tail` | 100,00% | 67,08% | 44,08% | 3,33% | 0,00% | 5,25x |
| MiniCPM5-1B instruct Q5_K_M | 94,17% | 77,92% | 27,88% | 0,42% | 10,83% | 7,42x |
| Qwen3-0.6B instruct Q5_K_M | 100,00% | 89,17% | 32,48% | 1,25% | 7,50% | 7,79x |
| Alembic 1.1 Q5_K_M + LoRA, pass@1 greedy | 99,58% | 96,25% | 76,93% | 27,08% | 2,92% | 6,10x |
| Alembic 1.1 Q5_K_M + LoRA, pass@2 retry | 100,00% | 96,67% | 76,65% | 27,08% | 1,25% | 6,11x |

Auditoria de paridad de cuantizacion (240 filas de `dev_selection`):

| Cuantizacion | Tamano | Recuerdo de hechos criticos | Delta vs F16 | Alucinacion | Decision |
|---|---:|---:|---:|---:|---|
| PyTorch FP16 + LoRA | n/a | 75,86% | +0,66 pp | 4,17% | Referencia |
| F16 GGUF + LoRA | 2.166,6 + 22,4 MB | 75,20% | 0,00 pp | 4,58% | Referencia |
| Q5_K_M GGUF + LoRA | 786,9 + 22,4 MB | 74,18% | -1,02 pp | 4,17% | Seleccionada |
| Q4_K_M GGUF + LoRA | 688,1 + 22,4 MB | 68,77% | -6,43 pp | 6,25% | Rechazada |

Rendimiento local (10 logs estratificados de `dev_selection`, entre 2.292 y 5.812 caracteres, 1.148-2.664 tokens de prompt y 165-331 generados; `AMD Ryzen 5 7430U`, 6 hilos, `llama-server b13729`, `-ngl 0`):

| Metrica | Valor |
|---|---:|
| JSON estricto | 100,0% |
| Precision status | 100,0% |
| Alucinacion | 0,0% |
| Reintentos necesarios | 0 |
| Recuerdo de hechos criticos | 71,07% |
| Compresion mediana | 7,49x |
| Latencia p50 / p95 / media | 25,5 s / 34,5 s / 24,3 s |
| Memoria residente arranque / pico | 1.054,0 MiB / 1.522,1 MiB |
| Delta de `MemAvailable` | 797 MiB |

## Requisitos de hardware
- VRAM estimada: no aplica si se ejecuta en CPU; en GPU, la base Q5_K_M (786,87 MB) mas el LoRA F16 (44,85 MB) son aproximadamente 0,83 GB de pesos, aunque el autor no publica mediciones de VRAM en GPU.
- Memoria del sistema: 1.054 MiB residentes al arranque y 1.522 MiB pico en CPU segun la medicion del autor.
- GPU recomendadas: no disponibles. La unica configuracion medida es CPU con `-ngl 0 -t 6`, es decir, sin descarga de capas a GPU.
- Cabe en GPU de consumo: si, en principio, por tamano de pesos (menos de 1 GB), pero no hay datos de rendimiento GPU publicados. Las integradas y CPU domesticas estan cubiertas por la medicion con Ryzen 5 7430U.
- Opciones de despliegue: `llama.cpp` b13729 o superior, `llama-server` con `--lora`, y por extension cualquier runtime GGUF compatible con LoRA GGUF.
- Latencia y throughput: con 1.148-2.664 tokens de prefill y aproximadamente 224 tokens generados, latencia de 16 a 35 segundos en 6 hilos de CPU; el autor recomienda invocar el modelo solo sobre salidas de al menos 4.000 caracteres y con timeout "fail-open".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alembic 1.1 GGUF (este) | No disponible; base 786,87 MB + LoRA 44,85 MB | `n_ctx = 8192` por slot en la config recomendada | 99,58% JSON estricto, 76,93% recuerdo de hechos criticos, 2,92% alucinacion (pass@1) | Apache-2.0 | Hugging Face + GitHub |
| `openbmb/MiniCPM5-1B` instruct Q5_K_M | No disponible | No disponible | 94,17% JSON estricto, 27,88% recuerdo, 10,83% alucinacion | No disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-0.6B` instruct Q5_K_M | No disponible | No disponible | 100,00% JSON estricto, 32,48% recuerdo, 7,50% alucinacion | No disponible en la informacion | Hugging Face |
| `deterministic_head_tail` (baseline no neuronal) | n/a | n/a | 100,00% JSON estricto, 44,08% recuerdo, 0,00% alucinacion, 5,25x compresion | n/a | Referencia interna |

## Limitaciones y advertencias
- Solo ingles; no hay evaluacion multilingue.
- Evaluaciones con un unico seed (42) y sin varianza entre semillas; los numeros de `locked_test` no garantizan generalizacion a otros dominios.
- Alucinacion residual del 2,92% en `pass@1`, mayoritariamente prefijos de rutas absolutas inventados como `/content/` o `/home/`; se reduce a 1,25% con `pass@2`.
- Recuerdo de hechos criticos del 76,93% y preservacion de todos los hechos solo del 27,08%: el JSON comprimido puede omitir informacion relevante.
- Solo es adecuado para salidas de herramientas largas (mas de 4.000 caracteres). En comandos cortos el coste de latencia (16-35 s en CPU) no se amortiza.
- Requiere `llama-server` b13729 o superior y cuidado con la tokenizacion: `add_special=True` anade el token de inicio de secuencia `0`, por lo que hay que renderizar la plantilla sin `<s>` literal para evitar duplicados.
- El recuento de parametros no esta verificado en la model card; no debe inferirse el tamano del modelo a partir de las etiquetas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base `openbmb/MiniCPM5-1B` por separado, ya que no se incluye en la informacion proporcionada.
- No hay datos publicados de VRAM ni de rendimiento en GPU.

## Enlaces
- Hugging Face (este paquete GGUF): https://huggingface.co/marinarosa/alembic-1.1-GGUF
- Modelo base / LoRA: https://huggingface.co/marinarosa/alembic-1.1
- Dataset sintetico abierto: https://huggingface.co/marinarosa/alembic-1-open-dataset
- Codigo, notebooks y daemon local: https://github.com/amphetamarina/alembic-1
- Modelo base MiniCPM5-1B (referencia citada por el autor): `openbmb/MiniCPM5-1B`
