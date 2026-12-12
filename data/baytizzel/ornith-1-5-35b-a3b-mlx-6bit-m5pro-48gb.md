# baytizzel/Ornith-1.5-35B-A3B-MLX-6bit-M5Pro-48gb

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por ornith-ai, con 35.000 millones de parametros totales de los cuales aproximadamente 3.000 millones se activan por token. Esta ficha concreta no contiene los pesos del modelo, sino una receta de despliegue optimizada para ejecutarlo en Apple Silicon: el repositorio de baytizzel empaqueta scripts, configuracion y resultados de rendimiento medidos sobre un MacBook Pro con chip M5 Pro y 48 GB de memoria unificada.

El interes de esta publicacion reside en las optimizaciones de inferencia para MLX, la libreria de Apple para computacion en GPU. El autor mantiene un fork de mlx-vlm con kernels Metal personalizados para atencion sobre cache cuantizada a 6 bits, lo que permite servir el checkpoint de 28,2 GB con una ventana de 131.072 tokens y velocidades de decodificacion de hasta 60,5 tok/s en contextos medios. Los pesos originales se descargan desde el repositorio de ornith-ai en una revision fijada y verificada por sha256.

La relevancia actual es practica: demuestra que un modelo MoE de 35B puede servirse de forma local en hardware de consumo Apple con latencia utilizable y contexto largo real, sin depender de GPUs de centro de datos. La licencia MIT facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens (ventana total, salida incluida) |
| Tipos de cuantizacion | 6 bits (MLX), pesos de 28,2 GB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (checkpoint original de ornith-ai, descargado aparte) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de ornith-ai: 35B parametros totales con enrutamiento que activa aproximadamente 3B por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion tecnica de este repositorio no esta en el entrenamiento sino en la inferencia. El fork de mlx-vlm introduce dos kernels Metal opcionales: `MLX_VLM_QUANT_DECODE_KERNEL`, que evita releer las claves y valores empaquetados a 6 bits una vez por cada cabeza de consulta de su grupo (16 cabezas de consulta sobre 2 de KV, factor 8), descomprimiendo cada fila una sola vez con puntuaciones en fp32; y `MLX_VLM_QUANT_PREFILL_SDPA`, que descomprime K/V de la capa y llama a `mx.fast.scaled_dot_product_attention` en lugar de materializar puntuaciones bf16 de tamano cabezas × chunk × claves (2,1 GB por capa con 512 × 125K), lo que hace viables chunks de prefill de 2.048 tokens a 124,8K de contexto. Ademas, los pesos se fijan en memoria cableada desde el arranque para evitar la compresion de macOS.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable mediante `enable_thinking: false`; el presupuesto de salida por defecto del servidor es de 8.192 tokens, pensamiento incluido.
- Conversaciones multi-turno con contexto largo: la ventana de 131.072 tokens permite mantener dialogos extensos sin resumen si se envia `context_management: []`.
- Reutilizacion de prefijo en RAM: el checkpoint exacto de la ultima conversacion permite saltar el prefill del siguiente turno (aproximadamente un segundo).
- Servido mediante API compatible con OpenAI en `127.0.0.1:8081` (endpoint `/v1/chat/completions`).
- Muestreo configurable con temperatura, top_p y top_k (los valores medidos son 0,6 / 0,95 / 20).
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo se sirve con API compatible con OpenAI y puede conectarse a editores o CLI que hablen ese protocolo, manteniendo los datos en la maquina gracias al despliegue local.
- Analisis de documentos largos: con 131.072 tokens de ventana, un informe o base de codigo de decenas de miles de tokens cabe en una sola peticion; el prefill en frio de 124,8K tarda unos 132 segundos y las peticiones posteriores reutilizan prefijo.
- Chat multi-turno de larga duracion: enviando `context_management: []` se evita el resumen automatico a los 98.304 tokens y la conversacion continua literal, util para sesiones de depuracion o tutorizacion prolongadas.
- Prototipado de agentes con razonamiento: el modo de pensamiento con presupuesto de 8.192 tokens permite cadenas de razonamiento antes de responder, adecuado para tareas de planificacion en local.
- Inferencia privada en portatil: al ejecutarse integramente en el chip M5 Pro sin llamadas externas, encaja en flujos con requisitos de confidencialidad (borradores legales, datos internos).
- Evaluacion de modelos MoE en Apple Silicon: investigadores pueden reproducir las mediciones de `results/RESULTS.md` y comparar variantes de cuantizacion o kernels sobre el mismo hardware.
- Servicio interno de bajo volumen: con 42,7 a 60,5 tok/s en decodificacion segun contexto, es viable para equipos pequenos que necesiten un endpoint de generacion sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento de inferencia medidos en un MacBook Pro M5 Pro con 48 GB son los siguientes:

