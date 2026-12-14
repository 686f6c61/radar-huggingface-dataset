# ayunabe/ZUIHO_11D_Nano_HF

## Resumen

ZUIHO-11D-Nano es un modelo de lenguaje causal para japones publicado por el autor independiente ayunabe bajo licencia Apache 2.0. No sigue la arquitectura transformer convencional: se presenta como una implementacion de la "Unified Eleven-Dimensional Active-Weight Kinematic Manifold Architecture" (ZUIHO-11D), un diseno sin self-attention y sin KV-cache que sustituye la atencion por un espacio de fase simpectico de 11 dimensiones y una dinamica de pesos activos basada en descomposicion Tucker. El modelo se distribuye en un formato binario propio (`.zuipo` v2.0) con empaquetado de pesos de 4 bits en super-celdas `int64`, con un tamano total de repositorio de 0,1 GB.

El modelo esta entrenado desde cero sobre corpus japones (Wikipedia japonesa y el dataset izumi-lab/wikipedia-ja-20230720) y conserva un tokenizador BPE japones de 32K entradas para evitar la inflacion de secuencias UTF-8 en CJK. Su propuesta tecnica mas destacable es el denominado "zero-backprop imprinting": el autor afirma haber imprimido 22,50 millones de tokens japoneses en 1,54 segundos sin gradientes sobre el backbone, lo que constituye una reivindicacion muy alejada de los paradigmas de entrenamiento habituales.

