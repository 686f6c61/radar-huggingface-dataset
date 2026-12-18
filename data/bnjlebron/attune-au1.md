# bnjlebron/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental publicado por el usuario bnjlebron sobre el backbone Qwen4-35B-A3B-FP8 (arquitectura MoE con 56,82B de parametros totales, 40 capas de decoder, Hyper-Connections de 4 flujos y mezcla 3:1 de Gated DeltaNet y QSA). Sobre ese backbone el autor injerta una arquitectura propietaria denominada "cortical" que anade atencion vertical entre capas, bucle adaptativo de bloques, reentrada ejecutiva top-down y razonamiento latente continuo al estilo COCONUT, gobernados por un router de 110,84M de parametros (el 0,1951% del total).

El modelo se distribuye en dos formatos: pesos FP8 fusionados en 33 shards (60,166 GB) y un export GGUF v3 del router cortical (222,10 MB) pensado para un fork propio de llama.cpp. Su propuesta es que el propio modelo decida de forma autonoma la profundidad de computo, la iteracion y la terminacion, en lugar de usar parametros fijos de inferencia. La relevancia actual es doble: por un lado, explora tecnicas de computo adaptativo y razonamiento latente aplicadas a un MoE grande; por otro, su model card reporta inyeccion de conocimiento posterior al corte mediante filas dispersas de "Engram" en la tabla PLE de la capa 1, con un coste declarado de 44 MB modificados.

La licencia es Apache 2.0 y el unico idioma declarado es ingles. El modelo es experimental, con evaluaciones publicadas por el propio autor y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 40 capas de decoder, Hyper-Connections de 4 flujos, mezcla 3:1 de Gated DeltaNet y QSA; router cortical adicional con atencion vertical entre capas, bucle por bloques, reentrada top-down y razonamiento latente continuo |
| Parametros totales | 56,82B (35B de backbone MoE + 20,5B de tabla PLE Engram en capa 1); router cortical: 110,84M (0,1951%) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (pesos fusionados), UD-Q6_K_XL y Q8_0 (GGUF); export GGUF v3 del router cortical |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, 33 shards, 60,166 GB) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone es Qwen4-35B-A3B, un MoE con 40 capas de decoder, Hyper-Connections de 4 flujos y una mezcla 3:1 entre Gated DeltaNet y QSA. El autor describe 56,82B de parametros totales repartidos entre 35B del backbone y 20,5B de una tabla PLE Engram en la capa 1. Sobre esa base se fusionan en BF16 sin perdida un adaptador `optout_rsi_adapter` (250 proyecciones r=16), 6 tensores de puerta PLE de capa 1 y 15.453 filas dispersas de Engram posteriores a 2025, ajustadas con un desplazamiento exacto de escala potencia de 2 (4x) sin entradas recortadas.

El componente diferenciador es `CorticalRouterSuite v2`, con 110,84M de parametros entrenados en vivo sobre el GGUF UD-Q6_K_XL. Comprende cuatro primitivas: atencion vertical entre capas (88,25M), donde los hubs QSA de las capas 3, 7, ..., 39 atienden hacia capas ancla anteriores incluida la tabla PLE Engram; bucle adaptativo por bloque (12,61M), con controladores de parada aprendidos que repiten los bloques [12..15], [20..23] y [28..31] de 1 a K veces con caches KV/DeltaNet por iteracion; reentrada ejecutiva top-down (8,40M), donde el estado de la capa 39 calcula una puerta de reentrada y proyecta retroalimentacion hacia [16, 19, 27]; y razonamiento latente continuo (1,58M, estilo COCONUT), que recircula estados ocultos ejecutivos de 2048 dimensiones normalizados hacia `inputs_embeds` durante 0 a K pasos silenciosos.