| Metrica | Stock | Receta optimizada | Mejora |
|---|---|---|---|
| Decodificacion con 124,8K de contexto | 21,5 tok/s | 43,4 tok/s | 2,0× |
| Decodificacion con 43K de contexto | 42,7 tok/s | 60,5 tok/s | +42% |
| Prefill a 2,8K | referencia | +12% | — |
| Prefill a 10,8K | referencia | +29% | — |
| Prefill a 43K | referencia | +25% | — |
| Prefill en frio de 124,8K | 191 s | 132 s | -31% |
| Primer token tras inactividad | no disponible | ~124 ms | — |

## Requisitos de hardware

- Memoria unificada: 48 GB o mas; probado en un M5 Pro con 48 GB. Con menos memoria hay que reducir la cache KV o acortar la ventana.
- Limite de memoria cableada de GPU: `sudo sysctl iogpu.wired_limit_mb=43008` (42 GiB); no persiste tras reiniciar.
- Espacio en disco: unos 31 GB libres (28,2 GB de pesos mas aproximadamente 2 GB de entorno).
- Software: macOS en Apple Silicon, git, Python 3.11 o superior, CLI `hf` de huggingface_hub.
- Dependencias fijadas: 78 paquetes, entre ellos MLX 0.32.4 y transformers 5.22.1.
- Motor: fork betizzel/mlx-vlm, rama `m5pro-tuning`, commit `fa254da8`.
- Despliegue: servidor MLX con API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato MLX.
- Throughput: 43,4 tok/s con 124,8K de contexto y 60,5 tok/s con 43K; latencia al primer token de aproximadamente 124 ms tras inactividad y unos 132 s para un prefill en frio de 124,8K.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables en la misma categoria (MoE de ~35B en MLX) ni resultados de calidad que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio no contiene los pesos: solo scripts y resultados; la descarga depende de la disponibilidad del checkpoint de ornith-ai en la revision `585b7867`.
- El ajuste de `iogpu.wired_limit_mb` no sobrevive a un reinicio y debe reaplicarse.
- Sin `context_management: []`, el servidor resume los turnos antiguos al alcanzar 98.304 tokens, lo que puede perder informacion frente a la conversacion literal.
- El modo de pensamiento esta activado por defecto; si no se desactiva, consume parte del presupuesto de 8.192 tokens de salida.
- La reutilizacion de prefijo es solo en RAM: una conversacion que se ramifica o un documento nuevo obliga a repetir el prefill, con costes de hasta dos minutos en 128K.
- Prompt mas `max_tokens` deben caber en los 131.072 tokens de ventana.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base.
- La licencia MIT del repositorio de receta no necesariamente cubre los pesos originales de ornith-ai; conviene verificar la licencia del checkpoint upstream antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad sobre esta receta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baytizzel/Ornith-1.5-35B-A3B-MLX-6bit-M5Pro-48gb
- Fork del motor mlx-vlm: https://github.com/betizzel/mlx-vlm (rama `m5pro-tuning`)
- mlx-vlm original: https://github.com/Neywa-Labs/mlx-vlm
- Resultados completos: `results/RESULTS.md` dentro del repositorio
- Checkpoint upstream: repositorio de ornith-ai, revision `585b7867` (descarga mediante `scripts/fetch-upstream.sh`)
