# Logn001/oscillation-driven-precision-expansion

## Resumen

ODPE (Oscillation-Driven Precision Expansion) es un metodo de cuantizacion progresiva acompanado de una libreria en PyPI (`odpe`) y de una familia de checkpoints entrenados que invierte el flujo habitual del entrenamiento con baja precision. En lugar de partir de pesos en FP32 o BF16 y comprimirlos hacia abajo, inicializa los pesos en baja precision (FFN de 1 bit, atencion de 1,585–2 bits, cabeza de 4 bits) y expande la precision unicamente de aquellas neuronas cuyo signo oscila durante el entrenamiento, aplicando reasignacion de bloques homogeneos, penalizaciones de rollback causal y calibracion en dos etapas.

El autor, Levon Ginosyan (Logn001), documenta una prueba de escalado de 10 M a 100 M parametros sobre tareas de inferencia de lenguaje natural (NLI) multilingue en ruso e ingles, y ramas generativas de chatbot construidas sobre una arquitectura tipo Llama. La afirmacion central es que la relacion de compresion y la exactitud mejoran simultaneamente al crecer la escala: en 100 M parametros reporta 1,19 bits de peso (26,89x de compresion) con 54,79 % de exactitud BestVal en NLI, por encima de la linea base en FP32.

Es relevante porque propone una alternativa operativa a BitNet y a la cuantizacion post-entrenamiento para modelos pequenos de despliegue local: checkpoints sub-byte en `.safetensors` de unos 30 MiB, routers jerarquicos de bajo coste y cuantizacion ternaria de 1,58 bits, todo bajo licencia Apache 2.0 con terminos comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con RMSNorm, RoPE, QK-Norm y SwiGLU; cuantizacion progresiva por niveles |
| Parametros totales | 99,50 M (V7/V7.1), 86,92 M (V7.2 FP16 con weight tying); 10,85 M en las configuraciones V1–V5 y 10,67 M en V5.8. Alcance del recuento sin verificar por el autor |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Escalera ternaria BitNet de 1,585 bits (1,0 → 1,585 → 2 → 4 → 8 → 16 → 32), niveles de 1 a 32 bits, mezcla sub-byte y FP16; escalas FP16 con group_size 64 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0, con terminos comerciales adicionales en `licenses/COMMERCIAL_LICENSE.md` |
| Formato de pesos | PyTorch (`.safetensors` sub-byte y GGUF) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer decoder-only de estilo Llama con normalizacion RMSNorm, embeddings rotatorios (RoPE), QK-Norm y capas feed-forward SwiGLU. En la configuracion de 100 M, `d_model=768`, `n_layers=12`, `n_heads=12` y `d_ff=2240`. Cada peso se asigna a un nivel de precision gestionado por un `PrecisionRouter`; el enrutado se decide a partir de la oscilacion del signo de la neurona, con penalizaciones de rollback causal y reversion estricta durante la verificacion. Las variantes V5 introducen escalas de nivel aprendibles, consolidacion por saliencia, SAM en la segunda etapa y regularizacion asimetrica de embeddings. Las variantes V5.9 sustituyen el historial completo de pesos por `Sign-EMA` (estado de router de unos 1,92 MiB en 100 M) y anaden arbitraje global y enfriamiento anti ping-pong por neurona. La rama V7 distribuye routers locales (`LocalRouterNode`, de 5,23 KiB por bloque y 29,45 KiB por capa en 100 M) bajo un Master Arbiter con cuotas de bits, y la V7.2 anade weight tying entre `tok_emb` y `lm_head` (ahorro de 12,58 M parametros), `PackedEmbeddingRuntime` en FP16, cache KV nativa en CUDA con INT8/INT4 y una cabeza borrador EAGLE para decodificacion especulativa.

El entrenamiento cubre dos regimens. La rama NLI se entrena con `facebook/xnli`, `MoritzLaurer/multilingual-NLI-26lang-2mil7` y `stanfordnlp/snli` (50.000 ejemplos en 10 M y 200.000 ejemplos multiorigen en 100 M). La rama generativa usa datos de conversacion, codigo y matematicas en ruso e ingles: `IlyaGusev/saiga_scored`, `HuggingFaceH4/ultrachat_200k`, `HuggingFaceH4/CodeAlpaca_20K`, `Vikhrmodels/GrandMaster-PRO-MAX`, `Den4ikAI/russian_instructions_2`, `HuggingFaceTB/smol-smoltalk`, `OpenCoder-LLM/opc-sft-stage2`, `ise-uiuc/Magicoder-OSS-Instruct-75K`, `d0rj/MathInstruct-ru`, `d0rj/orca-math-word-problems-200k-ru`, `s85io/math-logic-ru`, `TIGER-Lab/MathInstruct`, `openai/gsm8k` y `d0rj/gsm8k-ru`. Las metricas registradas son exactitud y perplejidad, junto con ECE en una variante basada en calibracion.

