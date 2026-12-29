# 1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom

## Resumen

`1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom` es una tarjeta Loom publicada por 1bit-MONSTER que empaqueta los pesos cuantizados en GGUF (`q4_k_m`) de Qwen/Qwen2.5-Coder-1.5B-Instruct para ejecutarlos sobre aceleradores AMD mediante la pila HRX/Loom. No contiene pesos propios: el repositorio incluye programas `.loom` y un `model.json` que referencian el GGUF original de Qwen en una revisión fijada, y `loom-fetch` descarga y verifica el sha256 de los pesos. Es, por tanto, una pieza de infraestructura de despliegue más que un modelo nuevo.

El modelo subyacente es un transformer denso de 1.500 millones de parámetros especializado en código e instrucciones, con licencia Apache 2.0. El interés de la tarjeta está en las medidas que acompañan: el propio autor advierte de que la calidad del `q4_k_m` queda por debajo de su umbral interno (88,3 % de coincidencia top-1 y KLD medio de 0,0425 frente a BF16, cuando su barra publicada es del 95 %), e incluye una escala completa de cuantizaciones medidas (Q8_0 y q4_k_m frente a F16) que ninguna alcanza ese umbral.

Además, la tarjeta documenta rendimiento en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151): 16,08 ms de TTFT, 6.735 tok/s de prefill y 172 tok/s de decodificación, con soporte exclusivo para kernels RDNA 3/3.5. La relevancia actual reside en que abre una ruta de inferencia nativa en GPUs integradas de AMD, pero con calidad y compatibilidad de hardware estrictamente acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; la tarjeta fija `q4_k_m` (medida junto a Q8_0 y F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF externo (referenciado, no alojado en el repositorio); artefactos propios en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1,5B parámetros afinado para instrucciones y generación de código. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos corresponden a la model card original de Qwen y no aparecen en esta tarjeta.

La innovación de esta publicación no está en el entrenamiento sino en el empaquetado de ejecución: los programas `.loom` derivan de `loom-skills port.sh` (MIT) y del port de referencia `loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom`, y generan kernels dirigidos a RDNA 3/3.5 (gfx11). La tarjeta documenta además un proceso de validación de cuantizaciones con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, comparando los logits de cada cuantización contra el F16 de referencia (PPL 16,5238 ± 0,8037): Q8_0 obtiene 93,65 ± 0,38 % de coincidencia top-1 (KLD 0,0133) y q4_k_m 87,94 ± 0,51 % (KLD 0,0423). La ejecución Loom no devuelve logprobs, por lo que la KLD en la ruta Loom no se mide.

## Capacidades

- Generación de texto y de código con enfoque instructivo.
- Razonamiento y matemáticas de ámbito general, propios de la familia Qwen2.5-Coder.
- Soporte de modo think: la tarjeta menciona "etiquetas think" y verifica el renderizado de prompts con el modo activado y desactivado (26/26 coincidencias).
- Capacidad multilingüe: no disponible en la información proporcionada (depende del modelo base).
- Vertex/visión/audio: no disponible; el modelo base es solo texto.
- Integración con la pila HRX/Loom: exposición mediante `loom-serve` con API compatible `/v1/chat/completions`, con presets de chat y gestión de pools de memoria (`--pool_backing=fixed`).
- Tool calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en entornos AMD integrados: desplegar un asistente de autocompletado y chat sobre Ryzen AI Max+ 395 aprovechando las medidas de la tarjeta (16 ms de TTFT y 6.735 tok/s de prefill), lo que permite iterar con repositorios de tamaño medio.
- Evaluar la ruta Loom frente a llama.cpp-HRX: la tarjeta incluye un brazo de referencia medido, útil para testing de regresiones de kernels y comparativas de motor en hardware Strix Halo.
- Prototipos de agentes con ventana de 4k: la tarjeta mide 144 tok/s de decodificación tras un prompt de ~4k tokens, adecuado para procesos de refactorización que necesitan contexto amplio.
- Servidor local de código para desarrollo: exponer `loom-serve` en `127.0.0.1:18311` como backend OpenAI-compatible para plugins de IDE o scripts de generación de tests.
- Enseñanza e investigación de cuantizaciones: la escala KLD/top-1 publicada sirve como caso de estudio para medir el coste de calidad de q4_k_m frente a Q8_0 y F16.
- CI/CD con validación de calidad: incluir `loom-fetch` y la comprobación de sha256 en pipelines para garantizar reproducibilidad de pesos en entornos AMD.

## Benchmarks y rendimiento

| Métrica | Tarjeta Loom (q4_k_m) | Ruta llama.cpp-HRX (referencia) |
|---|---|---|
| TTFT (ms) | 16,08 (15,1-18,5) | 37,73 (20,0-112,4) |
| pp512 (tok/s) | 6.735,08 (6.593,6-6.905,1) | 4.997,22 (1.541,7-6.478,6) |
| tg128 (tok/s) | 172,13 (161,5-181,9) | 174,78 (164,2-175,8) |
| tg @4k (tok/s) | 144,22 (134,6-151,8) | 57,33 (49,6-67,8) |
| Precisión (8 prompts × 64 tokens, greedy) | 87,5 % | 87,5 % |

Escala de calidad de cuantizaciones frente al F16 de referencia (PPL 16,5238 ± 0,8037):

| Archivo | Tamaño | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| F16 (referencia, unsloth/…) | 3,09 GB | 0,0000 | 100,00 % |
| Q8_0 | 1,89 GB | 0,0133 | 93,65 ± 0,38 % |
| q4_k_m (esta tarjeta) | 1,12 GB | 0,0423 | 87,94 ± 0,51 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware validado: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Los kernels generados apuntan a RDNA 3/3.5 (gfx11) y no se ejecutan en RDNA 4 (gfx12, por ejemplo RX 9070 XT o R9700).
- VRAM: no se indica un requisito mínimo; el archivo GGUF de 1,12 GB (q4_k_m) es el que se carga.
- GPU de consumo: cabe en el dispositivo integrado Strix Halo; no hay confirmación de funcionamiento en otras GPUs de consumo (NVIDIA o AMD RDNA 4).
- Despliegue: `loom-fetch` y `loom-serve` de `hrx-loom` (versión 0.3.0 para instalación, medidas con 0.2.0), con backend llama.cpp-HRX como alternativa de referencia. vLLM, Ollama y TGI no aparecen documentados para esta tarjeta.
- Rendimiento medido: 172 tok/s de decodificación a 128 tokens y 144 tok/s tras contexto de ~4k; el brazo Loom supera al de referencia en prefill largo (7.828,5 vs 5.268,6 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Esta tarjeta (Qwen2.5-Coder-1.5B-Instruct, Loom q4_k_m) | 1,5B | no disponible | Apache 2.0 | HF; requiere hardware AMD Strix Halo |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (BF16) | 1,5B | no disponible | Apache 2.0 | HF, ejecutable en múltiples backends |
| unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF (F16) | 1,5B | no disponible | Apache 2.0 | HF; utilizado como referencia de logits |
| Qwen2.5-Coder-1.5B-Instruct GGUF vía llama.cpp | 1,5B | no disponible | Apache 2.0 | Universal, incluido hardware RDNA 4 y NVIDIA |

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: la tarjeta marca el modelo como "below our quality bar", con KLD 0,0425 frente a 0,0423 en la escala y 88,3 % / 87,94 % de coincidencia top-1.
- Ninguna cuantización de esta familia alcanza la barra del 95 %; incluso Q8_0 se queda en 93,65 %. Para calidad máxima, el autor recomienda el F16 completo (3,09 GB).
- Compatibilidad de hardware muy restringida: solo Strix Halo (gfx1151) está validado; los kernels fallan en RDNA 4.
- Los pesos no residen en el repositorio: la disponibilidad depende del GGUF upstream en una revisión fijada y de la verificación de sha256.
- La ruta Loom no permite medir KLD por ausencia de logprobs; la validación de calidad en esa ruta se limita a la precisión sobre 8 prompts.
- Riesgo de alucinación y sesgos: no documentados en la tarjeta; son los del modelo base Qwen2.5-Coder-1.5B, que no se detallan aquí.
- Idiomas soportados no declarados en la tarjeta.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones de atribución de la licencia del modelo base y de los programas derivados (`LICENSE-programs.md`, MIT para loom-skills).

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Referencia de logits F16: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Repositorio HRX: https://github.com/ROCm/hrx-system
- Familia del autor: https://huggingface.co/1bit-MONSTER#families
- Port de referencia: https://huggingface.co/loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom@a78f4fd5
- Perfil del autor de las tarjetas: https://huggingface.co/loom-fun
