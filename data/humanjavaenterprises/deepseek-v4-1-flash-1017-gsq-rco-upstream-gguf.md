# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF es una redistribución en formato GGUF del cuantizado IQ2_XXS de DeepSeek-V4.1-Flash, un modelo de lenguaje de arquitectura MoE con 748.494.628.464 parámetros totales. El cuantizado original lo produjo ISTA-DASLab con su método GSQ-RCO, pero en un layout propietario (Strata) que llama.cpp estándar no puede cargar. Este repositorio, publicado por HumanjavaEnterprises, reempaqueta esos mismos pesos sin recuantizar en el layout `deepseek41` que sí entiende el llama.cpp upstream, de modo que el modelo puede ejecutarse en un motor estándar sin forks ni dependencias de terceros.

La relevancia práctica del repositorio es que hace accesible un modelo de casi 750B parámetros en hardware relativamente modesto: alrededor de 138 GB residentes, con la tabla Engram de 103 GB leída de forma perezosa desde disco, y velocidades de decodificación de 66-72 tok/s en una sola GPU de 96 GB más RAM. Incluye además instrucciones para decodificación especulativa con el drafter DSpark de unsloth, que eleva el rendimiento en código a 80-102 tok/s.

El modelo se distribuye bajo licencia MIT y está pensado para text-generation conversacional. La información disponible no detalla la composición del dataset de entrenamiento ni los idiomas soportados, por lo que esos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; layout GGUF `deepseek41` |
| Parametros totales | 748.494.628.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de referencia (`-c 32768`); 16.384 en la configuración para GPU menor |
| Tipos de cuantizacion | IQ2_XXS (método GSQ-RCO de ISTA-DASLab); sin recuantizar respecto al original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards, 248,8 GB en total) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, de arquitectura MoE con 748.494.628.464 parámetros totales. La información proporcionada no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se especifica el mecanismo de atención ni innovaciones de arquitectura más allá de la naturaleza MoE y de la presencia de una tabla Engram de 103 GB empaquetada como un único tensor `per_layer_token_embd`.

El cuantizado lo realizó ISTA-DASLab con su método GSQ-RCO en tipo IQ2_XXS. HumanjavaEnterprises no recuantizó: cada tensor cuantizado es byte-idéntico al de ISTA, y el trabajo consistió en reempaquetar los pesos al layout upstream de llama.cpp y verificar que las 17 claves de metadatos derivadas coinciden con la conversión independiente de unsloth. El repositorio incluye sumas SHA-256 en `SHA256SUMS` y documenta la herramienta de conversión y el procedimiento completo en su repositorio de GitHub.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat configurable mediante `--chat-template-kwargs`.
- Razonamiento matemático: 97,2% en GSM8K (250 preguntas) según las evaluaciones del autor.
- Conocimiento general: 84,4% en MMLU (500 preguntas).
- Modo thinking desactivable mediante el parámetro `enable_thinking` de la plantilla de chat.
- Decodificación especulativa compatible con el drafter DSpark de unsloth (MIT, 8 GB), con una tasa de aceptación de borradores del 78-84%.
- Ejecución en llama.cpp upstream con caché de expertos en VRAM (`--moe-cache-mib`) y lectura perezosa de la tabla Engram desde SSD.
- Soporte de tool calling, function calling, capacidades de agente, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de largo contexto: con 32.768 tokens de ventana en la configuración de referencia, el modelo puede mantener diálogos multi-turno con historial extenso y documentación adjunta, adecuado para atención al cliente o asistentes internos.
- Generación de código en producción: con el drafter DSpark alcanza 80-102 tok/s en código sobre una GPU de 96 GB, lo que lo hace viable para autocompletado y generación en pipelines de CI/CD donde la latencia importa.
- Razonamiento matemático y resolución de problemas: el 97,2% en GSM8K lo sitúa al nivel de la API de DeepSeek en precisión completa para tareas aritméticas y de razonamiento paso a paso.
- Despliegue on-premise con requisitos de privacidad: al ejecutarse en llama.cpp estándar sobre hardware propio, permite procesar datos sensibles sin salida a APIs externas, con licencia MIT que facilita la integración comercial.
- Evaluación e investigación de cuantización extrema: al ser byte-idéntico al cuantizado de ISTA, sirve como referencia reproducible para estudiar el impacto de IQ2_XXS en un modelo de 748B frente a alternativas como UD-IQ1_M.
- Prototipado con presupuesto de VRAM limitado: la configuración sin caché de expertos (`-ot 'exps=CPU'`) ofrece unos 18 tok/s en GPUs menores, suficiente para pruebas funcionales y desarrollo de integraciones antes de escalar hardware.
- Fine-tuning y experimentación sobre variantes: el repositorio hermano abliterated, cuantizado desde BF16 con imatrix propio, demuestra que el ecosistema permite derivar variantes con la misma receta.