La relevancia del modelo es fundamentalmente experimental: explora alternativas a la atencion cuadratica con estado combinado declarado O(1) (0,3768 MB tanto a T=64 como a T=512) y verificacion formal de sus teoremas arquitectonicos en Lean 4.36.0. No obstante, se trata de un artefacto de investigacion con cero descargas en el momento de la consulta, sin benchmarks publicados y con afirmaciones de rendimiento que no han sido contrastadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZUIHO-11D: espacio de fase simpectico cotangente de 11 dimensiones, sin self-attention, sin KV-cache, con pesos activos por descomposicion Tucker |
| Parametros totales | no disponible (el autor no publica el recuento de parametros; el binario empaquetado es de 57,25 MB) |
| Parametros activos | no disponible (no es un MoE declarado; emplea 80 velocidades de modo Tucker dinamicas por capa sobre un operador de 1.024 x 1.024) |
| Longitud de contexto | no disponible (se reportan estados O(1) a T=64 y T=512, sin maxima oficial declarada) |
| Tipos de cuantizacion | Pesos de 4 bits empaquetados en super-celdas `int64` (16 en 1, GaussBell-SH4); soporte de inferencia en float16 via `enable_fast_inference(dtype=torch.float16)` |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario `.zuipo` v2.0 (SHA-256, zero-pickle); cargable via `transformers` con `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura ZUIHO-11D se define formalmente como un espacio de fase simpectico cotangente T*M_5.5, isomorfo a R^11, con una dimension de Hausdorff de 0,5 para el foliado asociado. En lugar de atencion, cada capa mantiene 80 coordenadas de velocidad dinamicas (5 x 4 x 4) que modulan en tiempo real un operador lineal efectivo de 1.024 x 1.024 canales mediante descomposicion Tucker de cinco modos, lo que el autor denomina "13.107x leverage". La dinamica sigue una ecuacion de relajacion con gamma = 0,85 (horizonte de relajacion de aproximadamente 6,67 subtokens) y eta = 0,12, con cota de Lyapunov declarada de 0,9990 sobre `tanh(v)`. Ademas, incorpora un plano hiperbolico de Poincare suavizado con funcion de decaimiento `tanh(beta r)/(beta r)`.

El entrenamiento declarado no usa retropropagacion sobre el backbone: el autor describe un "zero-backprop imprinting" de 22,50 millones de tokens japoneses en 1,54 segundos, con una reduccion de gradientes de bloque de 9,28 millones frente a 100,7 millones de un modelo denso 1D equivalente (10,85 veces menos). Los datos proceden de Wikipedia japonesa y de izumi-lab/wikipedia-ja-20230720. La tokenizacion es un BPE japones de 32K entradas que, segun el autor, preserva 12,36 caracteres japoneses por token frente a 5,57 con compresion por bytes (factor 2,34x). Los 12 teoremas arquitectonicos estan verificados en Lean 4.36.0 sin `sorry` ni axiomas externos.

## Capacidades

- Generacion de texto causal en japones, orientada a continuacion de discurso y generacion de texto libre.
- Estado recurrente de complejidad combinada O(1) declarada: 0,3768 MB tanto a T=64 como a T=512, con diferencia maxima prefill-paso de 0,003906.
- Inferencia acelerada mediante `enable_fast_inference()` en float16 sobre GPU.
- Carga nativa en `transformers` con `trust_remote_code=True` y tokenizador BPE japones de 32K.
- Pesos empaquetados de 4 bits con verificacion de integridad SHA-256 y formato sin pickle.
- No se declara soporte de tool calling, function calling, agentes, vision, audio, ni modo de razonamiento extendido.
- No se declara capacidad multilingue mas alla del japones.

## Casos de uso

- Investigacion en arquitecturas alternativas a la atencion: el modelo permite experimentar con dinamicas de pesos activos y espacios de fase simpecticos en un entorno `transformers` estandar, sin necesidad de infraestructura especial.
- Generacion de texto japones de bajo coste en hardware modesto: con 57,25 MB de binario y 17,35 tok/s en una GTX 1080, es viable en entornos con recursos muy limitados para prototipos de continuacion de texto.
- Pruebas de concepto de inferencia con estado constante: util para validar pipelines que requieren memoria de estado independiente de la longitud de secuencia, gracias al estado O(1) declarado.
- Educacion y divulgacion tecnica: sirve como caso de estudio de verificacion formal en Lean 4 y de empaquetado de pesos de 4 bits en super-celdas `int64`.
- Evaluacion de formatos binarios seguros: el formato `.zuipo` v2.0 con SHA-256 y sin pickle puede estudiarse como alternativa a `safetensors` en pipelines con requisitos de integridad.
- Experimentacion con tokenizacion CJK: el tokenizador BPE de 32K permite analizar el impacto de la tokenizacion por subpalabras frente a la compresion por bytes en japones.
- Prototipado de generacion de texto japones offline: al caber en 8 GB de VRAM y no requerir servicios externos, es adecuado para demos locales sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de verificacion:

| Metrica | Valor declarado |
|---|---|
| Tamano del binario | 57,25 MB (`.zuipo` v2.0) |
| Super-celdas `int64` | 4.685.824 (16 en 1, GaussBell-SH4; coseno de `embed_tokens` 0,99591) |
| Reduccion de gradientes de bloque | 9,28 M frente a 100,7 M denso 1D (10,85x menos) |
| Imprinting sin retropropagacion | 22,50 M tokens japoneses en 1,54 s (0 gradientes de backbone) |
| Estado combinado O(1) (T=64 / T=512) | 0,3768 MB / 0,3768 MB |
| Diferencia maxima prefill-paso | 0,003906 |
| Cota de Lyapunov | 0,9990 <= 1,0 |
| Velocidad de decodificacion (GTX 1080) | 17,35 tok/s |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el binario de 57,25 MB en 4 bits; en float16 el consumo es marginal, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB; el autor valida explicitamente una NVIDIA GTX 1080 de 8 GB.
- Cabe en GPU de consumo: si, incluidas GTX 1080, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `enable_fast_inference(dtype=torch.float16)`. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, dado el formato binario propietario y el codigo personalizado.
- Latencia y throughput: 17,35 tok/s medidos en GTX 1080 con inferencia rapida habilitada; no hay datos para otras GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (arquitecturas sin atencion con estado O(1) y tokenizacion japonesa), y el autor no ofrece comparaciones con alternativas.

## Limitaciones y advertencias

- Cero descargas y un unico "like" en el momento de la consulta: no existe validacion independiente de las afirmaciones de rendimiento.
- Las metricas declaradas (imprinting de 22,50 M tokens en 1,54 s sin retropropagacion, leverage de 13.107x, verificacion Lean de 12 teoremas) no han sido replicadas por terceros y deben tratarse con cautela.
- No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, JGLUE u otros), por lo que no es posible situar su calidad frente a modelos japoneses establecidos.
- El modelo solo declara japones; no hay evidencia de capacidad multilingue ni de generalizacion fuera de ese idioma.
- La longitud de contexto maxima no esta especificada; los estados O(1) se reportan solo hasta T=512.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; debe auditarse antes de usarlo en produccion.
- El formato `.zuipo` v2.0 es propietario y no es compatible con herramientas estandar como llama.cpp, vLLM u Ollama, lo que limita su integracion en pipelines convencionales.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual; al entrenarse sobre Wikipedia japonesa, puede heredar sesgos de esa fuente.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validacion externa desaconseja su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayunabe/ZUIHO_11D_Nano_HF
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Wikipedia japones (izumi-lab): https://huggingface.co/datasets/izumi-lab/wikipedia-ja-20230720
- Lean 4: https://lean-lang.org/
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales del autor.
