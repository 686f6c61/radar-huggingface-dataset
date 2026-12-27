# levossadtchi/HTLM-B-Base-8K-Clean

## Resumen

HTLM-B-Base-8K-Clean es un modelo de lenguaje de tipo decoder-only con arquitectura Qwen3 exportada a formato Hugging Face, desarrollado por el usuario levossadtchi y publicado a mediados de diciembre de 2026. Cuenta con 125.856.512 parametros y una ventana de contexto de 8K tokens (segun la denominacion "8K" del repositorio), orientado a la generacion de texto autoregresiva sobre un corpus fijo de evaluacion de 902.467 tokens repartidos en nueve generos.

El modelo destaca mas por su proceso de entrenamiento documentado que por una capacidad puntera: el run completo consumio 126.000.000.000 posiciones en una unica pasada sobre la release fijada, con 480.652 pasos y 1.303 snapshots publicados con sus evaluaciones y estados completos (`resume.pt` incluye pesos, estado de Adam, momentos de Muon y generadores aleatorios). Es relevante para desarrolladores e investigadores que necesitan modelos pequenos con trazabilidad completa de entrenamiento, recetas reproducibles y evaluaciones por genero detalladas.

El checkpoint final alcanza 1,08349 bits por byte (BPB) en el conjunto de evaluacion fijo, el mejor del run en 1,07979 BPB en el paso 478.000. El repositorio pesa 1.366,1 GB, lo que indica que incluye todos los snapshots y estados intermedios, no solo los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, exportado con arquitectura Qwen3 |
| Parametros totales | 125.856.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8K tokens (por denominacion del modelo) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/FP32 en el export; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | formato Hugging Face (safetensors via exportador); incluye `resume.pt` con estados de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura Qwen3 en la exportacion final a Hugging Face, con 125.856.512 parametros. El entrenamiento partio de una inicializacion limpia con semilla 19 y contexto completo intercalado desde la posicion cero. La receta se fijo en el commit `02e9ada52aa124b8a07d8ba314bbd924d137bd42` antes de la inicializacion, sin reutilizar pesos del run anterior (que termino en el paso 99.000 en su propio repositorio).

El run final completo 480.652 pasos y 126.000.000.000 posiciones en una sola pasada sobre la release fijada, terminando el 22 de diciembre de 2026 con codigo de salida 0. El optimizador combino Muon (lr 0.01) y Adam (lr 0.0006) tras 1.000 pasos de warmup, con fase estable hasta el paso 432.587 y decaimiento coseno al 10 % del pico en los ultimos 48.065 pasos. La evaluacion se mantuvo en 1,23-1,24 BPB durante la fase estable y bajo hasta 1,08 en el decaimiento. A partir del snapshot posterior al paso 3.900, la evaluacion paso a ejecutarse de forma asincrona en Apple Metal (BF16) sin alterar optimizador, planificador ni orden de datos.

La exportacion verifico errores maximos de logit de 8,8·10⁻⁶, de KV-cache de 8,1·10⁻⁶, y concordancia con el modelo de entrenamiento de +4,0·10⁻⁶ BPB en float32 y +6,6·10⁻⁵ en bfloat16. Posteriormente se publico una bifurcacion de datos de tres ramas de dos mil millones de tokens cada una en HTLM-B-Base-8K-Fork.

## Capacidades

- Generacion de texto autoregresiva en modo greedy verificado durante la exportacion.
- Modelado de lenguaje sobre nueve generos del corpus de evaluacion: legislacion, conversacion, codigo, ciencia, documentos tecnicos, periodismo, referencia, libros y matematicas formales.
- Capacidades multilingues: no disponibles; la model card no documenta idiomas y menciona una categoria "reference-ru" excluida del parent filtrado, pero no confirma cobertura multilingue.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en metodos de entrenamiento de LLM: el modelo publica 1.303 snapshots con evaluaciones y estados completos (`resume.pt`), lo que permite estudiar la dinamica de convergencia, el efecto del planificador de learning rate (Muon + Adam) y la evolucion del BPB por genero paso a paso.
- Reproducibilidad y auditoria de runs: la receta esta fijada en un commit concreto y cada evaluacion usa el mismo corpus de 902.467 tokens, lo que lo hace adecuado para validar pipelines de entrenamiento y comparar recetas bajo condiciones controladas.
- Generacion de codigo basica: el genero "code" obtiene 0,932 BPB, uno de los mejores resultados del modelo por genero, por lo que puede usarse en tareas sencillas de autocompletado o generacion de fragmentos dentro de entornos con recursos muy limitados.
- Prototipado de aplicaciones de conversacion: el genero "conversation" alcanza 0,877 BPB, adecuado para experimentos de dialogo multi-turno acotados a 8K tokens de contexto en entornos de desarrollo o investigacion.
- Evaluacion comparativa de modelos pequenos: el BPB por genero permite situar el modelo frente a referencias publicas (Mantis-50M-Base, GPT-X3-150M, GPT-X2.5-135M, QED-75M) en tareas de modelado de lenguaje.
- Base para fine-tuning o mid-training: el proyecto ya explora esta via con HTLM-B-Base-8K-Fork (bifurcacion de tres ramas de 2.000 millones de tokens), que alcanzo 0,99574 BPB con una mezcla 70 % mid-training y 30 % pre-training.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Loss (snapshot final, paso 480.652) | 2,85817 |
| Perplejidad | 17,430 |
| Bits por byte (BPB) fijo, BF16 | 1,08349 |
| BPB fijo, float32 | 1,08340 |
| Mejor punto del run | 1,07979 BPB (paso 478.000) |
| BPB legislacion | 0,876 |
| BPB conversacion | 0,877 |
| BPB codigo | 0,932 |
| BPB ciencia | 1,037 |
| BPB documentos tecnicos | 1,054 |
| BPB periodismo | 1,138 |
| BPB referencia | 1,184 |
| BPB libros | 1,356 |
| BPB matematicas formales | 1,458 |

