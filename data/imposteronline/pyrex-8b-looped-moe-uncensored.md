# ImposterOnline/Pyrex-8B-Looped-MoE-Uncensored

## Resumen

Pyrex-8B-Looped-MoE-Uncensored es un adaptador de tipo MoLoRA (Mixture of LoRA) de 127,81 MB en bf16 que convierte el modelo base ImposterOnline/Pyrex-8B-Instruct-Uncensored (28 capas fisicas, hidden_size=3584, atencion GQA 28Q/4KV) en una arquitectura de Mixture-of-Experts disperso con profundidad recurrente. El autor, ImposterOnline, lo disena para escalar la profundidad efectiva de razonamiento de 28 capas hasta 268+ capas efectivas mediante el reenvio repetido de un nucleo compartido de 16 capas, sin duplicar los FFN completos como haria un MoE denso equivalente.

El modelo incorpora 128 expertos dispersos (top-2 activos por token y por bucle) implementados como LoRA de rango 64 por bucle, con routers independientes por profundidad de bucle para evitar el colapso de expertos. Incluye mecanismos de estabilizacion inspirados en LOOM y LoopUS: reinyeccion selectiva del estado inicial h0, escalado residual aprendible por bucle, embeddings de paso de bucle inicializados a cero y acotado suave de la norma RMS. Tambien ofrece un modo de cache KV constante (shared) que mantiene el uso de memoria KV en 1x para bucles profundos.

Su relevancia practica radica en que permite ejecutar razonamiento multi-paso con una huella de memoria reducida (adaptador de ~32 MB en 4 bits sobre un base cuantizado), orientado a GPUs de consumo y dispositivos moviles. Es un modelo sin censura (zero refusal tuning), afinado exclusivamente sobre datos de codigo, matematicas y trazas de razonamiento. La licencia es MIT y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped-transformer) y MoE disperso via MoLoRA (rango 64, top-2) |
| Parametros totales | 63,90 M de parametros entrenables en el adaptador (base de 8B congelada) |
| Parametros activos | No disponible (top-2 de 128 expertos por token y por bucle) |
| Longitud de contexto | No disponible (max_seq_len de entrenamiento: 512) |
| Tipos de cuantizacion | bf16 (adaptador 127,81 MB), 4-bit NF4 (~32 MB); GGUF moviles de 3,02 a 4,22 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Adaptador compatible con transformers (bf16 y 4-bit); GGUF para moviles en repo separado |

## Arquitectura y entrenamiento

La arquitectura divide las 28 capas fisicas en tres segmentos: un Prelude de 6 capas (indices 0-5) que codifica los tokens en el estado latente h0, un Shared Core de 16 capas (indices 6-21) que se ejecuta de 1 a 16+ veces como razonamiento recurrente con 128 expertos MoLoRA dispersos y routers por bucle, y una Coda de 6 capas (indices 22-27) que proyecta el estado latente final a logits de vocabulario. El mecanismo SelectiveLoopMixer reinyecta h0 mediante una puerta sigmoide de bajo rango dependiente de la entrada, suma embeddings de paso de bucle inicializados a cero, escala las actualizaciones por un alpha_r aprendible y acota suavemente la norma RMS de la actualizacion respecto a la del estado. El modulo PerLoopSparseMoLoRA usa proyecciones de router separadas por bucket de bucle (max_router_loops=8) para evitar que los routers colapsen a los mismos expertos. La cabeza AdaptiveExitHead estima la probabilidad de parada por token (media de 0,468-0,469 tras el entrenamiento en L1-L4). El modo shared emplea una vista de cache KV de solo lectura (_ReadOnlyCacheView) que sustituye solo los ultimos S slots durante r>0, manteniendo la memoria KV en 1x.

El entrenamiento consistio en 120 pasos de optimizador (grad_accum=6, curriculum de profundidad R en {1,2,3,4}, max_seq_len=512, pesos maestros en FP32 bajo autocast FP16, lr=1.8e-4 con decaimiento coseno) sobre 2.000 ejemplos publicos curados y sin datasets de rechazo: 500 problemas de codigo multi-lenguaje de ise-uiuc/Magicoder-OSS-Instruct-75K, 450 muestras de QA de codigo filtradas de m-a-p/CodeFeedback-Filtered-Instruction y 350 ejemplos de razonamiento de bespokelabs/Bespoke-Stratos-17k (la descripcion del dataset se corta en la informacion disponible). La destilacion KL online de profundo a superficial transfiere la calidad multi-bucle a la inferencia de un solo paso (R=1).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento latente (latent-reasoning) mediante bucles recurrentes de profundidad variable.
- Generacion de codigo y resolucion de problemas de programacion multi-lenguaje.
- Razonamiento matematico y trazas de razonamiento estilo R1.
- Razonamiento multi-paso mediante profundidad recurrente configurable (R=1, 4, 16+).
- Parada adaptativa por token mediante AdaptiveExitHead.
- Sin censura: sin ajuste de rechazo, orientado a casos donde los modelos alineados se niegan a responder.
- Orientado a despliegue movil mediante GGUF cuantizados y modo de cache KV constante.
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia de programacion en dispositivo movil: el adaptador de ~32 MB en 4 bits sobre un base cuantizado cabe en telefonos de 6-8 GB, con R=1 a 10,6 tok/s en T4 y 80,0% de HumanEval Pass@1 (n=15), adecuado para autocompletado y generacion de funciones en local sin conexion.
- Razonamiento profundo en GPUs de consumo: el modo R=4 (76 capas efectivas) ejecuta razonamiento multi-paso con 66,7% HumanEval y 46,7% GSM8K a 3,3 tok/s en T4, util para problemas de matematicas y algoritmia en equipos con VRAM limitada.
- Investigacion en arquitecturas recurrentes: el modelo sirve como banco de pruebas reproducible para estudiar profundidad recurrente, routers por bucle y destilacion profundo-a-superficial con un adaptador pequeno.
- Evaluacion de tecnicas de estabilizacion: los mecanismos SelectiveLoopMixer, alpha por bucle y acotado RMS permiten validar estabilidad de normas ocultas hasta 16+ pasadas (14,09 a 18,50) en experimentos de investigacion.
- Despliegue en entornos con RAM restringida: el modo shared mantiene la cache KV en 1x para bucles profundos, util en dispositivos embebidos o servidores con memoria limitada que necesitan contexto multi-paso.
- Generacion de codigo sin filtros de rechazo: para pipelines internos que requieren respuestas directas en tareas de seguridad ofensiva o analisis de codigo donde los modelos alineados rechazan peticiones.
- Prototipado de modelos MoE de bajo coste: el adaptador de 127,81 MB frente a ~52,2 GB de un MoE denso equivalente permite experimentar con 128 expertos en hardware modesto.

