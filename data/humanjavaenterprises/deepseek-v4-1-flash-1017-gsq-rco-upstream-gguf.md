# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF es un reempaquetado en formato GGUF de la cuantización IQ2_XXS realizada por ISTA-DASLab sobre el modelo DeepSeek-V4.1-Flash-1017 (748.494.628.464 parámetros totales), una arquitectura MoE de DeepSeek. El trabajo lo publica HumanjavaEnterprises y su aportación concreta es convertir los pesos al layout `deepseek41` que entiende el llama.cpp upstream estándar, de modo que el modelo se pueda ejecutar sin necesidad de usar el motor Strata ni forks de terceros.

El modelo original de ISTA se distribuye en el layout propio de Strata junto a un fichero Engram separado de 103 GB que el llama.cpp upstream no sabe cargar. En esta versión, los pesos cuantizados son byte a byte idénticos a los de ISTA (no se ha recuantizado nada), pero se reorganizan para que la tabla Engram se lea de forma perezosa desde disco durante la generación. El resultado ocupa 248,8 GB en disco, con unos 138 GB residentes en memoria y la tabla Engram de 110,6 GB permaneciendo en SSD.

La relevancia práctica está en que permite ejecutar un MoE de casi 748B parámetros en hardware de gama alta pero asequible (una GPU de 96 GB más RAM del sistema, o dos GPU de 96 GB) con velocidades de decodificación de 66-72 tok/s en una tarjeta y hasta ~163 tok/s en código con dos tarjetas y decodificación especulativa DSpark. La licencia es MIT y el pipeline es text-generation con formato conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de DeepSeek, layout `deepseek41` para llama.cpp |
| Parámetros totales | 748.494.628.464 (~748B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 32768` y `-c 16384`) |
| Tipos de cuantización | IQ2_XXS (cuantización GSQ-RCO de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 ficheros, uno de ellos la tabla Engram leída de forma perezosa) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE de DeepSeek en su variante V4.1-Flash, con 748.494.628.464 parámetros totales. El fichero reparte los pesos en cuatro shards GGUF: tres con la mayor parte de los tensores (48,3 GB, 48,9 GB y 41,0 GB) y un cuarto de 110,6 GB que contiene la tabla Engram empaquetada como un único tensor `per_layer_token_embd`, leído de forma perezosa desde disco por el llama.cpp upstream.

La cuantización subyacente es la GSQ-RCO IQ2_XXS de ISTA-DASLab. HumanjavaEnterprises no recuantiza: todos los tensores cuantizados son idénticos byte a byte a los de ISTA y el cambio consiste únicamente en el reempaquetado al layout `deepseek41`. Según la model card, el modelo base es DeepSeek-V4.1-Flash-1017. Se menciona que la variante abliterada hermana fue cuantizada desde BF16 con el mapa de tipos de ISTA y una imatrix calculada sobre el propio modelo, cubriendo los 15.360 expertos. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

Como técnica de aceleración, la model card documenta el uso de decodificación especulativa con el drafter DSpark de unsloth (MIT, 8 GB, cuantización Q8_0), con aceptación de borradores del ~78-84% y aumentos de rendimiento del 30-45% en código. También se mencionan las opciones `--moe-cache-mib` de llama.cpp (2026-11-03 o posterior) para mantener en VRAM una caché de los expertos más calientes mientras el resto residen en RAM.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, formatos de chat con `--chat-template-kwargs`).
- Razonamiento y matemáticas: la model card reporta 97,2% en GSM8K y 83,6% en MMLU para la variante abliterada hermana cuantizada con la misma metodología; en los ejemplos de evaluación de este reempaquetado se citan 243/250 en GSM8K y 418/500 en MMLU con el drafter activado.
- Generación de código: es el escenario donde la model card reporta el mayor rendimiento, con hasta ~163-175 tok/s en dos GPU de 96 GB y decodificación especulativa.
- Modo de pensamiento: los ejemplos de ejecución desactivan `enable_thinking` mediante `--chat-template-kwargs '{"enable_thinking":false}'`, lo que indica que el modelo implementa etiquetas think conmutable.
- Expertos MoE: 15.360 expertos según la model card (cubiertos en la imatrix de la variante abliterada).
- Capacidades de agente, tool calling y multilingüismo: no documentadas en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- **Generación de código en producción con asistencia de autocompletado**: con dos GPU de 96 GB y el drafter DSpark se alcanzan ~163 tok/s (hasta 175 con `--spec-draft-n-max 4`), lo que permite integrar el modelo en pipelines de CI/CD y revisores automáticos de cambios con latencias compatibles con uso interactivo.
- **Razonamiento matemático en entornos de evaluación**: la model card reporta 243/250 en GSM8K, por lo que el modelo es adecuado para resolver problemas aritméticos multi-paso en pipelines de validación de datos o como solver interno en entornos de agentes.
- **Inferencia local en un solo servidor de gama alta**: con una GPU de 96 GB (por ejemplo, una tarjeta de clase H100/96 GB) y ~130 GB de RAM, el modelo decodifica a 66-72 tok/s, lo que hace viable un servicio conversacional de un solo inquilino en un nodo dedicado.
- **Despliegue sobre voluntad de memoria reducida**: al leerse la tabla Engram de forma perezosa desde SSD, el footprint residente baja a ~138 GB, comparable a cuantizaciones de ~140 GB como UD-IQ1_M, permitiendo ejecutar el modelo en servidores con menos VRAM si se reduce `--moe-cache-mib` (rendimiento de ~18 tok/s sin caché de expertos).
- **Evaluación comparativa de cuantizaciones GSQ**: al ser byte a byte idéntico a la cuantización de ISTA-DASLab, sirve como referencia reproducible para comparar su calidad frente a otras cuantizaciones (por ejemplo, las de unsloth) sin recuantizar.
- **Integración en llama.cpp upstream**: el modelo funciona con `llama-server` estándar (commit `ca8daad1` o posterior, 2026-11-03), de modo que los equipos que ya usan llama.cpp pueden desplegarlo sin adoptar Strata ni un fork.
- **Investigación sobre decodificación especulativa**: la model card documenta que con `--spec-draft-n-max 2` se obtienen 80-102 tok/s en código con un 78-84% de borradores aceptados, lo que lo convierte en un banco de pruebas realista para experimentos de decodificación especulativa a gran escala.
- **Atención al cliente o asistentes conversacionales de contexto largo**: los ejemplos de ejecución usan `-c 32768` y `--np 1`, lo que indica que el modelo soporta ventanas de al menos 32.768 tokens en una sola petición.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| GSM8K | 243/250 | Variante abliterada hermana con DSpark activado en una tarjeta de 96 GB |
| GSM8K | 242/250 | Misma variante sin DSpark |
| MMLU | 418/500 | Variante abliterada hermana con DSpark |
| MMLU | 415/500 | Misma variante sin DSpark |
| Test de rechazos (refusals) | 19/20 | Variante abliterada (vs 19/20 en el build original citado) |
| Decodificacion 1 GPU 96 GB + RAM | 66-72 tok/s | Caché de 80 GB de expertos calientes |
| Decodificacion 1 GPU 96 GB sin caché de expertos | ~18 tok/s | Con `--moe-cache-mib` eliminado |
| Decodificacion 1 GPU 96 GB + DSpark | 80-102 tok/s (código), 68-74 (prosa) | Aceptación de borradores 78-84% |
| Decodificacion 2 GPU 96 GB | ~86 tok/s | Sin drafter |
| Decodificacion 2 GPU 96 GB + DSpark | ~163 tok/s (código), ~100 (prosa) | ~75 + ~73 GiB de VRAM en uso |
| Decodificacion 2 GPU 96 GB + DSpark `--spec-draft-n-max 4` | ~175 tok/s (código), ~93 (prosa) | Sesgo hacia código |

Nota: la model card indica que la salida con decodificación especulativa a temperatura 0 no es bit-idéntica a la decodificación plana (issue #31472 de llama.cpp), por lo que las evaluaciones deben ejecutarse con el drafter desactivado. Los resultados de GSM8K y MMLU proceden de la variante abliterada hermana, no de este reempaquetado exacto.

## Requisitos de hardware

- **VRAM y RAM mínimas**: una GPU de 96 GB más ~130 GB de RAM libre para una configuración con caché de 80 GB de expertos calientes; sin caché de expertos el requisito de VRAM baja y el rendimiento cae a ~18 tok/s. La model card reporta ~75 + ~73 GiB de VRAM ocupados en el caso de dos tarjetas de 96 GB.
- **GPU recomendadas**: una o dos GPU de 96 GB (clase H100 96 GB o equivalente); no se documentan resultados en GPU de consumo.
- **GPU de consumo**: no cabe en una RTX 4090 ni en tarjetas consumer equivalentes dadas las dimensiones reportadas; no hay datos de ejecución en consumer en la información disponible.
- **Estructura de almacenamiento**: 248,8 GB en disco, con el shard 4 (`…-00004-of-00004.gguf`, 110,6 GB, tabla Engram) obligatoriamente en SSD; en disco duro la decodificación de prompt corto con texto nuevo cae a 17-21 tok/s.
- **Opciones de despliegue**: llama.cpp upstream `ca8daad1` (2026-11-03) o posterior, que incluye `--moe-cache-mib` y el arreglo de caché de prompt #30944; el commit `de5122d8` (2026-10-27) funciona pero más lento. Se ha probado con `llama-server` en build `29bf7a1b`. No se documenta vLLM, TGI ni Ollama.
- **Rendimiento esperado**: entre ~18 tok/s (una GPU sin caché de expertos) y ~175 tok/s (dos GPU con DSpark, sesgo a código). El modelo es memory-bandwidth bound: la model card recomienda usar un número de hilos igual al número de núcleos físicos, ya que los hyperthreads redundaron en menor rendimiento.
- **Decodificación especulativa opcional**: drafter DSpark de unsloth en cuantización Q8_0 (8 GB), en la misma tarjeta, con `--spec-type draft-dspark -ngld 99`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF (éste) | 748B totales | no disponible (ejemplos a 32k) | MIT | Hugging Face, GGUF para llama.cpp upstream | Cuantización IQ2_XXS, tabla Engram de 110,6 GB leída de forma perezosa |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 748B totales | no disponible | no disponible | Hugging Face | Original GSQ-RCO; requiere Strata |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF (UD-IQ1_M) | 748B totales | no disponible | no disponible | Hugging Face | ~140 GB residentes, cuantización distinta |
| OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated | 748B totales | no disponible | no disponible | Hugging Face | Variante abliterada, cuantizada desde BF16 con imatrix propia |

## Limitaciones y advertencias

- **Alucinación**: no se han publicado tasas de alucinación en la información disponible; al ser un modelo de 748B cuantizado a IQ2_XXS, el comportamiento sobre conocimiento factual depende de la cuantización y debe validarse antes de producción.
- **Idiomas**: la model card no declara idiomas soportados; no hay garantía documentada de calidad multilingüe.
- **Contexto**: no se declara la longitud máxima de contexto; los ejemplos usan 32.768 y 16.384 tokens, por lo que esas son las ventanas validadas, no necesariamente el límite del modelo.
- **Licencia MIT**: es permisiva para uso comercial, pero la model card no documenta restricciones adicionales del modelo base ni de la cuantización de ISTA-DASLab. Conviene revisar la ficha de ISTA y de DeepSeek-V4.1-Flash antes de un despliegue comercial.
- **Requiere SSD para la tabla Engram**: durante la generación se lee el shard de 110,6 GB; en disco duro la decodificación de texto nuevo tras prompt corto cae a 17-21 tok/s.
- **Dependencia de versión de llama.cpp**: se necesita `ca8daad1` (2026-11-03) o posterior; versiones anteriores funcionan pero son más lentas, y el uso de `--moe-cache-mib` solo está disponible desde esa fecha.
- **Decodificación especulativa y evaluaciones**: la salida con el drafter DSpark activado no es bit-idéntica a la decodificación plana a temperatura 0 (issue #31472 de llama.cpp), por lo que los resultados de benchmark deben medirse con el drafter desactivado.
- **Variante abliterada**: la model card indica que en la variante abliterada los rechazos se reducen, no se eliminan (7 de 20 frente a 19 de 20); la model card habla de un modelo abliterado hermano, no de éste.
- **Rendimiento dependiente de la memoria**: la decodificación está limitada por ancho de banda de memoria; el número de hilos debe igualarse a los núcleos físicos (los hyperthreads son contraproducentes).
- **Estado de la publicación**: el repositorio tiene 958 descargas y 0 likes en el momento de la consulta, y es un reempaquetado de terceros sobre el trabajo de ISTA-DASLab y DeepSeek; la trazabilidad de la cuantización no está verificada más allá de la afirmación de "byte-identical" de la model card y los checksums en `SHA256SUMS`.

## Enlaces

- [Hugging Face: HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF](https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Cuantización original: ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF)
- [Repositorio de conversión y guía: github.com/HumanjavaEnterprises/deepseek-v41-upstream](https://github.com/HumanjavaEnterprises/deepseek-v41-upstream)
- [Evaluaciones del repositorio: EVALS.md](https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/EVALS.md)
- [Receta de construcción: build/README.md](https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md)
- [Variante abliterada en Hugging Face: OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated](https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated)
- [Variante abliterada reempaquetada: HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF](https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF)
- [Drafter DSpark: unsloth/DeepSeek-V4.1-Flash-1017-GGUF](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF)
- [llama.cpp upstream](https://github.com/ggml-org/llama.cpp)
- [Issue llama.cpp #30944 (caché de prompt)](https://github.com/ggml-org/llama.cpp/issues/30944)
- [Issue llama.cpp #31472 (decodificación especulativa a temperatura 0)](https://github.com/ggml-org/llama.cpp/issues/31472)
