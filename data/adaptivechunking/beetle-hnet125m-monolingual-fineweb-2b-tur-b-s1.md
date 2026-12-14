# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-b-s1

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-tur-b-s1` es un checkpoint de investigación de 125 millones de parametros (124.979.328 segun los metadatos del Hub) publicado por el usuario AdaptiveChunking dentro del proyecto `beetle-hnet`. Se trata de un modelo de lenguaje de nivel de byte (*byte-level*) con arquitectura H-Net, entrenado con un objetivo de paridad (*parity*) y una segmentacion dinamica en bloques (*dynamic chunking*) que sustituye la tokenizacion BPE clasica por un mecanismo de troceado aprendido sobre flujo de bytes.

El entrenamiento se realizo sobre el corpus FineWeb-2B con un regimen de 19.481 pasos x 32 secuencias x 2048 bytes, con `schedule=B`, `dechunk=ema` y semilla 1. La lista de idiomas declarada en la model card incluye doce lenguas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), aunque el identificador del repositorio sugiere un ajuste monoingles o mono-turco y la ficha de idiomas del Hub figura como no disponible.

Su relevancia es metodologica mas que de producto: sirve para estudiar si el chunking dinamico a nivel de byte puede competir con la tokenizacion subword en modelos pequenos, y publica checkpoints intermedios con estado completo del entrenador para reproducibilidad. El repositorio ocupa 23,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) con chunking dinamico a nivel de byte |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2048 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible en el Hub; la model card declara entrenamiento con en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `tied_weights` en `config.json`), mas `training_state/checkpoint.pt` en formato PyTorch |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net del proyecto `beetle-hnet`, una red jerarquica que opera directamente sobre bytes y decide dinamicamente donde cortar el flujo de entrada en chunks, en lugar de depender de un vocabulario BPE preentrenado. El objetivo de entrenamiento es de tipo *parity*, con un mecanismo de dechunking basado en media exponencial (`dechunk=ema`) y un calendario de fases denominado `schedule=B`. El repositorio organiza los pesos en ramas `step-N` siguiendo un calendario log2 por fase (0, 1, 2, 4, 6, 8, 16, ..., 2^k) mas el paso final, lo que permite auditar la evolucion del modelo durante el entrenamiento.

El presupuesto de entrenamiento es de 19.481 pasos con 32 secuencias por paso y 2048 bytes por secuencia, aproximadamente 1.276 millones de bytes procesados, sobre FineWeb-2B. No se documentan en la informacion disponible detalles sobre RLHF, DPO, composicion exacta del dataset ni tecnicas de decodificacion especulativa. Los tensores compartidos (*tied weights*) se almacenan una sola vez en `model.safetensors` y se reconstruyen mediante el mapa `config.json["tied_weights"]`.

## Capacidades

- Generacion de texto a nivel de byte, sin tokenizador subword asociado.
- Procesamiento multilingue potencial sobre los doce idiomas declarados en el entrenamiento, incluyendo alfabetos no latinos (griego, hindi, tamil, tailandes, chino, birmano).
- Segmentacion dinamica de la entrada en chunks aprendidos, lo que permite adaptar la granularidad a la entropia local del texto.
- Reanudacion exacta del entrenamiento gracias a los estados completos `training_state/checkpoint.pt` por rama.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre tokenizacion libre de vocabulario: el modelo permite comparar el rendimiento de un esquema de chunking dinamico frente a modelos BPE de tamano equivalente en tareas de modelado de lenguaje, usando las ramas `step-N` para trazar curvas de aprendizaje.
- Analisis de lenguas morfologicamente ricas o de alfabetos poco cubiertos por tokenizadores comerciales (tamil, birmano, tailandes), donde el enfoque byte-level evita el coste de fragmentacion excesiva de tokens.
- Reproduccion de experimentos de scaling en modelos pequenos: con 125 M de parametros y checkpoints intermedios completos, es adecuado para validar hipotesis de calendario de entrenamiento y objetivos de paridad antes de escalar.
- Estudio de robustez frente a ruido y errores tipograficos: al operar sobre bytes, el modelo no sufre fallos de tokenizacion ante caracteres desconocidos o texto corrupto.
- Base para ajuste fino (*fine-tuning*) en tareas de clasificacion o etiquetado de secuencias en entornos con recursos limitados, dado su tamano reducido y licencia permisiva.
- Prototipado de pipelines de preprocesado de texto donde interesa exponer la segmentacion interna del modelo como senal auxiliar (por ejemplo, deteccion de fronteras de palabra o de cambio de idioma).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB solo para pesos (125 M de parametros), mas activaciones y estado del chunking; en FP16/BF16 alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer de 8 GB o incluso en equipos integrados con 4 GB de RAM.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura H-Net no estandar, no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante `transformers`/PyTorch con el codigo del repositorio `beetle-hnet`.
- Latencia y throughput estimados: no disponibles. El repositorio completo ocupa 23,0 GB por la acumulacion de ramas `step-N` con estados del entrenador, pero solo la rama `main` o una rama concreta es necesaria para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-tur-b-s1 | 125 M | no disponible (entrenado a 2048 bytes) | H-Net byte-level con chunking dinamico | Apache 2.0 | Hugging Face, 0 descargas |
| GPT-2 small | 124 M | 1024 tokens | Transformer decoder con BPE | MIT | Ampliamente disponible |
| Pythia-160m | 162 M | 2048 tokens | Transformer decoder con BPE | Apache 2.0 | Ampliamente disponible |
| ByT5-small | 300 M | 512 bytes | Transformer encoder-decoder byte-level | Apache 2.0 | Ampliamente disponible |

La comparativa es orientativa: el modelo de AdaptiveChunking no publica metricas que permitan situarlo frente a estas alternativas, y su interes radica en la arquitectura de chunking mas que en el rendimiento absoluto.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el Hub; no hay evidencia de validacion por terceros ni de uso en produccion.
- No se han publicado benchmarks, por lo que se desconoce su calidad real frente a modelos BPE de tamano similar.
- La lista de idiomas del Hub figura como no disponible y la model card mezcla una lista de doce idiomas con un identificador que sugiere ajuste mono-idioma; conviene verificar el alcance linguistico real antes de usarlo.
- Riesgo de alucinacion no evaluado; en modelos de 125 M entrenados con ~1.276 millones de bytes el conocimiento factual es muy limitado.
- El contexto maximo efectivo no esta documentado; el entrenamiento se realizo con 2048 bytes por secuencia y no hay garantia de generalizacion a longitudes mayores.
- La arquitectura H-Net no es estandar: no hay soporte en runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue en produccion.
- El repositorio de 23,0 GB incluye estados completos del entrenador por cada rama; descargar el repo completo es innecesario para inferencia y conviene seleccionar una revision concreta.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones desaconseja su empleo en aplicaciones orientadas al usuario final sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-b-s1
- Repositorio del proyecto beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Corpus FineWeb-2B (referencia del autor): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponibles
