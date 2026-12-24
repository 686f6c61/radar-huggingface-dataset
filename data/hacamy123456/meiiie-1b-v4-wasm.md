# hacamy123456/Meiiie-1B-v4-WASM

## Resumen

Meiiie 1B v4 es un modelo de lenguaje de 1.058,2 millones de parametros entrenado desde inicializacion aleatoria por Neko Core exclusivamente con datos en vietnamita. Esta release concreta no es el checkpoint en si, sino un empaquetado orientado a ejecucion en navegador: los pesos del modelo base de 25.000 millones de tokens se serializan en un binario Q8_0 de 1.064,8 MB en formato propio `MEIIIE01`, acompanado de un runtime WebAssembly SIMD128 de 96,8 KB que permite inferencia 100 % local en el cliente, sin servidor.

La arquitectura es un transformer decoder-only de 20 capas con dimension de modelo 2048, 16 cabezas de atencion y 4 cabezas KV (GQA), mas un bloque de feed-forward de 5632. Incorpora componentes propios del autor: bloques `Canon-4`, `BlockAttnRes` con `block_size = 4`, un modulo `Engram-65k` de dimension 256, `SmearGate`, `ValueResidual`, QK-Norm y `logit_softcap = 30.0`. La longitud de contexto maxima es de 2048 tokens con `rope_theta = 100000.0`.

Su relevancia es doble: por un lado, un modelo de 1B entrenado desde cero para un unico idioma de recursos medios como el vietnamita; por otro, una demostracion de despliegue en el borde con cuantizacion Q8_0 y un runtime WASM de menos de 100 KB, con audits de divergencia KL frente a la referencia FP32 documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y bloques propietarios (`Canon-4`, `BlockAttnRes`, `Engram-65k`, `SmearGate`, `ValueResidual`, QK-Norm, `logit_softcap = 30.0`) |
| Parametros totales | 1.058,2 M (991,1 M unicos con `embed`/`lm_head` atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`rope_theta = 100000.0`); KV-cache configurable en el runtime, con las medidas moderadas en `kv=512` y `kv=1536` |
| Tipos de cuantizacion | Q8_0 (por defecto, `group_size = 32`), Q4_0 (respaldo compacto); normas, sesgos y gates en FP32; KV-cache en BF16 |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `MEIIIE01` (`.mbin`): `meiiie_1b_v4_q8.mbin` (1.064,8 MB) y `meiiie_1b_v4_q4.mbin` (634,8 MB); runtime `meiiie.wasm` (96,8 KB) compilado con `wasm32-wasi -O3 -msimd128`; tokenizer `tokenizer.json` (2,29 MB) |

Dimensiones internas: `d_model = 2048`, `n_layers = 20`, `n_heads = 16`, `n_kv_heads = 4`, `ffn_hidden = 5632`. Tokenizer `vn-bpe-32768-v2` con vocabulario de 32.768 entradas, normalizacion NFC y BPE ByteLevel al estilo GPT-2.

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo con atencion multi-cabeza agrupada (16 cabezas de consulta frente a 4 de clave/valor). Sobre el bloque convencional, el autor anade modificaciones: `BlockAttnRes` con `block_size = 4`, `ValueResidual`, `SmearGate`, normalizacion de Q y K, un modulo `Engram-65k` de dimension 256 —presumiblemente una memoria o tabla de rasgos estaticos de 65.536 entradas, el nombre no se detalla en la model card— y un `logit_softcap` de 30,0 que acota los logits antes del softmax.

El entrenamiento parte de inicializacion aleatoria y consume 25.000 millones de tokens exclusivamente en vietnamita. La model card describe el checkpoint como "base" y limpio, es decir, sin ajuste por instrucciones, y senala explicitamente que no es una base de conocimiento factico. El modo conversacional `Meiiie · Hon Tan Van (PoE)` no se obtiene por fine-tuning, sino por decodificacion: una combinacion Product-of-Experts con pesos compartidos (`0.45 logP(<|tanvan|>) + 0.55 logP(BaseChat)`) sobre el mismo checkpoint, acompasada de penalizaciones anti-repeticion entre turnos (`prev_assistant_ids`), bloqueo de bucles en 7-gramas y guardas contra spam de puntuacion.

