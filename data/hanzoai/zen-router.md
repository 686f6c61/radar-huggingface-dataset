# hanzoai/zen-router

## Resumen

Zen Router 0.6B es un modelo de enrutamiento (routing) de texto desarrollado por Hanzo AI (Zen AI Team) que, dado un prompt, predice la clase de tarea y una distribucion de enrutamiento sobre un catalogo de modelos, ademas de emitir un embedding de caracteristicas para personalizacion por usuario. Se distribuye como una edicion empresarial ("Hanzo AI Edition") derivada del modelo maestro `zenlm/zen-router`, pensada para ejecutarse delante de cada peticion en Hanzo Cloud y `hanzo-engine`.

Arquitectura de encoder con pooling sobre un backbone causal de 0,6B parametros congelado (`zenlm/zen-embedding-0.6B`, arquitectura Zen 3, 596M parametros, hidden 1024, 28 capas) mas unas cabezas de enrutamiento de aproximadamente 1,2 MB. El contexto es de 32K tokens y el objetivo de latencia es inferior a 50 ms en CPU y a 10 ms en Metal con cuantizacion Q4.

Su relevancia practica es que permite decidir que modelo del catalogo debe atender una peticion en una sola pasada y con un coste computacional minimo, lo que habilita enrutamiento dinamico basado en SLO (techo de coste, presupuesto de latencia, suelo de calidad) sin reentrenar el backbone. El modelo se marca como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 3 (`ZenForCausalLM`) con pooling de encoder y cabezas de routing (backbone causal congelado); tarea de text-classification |
| Parametros totales | 0,6B (backbone congelado, 596M) + ~1,2 MB de cabezas de routing |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | GGUF Q4_K_M y MLX (segun el flujo de `make quantize`); entrenamiento/evaluacion en fp32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB en la pagina de Hugging Face; se mencionan GGUF y MLX como artefactos de cuantizacion) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer causal denso de la arquitectura Zen 3 (`ZenForCausalLM`) con 596M parametros, hidden de 1024 y 28 capas, servido como backbone congelado (`zenlm/zen-embedding-0.6B`). Sobre el estado oculto final aplicado con pooling se conectan tres cabezas: una de clasificacion de tarea (taxonomia `hanzo-router`: code, reasoning, math, creative, vision, long-context, cheap-chat, general), una de distribucion sobre el catalogo de modelos, y una de caracteristicas (embedding compacto) destinada a adaptacion por usuario mediante bandits contextuales. Tambien se entrena un modo generativo con decodificacion restringida de una unica etiqueta de ruta (`<route model="..." level="fast|balanced|max"/>`) para pasarelas que solo aceptan texto.

El entrenamiento se realiza en dos fases. La primera es SFT sobre pares `(prompt → tarea, mejor modelo)` construidos a partir de perfiles de evaluacion y telemetria de pasarela (cada peticion enrutada registra coste y latencia reales, que se convierten en etiquetas). La segunda es ajuste de recompensa con GRPO sobre el objetivo `quality − λ·cost − μ·latency`, el mismo que usa la capa de servicio para aplicar los SLO. El catalogo de modelos enrutables se define en `training/catalog.yaml` y tiene 28 entradas (modelos locales zen, niveles cloud de zen, Anthropic, OpenAI, Gemini, Grok, proveedores externos, Kimi y MiniMax); el tamano de la cabeza de routing se deriva del catalogo, por lo que anadir un modelo enrutable requiere solo anadir una fila.

Los pesos publicados corresponden al Run B de dos ejecuciones reales documentadas: el Run A (fine-tune completo sobre 5.455 prompts unicos locales, 1 epoca, batch 16, seq 512) obtuvo en holdout (n=1.091) una `task_acc` de 0,824, `route_acc` de 0,961 y top-3 de 0,999, pero con solo 2 de 24 modelos emitidos por la cabeza y un baseline mayoritario del 94,2%, por lo que el autor lo califica de memorizacion de etiquetas. El Run B combina los datos locales (5.993 filas) con un corpus privado agentico interno no redistribuido y usa backbone congelado. El hardware de entrenamiento fue un Apple M4 Max con 128 GB de memoria unificada, PyTorch 2.12.1, Transformers 5.13.0 y backend MPS.

