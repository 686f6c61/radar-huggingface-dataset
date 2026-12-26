# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario hletrd (proyecto vinculado a Xylolabs) y empaquetada específicamente para las NPU Tensix de Tenstorrent. Se trata de una conversión de precisión en formato block-floating-point `bfloat4_b` con disposición de pesos en *tiles* (Tensix tiles), pensada para ejecutarse sobre el stack `tt-metal`/`ttnn`/`tt-forge` mediante el runner `tensix-runner` v0.2.0 o superior. El modelo base es un MoE multimodal de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, orientado a tareas de image-text-to-text.

La relevancia de esta ficha radica en que es una de las primeras exportaciones comunitarias de un modelo Qwen3.6 en precisión de 4 bits empaquetada para hardware Tensix (Blackhole, Wormhole), lo que permite ejecutar un modelo de 35B con cuantización agresiva en aceleradores de bajo consumo. El autor reporta una divergencia media de KL de 0,05013 frente al modelo en `bf16` sobre 8.188 posiciones de texto en inglés y coreano, y ofrece métricas de rendimiento y consumo energético medidas sobre Blackhole p300c.

El repositorio ocupa 23,6 GB y contiene únicamente la carpeta `bfp4-packed/`; no se publican pesos en `safetensors` estándar para uso directo con `transformers` sin desempaquetado previo. La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer multimodal; incluye atención, DeltaNet, expertos enrutados y compartidos (según la descripción del autor) |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo base; no disponible como dato verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point de 4 bits) para atención, DeltaNet, expertos enrutados y compartidos; resto en `bf16` |
| Idiomas soportados | No disponibles (la evaluación de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `bfp4-packed/` (tensores empaquetados en *tiles* Tensix); se puede desempaquetar a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 35B parámetros totales y 3B activos, según la denominación del repositorio. La exportación Tensix conserva la estructura del modelo base pero aplica cuantización de bloque a 4 bits (`bfloat4_b`) a los módulos de atención, las capas DeltaNet y todos los expertos (enrutados y compartidos), mientras que el resto de componentes permanece en `bf16`. Los pesos se reorganizan en *tiles* compatibles con el formato nativo de las NPU Tensix.

No se proporciona información sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento específicas de esta exportación. La única métrica de calidad publicada es la divergencia media de KL de 0,05013 frente al modelo en `bf16`, calculada sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). El proceso de cuantización se apoya en la herramienta `tensix-bfp-gptq`.

## Capacidades

- Generación de texto multimodal: pipeline declarado `image-text-to-text`, con soporte de entradas de imagen y texto.
- Razonamiento y generación de texto de propósito general, heredados del modelo base Qwen3.6.
- Procesamiento multilingüe: los idiomas no están listados de forma explícita, pero la evaluación de calidad cubre inglés y coreano.
- Ejecución sobre NPU Tensix (Blackhole, Wormhole) a través de `tensix-runner` v0.2.0 o superior, con soporte de trazado y *kernels* personalizados.
- Soporte de ejecución multipunto con paralelismo de tensor (TP2, TP4) documentado sobre Blackhole p300c.
- No se documentan capacidades de tool calling, function calling, agentes o modo de razonamiento explícito; el modelo base podría soportarlas pero no es información disponible aquí.

## Casos de uso