Existe un perfil por defecto `deep_focus` con parametros de temperatura y precision concretos (`depth_temp=0.65`, +0.35 de precision PLE en capas 0 y 1, +0.35/+0.40 de bucle y continuacion latente, 0.04 de exploracion asociativa en z_1..z_{K-1}), y un perfil `standard` que restaura el enrutamiento base con invariancia de 0,00000000. El autor publica un fork de llama.cpp en C++17 con paridad verificada de 0,000000 frente a PyTorch y ejecucion end-to-end de pasos latentes continuos.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso y computo adaptativo controlado por puertas aprendidas.
- Razonamiento latente continuo: pasos silenciosos en espacio latente sin colapso a tokens discretos, con controlador de parada aprendido.
- Bucle profundo por bloques y reentrada top-down autonoma: el modelo decide cuantas iteraciones hacer segun la dificultad de la peticion.
- Atencion vertical entre capas que permite a las capas superiores consultar representaciones de capas ancla inferiores.
- Terminacion autonoma mediante una puerta de opt-out de un token (`<|im_end|>`).
- Inyeccion de conocimiento posterior a 2025 mediante filas dispersas de Engram en la capa 1.
- Soporte de tool calling y function calling: no disponible (no se declara en la informacion proporcionada).
- Capacidades de vision: el tag de pipeline es `image-text-to-text`, pero la model card no detalla capacidades visuales concretas.
- Capacidades de audio: no disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Estimacion de esfuerzo y riesgos en proyectos de sistemas: el modelo se usa para analizar especificaciones tecnicas y devolver estimaciones de tiempo de trabajo y riesgos clave, aprovechando la calibracion de work-time declarada en el adaptador y el enrutamiento adaptativo que profundiza el computo en peticiones dificiles.
- Generacion de codigo de sistemas en sesiones largas: el autor reporta evaluacion en codigo de sistemas de mas de 10 horas; el bucle adaptativo y el razonamiento latente permiten mantener computo extra en tareas de implementacion complejas sin cambiar la configuracion de inferencia.
- Consulta de conocimiento posterior al corte: con las filas de Engram inyectadas, el modelo responde sobre hechos de 2025-2026 que el backbone base no conoce, util en asistentes internos que necesitan informacion reciente sin reentrenar el backbone.
- Investigacion en computo adaptativo: sirve como banco de pruebas para estudiar enrutamiento dinamico, bucle de capas y razonamiento latente sobre un MoE de 56,82B, con perfil `standard` para comparaciones exactas contra la linea base.
- Despliegue en llama.cpp con el fork incluido: el export GGUF del router cortical y el fork C++17 permiten ejecutar el modelo completo con pasos latentes continuos en entornos de inferencia local o servidor.
- Analisis de RFC y prosa tecnica fuera de distribucion: la model card menciona evaluacion sobre RFCs en prosa OOD, lo que lo hace apto para revision de documentos tecnicos largos en ingles.
- Control de terminacion en pipelines automatizados: la puerta de opt-out de un token permite que el modelo senale cuando debe detenerse una generacion, util en agentes con bucles de generacion.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor, sobre el modelo cuantizado UD-Q6_K_XL en una A100-SXM4-80GB con 40,14 GB de VRAM pico. No hay validacion independiente.

Verificacion en vivo del router cortical v2:

| Metrica | UD-Q6_K_XL base (step 0) | + CorticalRouterSuite v2 (48 pasos) | Observacion |
|---|---:|---:|---|
| Identidad step-0 (standard / latente) | 0,00000000 / 0,06250000 | Verificado exacto | 0,0625 = 1 ULP BF16 en GEMM de fila unica |
| NLL en hechos post-2025 held-out | 0,6389 | 0,1219 | -0,5171 nats (caida de 5,2x) |
| NLL en work-time held-out | 0,1156 | 0,2100 | +0,0944 nats (deriva por lote pequeno) |
| NLL en Attune RSI held-out | 2,6458 | 3,1185 | +0,4727 nats (sobreajuste con 24 trazas, lr=3e-4) |
| Reentrada top-down emergente (facil vs dificil) | - | 16,24% vs 49,36% | 3,04x mayor en peticiones dificiles sin etiquetas |
| Bucle [28..31] emergente (facil vs dificil) | - | 1,67 vs 1,81 iteraciones | Mas bucle en especificaciones multihora |

Inyeccion de hechos post-corte (octubre 2025 a octubre 2026) con Engram disperso:

