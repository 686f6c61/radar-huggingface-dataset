# Lanilen/Inkling-2-Mini-Expert-Predictor

## Resumen

Inkling-2-Mini-Expert-Predictor es un componente auxiliar, no un modelo de lenguaje, desarrollado por el usuario Lanilen. Se trata de un predictor de enrutamiento de expertos diseñado especificamente para el modelo thinkingmachines/Inkling-2-Mini, un transformer MoE de 26.4B parametros totales del que aproximadamente 24.5B corresponden a expertos. El predictor decide que expertos conviene mantener en VRAM cuando la GPU no puede albergarlos todos, permitiendo que un motor de inferencia los descarte a RAM del sistema y los recambie de forma anticipada.

El problema que resuelve es el coste de los fallos de cache en escenarios de offloading de expertos. Cada experto que no esta en VRAM obliga a computar en CPU, lo que penaliza fuertemente el throughput. El predictor estima, para cada una de las 24 capas MoE, la frecuencia con la que cada uno de los 128 expertos enrutados sera seleccionado en los proximos 128 tokens, de modo que la cache pueda priorizar las subidas a GPU dentro de su presupuesto de ancho de banda.

Es relevante porque permite ejecutar un modelo de 26.4B parametros con enrutamiento disperso en tarjetas consumer de 12 GB, como una RTX 4070 Ti, manteniendo un subconjunto caliente de expertos en memoria de video. El predictor ocupa apenas 17.3 MiB en float32 (mas 7.6 MiB del fichero de arranque) y funciona exclusivamente con el fork Polaris de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas (768 → 128, GELU) con gating dinamico de mapas condicionado por entrada y cabeza residual de bajo rango (rank 128); formato `moe_predictor.version 2` |
| Parametros totales | no disponible (fichero principal de 17.3 MiB en float32) |
| Parametros activos | no aplica (no es un modelo generativo) |
| Longitud de contexto | no aplica; horizonte de prediccion H=128 tokens |
| Tipos de cuantizacion | no aplica; pesos en float32 |
| Idiomas soportados | no disponible (el modelo base Inkling-2-Mini no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor con `general.architecture` = `moe-predictor`, extension `.moepred`) |

## Arquitectura y entrenamiento

El predictor consume el estado oculto del modelo en el token mas reciente (las entradas de las capas 8 y 16 en su primera pasada, 2 × 2304 floats), nueve mapas de conteo de selecciones previas con distintos decaimientos (vida media 64 y 512 sobre todos los tokens, la conversacion, el prompt del turno actual, la respuesta anterior, la respuesta en curso entera y con vidas medias 32 y 8, y un prior fijo), estadisticas resumen de esos mapas (masa logaritmica de tokens, flags de no vacio, entropia normalizada por mapa y 8 solapamientos de Bhattacharyya por pares) y una proyeccion compartida de rango 64 sobre el enrutamiento cruzado entre expertos. Tambien incorpora la posicion dentro de la respuesta en 13 buckets (de 0 a 1024 tokens).

La version 7 se entreno sobre 718 trazas de enrutamiento extraidas del GGUF `Q8_0` de ggml-org, con un horizonte unico H=128 que segun el autor supera al dual (128, 512) en el enrutamiento de 128 expertos de Inkling 2 Mini. El fichero de arranque predice a partir del texto del turno y los conteos previos al prompt, de modo que los expertos se suben mientras el prompt se computa. Una prediccion tarda 0.64 ms en un Intel 14600KF, 0.76 ms en un Threadripper 1920X y aproximadamente 1.5 ms en GPU Vulkan.

## Capacidades

- Prediccion de frecuencia de seleccion de expertos por capa y horizonte de 128 tokens para el modelo Inkling-2-Mini.
- Generacion de mapas de prioridad para el gestor de cache "hot spare" del fork Polaris de llama.cpp.
- Ejecucion periodica cada 16 tokens generados y al inicio de cada respuesta.
- Prediccion de arranque a partir del texto del turno antes de ejecutar el prompt.
- No genera texto, no razona, no responde a prompts y no puede ejecutarse de forma autonoma.
- No soporta tool calling, agentes ni capacidades multilingues por si mismo.
- Compatible unicamente con peticiones que pasen por la plantilla de chat del modelo base.

## Casos de uso