Comparativa con referencias publicas (mismo corpus de evaluacion): por delante de Mantis-50M-Base y por detras de las otras nueve referencias; las mas cercanas son GPT-X3-150M (+0,046 BPB) y GPT-X2.5-135M (+0,080 BPB). El predecesor QED-75M se situa en 1,45625 BPB. Los benchmarks clasicos (MMLU, HumanEval, GSM8K) no estan publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 125,9 millones de parametros, en BF16 los pesos ocupan aproximadamente 252 MB y en FP32 unos 504 MB, a lo que hay que sumar la cache KV para 8K tokens.
- GPU recomendadas: no se documentan GPU concretas para inferencia; el entrenamiento completo se ejecuto con el evaluador en la GPU de entrenamiento hasta el paso 3.900 y despues en Apple Metal (BF16), sin especificar modelo de GPU de entrenamiento.
- Cabe en GPU de consumo: si, por tamano de pesos (del orden de cientos de MB), aunque no se indican modelos concretos.
- Opciones de despliegue: exportacion a formato Hugging Face con arquitectura Qwen3, compatible con librerias del ecosistema Transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo ocupa 1.366,1 GB por los 1.303 snapshots y estados de entrenamiento; no se indica el tamano del solo snapshot final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB en conjunto fijo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTLM-B-Base-8K-Clean | 125.856.512 | 8K | 1,08349 | no disponible | Hugging Face (repo de 1.366,1 GB, 0 descargas, 0 likes) |
| GPT-X3-150M | no disponible | no disponible | +0,046 respecto a HTLM-B | no disponible | referencia publica |
| GPT-X2.5-135M | no disponible | no disponible | +0,080 respecto a HTLM-B | no disponible | referencia publica |
| Mantis-50M-Base | no disponible | no disponible | peor que HTLM-B (por detras) | no disponible | referencia publica |
| QED-75M (predecesor) | no disponible | no disponible | 1,45625 | no disponible | repo propio citado en la model card |

El modelo se situa por delante de Mantis-50M-Base y QED-75M (su predecesor) y por detras de GPT-X3-150M y GPT-X2.5-135M; las otras siete referencias publicas puntuadas en el mismo corpus tambien quedan por delante y no se detallan.

## Limitaciones y advertencias

- Licencia no disponible: el repo no declara licencia, por lo que no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- Idiomas no documentados: no se confirma cobertura multilingue; la model card menciona la exclusion de una categoria "reference-ru" del parent filtrado, sin aclarar el impacto en espanol u otros idiomas.
- Rendimiento por debajo de todas las referencias publicas salvo Mantis-50M-Base en BPB, y lejos del mejor (las nueve restantes le superan).
- Los peores generos son libros (1,356 BPB) y matematicas formales (1,458 BPB), lo que limita su uso en tareas literarias o matematicas sin fine-tuning.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad, verdad o alucinacion; al ser un modelo base de 126M de parametros, el riesgo de generacion factual incorrecta es alto en uso sin adaptacion.
- Sin soporte documentado de tool calling, agentes, vision ni modo thinking.
- El repositorio de 1.366,1 GB contiene 1.303 snapshots y estados de entrenamiento; quien solo quiera inferencia debe descargar solo el snapshot final `runs/3dd18d0aebba42b18931a2843dd03d2d/step-480652` (revision `2dc71bf3a99b9642aaec02bc2454857358a328d3`) para evitar descargas masivas.
- Advertencia de trazabilidad: la exportacion a HF solo verifica generacion greedy y errores maximos de logit y KV-cache; no hay garantia documentada sobre decodificacion muestral ni sobre estabilidad en bfloat16 mas alla de +6,6·10⁻⁵ BPB de diferencia.
- 0 descargas y 0 likes en el momento de redactar la ficha: no hay comunidad ni validacion externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Clean
- Bifurcacion posterior: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Fork
- Commit de receta fijada: `02e9ada52aa124b8a07d8ba314bbd924d137bd42` (referenciado en la model card)
- Revision del snapshot final: `2dc71bf3a99b9642aaec02bc2454857358a328d3`
- Handoff y medicion emparejada en Apple Metal: `operations/metal/metal-handoff.json` (referenciado en la model card)
- Procedencia de evaluacion: `evaluation/freeze.json` (referenciado en la model card)
- Paper, blog, demo o repositorio adicionales: no disponibles
