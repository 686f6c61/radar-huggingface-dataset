# erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw

## Resumen

Qwen4-35B-A3B-EraLLM-6.1bpw es una cuantizacion de 6,1430 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario erallm-dev dentro del ecosistema de runtime EraLLM. Se trata de un checkpoint de tipo MoE (mezcla de expertos) con 35B de parametros totales y 3B activos, pensado para servir generacion de texto y conversacion multilingue en entornos locales de alta capacidad. El repositorio ocupa 40,33 GiB en disco, con 25,86 GiB correspondientes a los shards no-PLE y 14,45 GiB a la tabla PLE de 6 bits (formato Q4PLES1).

La relevancia de esta variant concreta es que reduce el peso del modelo un 5,72 GiB frente a ExLlamaV3 6,08 bpw y 15,54 GiB frente a un GGUF Q8_0, manteniendo una divergencia KL comparable (0,026333 en Public 530k y 0,017965 en Chat 152i macro KL, medido contra un teacher BF16 evaluado en FP32). Esta orientada a equipos con al menos 64 GB de memoria unificada en Apple Silicon (Metal) o configuraciones CUDA con 32 GB o mas de VRAM, incluyendo multi-GPU. La licencia es Apache-2.0, lo que facilita su uso comercial y su redistribucion.

