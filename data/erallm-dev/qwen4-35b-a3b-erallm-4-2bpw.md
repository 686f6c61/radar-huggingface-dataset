# erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw

## Resumen

Qwen4-35B-A3B-EraLLM-4.2bpw es un checkpoint cuantizado a baja precision del modelo base Qwen/Qwen4-35B-A3B, publicado por erallm-dev. Se trata de una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, comprimida a una tasa medida de 4,2401 bits por peso (bpw) en el formato nativo `erallm-checkpoint` v1. El resultado ocupa 27,85 GiB en disco, frente a los aproximadamente 70 GB que requeriria el modelo en BF16, y esta disenado para ejecutarse de forma nativa tanto en CUDA (una unica RTX 4090) como en Metal (Apple Silicon con mas de 32 GB de memoria unificada).

El problema que resuelve es el de servir un modelo MoE de 35B en hardware de consumo sin renunciar apenas a fidelidad. Segun los datos del autor, la divergencia KL media frente a la referencia BF16 es de 0,049016 sobre 530.000 tokens de evaluacion, un valor inferior al de alternativas como Unsloth UD-Q4_K_XL (0,051801) o ExLlamaV3 4,17bpw (0,057604), con un tamano en disco notablemente menor (7,77 GiB menos que UD-Q4_K_XL). La relevancia actual radica en que combina una tasa de bits muy baja con una calidad cercana a la del modelo original y un rendimiento de decodificacion de 214 tok/s en RTX 4090.