En el plano de la cuantizacion, el autor justifica Q8_0 frente a Q4_0 con audits de logits contra la referencia PyTorch FP32 (`meiiie_1b_v4_best_base.pt`): Q4_0 introduce entre 0,106 y 0,609 nats de KL, mientras que Q8_0 lo reduce a 0,0014-0,0078 nats con coseno 0,999987. No se documentan detalles sobre composicion del corpus, regimen de optimizacion ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en vietnamita, con enfasis declarado en prosa expresiva y conversacion literaria.
- Modo conversacional `Meiiie · Hon Tan Van (PoE)` por decodificacion Product-of-Experts con dos cabezas de distribucion sobre los mismos pesos.
- Inferencia 100 % local en navegador via WebAssembly SIMD128, con runtime de 96,8 KB y slab de pesos en memoria lineal WASM.
- Ejecucion nativa en C++ con AVX2 (segun el titulo del proyecto).
- Dos perfiles de cuantizacion conmutables: Q8_0 para maxima fidelidad y Q4_0 para dispositivos con poca RAM.
- Soporte de KV-cache en BF16 con tamano configurable (`kv=512` o `kv=1536` en las mediciones publicadas).
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Demo en navegador sin backend: el runtime `meiiie.wasm` y el binario Q8_0 permiten servir generacion de texto vietnamita desde una pagina estatica, sin coste de GPU ni de servidor, gracias a la ejecucion en WASM SIMD128.
- Investigacion de inferencia en el borde: util como banco de pruebas para estudiar latencia, uso de memoria lineal WASM y fidelidad de cuantizacion (KL y coseno frente a FP32) en un modelo de 1B real.
- Aplicaciones de escritorio o moviles con RAM limitada: el binario Q4_0 (634,8 MB) y un KV-cache de 512 tokens dejan el consumo en torno a 706 MB, lo que permite integrarlo en apps Android con 8 GB o mas de RAM.
- Generacion de prosa y textos literarios en vietnamita: el autor orienta explicitamente el checkpoint a prosa expresiva y conversacion literaria, ambito donde el modo PoE con `logit_softcap` y guardas anti-repeticion resulta mas adecuado que un chat generico.
- Prototipado linguistico rapido para vietnamita: al estar entrenado solo en `vi`, sirve como base para evaluar tokenizacion (`vn-bpe-32768-v2`), perplejidad y cualidades estilisticas antes de invertir en modelos mayores.
- Escenarios sin conectividad o con requisitos de privacidad: al ejecutarse integramente en el cliente, los prompts no salen del dispositivo, algo relevante para demos educativas o entornos con datos sensibles.
- Experimentacion con arquitecturas propias: los bloques `BlockAttnRes`, `Engram-65k`, `SmearGate` y `ValueResidual` permiten reproducir o comparar variantes frente a transformer estandar usando el binario `MEIIIE01` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni evaluaciones de terceros). Las unicas metricas publicadas son de fidelidad de cuantizacion frente a la referencia FP32:

| Build | Tamano | RAM WASM (`kv=512` / `kv=1536`) | Coseno vs FP32 | KL vs FP32 |
|---|---:|---:|---:|---:|
| Q8_0 (por defecto) | 1.064,8 MB | 1.136,4 MB / 1.264,4 MB | 0,999987 | 0,0014 a 0,0078 |
| Q4_0 (compacto) | 634,8 MB | 706,4 MB / 835 MB | 0,998263 | 0,1060 a 0,6087 |

## Requisitos de hardware