- Inferencia multimodal en hardware Tensix: desplegar un modelo de 35B (3B activos) en aceleradores Blackhole p300c con 1, 2 o 4 chips para cargas de imagen y texto, aprovechando el formato `bfloat4_b` que reduce el repo a 23,6 GB.
- Investigación sobre cuantización de bloques a 4 bits: usar la métrica KL publicada y los scripts de `tensix-bfp-gptq` para comparar `bfloat4_b` frente a otras precisiones en modelos MoE multimodales.
- Evaluación de eficiencia energética: con 0,606 J/token en un único chip Blackhole a 54,8 W, el modelo encaja en estudios de coste energético por token en despliegues de borde y centros de datos de baja potencia.
- Prototipado de aplicaciones de image-text-to-text sobre `ttnn`: gracias al soporte de `--image` en `tensix-runner` v0.2.0, se pueden construir demos de descripción de imágenes y respuesta a preguntas visuales en entornos con NPU Tensix.
- Benchmarking de paralelismo tensorial en NPUs: el autor publica throughput con TP1, TP2 y TP4 (90,53 / 108,28 / 116,97 tok/s en *steady state*), útil para calibrar estrategias de reparto en TT-QuietBox 2.
- Integración en agentes de código: la model card incluye una instrucción tipo *prompt* para que un agente de programación ejecute el modelo en `tensix-runner`, escenario útil para automatizar *setups* de evaluación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, *plain decode*, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Calidad reportada: KL media de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia coreana). Las ejecuciones con 1, 2 y 4 chips coinciden con el modo *eager* en 32 de 32 casos según el autor.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c; también se mencionan Wormhole como marca de la familia). Requiere `tensix-runner` v0.2.0 o superior.
- No está diseñado para GPU convencionales; el formato `bfp4-packed/` es específico de Tensix y hay que desempaquetar a `bf16` para usar con `transformers`.
- Tamaño del repositorio: 23,6 GB (carpeta `bfp4-packed/`).
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) sobre TT-QuietBox 2 con TDP de 180 W.
- Consumo y eficiencia: 54,8 W (1 chip), 103,1 W (2 chips) y 183,9 W (4 chips); 0,606 / 0,952 / 1,573 J por token.
- Throughput en *steady state*: hasta 116,97 tok/s con 4 chips.
- Opciones de despliegue: `tensix-runner` (con `--chips` y `--trace`); para `transformers`, desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia no reportada explícitamente; se ofrecen cifras de *prompt processing* (pp512) y generación (tg128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware / formato | Rendimiento publicado |
|---|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Tensix-BFP4 | 35B (3B activos, no verificado) | No disponible | Apache 2.0 | NPU Tensix, `bfp4-packed/` | KL 0,05013; hasta 116,97 tok/s en 4 chips Blackhole |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B (3B activos) | No disponible | Apache 2.0 | GPU/CPU, `safetensors` (precisión completa) | No disponible en la información proporcionada |
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix | 35B (3B activos) | No disponible | Apache 2.0 | NPU Tensix, `bfp4-packed/` | Mismo perfil que esta ficha (proyecto relacionado) |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar para GPU) porque no están en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce degradación respecto a `bf16`: se reporta KL media de 0,05013 sobre texto en inglés y coreano; el impacto en tareas multimodales no está cuantificado.
- El formato `bfp4-packed/` es específico de Tensix; no se puede cargar directamente con `transformers` sin desempaquetar a `bf16`, ni ejecutar en GPU estándar.
- Requiere `tensix-runner` v0.2.0 o superior y las versiones concretas de `ttnn` y `tensix-kernels` indicadas por el autor; variaciones de versión pueden romper el trazado o los *kernels*.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad del modelo base en esta model card.
- Los idiomas soportados no están listados; la evaluación de calidad solo cubre inglés y coreano.
- La longitud de contexto y la arquitectura exacta del modelo base no se detallan en la información disponible.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo base y no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto se declara independiente de Tenstorrent Inc.; sus marcas (Tenstorrent, Tensix, Blackhole, Wormhole) son propiedad de dicha empresa.
- Correspondencia de salida: las ejecuciones con 1, 2 y 4 chips coinciden con el modo *eager* en 32 de 32 casos, lo que no garantiza paridad completa en todas las tareas.
- No hay información sobre tool calling, function calling, capacidades de agentes ni modo de razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runner `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: archivo `BENCHMARKS.md` en la raíz del repositorio (referenciado en la model card)
- Registro de cambios: archivo `NOTICE` en la raíz del repositorio (referenciado en la model card)
- Exportación relacionada en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
