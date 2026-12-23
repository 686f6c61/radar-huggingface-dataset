# 1bit-MONSTER/ZAYA1-base-GGUF

## Resumen

ZAYA1-base-GGUF es la conversión a formato GGUF del modelo Zyphra/ZAYA1-base, publicada por el usuario 1bit-MONSTER. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de aproximadamente 8.840 millones de parámetros en su forma completa, con 40 capas, 16 expertos y una ventana de contexto de 32.768 tokens, según los metadatos del repositorio. El modelo base procede de Zyphra y se distribuye bajo licencia Apache 2.0.

La relevancia de este repositorio radica en que el checkpoint original de Zyphra usa un layout Megatron que transformers no puede cargar directamente; el autor ha desarrollado un conversor propio (integrado en su fork de llama.cpp) que lo mapea al layout estándar de ZAYA. Además, el repositorio ofrece cuatro variantes de cuantización (BF16, Q8_0, Q6_K y Q4_K_M) con métricas de calidad medidas frente a la referencia BF16, lo que permite evaluar el compromiso entre tamaño y fidelidad.

Es un modelo base (no post-entrenado para instrucciones), orientado a tareas de generación de texto y evaluación de perplejidad, y su despliegue requiere el fork de llama.cpp del autor o el motor 1bit, ya que el llama.cpp upstream no soporta la arquitectura ZAYA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas, 16 expertos, rope theta 1e6 |
| Parametros totales | 8.840.233.464 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según la variante Q4_K_M) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-base emplea una arquitectura MoE con 40 capas y 16 expertos, con un valor de rope theta de 1e6 que permite extender el contexto hasta 32.768 tokens. El checkpoint original de Zyphra utiliza un layout Megatron que no es cargable por transformers; el conversor del autor (en su fork de llama.cpp, PR #14) lo remapea al layout estándar de ZAYA. Según la model card, convertir Zyphra/ZAYA1-8B-legacy de esta forma produce tensores byte-idénticos a los de Zyphra/ZAYA1-8B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo es de tipo base, es decir, no está ajustado para seguir instrucciones. La conversión a GGUF se realizó el 27 de noviembre de 2026 desde Zyphra/ZAYA1-base@191077981b16, y las cuantizaciones Q8_0 y Q6_K se generaron posteriormente con llama-quantize (sin importance matrix para Q6_K). El conversor escribe los pesos de la convolución agrupada en orden tap-major, que es lo que espera el grafo del modelo.

## Capacidades

- Generación de texto autoregresiva en modo base (sin ajuste a instrucciones).
- Razonamiento y modelado de lenguaje general, evaluable mediante perplejidad en wikitext-2.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades de visión o audio: no disponibles.
- Conversacional: el tag "conversational" aparece en los metadatos del Hub, pero al ser un modelo base no se garantiza un comportamiento conversacional ajustado.

## Casos de uso

- Evaluación de perplejidad y benchmarking de cuantizaciones: el repositorio incluye métricas de KLD y same top-1 frente a BF16, lo que permite usar el modelo para validar pipelines de cuantización en wikitext-2 y comparar instrumentos de medida.
- Investigación sobre arquitecturas MoE: al ser un modelo base con 16 expertos y 40 capas, es adecuado para estudiar el comportamiento de expertos, routing y eficiencia de inferencia en entornos de investigación.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para experimentos de ajuste o destilación en tareas específicas, aunque para fine-tuning convendría partir del checkpoint original de Zyphra.
- Despliegue en hardware de consumo: la variante Q4_K_M (5,57 GB) cabe en GPUs consumer y permite ejecutar inferencia local con el fork de llama.cpp del autor, útil para prototipos y demos.
- Generación de texto en pipelines de investigación: con 32.768 tokens de contexto, puede emplearse para tareas de continuación de texto largo y análisis de documentos en entornos controlados.
- Validación de conversores y formatos: el repositorio documenta el proceso de conversión Megatron→ZAYA→GGUF, por lo que es útil como referencia para desarrolladores que necesiten portar checkpoints con layouts no estándar.
- Pruebas de rendimiento en hardware específico: la model card incluye mediciones en Strix Halo (Radeon 8060S) con prefill y decode, útil para comparar throughput en plataformas AMD.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización frente a la referencia BF16 (wikitext-2, 8 chunks de 512 tokens, CPU, llama-perplexity --kl-divergence):

| Archivo | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| ZAYA1-base-BF16.gguf (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| ZAYA1-base-Q8_0.gguf (recomendado) | 9,49 GB | 0,0069 | 95,78 % |
| ZAYA1-base-Q6_K.gguf | 7,35 GB | 0,0438 | 89,02 % |
| ZAYA1-base-Q4_K_M.gguf | 5,57 GB | 0,1798 | 80,00 % |

Perplejidad en wikitext-2 (60 chunks de 512 tokens, Q4_K_M en Vulkan/Radeon 8060S): 8,53 ± 0,17. La referencia BF16 mide 7,5074 ± 0,4293 en las ventanas de validación. El modelo post-entrenado ZAYA1-8B obtiene 32,13 en la misma prueba (la perplejidad de texto crudo favorece a los modelos base).

Rendimiento medido en Strix Halo (AMD Ryzen AI Max+ 395, Radeon 8060S) con ZAYA1-base-Q4_K_M.gguf y llama.cpp build 5776842df:

| Medición | Tok/s |
|---|---|
| Prefill pp512 | 2.775 ± 347 |
| Decode tg128 | 146 ± 8,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB para BF16, 9,5 GB para Q8_0, 7,4 GB para Q6_K y 5,6 GB para Q4_K_M (tamaños de archivo; la VRAM real depende del overhead del runtime).
- GPU recomendadas: para BF16, GPUs con 24 GB o más (RTX 4090, A100 40/80 GB, H100); para Q8_0, GPUs de 12-16 GB; para Q4_K_M, GPUs de 8 GB en adelante.
- Cabe en GPU consumer: sí, en RTX 4090 (BF16 y Q8_0), y en GPUs de 8-12 GB con Q4_K_M. También se ha medido en Radeon 8060S (Strix Halo) con Vulkan.
- Opciones de despliegue: fork de llama.cpp del autor (rama 1bit/hrx-vulkan-patched) o el motor 1bit (comando `1bit serve -m ZAYA1-base-Q4_K_M.gguf --device hrx`). El llama.cpp upstream no soporta ZAYA.
- Latencia y throughput estimados: en Strix Halo con Q4_K_M, prefill de 2.775 tok/s y decode de 146 tok/s (mediciones de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1-base-GGUF (este) | 8,84 B (MoE, 16 expertos) | 32.768 | Apache 2.0 | GGUF | Conversión de Zyphra/ZAYA1-base; requiere fork de llama.cpp |
| Zyphra/ZAYA1-base | 8,84 B (MoE) | 32.768 | Apache 2.0 | Megatron (no cargable por transformers) | Checkpoint original |
| Zyphra/ZAYA1-8B | no disponible | no disponible | no disponible | no disponible | Versión post-entrenada; PPL 32,13 en wikitext-2 |
| Zyphra/ZAYA1-8B-legacy | no disponible | no disponible | no disponible | no disponible | Conversión produce tensores byte-idénticos a ZAYA1-8B |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, Llama o Qwen) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El propio autor advierte que Q6_K y Q4_K_M están por debajo de su umbral de calidad (95 % same top-1); solo Q8_0 lo cumple. Q6_K y Q4_K_M deben usarse solo cuando el tamaño importe más que la fidelidad.
- Es un modelo base: no está ajustado para seguir instrucciones ni para uso conversacional fiable, pese al tag "conversational" del Hub.
- Requiere el fork de llama.cpp del autor o el motor 1bit; no funciona con llama.cpp upstream ni, presumiblemente, con transformers sin el conversor.
- Los GGUFs deben provenir del conversor del autor, que escribe los pesos de la convolución agrupada en orden tap-major; otras conversiones podrían no ser compatibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base, la generación no está alineada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; heredada del modelo base.
- La validación de calidad se realizó en CPU con 8 chunks de 512 tokens, una muestra reducida; las métricas pueden no generalizar a otros dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-base
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PR de conversión: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