- Despliegue de Inkling-2-Mini en GPU consumer de 12 GB: el predictor permite mantener en VRAM los expertos mas probables y computar el resto en CPU, habilitando un modelo de 26.4B en una RTX 4070 Ti con 8000 MiB de cache caliente.
- Servicio de chat multi-turno en local: al integrarse con el endpoint `/v1/chat/completions` de llama-server, reduce los fallos de cache en conversaciones donde el enrutamiento tiende a estabilizarse por turno.
- Inferencia por lotes en estaciones con GPU limitada: el fichero de arranque precarga expertos mientras se computa el prompt, lo que amortigua la latencia inicial en peticiones largas.
- Investigacion sobre offloading de MoE: sirve como caso de estudio reproducible de prediccion de enrutamiento con metricas publicadas (tiempos de 0.64 a 1.5 ms por prediccion).
- Optimizacion de pipelines de generacion larga: al reejecutarse cada 16 tokens, mantiene actualizada la cache en respuestas extensas con decaimientos ajustados a la ventana reciente.
- Evaluacion comparativa de estrategias de cache: los vectores de prueba incluidos (`checks/pred-v7.vec`, `checks/start-v7.vec`) permiten validar la implementacion de un motor frente a las salidas de referencia en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. Los unicos datos de rendimiento son los tiempos de inferencia del propio predictor:

| Plataforma | Tiempo por prediccion |
|---|---|
| Intel 14600KF (CPU) | 0.64 ms |
| Threadripper 1920X (CPU) | 0.76 ms |
| GPU Vulkan | ~1.5 ms |

## Requisitos de hardware

- VRAM: el predictor no requiere VRAM propia significativa; su funcion es gestionar la VRAM del modelo base. El escenario medido usa 8000 MiB de cache caliente en una RTX 4070 Ti de 12 GB.
- GPU recomendadas: RTX 4070 Ti (12 GB) como caso validado; cualquier GPU con soporte del fork Polaris y suficiente VRAM para el subconjunto caliente de expertos.
- Cabe en GPU consumer: si, siempre que se use una tarjeta con al menos 12 GB para el escenario documentado; el modelo base completo no cabe en consumer y depende del offloading.
- Opciones de despliegue: exclusivamente el fork Polaris de llama.cpp (rama `polaris`, build del 2026-12-03 o posterior), con los flags `--moe-cache-predictor` y `--moe-cache-predictor-start`. No funciona con llama.cpp upstream, Ollama, LM Studio ni otros motores.
- Latencia y throughput: el predictor anade entre 0.64 y 1.5 ms por prediccion, ejecutada cada 16 tokens; el throughput global depende del modelo base y de la tasa de fallos de cache.

## Comparativa con modelos similares

| Predictor | Modelo objetivo | Arquitectura | Tamano | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Inkling-2-Mini-Expert-Predictor v7 | Inkling-2-Mini (26.4B MoE, 128 expertos, 8 por token) | MLP 2 capas con gating dinamico y cabeza residual rank 128 | 17.3 MiB + 7.6 MiB | MIT | Fork Polaris de llama.cpp |
| Versiones anteriores del mismo predictor (v5 y previas) | Inkling-2-Mini | no disponible | no disponible | MIT | Builds de Polaris anteriores al 2026-12-03 |
| Predictores de enrutamiento para otros MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre predictores equivalentes para otros modelos MoE en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no puede fusionarse, afinarse ni ejecutarse de forma independiente.
- Solo funciona con el modelo Inkling-2-Mini; no es compatible con Inkling 2 ni con ningun otro modelo.
- Solo funciona con el fork Polaris de llama.cpp en builds del 2026-12-03 o posteriores; versiones anteriores y motores alternativos no lo soportan.
- Disenado para peticiones con plantilla de chat; en completado crudo (`llama-completion -no-cnv` o `/completion`) debe omitirse el flag `--moe-cache-predictor`.
- El fichero nombra las 24 capas fisicas del modelo, no los 48 slots de cache de las tres pasadas; un fichero hecho para slots es ignorado por la cache.
- Los pesos estan en float32 y el formato es propietario del fork (`.moepred` sobre GGUF), lo que limita la portabilidad.
- Entrenado sobre 718 trazas de un unico GGUF `Q8_0`; el comportamiento con otras cuantizaciones se midio con `UD-Q4_K_XL` y `Q4_K_M`, pero no se documentan sesgos ni tasas de acierto.
- Sin datos publicados sobre sesgos, alucinacion o rendimiento multilingue, ya que el predictor no produce contenido linguistico.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque la dependencia del fork Polaris condiciona el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/Inkling-2-Mini-Expert-Predictor
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- GGUF alternativo: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Fork Polaris de llama.cpp: https://github.com/Lanilen/llama.cpp
- Codigo del formato: https://github.com/Lanilen/llama.cpp/blob/polaris/src/llama-moe-predictor.cpp
- Documentacion del modelo en el fork: https://github.com/Lanilen/llama.cpp/blob/polaris/docs/inkling2-mini.md