## Capacidades

- Clasificacion de tarea del prompt en 8 categorias: code, reasoning, math, creative, vision, long-context, cheap-chat y general.
- Prediccion de una distribucion de enrutamiento sobre un catalogo de 28 modelos, decodificada segun los SLO del llamador (techo de coste, presupuesto de latencia, suelo de calidad).
- Emision de un embedding de caracteristicas por prompt para adaptacion personalizada online con bandits contextuales, sin reentrenamiento.
- Modo generativo con decodificacion restringida de una etiqueta de ruta unica para pasarelas texto-entrada/texto-salida.
- Capacidad multilingue limitada a ingles y chino (tag de idiomas `en, zh`).
- Ejecucion en dispositivo ("edge") con objetivos de latencia de <50 ms en CPU y <10 ms en Metal en Q4.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso ni vision generativa: su proposito es exclusivamente el enrutamiento.

## Casos de uso

- Puerta de seleccion de modelo en una pasarela LLM: el modelo se ejecuta delante de cada peticion y elige, en una sola pasada, cual de los 28 modelos del catalogo la atiende, aplicando el techo de coste y el presupuesto de latencia configurados.
- Reduccion de coste por peticion: al emitir una distribucion sobre modelos con distinto `cost_per_1k`, permite derivar peticiones simples (`cheap-chat`) a modelos economicos y reservar los de mayor coste para `code`, `math` o `reasoning`, con un objetivo de recompensa explicito `quality − λ·cost − μ·latency`.
- Enrutamiento en el borde (edge) y en dispositivo: con <50 ms en CPU y <10 ms en Metal en Q4 y apenas ~1,2 MB de cabezas sobre un backbone de 0,6B, es viable ejecutarlo localmente antes de hacer la llamada al modelo grande, por ejemplo en clientes de escritorio o gateways en la propia maquina.
- Personalizacion por usuario sin reentrenamiento: la cabeza de caracteristicas alimenta un bandit contextual que adapta las preferencias de ruta de cada usuario a partir del feedback acumulado.
- Clasificacion previa de prompts para observabilidad y estaticas: la cabeza de tarea etiqueta las peticiones entrantes para medir la mezcla de cargas (por ejemplo, porcentaje de code frente a general) y dimensionar el catalogo.
- Pasarelas que solo aceptan texto: el modo generativo con decodificacion restringida devuelve una unica etiqueta `<route .../>` con modelo y nivel (`fast`, `balanced`, `max`), integrable en gateways sin soporte de logits.
- Orquestacion de agentes: al clasificar los prompts de cada paso de un agente (por ejemplo, distinguir pasos de codigo de pasos de razonamiento) se puede asignar un modelo distinto por tipo de paso y acotar la latencia total.
- Generacion de datasets de routing: los pares (prompt, tarea, modelo servido) extraidos de registros de sesion permiten construir y evaluar el propio enrutador con metricas de accuracy y regret frente al oraculo (`make eval`).

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren unicamente a las cabezas de routing entrenadas sobre datos locales, no a benchmarks estandar de razonamiento o lenguaje, que no se han publicado.

| Metrica | Run A (fine-tune completo, holdout n=1.091) | Run B (backbone congelado, pesos publicados) |
|---|---|---|
| Task accuracy | 0,824 | no disponible |
| Route accuracy | 0,961 (baseline mayoritario 94,2%) | no disponible |
| Top-3 accuracy | 0,999 | no disponible |
| Modelos distintos emitidos | 2 de 24 | no disponible |
| Latencia objetivo | <50 ms CPU / <10 ms Metal en Q4 | no disponible |

Mejoras en MMLU, HumanEval, GSM8K u otros benchmarks estandar: no disponibles. La advertencia del propio autor es que la `route_acc` del Run A apenas supera el baseline mayoritario y refleja memorizacion de etiquetas (distribucion de datos: `claude-opus-4-8` con 94,6% de las filas, 19 modelos del catalogo sin filas; tareas: code 59,6%, general 24%, cheap_chat 8,5%, math 5,3%, reasoning 2,6%, long_context 0,07%, vision y creative 0%).

## Requisitos de hardware