## Benchmarks y rendimiento

| Métrica | ISTA GSQ-RCO (este) | unsloth UD-IQ1_M | DeepSeek API (precisión completa) |
|---|---|---|---|
| Perplejidad wikitext-2 | 3,507 ± 0,040 | 3,333 ± 0,037 | no disponible |
| GSM8K (250) | 97,2% | 96,4% | 96,8% |
| MMLU (500) | 84,4% | 84,6% | 87,0% |
| Decodificación (tok/s) | 31,9 | 24,3 | no disponible |

Mediciones realizadas en una RTX PRO 6000 Blackwell Max-Q (96 GB) con Xeon w5-3525 (16 núcleos) y 256 GB de RAM. Con caché de expertos de 80 GB en VRAM y todos los expertos en RAM, la decodificación alcanza 66-72 tok/s; con decodificación especulativa DSpark, 80-102 tok/s en código y 68-74 en prosa. La variante abliterated reporta GSM8K 97,2% y MMLU 83,6%.

## Requisitos de hardware

- VRAM estimada: una GPU de 96 GB permite 66-72 tok/s de decodificación con `--moe-cache-mib 80000`; GPUs menores funcionan reduciendo o eliminando la caché (unos 18 tok/s sin ella).
- RAM: aproximadamente 130 GB libres para alojar todos los expertos en memoria del sistema.
- Almacenamiento: 248,8 GB en disco para los cuatro shards; la tabla Engram de 110,6 GB se lee de forma perezosa desde SSD.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (96 GB) es la configuración medida; A100 80 GB o H100 podrían funcionar con caché de expertos reducida, aunque no se han publicado mediciones.
- GPU de consumo: no cabe en GPUs consumer de 24 GB con rendimiento práctico; requeriría descarga masiva a RAM y velocidades muy reducidas.
- Opciones de despliegue: llama.cpp upstream desde 2026-11-03 o posterior (commit de referencia `ca8daad1`), mediante `llama-server`. No es compatible con versiones anteriores ni con forks sin el layout `deepseek41`.
- Throughput: 66-72 tok/s de decodificación con caché de expertos; 31,9 tok/s en la configuración de comparación; 80-102 tok/s en código con DSpark. `-ub 2048` mejora el procesamiento de prompt entre 2,5 y 3,2 veces a cambio de unos 0,5 GB más de VRAM.
- Hilos: usar tantos como núcleos físicos; los hyperthreads penalizan en este cuantizado por estar limitado por ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este (GSQ-RCO IQ2_XXS upstream) | 748B | 32.768 | 97,2% | 84,4% | MIT | GGUF |
| unsloth UD-IQ1_M | misma clase (~140 GB residentes) | no disponible | 96,4% | 84,6% | no disponible | GGUF |
| ISTA-DASLab GSQ-RCO original | 748B | no disponible | no disponible | no disponible | no disponible | Strata + Engram |
| DeepSeek API (precisión completa) | 748B | no disponible | 96,8% | 87,0% | no disponible | API |

La diferencia principal frente a unsloth es la velocidad de decodificación (31,9 frente a 24,3 tok/s) con precisión de tareas equivalente; unsloth obtiene mejor perplejidad. Frente a la precisión completa, ambos cuantizados de 2 bits ceden unos 2,5 puntos de MMLU.

## Limitaciones y advertencias

- El cuantizado IQ2_XXS de 2 bits implica una pérdida de conocimiento medible: aproximadamente 2,5 puntos de MMLU respecto a la precisión completa.
- La perplejidad en wikitext-2 es superior a la del cuantizado UD-IQ1_M de unsloth (3,507 frente a 3,333).
- Requiere llama.cpp desde 2026-11-03 o posterior; versiones anteriores no cargan el layout o funcionan más lentas.
- La salida con decodificación especulativa a temperatura 0 no es bit-idéntica a la decodificación normal (issue #31472 de llama.cpp); las evaluaciones deben ejecutarse sin especulación.
- El rendimiento depende críticamente del ancho de banda de memoria y del almacenamiento: la tabla Engram se lee de disco de forma perezosa.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia MIT del repositorio no exime de verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017.
- El autor reporta 4/4 respuestas correctas en pruebas de sanidad a temperatura 0; no se han publicado evaluaciones exhaustivas independientes.
- Verificar la integridad de la descarga con `sha256sum -c SHA256SUMS` antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Cuantizado original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de conversión y documentación: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Evaluaciones detalladas: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/EVALS.md
- Receta de cuantización: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Variante abliterated: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Variante abliterated en GGUF upstream: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Drafter DSpark de unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue de caché de prompt: https://github.com/ggml-org/llama.cpp/issues/30944
- Issue de decodificación especulativa: https://github.com/ggml-org/llama.cpp/issues/31472
