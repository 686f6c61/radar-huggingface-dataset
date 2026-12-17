# naughtyrabbit/Qwen3-4B-Ocyroe-NonThinking-b16

## Resumen

Qwen3-4B-Ocyroe-NonThinking-b16 es un modelo borrador (*draft model*) para decodificacion especulativa basada en arboles, disenado para acelerar la inferencia de `Qwen/Qwen3-4B` en modo no-thinking. Lo desarrolla el usuario naughtyrabbit dentro del proyecto Ocyroe, presentado en el articulo arXiv:2612.26162 (*Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding*). No es un modelo de proposito general, sino un componente auxiliar que propone multiples tokens candidatos por paso para que el modelo objetivo los verifique en paralelo.

El modelo parte de una backbone Qwen3 de 5 capas con 588,25 millones de parametros en BF16 (1,18 GB) y una cabeza dual DominoTree: una cabeza base de tokens y una cabeza GRU condicional de camino (`gru_hidden_dim=1024`, `emb_dim=256`). Se inicializa desde `Huang2020/Qwen3-4B-Domino-b16` y se destila a partir de distribuciones objetivo suaves sobre trayectorias completas en modo no-thinking (49.833 trayectorias de entrenamiento y 1.995 de validacion).

Su relevancia radica en el rendimiento medido: en una unica H100 con temperatura 1,0 y concurrencia 1, alcanza 909,2 tok/s en MATH-500 (3,92x frente a decodificacion autoregresiva, con longitud aceptada media de 8,67 tokens) y 748,3 tok/s en LiveCodeBench v6 (3,28x). Esta pensado exclusivamente para trafico no-thinking; para trafico mixto o con razonamiento extendido el autor recomienda la variante `Qwen3-4B-Ocyroe-b16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 de 5 capas con cabeza dual DominoTree (cabeza base de tokens + cabeza GRU condicional de camino) |
| Parametros totales | 588,25 M (588.250.368 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un borrador de 5 capas derivado de Qwen3, inicializado desde `Huang2020/Qwen3-4B-Domino-b16`. Sobre esa backbone monta la arquitectura DominoTree de doble cabeza: una cabeza estandar de prediccion de tokens y una cabeza GRU que modela la probabilidad condicional de cada camino del arbol de borradores (`gru_hidden_dim=1024`, `emb_dim=256`). El presupuesto de arbol por defecto es de 32 nodos con `block_size=16`, lo que permite proponer arboles de hasta 16 tokens por paso de verificacion.

El entrenamiento es una destilacion desde el modelo objetivo `Qwen/Qwen3-4B` sobre distribuciones objetivo suaves a lo largo de trayectorias completas en modo no-thinking, con supervision conjunta sobre la cabeza base y la cabeza GRU condicional. El corpus consta de 49.833 trayectorias de entrenamiento y 1.995 de validacion. El checkpoint seleccionado es el paso 18.500, con `val_advance=7,60` y `val_kl=1,00`. La innovacion principal es el aprendizaje y verificacion de arboles de borradores para decodificacion especulativa de horizonte largo, integrado con SGLang.

## Capacidades

- Generacion de borradores especulativos en arbol para verificar contra `Qwen/Qwen3-4B` en modo no-thinking.
- Propuesta de multiples tokens por paso (hasta 16 por bloque, arbol de 32 nodos por defecto) con verificacion paralela en el modelo objetivo.
- Cabeza GRU condicional de camino para puntuar la probabilidad de cada rama del arbol de borradores.
- Integracion con SGLang como motor de inferencia.
- No es un modelo de chat ni de generacion autonoma: no debe usarse como modelo principal.
- No soporta modo thinking; para trafico con razonamiento o mixto existe la variante `Qwen3-4B-Ocyroe-b16`.
- No dispone de tool calling, vision, audio ni capacidades de agente propias; hereda el comportamiento del modelo objetivo al que acelera.

## Casos de uso

- Servicio de inferencia de Qwen3-4B en produccion: desplegar el modelo objetivo con SGLang y este borrador como draft permite multiplicar por 2,5-3,9 el throughput en cargas no-thinking, reduciendo coste por token en GPUs H100.
- Razonamiento matematico de baja latencia: en MATH-500 el sistema alcanza 909,2 tok/s con longitud aceptada de 8,67 tokens, adecuado para asistentes de resolucion de problemas donde el usuario espera respuestas casi instantaneas.
- Generacion de codigo en pipelines de CI/CD: con 748,3 tok/s en LiveCodeBench v6 y 507,4 tok/s en SWE-bench (replay), acelera tareas de autocompletado, generacion de tests y revision de parches en modo no-thinking.
- Evaluacion de modelos a gran escala: reduce el tiempo de ejecucion de benchmarks como AIME 2024/2025 o GPQA-Diamond (580,6 tok/s, 2,52x) al acelerar la generacion sin cambiar las salidas verificadas del modelo objetivo.
- Chat de atencion al cliente con respuestas directas: para conversaciones multi-turno sin razonamiento extendido, el borrador mantiene la calidad del objetivo (la verificacion garantiza la distribucion del modelo base) mientras reduce la latencia percibida.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar tecnicas de draft-tree frente a DSpark u otros metodos, con codigo y configuraciones publicadas en el repositorio Ocyroe.

## Benchmarks y rendimiento

Evaluacion en una unica H100, modo no-thinking, temperatura 1,0, concurrencia 1:

| Benchmark | Throughput (tok/s) | Speedup vs. AR | Speedup vs. DSpark | Longitud aceptada (τ) |
|---|---:|---:|---:|---:|
| MATH-500 | 909,2 | 3,92x | 1,11x | 8,67 |
| AIME 2024 | 723,7 | 3,20x | 1,25x | 6,82 |
| AIME 2025 | 725,9 | 3,21x | 1,03x | 6,84 |
| GPQA-Diamond | 580,6 | 2,52x | 1,25x | 5,63 |
| LiveCodeBench v6 | 748,3 | 3,28x | 1,94x | 7,06 |
| SWE-bench (replay) | 507,4 | 2,74x | 1,58x | 5,89 |

Comparativa dentro de la familia Ocyroe (MATH-500, H100, T=1):

| Modelo | Objetivo | Modo | Parametros | Rendimiento |
|---|---|---|---:|---|
| Qwen3-4B-Ocyroe-b16 | Qwen3-4B | Thinking | 588 M | 644,3 tok/s (2,89x AR, τ=6,41) |
| Qwen3-4B-Ocyroe-NonThinking-b16 | Qwen3-4B | Non-thinking | 588 M | 909,2 tok/s (3,92x AR, τ=8,67) |
| Qwen3-8B-Ocyroe-b16 | Qwen3-8B | Thinking | 1,10 B | 524,0 tok/s (3,58x AR, τ=6,46) |
| Qwen3-14B-Ocyroe-b16 | Qwen3-14B | Thinking | 1,84 B | 361,5 tok/s (4,12x AR, τ=6,48) |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,2 GB en BF16 (1,18 GB de pesos), mas el estado del arbol de borradores y buffers de inferencia.
- VRAM total del sistema: la del modelo objetivo Qwen3-4B (aproximadamente 8 GB en BF16) mas el borrador; el rendimiento publicado se midio en una H100.
- GPU recomendadas: H100 para las cifras de la model card; cualquier GPU con capacidad suficiente para Qwen3-4B en BF16 (A100 40/80 GB, L40S) deberia funcionar, aunque no hay datos publicados de throughput en esas tarjetas.
- GPU de consumo: cabe en tarjetas consumer de 16-24 GB (RTX 4090, RTX 3090) ejecutando el objetivo en BF16 o cuantizado, pero no se han publicado mediciones en ese escenario.
- Opciones de despliegue: SGLang (soporte oficial via el repositorio Ocyroe); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 909,2 tok/s en MATH-500 y 507,4 tok/s en SWE-bench (replay) sobre una H100 en modo no-thinking; no hay datos para otros tamanos de lote o concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Throughput MATH-500 (H100) | Speedup vs. AR | Licencia |
|---|---:|---|---:|---:|---|
| Qwen3-4B-Ocyroe-NonThinking-b16 | 588 M | Non-thinking | 909,2 tok/s | 3,92x | Apache-2.0 |
| Qwen3-4B-Ocyroe-b16 | 588 M | Thinking | 644,3 tok/s | 2,89x | Apache-2.0 |
| Qwen3-8B-Ocyroe-b16 | 1,10 B | Thinking | 524,0 tok/s | 3,58x | Apache-2.0 |
| Qwen3-14B-Ocyroe-b16 | 1,84 B | Thinking | 361,5 tok/s | 4,12x | Apache-2.0 |

Frente a DSpark, el metodo de decodificacion especulativa comparado en la model card, este borrador obtiene entre 1,03x y 1,94x de mejora segun el benchmark. No se proporcionan datos de otros borradores (por ejemplo, EAGLE o Medusa) en la informacion disponible.

## Limitaciones y advertencias

- Uso restringido a modo no-thinking: en trafico con razonamiento extendido o mixto el autor recomienda explicitamente `Qwen3-4B-Ocyroe-b16`; usar este borrador en ese escenario degradara la tasa de aceptacion.
- No es un modelo autonomo: no debe desplegarse como modelo de chat ni de generacion; solo funciona emparejado con `Qwen/Qwen3-4B` y con el runtime Ocyroe/SGLang.
- Requiere `custom_code`: la carga exige confiar en codigo remoto del repositorio, lo que implica un riesgo de seguridad en entornos de produccion.
- Longitud de contexto e idiomas no documentados en la model card; no hay garantias publicadas sobre comportamiento multilingue del borrador.
- Los benchmarks se midieron con temperatura 1,0 y concurrencia 1 en una H100; el rendimiento en otros regimenes de carga, temperaturas o GPUs no esta documentado.
- Riesgo de alucinacion: al ser un borrador verificado por el modelo objetivo, las salidas finales mantienen la distribucion del objetivo, pero el borrador puede proponer tokens de baja calidad que reducen la longitud aceptada y, por tanto, el speedup.
- Sin datos de sesgos; al heredar el comportamiento de Qwen3-4B, los sesgos del modelo objetivo se trasladan a las salidas verificadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-NonThinking-b16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante thinking: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-b16
- Inicializacion DominoTree: https://huggingface.co/Huang2020/Qwen3-4B-Domino-b16
- Coleccion Ocyroe: https://huggingface.co/collections/naughtyrabbit/ocyroe-6b222710b5da0b60e4f001a9
- Codigo y documentacion: https://github.com/hzeng2000/Ocyroe
- Articulo: https://arxiv.org/abs/2612.26162
