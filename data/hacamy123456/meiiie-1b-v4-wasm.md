# hacamy123456/Meiiie-1B-v4-WASM

## Resumen

Meiiie 1B v4 es un modelo de lenguaje de 1.058,2 millones de parametros entrenado desde cero exclusivamente con datos en vietnamita por el proyecto Neko Core. Se distribuye empaquetado en un binario cuantizado Q4_0 de 634,8 MB en formato propietario MEIIIE01, acompanado de un runtime WebAssembly SIMD128 de 96,6 KB que permite ejecutar la inferencia integramente en el navegador, sin servidor y con computo local en el dispositivo.

El checkpoint publicado corresponde al modelo base entrenado con 25.000 millones de tokens, sin ajuste por instrucciones ni RLHF. La arquitectura es un transformer de 20 capas con dimension de modelo 2048, 16 cabezas de atencion y 4 cabezas KV (GQA), con un maximo de 2048 tokens de contexto y un vocabulario BPE de 32.768 tokens disenado para vietnamita. Incorpora bloques propietarios como Canon-4, BlockAttnRes, Engram-65k, SmearGate, ValueResidual y QK-Norm.

Su relevancia radica en la combinacion de tres factores poco habituales: entrenamiento desde cero en un idioma distinto del ingles, cuantizacion agresiva Q4_0 empaquetada en un formato propio y un motor de inferencia WASM que logra 6,14 tokens por segundo en un solo hilo de CPU, lo que lo convierte en una pieza interesante para investigacion de inferencia en el borde y despliegue web sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y bloques propietarios (Canon-4, BlockAttnRes, Engram-65k, SmearGate, ValueResidual, QK-Norm) |
| Parametros totales | 1.058,2 M (991,1 M unicos con embed/lm_head atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (rope_theta = 100000,0) |
| Tipos de cuantizacion | Q4_0 (group_size 32) en las 20 capas transformer; Q8_0 en embed/lm_head y Engram; FP32 en normas, sesgos y gates; KV-cache en BF16 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | MEIIIE01 (binario propietario cuantizado Q4_0, 634,8 MB); no se distribuyen safetensors ni GGUF |

Dimensiones adicionales: d_model = 2048, n_layers = 20, n_heads = 16, n_kv_heads = 4, ffn_hidden = 5632, block_size = 4 en BlockAttnRes, dim = 256 en Engram, logit_softcap = 30,0. Tokenizer: vn-bpe-32768-v2 (32.768 tokens, NFC + GPT-2 ByteLevel BPE).

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer decoder-only con atencion por grupos de consultas (4 cabezas KV frente a 16 cabezas de consulta), QK-Norm y un tope de logits de 30,0. Sobre esa base se anaden varios componentes propietarios: Canon-4, BlockAttnRes con tamano de bloque 4, un modulo Engram de 65.000 entradas y dimension 256, SmearGate y ValueResidual. El checkpoint publicado es el modelo base limpio tras 25.000 millones de tokens de entrenamiento desde inicializacion aleatoria, con datos exclusivamente en vietnamita y sin etapas documentadas de RLHF, DPO ni ajuste por instrucciones.

La innovacion mas destacable no esta en la arquitectura sino en el empaquetado y el runtime. Los pesos se serializan en un formato propio MEIIIE01 que mezcla precisiones por tipo de tensor (Q4_0 en las capas, Q8_0 en embeddings y Engram, FP32 en normas y gates) y reduce el peso de 2.117,1 MB en BF16 a 634,8 MB, un factor de 3,33x. El runtime WASM de 96,6 KB, compilado con wasm32-wasi -O3 -msimd128, alcanza una paridad coseno de 0,999978 frente a la implementacion nativa AVX2, y el modo nativo en FP32 reporta un error maximo de 0,000000. Ademas, el modelo soporta dos modos de decodificacion sobre los mismos pesos: un modo PoE (product-of-experts con pesos compartidos, combinacion 0,45 logP de etiqueta tanvan y 0,55 logP de BaseChat) y un modo de rama unica 1x con aproximadamente 1,7x mas velocidad.

## Capacidades

- Generacion de texto en vietnamita, orientada a prosa literaria y conversacion expresiva.
- Dos modos conversacionales conmutables sin recarga de pesos: PoE (Hồn Tản Văn) y rama unica (Bản Gốc 25B 1x).
- Inferencia 100% local en navegador mediante WebAssembly SIMD128, sin servidor.
- Inferencia nativa en C++17 con AVX2 para CPU.
- Razonamiento basico y continuacion de texto; no hay modo de pensamiento explicito ni etiquetas think documentadas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al vietnamita como idioma declarado.

## Casos de uso

- Demo interactiva en navegador: el modelo se ejecuta integramente en el cliente con el runtime WASM de 96,6 KB, lo que permite ofrecer generacion de texto en vietnamita sin coste de servidor ni envio de datos a terceros. Es adecuado para prototipos, portafolios y experimentos de inferencia en el borde.
- Generacion de prosa literaria vietnamita: el modo PoE combina dos distribuciones para mantener un registro calido y natural en conversacion cotidiana, evitando el tono robotico de asistentes ajustados por instrucciones. Encaja en herramientas de escritura creativa o generacion de ficcion breve.
- Aplicaciones web offline o de bajo ancho de banda: al cargar 634,8 MB una sola vez y ejecutar en local, el modelo sirve para entornos con conectividad intermitente o requisitos de privacidad estrictos, como edicion de texto en dispositivos personales.
- Investigacion de cuantizacion y formatos propietarios: el formato MEIIIE01 con mezcla Q4_0/Q8_0/FP32 y la comparativa de paridad frente a AVX2 lo convierten en una referencia util para estudiar el impacto de la cuantizacion por tipo de tensor.
- Benchmarking de runtimes WASM: el proyecto publica tiempos de carga (0,79 s en WASM, 0,68 s en nativo) y throughput (6,14 tok/s en WASM de un hilo, 21,51 tok/s en AVX2 con 4-12 hilos), lo que permite usarlo como caso de prueba para comparar motores de inferencia en navegador.
- Educacion y divulgacion sobre LLM desde cero: al ser un modelo entrenado desde inicializacion aleatoria con datos de un solo idioma y arquitectura documentada, sirve para explicar el ciclo completo de entrenamiento, tokenizacion BPE y despliegue en el borde.
- Asistente conversacional ligero en vietnamita para dispositivos Android con 8 GB o mas de RAM, donde el consumo de memoria WASM de 1,0 a 1,1 GB es asumible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son mediciones de velocidad y fidelidad en un Intel Core i7-11800H sin GPU:

| Motor | Tamano de pesos | Tiempo de carga | Base 1x | PoE Batch-2 | Paridad vs referencia |
|---|---:|---:|---:|---:|---|
| PyTorch BF16 (8 hilos) | 2.117,1 MB | ~12 s | ~4,0 tok/s | 2,0 tok/s | Referencia |
| WASM SIMD128 (1 hilo) | 634,8 MB | 0,79 s | 6,14 tok/s | 3,64 tok/s | cos = 0,999978 vs AVX2 nativo |
| C++17 AVX2 nativo (4-12 hilos) | 634,8 MB | 0,68 s | 21,51 tok/s | 15,15 tok/s | FP32 max_err = 0,000000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo publicado, que es CPU-only (WASM o AVX2). No se distribuyen pesos en formatos GPU como safetensors o GGUF.
- Memoria en navegador: el runtime WASM reserva aproximadamente 1,0 a 1,1 GB de memoria lineal.
- GPU recomendadas: no disponibles; el proyecto no documenta ejecucion en GPU.
- Compatibilidad consumer: funciona en CPU de escritorio y portatil. En navegador se recomienda escritorio con Chrome 91+, Edge 91+, Firefox 89+ o Safari 16.4+, y Android con 8 GB de RAM o mas. En iOS Safari las pestanas con limite de memoria por pestana pueden recargarse.
- Opciones de despliegue: runtime WASM propio (meiiie.wasm), motor nativo C++17 AVX2 y, para referencia, PyTorch BF16. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,14 tok/s en WASM de un hilo y 21,51 tok/s en AVX2 con 4-12 hilos en un i7-11800H; el modo PoE reduce la velocidad a 3,64 tok/s (WASM) y 15,15 tok/s (AVX2).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia estructural, el modelo se situa en la franja de 1B parametros con contexto de 2048 tokens y licencia Apache 2.0, pero no se dispone de datos de rendimiento frente a alternativas comparables.

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Meiiie 1B v4 | 1.058,2 M | 2048 | Apache 2.0 | MEIIIE01 Q4_0 + WASM/AVX2 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una base de conocimiento factual: al ser un checkpoint base de 25.000 millones de tokens sin grounding por recuperacion, puede inventar fechas, nombres o citas literarias.
- Deriva en generaciones largas: mas alla de unos 250 a 300 tokens generados, un modelo base de 1B puede repetir motivos narrativos.
- Cobertura linguistica restringida al vietnamita; no hay datos de calidad en otros idiomas.
- Sin ajuste por instrucciones ni RLHF: el seguimiento de instrucciones complejas no esta garantizado.
- Consumo de memoria elevado para navegador (1,0 a 1,1 GB de memoria lineal WASM), con riesgo de recarga en pestanas de iOS Safari.
- Formato de pesos propietario MEIIIE01: no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto no ofrece garantias de exactitud ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hacamy123456/Meiiie-1B-v4-WASM
- Demo en navegador: https://meiiie.holilihu.online
- Repositorio GitHub: https://github.com/meiiie/meiiie-wasm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