## Capacidades

- Generacion de texto conversacional y clasificacion de pares de frases (NLI) en ruso e ingles.
- Razonamiento de sentido comun y logica supervisada con datos de NLI y NLI multilingue.
- Pregunta-respuesta matematica de tipo escolar, con entrenamiento en GSM8K y sus variantes en ruso.
- Generacion de codigo e instrucciones tecnicas, con `CodeAlpaca_20K`, `Magicoder` y `opr-sft-stage2`.
- Seguimiento de instrucciones en formato chat multi-turno.
- Decodificacion especulativa mediante cabeza borrador EAGLE en la rama V7.2.
- Cache KV en INT8/INT4 como opcion de inferencia en CUDA.
- Capacidades de agente y multi-step reasoning: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Clasificacion NLI de produccion en ruso: el modelo V7 Layer de 100 M alcanza 54,62 % en un Stress set de 20.000 ejemplos con 1,19 bits de peso, lo que permite desplegar inferencia por pair en CPU o GPU pequeña con un checkpoint de 30,87 MiB.
- Moderacion de contenido por par frase-hipotesis: usa la tarea de implicacion para comprobar si una afirmacion contradice una politica ya etiquetada, con coste de almacenamiento minimo.
- Chatbot bilingue ruso-ingles de borde: la rama generativa de 100 M, entrenada con Saiga, GrandMaster-PRO-MAX y smol-smoltalk, permite conversacion multi-turno con checkpoints sub-byte aptos para dispositivos con poca memoria.
- Generacion asistida de codigo en editor local: la inclusion de `CodeAlpaca_20K` y `Magicoder-OSS-Instruct-75K` habilita completado de instrucciones tecnicas sin salida a la red, integrable via libreria `odpe`.
- Resolucion de problemas matematicos escolares en ruso: el entrenamiento con `d0rj/orca-math-word-problems-200k-ru` y `s85io/math-logic-ru` lo hace adecuado como tutor de practicas aritmeticas.
- Investigacion en cuantizacion: los routers `LocalRouterNode` y el Master Arbiter ofrecen un banco de pruebas reproducible para estudiar escalado de precision, con metricas de compresion, rollbacks y ECE ya reportadas.
- Prototipado de despliegue mixto: la combinacion de GGUF y `.safetensors` sub-byte permite cargar el mismo modelo en `odpe.prepare` para CUDA o en runtimes de cuantizacion ligera.

## Benchmarks y rendimiento

| Configuracion | Parametros | Bits de peso | Compresion | Exactitud Stress o BestVal | ECE | Rollbacks | Tiempo de entrenamiento | VRAM pico |
|---|---|---|---|---|---|---|---|---|
| Adaptive V5.8 (10 M) | 10,67 M | 1,94 | 16,48x | 52,04 % (Stress Ep. 8) | no disponible | 30.798 | 1.078,9 s | no disponible |
| Adaptive V5.9.1 (10 M) | ~10 M | 1,56 | 20,56x | 52,23 % Test | no disponible | 10.682 | 442,6 s | no disponible |
| Adaptive V6 (100 M) | 99,17 M | 1,23 | 26,07x (21,66x con escalas g64) | 54,51 % (Stress 20k Ep. 4) | no disponible | 17.535 | 8.963,4 s | 13.815,9 MiB |
| Adaptive V5.9.1 (100 M) | ~100 M | 1,35 | 23,74x | 54,48 % (BestVal Stress 20k) | 0,0080 (Test) | no disponible | 5.283,0 s | 10.241,4 MiB |
| Adaptive V7 Layer (10 M) | ~10 M | 1,37 | 23,42x | 53,07 % (BestVal Test) | no disponible | no disponible | no disponible | no disponible |
| Adaptive V7 Block (10 M) | ~10 M | 1,25 | 25,63x | no disponible | no disponible | 418 | 355,6 s | 4.311,7 MiB |
| Adaptive V7 Layer (100 M) | ~100 M | 1,19 (1,44 con escalas) | 26,89x (22,22x con escalas) | 54,79 % BestVal / 54,62 % Final Stress 20k | 0,0146 (Stress) | 1.762 | 3.799,2 s | 8.212,1 MiB |
| Classical FP32 (100 M) | 100,51 M | 32 (FP32) | 1x | ~50,1 % (base de comparacion) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. Los datos proceden de los conjuntos internos de evaluacion del autor (Stress 20k, BestVal) y no son directamente comparables con las cifras publicas de otros modelos.