| Variante | Backbone modificado | Engram modificado | Hechos 2025-26 directos | Parafrasis no vistas | Retencion pre-corte | Deriva NLL Attune RSI |
|---|---:|---:|---:|---:|---:|---:|
| Base UD-Q6_K_XL | 0% | 0% | 0,0% | 5,0% | 91,7% | +0,0000 |
| Solo Engram (3,89 MB) | 0% | 0,00966% | 45,0% (100% novedoso) | 35,0% | 91,7% | +0,0033 |
| Engram + PLE capa 1 (44 MB) | 0% | 0,00966% | 100,0% | 100,0% | 91,7% | +0,0268 (41x menor que LoRA) |
| Control solo LoRA (r=4) | 0,0081% | 0% | 100,0% | 95,0% | 91,7% | +1,1040 |

La tercera seccion de evaluaciones (work-time, RFC en prosa OOD, opt-out y codigo de sistemas de 10h+) aparece truncada en la informacion proporcionada, por lo que no se incluyen sus cifras.

## Requisitos de hardware

- VRAM estimada: 40,14 GB pico reportados por el autor para el modelo UD-Q6_K_XL completo con el router cortical en una A100-SXM4-80GB.
- GPU recomendadas: A100-SXM4-80GB (configuracion verificada por el autor). Para FP8 completo (60,166 GB de pesos) se necesita una GPU con al menos 80 GB de VRAM o descarga por capas.
- GPU de consumo: no hay datos del autor; con cuantizacion Q6_K_XL el peso ronda los 40 GB, lo que excede GPUs de consumo de 24 GB. No hay confirmacion de ejecucion en RTX 4090 u otras consumer.
- Despliegue: transformers con la libreria `attune_au1` (modos `fp8` y `q6`), y llama.cpp mediante el fork del autor (`legobele/llama.cpp`, rama `attune-au1`) con el export GGUF del router cortical. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune-Au1 (este) | 56,82B totales / 3B activos | No disponible | Datos solo del autor (ver seccion de benchmarks) | Apache 2.0 | Hugging Face, 220 descargas |
| Qwen4-35B-A3B-FP8 (modelo base) | 35B MoE | No disponible | Linea base de las evaluaciones del autor | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B MoE | No disponible | No disponible | No disponible en la informacion | Hugging Face (unsloth) |

No se dispone de datos de benchmarks independientes para establecer una comparativa de rendimiento con alternativas de la misma categoria. Las unicas referencias disponibles son el modelo base y su cuantizacion GGUF, sobre los que el autor mide las mejoras y derivas descritas arriba.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como experimental y las evaluaciones son propias, sin replicacion independiente.
- Sobreajuste declarado: la NLL en Attune RSI empeora +0,4727 nats tras el entrenamiento del router (24 trazas con lr=3e-4), y la NLL de work-time empeora +0,0944 nats por deriva de lote pequeno.
- Solo ingles: el unico idioma declarado es `en`; no hay evaluacion multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin medirla.
- Riesgo de alucinacion: no hay datos de evaluacion de factualidad general; la inyeccion de Engram se evalua solo en conjuntos pequenos del autor (100% directo y 100% parafrasis en su propio test).
- Dependencia de codigo propietario: requiere la libreria `attune_au1` o el fork de llama.cpp del autor; la paridad con el ecosistema estandar de llama.cpp solo esta verificada por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia, no disponible en la informacion proporcionada, que conviene verificar antes de uso comercial.
- Capacidades visuales inciertas: el tag `image-text-to-text` sugiere soporte de imagen, pero la model card no documenta su alcance ni calidad.
- Perfil por defecto no determinista: `deep_focus` altera el enrutamiento respecto a la linea base; para reproducibilidad exacta hay que activar el perfil `standard`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bnjlebron/Attune-Au1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantizacion GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork de llama.cpp (rama attune-au1): https://github.com/legobele/llama.cpp/tree/attune-au1
- Logs de evaluacion: `evals/attune_au1_evals.json` (dentro del repositorio del modelo)
- Parche del fork: `llama_cpp_fork/` (dentro del repositorio del modelo)