- VRAM/RAM para inferencia: Q8_0 requiere aproximadamente 1,14 GB de memoria lineal WASM con `kv=512` y 1,26 GB con `kv=1536`; Q4_0 baja a 706,4 MB y 835 MB respectivamente. En GPU dedicada, un binario de 1.064,8 MB cabe en tarjetas de 4 GB o mas, aunque el proyecto no publica metricas nativas con GPU.
- GPU recomendadas: no disponibles en la documentacion; el enfoque principal es CPU con AVX2 y WebAssembly SIMD128.
- Compatibilidad con GPU de consumo: si, por tamano cabria en cualquier GPU consumer actual (RTX 3060 12 GB, RTX 4090, etc.), pero no hay datos de rendimiento publicados para CUDA.
- Navegadores recomendados: Chrome 91+, Edge 91+, Firefox 89+ y Safari 16.4+; en Android se recomienda 8 GB de RAM o mas. Las pestanas de iOS Safari con limite de ~1 GB pueden recargar.
- Opciones de despliegue: runtime WASM propio (`meiiie.wasm`, `wasm32-wasi`, SIMD128) en navegador; implementacion nativa en C++ con AVX2; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es `MEIIIE01` propio.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo en el navegador ni en CPU nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Meiiie 1B v4 (esta ficha) | 1.058,2 M (991,1 M unicos) | 2048 | Vietnamita | Apache 2.0 | `MEIIIE01` (Q8_0/Q4_0) + WASM | Runtime de 96,8 KB para navegador; 25.000 M de tokens de entrenamiento |
| Qwen2.5-1.5B | 1.500 M | 32.768 | Multilingue (incluye vietnamita) | Apache 2.0 | safetensors, GGUF | Ecosistema amplio (llama.cpp, vLLM); mayor contexto |
| Gemma 2 2B | 2.600 M | 8.192 | Multilingue | Gemma Terms | safetensors, GGUF | Restricciones de licencia distintas a Apache 2.0 |
| Llama 3.2 1B | 1.200 M | 128.000 | Multilingue | Llama 3.2 Community | safetensors, GGUF | Contexto muy superior; no especializado en vietnamita |

Las cifras de Qwen2.5-1.5B, Gemma 2 2B y Llama 3.2 1B son de caracteristicas publicas conocidas y se aportan como referencia de categoria; la model card de Meiiie 1B v4 no incluye comparativa propia ni metricas de calidad frente a estos modelos.

## Limitaciones y advertencias

- No es una base de conocimiento factico: el autor indica que es un checkpoint base de 25.000 millones de tokens sin grounding por recuperacion, por lo que la probabilidad de fabricar datos facticos concretos es alta.
- Al estar entrenado exclusivamente en vietnamita, su competencia en castellano, ingles u otros idiomas es practicamente nula; no debe usarse en aplicaciones multilingues.
- Contexto de solo 2048 tokens, muy por debajo de los 32K-128K de los modelos contemporaneos de tamano similar.
- Sin soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines automatizados con herramientas.
- Memoria alta para navegador: Q8_0 necesita 1,14-1,26 GB de memoria lineal WASM; en iOS Safari las pestanas con limite de ~1 GB pueden recargarse.
- El modo conversacional depende de trucos de decodificacion (PoE, penalizaciones de 7-gramas, guardas de puntuacion) y no de ajuste por instrucciones; cabe esperar deriva estilistica o repeticiones fuera de la configuracion recomendada.
- El formato `MEIIIE01` es propietario y solo lo consume el runtime del autor; fuera de el, los pesos no son directamente cargables en llama.cpp o vLLM.
- Licencia Apache 2.0: permitida la explotacion comercial, con las obligaciones de atribucion y aviso habituales.
- Solo Q8_0 replica fielmente la voz FP32 del checkpoint; Q4_0 introduce hasta 0,609 nats de KL y puede degradar la prosa, segun las propias mediciones del autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de terceros sobre su calidad ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hacamy123456/Meiiie-1B-v4-WASM
- Demo en navegador: https://meiiie.holilihu.online/#meiiie-tanvan
- Repositorio GitHub del runtime WASM: https://github.com/meiiie/meiiie-wasm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