## Requisitos de hardware

- El autor advierte explicitamente de que no se infiera el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar. Los pesos sub-byte ocuparian aproximadamente 0,15 bytes por parametro en 1,19 bits, pero no se ha publicado el presupuesto de inferencia real.
- El tamano de repositorio es de 9,8 GiB, dominado por los artefactos de entrenamiento y variantes, no por un unico checkpoint de inferencia.
- VRAM pico de entrenamiento documentada: 8.212,1 MiB en Adaptive V7 Layer (100 M) y 13.815,9 MiB en Adaptive V6 (100 M); 4.311,7 MiB en V7 Block (10 M).
- Una GPU consumer de 16 GB (RTX 4080 o 4090) seria suficiente para entrenar el modelo de 100 M en V7 Layer, segun los datos de VRAM pico; para inferencia no hay cifras publicadas.
- Opciones de despliegue: libreria `odpe` en PyPI (`odpe.prepare`, `odpe.ODPE`, `odpe.save_packed`, `odpe.to_cuda`), formato GGUF para llama.cpp y Ollama, y checkpoints `.safetensors` sub-byte con `PackedEmbeddingRuntime` en FP16.
- Latencia y throughput de inferencia: no disponibles. Solo se reporta el tiempo de entrenamiento, util como referencia relativa de coste (3.799,2 s en V7 Layer frente a 8.963,4 s en V6).

## Comparativa con modelos similares

| Modelo | Parametros | Precision o cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODPE V7 Layer (100 M) | ~100 M | 1,19 bits | no disponible | Apache 2.0 con terminos comerciales | Hugging Face y PyPI |
| BitNet b1.58 | 1.585-bit ternario | 1,58 bits | no disponible | MIT | Repositorio de investigacion |
| LLM con PTQ INT4 (por ejemplo, Llama 3.2 1B INT4) | ~1 B | 4 bits | no disponible | licencia del modelo original | Hugging Face y llama.cpp |
| Qwen 2.5 0.5B | 0,5 B | FP16 / BF16 / GGUF | no disponible | Apache 2.0 | Hugging Face |

La comparacion es orientativa: ODPE es un metodo de entrenamiento-cuantizacion con modelos acompanantes, mientras que las alternativas son familias de modelos ya cuantizables. No hay cifras de contexto ni benchmarks comunes en la informacion proporcionada que permitan una comparacion numerica homogenea.

## Limitaciones y advertencias

- Alcance del recuento de parametros sin verificar por el autor: no usar esas cifras para estimar memoria de inferencia.
- Los benchmarks publicados (52–55 % de exactitud sobre NLI y datos Stress propios) indican un modelo de capacitad limitada, adecuado a tareas acotadas y no a razonamiento abierto de proposito general.
- El soporte linguistico confirmado se reduce a ruso e ingles; el comportamiento fuera de esos idiomas no esta documentado.
- La longitud de contexto no esta publicada, lo que impide planificar despliegues con ventanas largas.
- Los resultados comparativos frente a una linea base FP32 proceden de configuraciones internas del autor y no de suites estandar reproducibles como MMLU o HumanEval.
- La licencia es Apache 2.0 pero el README enlaza un documento `licenses/COMMERCIAL_LICENSE.md` con terminos comerciales adicionales: revisar las condiciones antes de uso comercial.
- El metodo introdujo rutas de precision adaptativa durante el entrenamiento: fallos de verificacion o desviaciones de routers pueden afectar a la reproducibilidad de los resultados entre versiones (V5.8, V5.9, V7).
- La rama generativa V7.2 es comentada en el README con un protocolo que aparece truncado en la informacion disponible; no se han publicado sus metricas finales.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay analisis de sesgos publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Logn001/oscillation-driven-precision-expansion
- Paquete PyPI: https://pypi.org/project/odpe/
- PyTorch: https://pytorch.org/
- Licencia comercial: licenses/COMMERCIAL_LICENSE.md (relativo al repositorio)
- Dataset `facebook/xnli`: https://huggingface.co/datasets/facebook/xnli