- VRAM estimada: el backbone tiene 0,6B parametros (aprox. 2,4 GB en fp32, ~1,2 GB en fp16/bf16 y menos de 1 GB con cuantizacion Q4), mas ~1,2 MB de cabezas. Los pesos completos del Run A pesaban 2,4 GB.
- GPU recomendadas: el autor reporta entrenamiento y ejecucion en Apple Silicon (M4 Max, 128 GB de memoria unificada, backend MPS). No se especifican GPU NVIDIA de referencia para inferencia.
- Cabe en GPU de consumo: si, por el tamano de 0,6B; el autor no indica modelos concretos (RTX 4090, etc.) como medidos.
- Opciones de despliegue: libreria `transformers`; cuantizacion GGUF Q4_K_M y MLX mediante `make quantize`; etiqueta `endpoints_compatible`. No se menciona soporte explicito de vLLM, Ollama ni TGI.
- Latencia y throughput: objetivo declarado de <50 ms en CPU y <10 ms en Metal con Q4; no se publican medidas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hanzoai/zen-router | 0,6B (backbone) + ~1,2 MB cabezas | 32K | Clasificacion y routing de modelos | task_acc 0,824 y route_acc 0,961 en Run A; sin benchmarks estandar | Apache 2.0 | Hugging Face, marcado como experimental |
| zenlm/zen-router | no disponible | no disponible | Routing de modelos | no disponible | Apache 2.0 (modelo base) | Hugging Face (modelo maestro) |
| zenlm/zen-embedding-0.6B | 0,6B | no disponible | Embeddings | no disponible | Apache 2.0 | Hugging Face (backbone congelado) |

No se dispone de datos de otros enrutadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental: los pesos se conservan para reproducibilidad, pero el autor no garantiza el estado de produccion.
- Repo de 0 GB en Hugging Face: los pesos pueden no estar publicados de forma completa o utilizable en la pagina; verificar su descarga real antes de integrarlo.
- Sesgo severo de catalogo en los datos de entrenamiento: un solo modelo concentro el 94,6% de las filas y 19 modelos del catalogo tenian cero; la `route_acc` apenas supera el baseline mayoritario del 94,2% y la cabeza solo emitia 2 de 24 modelos, por lo que el enrutamiento hacia el resto del catalogo es poco fiable.
- El Run B anade un corpus interno privado (9,9B tokens, 2,3M muestras, mayoritariamente SFT sintetico de identidad e historial de git) no redistribuido, lo que impide reproducir su rendimiento y su composicion exacta.
- La etiqueta de calidad usada en entrenamiento es un proxy fijo (1.0) porque la calidad contrafactual de los modelos no ejecutados es inobservable, y la latencia se registro como 0 al no estar en los logs; el ajuste por recompensa depende, por tanto, de senales de coste relativamente fiables y de calidad no observada.
- Clasificacion de tarea realizada por una heuristica de palabras clave (`Heuristic::classify`) portada de `hanzo-router`, con las limitaciones inherentes de los clasificadores por reglas.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Riesgo de alucinacion y de clasificacion incorrecta en prompts fuera de la distribucion de entrenamiento (code y general son el 83,6% de las filas); el enrutamiento hacia tareas de vision, creative o long-context no esta respaldado por datos.
- Aunque la licencia es Apache 2.0 (permite uso comercial con atribucion y sin garantia), el estado experimental y la dependencia de un corpus privado son caveats importantes para despliegue en produccion.
- Requiere un backbone congelado concreto (`zenlm/zen-embedding-0.6B`) y una infraestructura de catalogo (`training/catalog.yaml`) para interpretar la salida del routing.

## Enlaces

- [Modelo en Hugging Face: hanzoai/zen-router](https://huggingface.co/hanzoai/zen-router)
- [Modelo maestro: zenlm/zen-router](https://huggingface.co/zenlm/zen-router)
- [Backbone: zenlm/zen-embedding-0.6B](https://huggingface.co/zenlm/zen-embedding-0.6B)
- [Coleccion Zen Router](https://huggingface.co/collections/zenlm/zen-router-model-selection)
- [Zen LM](https://zenlm.io)
- [Hanzo AI](https://hanzo.ai)
- Paper referenciado por el tag `arxiv:2403.12031` (autor no identificado en la informacion disponible)