El modelo no usa `transformers` como runtime: los pesos solo se cargan con `erallm >= v0.1.5` (recomendado v0.3.0), lo que condiciona su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada del transformer de Qwen4-35B-A3B; cuantizacion trellis-w15 con tabla PLE Q4PLES1 de 6 bits y normalizacion RMSNorm de convencion zero-centred |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B en el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6,1430 bpw (medido); variantes hermanas de 3,3 / 4,2 / 5,1 / 6,1 bpw; contenedor PLE Q4PLES1 de 6 bits, lm_head affine-8, proyecciones densas de prefijo en BF16 |
| Idiomas soportados | multilingue (sin lista cerrada en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de EraLLM (checkpoint `erallm`), no compatible con `transformers` ni GGUF/safetensors estandar |
| Tamano en disco | 40,33 GiB (25,86 GiB no-PLE + 14,45 GiB PLE) |
| Manifiesto / revision | `78351087` |
| Runtime minimo | erallm >= v0.1.5 (recomendado v0.3.0) |
| Backends soportados | Metal (Apple Silicon) y CUDA (Linux, Windows x64 en v0.3.0) |
| Descargas | 221 |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35B de parametros totales y 3B activos por token. La cuantizacion emplea la tecnica trellis-w15 del proyecto EraLLM y una tabla PLE (parameter-level embedding / lookup) de 6 bits en formato Q4PLES1 repartida en 8 shards. Los shards no-PLE se almacenan en 6,1430 bpw y las proyecciones densas del prefijo y el lm_head se conservan en BF16 y affine-8 respectivamente para minimizar la perdida de fidelidad. La normalizacion usa RMSNorm con pesos centrados en cero (`norm_convention = "zero_centred"`), lo que obliga a usar `erallm >= v0.1.5`.

No constan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion pertenece a Qwen/Qwen4-35B-A3B y no se detalla en la ficha proporcionada. Si se describe el metodo de evaluacion de la cuantizacion: divergencia KL medida contra un teacher BF16 en precisión FP32 con reduccion de vocabulario completo en FP64 y enrutamiento Hard Top-8, con dos conjuntos de referencia (Public 530k y Chat 152i macro). El checkpoint declara la innovacion `MoE slab coalescing` en erallm v0.3.0, que reduce el pico de VRAM entre 0,93 y 1,11 GiB respecto a v0.2.0, y soporte nativo de Windows x64 con CUDA.

## Capacidades

- Generacion de texto y conversacion en modo chat (pipeline `text-generation`, tags `conversational` y `multilingual`).
- Razonamiento y generacion de codigo y matematicas, heredados del modelo base Qwen4-35B-A3B (sin benchmarks publicados en esta ficha).
- Capacidades multilingues; la informacion disponible no detalla la lista de idiomas.
- Integracion con una API HTTP compatible con OpenAI (`/v1/chat/completions`) mediante `erallm serve`.
- Ejecucion en Apple Silicon con Metal y en NVIDIA CUDA (Linux y Windows x64 en v0.3.0).
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistente local en estacion de trabajo Apple Silicon: con 64 GB de memoria unificada se puede cargar el checkpoint completo en Metal con lectura mmap zero-copy de la tabla PLE de 14,45 GiB, util para desarrollo y pruebas sin dependencia de la nube.
- Servidor privado de chat para equipos pequenos: `erallm serve --backend cuda` expone una API compatible con OpenAI, de modo que herramientas y clientes existentes pueden apuntar a un endpoint on-premise con licencia Apache-2.0.
- Evaluacion de calidad de cuantizacion en un proyecto de investigacion: permite reproducir las metricas de KL (`0.026333` en Public 530k y `0.017965` en Chat 152i macro) y compararlas con ExLlamaV3 6,08 bpw o GGUF Q8_0 usando `erallm-eval`.
- Pipeline de generacion de texto en produccion para equipos con GPU de 32 GB o multi-GPU: el reparto 25,86 GiB no-PLE + 14,45 GiB PLE en host permite encajar en configuraciones que no admiten cuantizaciones BF16 equivalentes.
- Referencia de maxima fidelidad dentro de la familia EraLLM 6 bpw: cuando prima la precision sobre el rendimiento y se dispone de 64 GB de Mac o de una GPU A100/H100 o un par de GPU de 24 GB, esta variante ofrece la menor divergencia KL publicada frente al teacher BF16.
- Migracion de pruebas entre backends: el mismo checkpoint se ejecuta en Metal y CUDA, lo que permite validar respuestas en portatil Apple Silicon y desplegar la misma version en servidores NVIDIA.
- Formacion y demos tecnicas sobre cuantizacion trellis y MoE: el autor publica el manifiesto y las metricas por variante, lo que lo convierte en una pieza didactica concreta para estudiar el compromiso entre bpw y divergencia KL.

## Benchmarks y rendimiento

### Calidad de cuantizacion (divergencia KL frente a teacher BF16 en FP32)

| Variante | bpw | Disco | Public 530k KL | Chat 152i macro KL | Manifiesto |
|---|---:|---:|---:|---:|---|
| 3.3bpw | 3,3030 | 21,70 GiB | 0,082364 | 0,069777 | `efee59b2` |
| 4.2bpw | 4,2401 | 27,85 GiB | 0,047462 | 0,035512 | `fc16d853` |
| 5.1bpw | 5,0988 | 33,48 GiB | 0,033720 | 0,024894 | `a7cb3b23` |
| 6.1bpw (esta variant) | 6,1430 | 40,33 GiB | 0,026333 | 0,017965 | `78351087` |

Comparativa indicada por el autor: `-5,4%` en Public 530k KL frente a ExLlamaV3 6,08 bpw siendo 5,72 GiB mas pequeno, y `-3,2%` frente a GGUF Q8_0 siendo 15,54 GiB mas pequeno, con empate en Chat macro dentro del intervalo de confianza del 95%.

### Rendimiento en RTX 4090 (CUDA, erallm v0.3.0, sin speculative decoding)

| Variante | Rendimiento | VRAM pico |
|---|---|---:|
| 3.3bpw | 215,6 tok/s | 14,51 GiB |
| 4.2bpw | 213,2 tok/s | 18,18 GiB |
| 5.1bpw | 147,3 tok/s | 21,50 GiB |
| 6.1bpw (esta variant) | No medido en 24 GB (requiere >24 GiB de VRAM) | >24 GiB |

Prefill en RTX 4090: 11,0k-12,5k tok/s para 3,3 y 4,2 bpw, con `--speculative off`. El autor indica que el tiempo en Apple Silicon Metal y la RSS pico de la export v2 6.1bpw no se han vuelto a medir, y que la matriz EvalScope 1.15.1 de 5 benchmarks ha quedado en `n=4.958` items comunes de Global-MMLU-Lit.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- Almacenamiento en disco: 40,33 GiB (25,86 GiB no-PLE + 14,45 GiB PLE).
- VRAM o memoria unificada minima: >=64 GB en Apple Silicon (Metal) o >=32 GB por GPU / multi-GPU en CUDA con PLE alojado en host.
- No cabe en una GPU consumer de 24 GB (RTX 4090, RTX 3090) para offload completo en CUDA; para esa categoria se recomienda 5.1bpw (21,50 GiB), 4.2bpw (18,18 GiB) o 3.3bpw (14,51 GiB).
- GPU recomendadas: A100 40 GB, A100 80 GB, H100, L40S o similar con >=32 GB; en Apple Silicon, Mac con 64 GB o mas de memoria unificada (M2/M3/M4 Max o Ultra).
- Runtime y despliegue: `erallm >= v0.1.5` (recomendado v0.3.0) instalado via `cargo` o binarios de GitHub Releases; el `erallm serve` expone una API compatible con OpenAI en el puerto indicado. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Preparacion: `erallm check --checkpoint <dir> --json` en v0.3.0 verifica el manifiesto; `hf download` o el resolutor integrado `<org>/<repo>[:rev]` (con `--offline` opcional) descargan el checkpoint.
- Rendimiento y latencia: no disponibles para esta variante en GPU; el autor advierte que las mediciones de Metal y la RSS pico no se han refrescado tras la export v2. En RTX 4090 las variantes 3,3 y 4,2 bpw rinden ~213-216 tok/s con 11,0k-12,5k tok/s de prefill, lo que da una referencia del orden de magnitud esperable.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Public 530k KL | Chat macro KL | Licencia | Runtime |
|---|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B-EraLLM 6.1bpw | 35B (3B activos) | 6,1430 bpw | 40,33 GiB | 0,026333 | 0,017965 | Apache-2.0 | erallm >= v0.1.5 |
| ExLlamaV3 6,08 bpw | 35B (3B activos) | 6,08 bpw | ~46,05 GiB (derivado) | ~5,4% peor | no disponible | segun ExLlamaV3 / Qwen4 | ExLlamaV3 |
| GGUF Q8_0 | 35B (3B activos) | Q8_0 | ~55,87 GiB (derivado) | ~3,2% peor | empate dentro de 95% CI | segun Qwen4 | llama.cpp / Ollama |
| Qwen4-35B-A3B-EraLLM 5.1bpw | 35B (3B activos) | 5,0988 bpw | 33,48 GiB | 0,033720 | 0,024894 | Apache-2.0 | erallm |
| Qwen4-35B-A3B-EraLLM 4.2bpw | 35B (3B activos) | 4,2401 bpw | 27,85 GiB | 0,047462 | 0,035512 | Apache-2.0 | erallm |
| Qwen4-35B-A3B-EraLLM 3.3bpw | 35B (3B activos) | 3,3030 bpw | 21,70 GiB | 0,082364 | 0,069777 | Apache-2.0 | erallm |

Los tamanos de ExLlamaV3 y GGUF son derivados de la diferencia declarada por el autor (5,72 GiB y 15,54 GiB respectivamente) y no se publican como cifras exactas en la informacion disponible. No se dispone de datos de modelos comparables fuera de la familia EraLLM y de las referencias citadas por el autor.

## Limitaciones y advertencias

- Compatibilidad: solo se carga con `erallm >= v0.1.5`; versiones anteriores no pueden abrir el checkpoint. No funciona con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Restriccion de VRAM: el reparto 25,86 GiB no-PLE + 14,45 GiB PLE impide el offload completo en una unica GPU de 24 GiB; es obligatorio usar 32 GB o mas, multi-GPU o Apple Silicon con >=64 GB.
- Metricas de rendimiento incompletas: el autor aun no ha re-medido tiempos Metal ni RSS pico de la export v2 6.1bpw, y la matriz EvalScope 1.15.1 esta en `n=4.958` items comunes; no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen4-35B-A3B; la informacion disponible no detalla sesgos conocidos, composicion del dataset de entrenamiento ni filtros de seguridad.
- Idiomas: etiquetado generico como multilingue; no se publica la lista de idiomas ni la calidad por idioma.
- Contexto: longitud de contexto no disponible; en produccion conviene verificar el limite efectivo del modelo base antes de asumir ventanas largas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base y las herramientas de terceros (ExLlamaV3, llama.cpp) tienen sus propias condiciones que deben respetarse.
- Runtime joven: erallm es un proyecto en fase temprana (v0.1.5 - v0.3.0) con cambios frecuentes de formato, como ilustra la incompatibilidad de formato PLE Q4PLES1 de 6 bits y la convencion de normalizacion zero-centred; conviene fijar version y verificar el manifiesto `78351087`.
- La descarga nativa del Hub sin CLI `hf` no esta implementada todavia (pendiente en ADR-0004 del proyecto).
- El checkpoint tiene 221 descargas y 0 likes en el momento de la consulta; es una ficha con poca validacion comunitaria.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-6.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.3bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-3.3bpw
- Variante 4.2bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-4.2bpw
- Variante 5.1bpw: https://huggingface.co/erallm-dev/Qwen4-35B-A3B-EraLLM-5.1bpw
- Coleccion EraLLM para Qwen4-35B-A3B: https://huggingface.co/collections/erallm-dev/qwen4-35b-a3b-erallm-6b18bc2590b458908b93f589
- Sitio del proyecto: https://erallm.dev
- Repositorio en GitHub: https://github.com/erallm/erallm
- Releases y binarios: https://github.com/erallm/erallm/releases
- Paquete en crates.io: https://crates.io/crates/erallm
- Herramientas Python en PyPI: https://pypi.org/project/erallm/
- ADR-0004 (superficie publica): https://github.com/erallm/erallm/blob/main/docs/adr/0004-single-brand-public-surface.md