## Benchmarks y rendimiento

Los datos provienen de una unica GPU Tesla T4 (base 4-bit NF4 + adaptador de 127,81 MB, temperature=0.0, max_new_tokens=160) sobre subconjuntos de 15 problemas, por lo que deben leerse como pilotos reproducibles y no como rankings de split completo.

| Config | Capas efectivas | Modo KV | HumanEval Pass@1 (n=15) | GSM8K Exact Match (n=15) | Bucles medios | Velocidad T4 |
|---|---:|---|---:|---:|---:|---:|
| R=1 (movil rapido) | 28 | per_loop | 80,0% (12/15) | 46,7% (7/15) | 1,00 | 10,6 tok/s |
| R=4 (nucleo profundo) | 76 | per_loop | 66,7% (10/15) | 46,7% (7/15) | 4,00 | 3,3 tok/s |
| R=16 (sonda KV 1x) | 268 | shared | Estabilidad verificada | No disponible | 16,00 | 0,86 tok/s |

| Variante | Capas fisicas | Expertos | Peso anadido | Cabe en movil de 6-8 GB |
|---|---:|---:|---:|---|
| Copia MoE FFN densa (8x16) | 28 | 128 | ~52,2 GB | No |
| Pyrex-8B-Looped-MoE (adaptador bf16) | 28 (28-268+ ef.) | 128 | 127,81 MB | Si (con base cuantizado) |
| Pyrex-8B-Looped-MoE (adaptador 4-bit) | 28 (28-268+ ef.) | 128 | ~32 MB | Si |

## Requisitos de hardware

- VRAM para inferencia: el adaptador ocupa 127,81 MB en bf16 o ~32 MB en 4 bits; el requisito dominante es el modelo base de 8B cuantizado (los GGUF moviles del repo relacionado pesan entre 3,02 y 4,22 GB).
- GPU recomendadas: Tesla T4 verificada en los benchmarks (10,6 tok/s en R=1, 3,3 tok/s en R=4, 0,86 tok/s en R=16); no se publican mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en telefonos de 6-8 GB con base cuantizada y adaptador 4-bit; en GPUs de consumo con 8-12 GB de VRAM es viable con cuantizacion del base.
- Opciones de despliegue: libreria transformers (compatible con versiones 4.x y 5.x segun la model card), GGUF moviles en el repositorio Pyrex-8B-Uncensored-Mobile-GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,6 tok/s en R=1, 3,3 tok/s en R=4 y 0,86 tok/s en R=16 sobre Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pyrex-8B-Looped-MoE-Uncensored | 8B base + adaptador de 63,90 M entrenables | No disponible (entrenamiento 512) | 80,0% HumanEval, 46,7% GSM8K (n=15, R=1) | MIT | Hugging Face |
| ImposterOnline/Pyrex-8B-Instruct-Uncensored (base) | 8B, 28 capas | No disponible | No disponible | No disponible | Hugging Face |
| Copia MoE FFN densa equivalente (8x16, 128 expertos) | 28 capas, 128 expertos | No disponible | No disponible | No disponible | No disponible |
| Inkling 2 Mini / LOOM / LoopUS (inspiracion arquitectonica) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks se midieron sobre subconjuntos de 15 problemas en una sola T4, por lo que no son comparables a evaluaciones de split completo y tienen alta varianza estadistica.
- El rendimiento cae al aumentar los bucles: HumanEval pasa de 80,0% en R=1 a 66,7% en R=4, y la velocidad cae de 10,6 a 3,3 tok/s (0,86 tok/s en R=16).
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El entrenamiento fue corto (120 pasos de optimizador, 2.000 ejemplos, max_seq_len=512), lo que limita la generalizacion y el contexto util en produccion.
- Es un modelo sin censura: puede generar contenido que otros modelos alineados rechazan, con los riesgos de uso y cumplimiento que ello implica.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un ajuste sobre codigo, matematicas y razonamiento, el comportamiento fuera de esos dominios es incierto.
- El adaptador requiere el modelo base ImposterOnline/Pyrex-8B-Instruct-Uncensored y codigo de arquitectura personalizado; no es un checkpoint autonomo.
- La licencia MIT cubre el adaptador, pero el modelo base tiene su propia licencia no detallada en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ImposterOnline/Pyrex-8B-Looped-MoE-Uncensored
- Modelo base: https://huggingface.co/ImposterOnline/Pyrex-8B-Instruct-Uncensored
- GGUF moviles: https://huggingface.co/ImposterOnline/Pyrex-8B-Uncensored-Mobile-GGUF
- Dataset de codigo: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset de QA de codigo: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset de razonamiento: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