El checkpoint emplea cuantizacion con codificacion de trellis (trellis-w15) y una tabla de embeddings por capa (PLE) separada de 9,69 GiB. No es compatible con `transformers` ni con llama.cpp: requiere el runtime `erallm`, que debe compilarse desde el codigo fuente del proyecto, ya que aun no hay publicacion en crates.io. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), checkpoint en formato `erallm-checkpoint` v1 |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,2 bpw (4,2401 bpw medidos), codec trellis-w15 |
| Idiomas soportados | multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `erallm-checkpoint` v1: 6 shards safetensors codificados + `ple_table.bin` (contenedor Q4PLES1) + `manifest.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. Sobre esa base, erallm-dev aplica una cuantizacion post-entrenamiento con codificacion de trellis (trellis-w15) que alcanza 4,2401 bpw medidos. El checkpoint separa los tensores principales (18,14 GiB en 6 shards) de una tabla de embeddings por capa (PLE) de 9,69 GiB almacenada en un contenedor propio `Q4PLES1`. El `manifest.json` actua como unico punto de entrada y declara la topologia, los codecs por tensor, los `eos_token_ids`, el digest del codebook y el SHA-256 de la PLE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos no aparecen en la informacion proporcionada. La innovacion tecnica destacable es el propio esquema de cuantizacion: un unico directorio de checkpoint ejecutable de forma nativa en CUDA y Metal, con fidelidad medida mediante divergencia KL frente a BF16 sobre 530.000 tokens (1.038 secuencias de 512 tokens), evaluada sobre los 256 tokens mas probables de la referencia. El autor reporta paridad de salida greedy en texto y codigo con 128 tokens generados.

## Capacidades

- Generacion de texto y conversacion multilingue, segun los tags del modelo (text-generation, conversational, multilingual).
- Razonamiento y generacion de codigo: el autor verifica paridad de salida greedy en texto y codigo frente a la referencia.
- Soporte de plantilla de chat mediante `chat_template.jinja` heredada del modelo base.
- Tokenizacion basada en `tiktoken.model`, con `eos_token_ids` declarados en el manifiesto.
- Ejecucion nativa en CUDA (RTX 4090) y Metal (Apple Silicon), con servidor HTTP via `erallm serve`.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision o audio en la documentacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con una RTX 4090: el checkpoint cabe en 18,62 GiB de VRAM pico con prompt de 512 tokens (18,94 GiB con 4K), lo que permite servir un MoE de 35B en una GPU de consumo de 24 GB sin offload a CPU.
- Asistente de codigo en el IDE: con 214,5 tok/s en prompts de codigo de 512 tokens y paridad greedy verificada en codigo, es adecuado para autocompletado y generacion de funciones en local.
- Procesamiento por lotes de texto multilingue: la evaluacion FLORES de 7 idiomas (KL de 0,050609) y en chino (0,056433) indica fidelidad aceptable en traduccion y generacion multilingue.
- Inferencia en Apple Silicon: en un Mac con M4 Max y mas de 32 GB de memoria unificada, el checkpoint usa 29,0 GiB de RSS pico, lo que permite ejecutar el modelo sin GPU dedicada.
- Servicio HTTP interno: `erallm serve` expone el modelo en un puerto local, util para prototipos y entornos de desarrollo sin infraestructura cloud.
- Experimentacion con cuantizacion de baja precision: el formato y las metricas KL publicadas sirven para investigar el compromiso entre tasa de bits, tamano en disco y fidelidad en modelos MoE.
- Sustitucion de un modelo denso de menor tamano: con 3B parametros activos, el coste de decodificacion por token es contenido, lo que lo hace viable para generacion interactiva en hardware de consumo.

## Benchmarks y rendimiento

Fidelidad medida como divergencia KL media frente a BF16 sobre 530.000 tokens (menor es mejor):

| Checkpoint | Disco (GiB) | KL media | WikiText-2 | FLORES 7 idiomas | FLORES zh | Top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|
| EraLLM 4.2bpw | 27,85 | 0,049016 | 0,047759 | 0,050609 | 0,056433 | 90,30 |
| EraLLM 3.3bpw | 21,70 | 0,079905 | 0,078892 | 0,081187 | 0,105849 | 87,84 |
| Unsloth UD-Q4_K_XL | 35,62 | 0,051801 | 0,051065 | 0,052732 | 0,056638 | 89,78 |
| ggml Q4_K_M | 34,74 | 0,090807 | no disponible | no disponible | no disponible | 86,53 |
| ExLlamaV3 4,17bpw | 38,28 | 0,057604 | 0,057362 | 0,057911 | 0,062704 | 89,05 |

Rendimiento en RTX 4090 (media de 2 ejecuciones en caliente, 128 tokens generados):

| Checkpoint | Texto 512 | Codigo 512 | Texto 4K | VRAM pico (512) |
|---|---:|---:|---:|---:|
| EraLLM 4.2bpw | 214,0 tok/s | 214,5 tok/s | 204,8 tok/s | 18,62 GiB |
| EraLLM 3.3bpw | 216,2 tok/s | 217,5 tok/s | 207,2 tok/s | 15,16 GiB |
| ExLlamaV3 4,17bpw | 172,1 tok/s | 172,0 tok/s | 167,0 tok/s | 20,79 GiB |
| llama.cpp UD-Q4_K_XL (`-ncmoe 4`) | 126,2 tok/s | no disponible | no disponible | 21,88 GiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en CUDA: 18,62 GiB pico con prompt de 512 tokens y 18,94 GiB con 4K en la RTX 4090; el checkpoint ocupa 27,85 GiB en disco.
- GPU recomendadas: RTX 4090 (24 GB) como plataforma de referencia; el autor no documenta otros modelos de GPU.
- Cabe en GPU de consumo: si, en RTX 4090. La variante 3.3bpw (15,16 GiB pico) deja mas margen para KV en contextos largos en GPUs de 24 GB.
- Apple Silicon: requiere mas de 32 GB de memoria unificada; RSS pico de 29,0 GiB en M4 Max. Los Mac de 32 GB deben usar la variante 3.3bpw; los de 24 GB no son viables.
- Despliegue: exclusivamente mediante el runtime `erallm` (compilado desde fuente con `--features cuda` o binario Metal), con comandos `erallm run` y `erallm serve`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: 214,0 tok/s en decodificacion con prompt de 512 tokens y 204,8 tok/s con 4K en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EraLLM 4.2bpw (este) | 35B totales / 3B activos | no disponible | 0,049016 | Apache-2.0 | Hugging Face, runtime propio |
| EraLLM 3.3bpw | 35B totales / 3B activos | no disponible | 0,079905 | Apache-2.0 | Hugging Face, runtime propio |
| Unsloth UD-Q4_K_XL | 35B totales / 3B activos | no disponible | 0,051801 | Apache-2.0 (heredada) | Hugging Face, llama.cpp |
| ExLlamaV3 4,17bpw | 35B totales / 3B activos | no disponible | 0,057604 | Apache-2.0 (heredada) | Hugging Face, ExLlamaV3 |
| ggml Q4_K_M | 35B totales / 3B activos | no disponible | 0,090807 | Apache-2.0 (heredada) | Hugging Face, llama.cpp |

Todas las alternativas derivan del mismo modelo base Qwen/Qwen4-35B-A3B, por lo que comparten parametros y licencia; la diferencia esta en el esquema de cuantizacion, el tamano en disco, la fidelidad y el runtime necesario.

## Limitaciones y advertencias

- El checkpoint no es cargable con `transformers`, vLLM, llama.cpp, Ollama ni TGI: requiere el runtime `erallm`, que debe compilarse desde el codigo fuente porque aun no hay publicacion en crates.io.
- El acceso directo al hub (`erallm run erallm-dev/...`) esta planificado pero no implementado; hay que descargar el directorio con `hf download` y pasar la ruta local.
- La fidelidad se evalua mediante divergencia KL frente a BF16, no mediante benchmarks academicos; no hay datos de MMLU, HumanEval o GSM8K para estimar la degradacion en tareas concretas.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; la cuantizacion a 4,2 bpw anade una degradacion adicional, con un 9,70 % de tokens en los que el top-1 difiere de la referencia BF16.
- La longitud de contexto no esta documentada; el consumo de KV cache en contextos largos no se puede planificar con los datos publicados.
- En Apple Silicon, los Mac de 32 GB deben usar la variante 3.3bpw y los de 24 GB no son viables; en CUDA, el margen de VRAM sobre 24 GB es de unos 5 GiB con prompt de 512 tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de las metricas del autor.
- La licencia Apache-2.0 permite uso comercial, pero el runtime `erallm` debe verificarse por separado en cuanto a su licencia y madurez.

## Enlaces

- Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Coleccion Qwen4-35B-A3B · EraLLM: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/erallm/erallm
- ADR-0004 (superficie publica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
- Grafico de frontera de Pareto: https://erallm.dev/fig/pareto-frontier-1600.webp
