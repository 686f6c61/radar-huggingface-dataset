# geoffsym/DavidAU_Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-basalt

## Resumen

Este repositorio contiene un pack cuantizado en formato Basalt del modelo DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, un fine-tune de Qwen/Qwen4-35B-A3B. El modelo es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos, con capacidad multimodal de entrada (image-text-to-text). La cuantizacion emplea expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hyper-connections en FP8, tabla n-gram en IQ4_NL, torre de vision en BF16 y un drafter Dflash2 para decodificacion especulativa.

El pack esta pensado para el motor Basalt 0.7.0 o superior sobre GPU NVIDIA Blackwell (`sm_120`), lo que restringe fuertemente su despliegue. Su interes practico es demostrar que un MoE de 35B con ventana de contexto de 1.048.576 tokens puede ejecutarse en una GPU de consumo de 16 GB (RTX 5060 Ti) con 22 GB de RAM del sistema, manteniendo velocidades de decodificacion superiores a 175 tokens por segundo.

La relevancia actual radica en la combinacion de contexto de un millon de tokens, vision dinamica y decodificacion especulativa sobre hardware consumer, aunque la dependencia de un runtime concreto y de arquitectura Blackwell limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision y drafter MTP/Dflash2 |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hyper-connections), IQ4_NL (tabla n-gram), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), 32,01 GiB, SHA-256 `6c8ea867e0a805dd8738caa480356a6a0c6bdebeee1948860d4a01907e53c9ca` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B totales y 3B activos por token. Sobre el se aplico un fine-tune (DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x) cuyo detalle de datos de entrenamiento, numero de tokens, composicion del dataset y tecnicas de alineacion (RLHF/DPO) no esta disponible en la informacion proporcionada. El pack Basalt anade una torre de vision en BF16, lo que habilita la modalidad image-text-to-text, y un drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa con precision de borrador en torno al 54-55 % en los benchmarks del autor.

La innovacion tecnica principal es la cuantizacion heterogenea por tipo de modulo: los expertos enrutados se almacenan en NVFP4, las proyecciones densas y la cabeza en int8, las hyper-connections en FP8 y la tabla n-gram en IQ4_NL. El autor indica que la calibracion de expertos (`--expert-stats`) no pudo ejecutarse en BF16 con vLLM por limitaciones de su hardware, por lo que los expertos se redondearon con escalas de minimos cuadrados, lo que anade aproximadamente 0,007 KLD (0,4 % top-1) respecto al pack calibrado oficial. El pack incluye los pesos MTP actualizados de Qwen publicados el 2026-12-07, verificados byte a byte contra jesdga/Qwen4-35B-A3B-Basalt.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Entrada multimodal de imagenes (pipeline image-text-to-text) con torre de vision en BF16 y modo `--vision dynamic`.
- Contexto de hasta 1.048.576 tokens, con KV cache en `int8` o `fp16`.
- Decodificacion especulativa mediante drafter Dflash2, con precision de borrador del 53,9-55,0 %.
- Pesos MTP (multi-token prediction) incluidos para acelerar la generacion.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos largos con vision: el modelo puede procesar libros, informes o expedientes de hasta 1M de tokens junto con imagenes, usando la torre de vision en modo dinamico para extraer informacion de graficos y tablas.
- Asistentes de codigo sobre repositorios completos: el contexto de 1M tokens permite cargar grandes bases de codigo y mantener conversaciones multi-turno sin truncar, con decodificacion a mas de 175 t/s en hardware consumer.
- Procesamiento batch de imagenes y texto: pipelines de extraccion de metadatos, descripcion de imagenes o clasificacion multimodal aprovechando el prefill de mas de 2.100 t/s.
- Investigacion sobre cuantizacion NVFP4: el pack sirve como referencia reproducible de cuantizacion heterogenea, con scripts de build y comparativas de KLD frente a reglas por defecto de NVIDIA Model Optimizer.
- Despliegue en estaciones de trabajo con GPU de 16 GB: permite ejecutar un MoE de 35B con vision y contexto de 1M en una RTX 5060 Ti, reservando 22 GB de RAM del sistema.
- Evaluacion de decodificacion especulativa: el drafter Dflash2 y los pesos MTP permiten medir precision de borrador y throughput en escenarios de baja latencia.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.8.0.230.g8d3b9c4b4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 2.162,5 | 177,0 | 55,0 % | 13,99 | 22,18 | `--vision dynamic` |
| 1.048.576 | `int8` | 2.048 | 2.169,6 | 184,3 | 53,9 % | 13,99 | 22,15 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor menciona una degradacion de aproximadamente 0,007 KLD (0,4 % top-1) frente al pack calibrado oficial, sin numeros absolutos de calidad.

## Requisitos de hardware

- GPU NVIDIA Blackwell (`sm_120`) obligatoria; el motor Basalt 0.7.0+ no soporta arquitecturas anteriores segun la model card.
- VRAM medida: 13,99 GiB en una RTX 5060 Ti de 16 GB con contexto de 262.144 o 1.048.576 tokens y `--vision dynamic`.
- RAM del sistema: aproximadamente 22,15-22,18 GiB.
- Tamano del pack en disco: 32,01 GiB (34.374.325.758 bytes).
- Opciones de despliegue: exclusivamente `basalt-inference serve` con los flags `--max-context`, `--kv int8|fp16`, `--vision dynamic` y `--vram-reserve-mib`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: prefill de 2.162-2.170 t/s y decode de 177-184 t/s en RTX 5060 Ti 16 GB.
- No cabe en GPU consumer sin arquitectura Blackwell; en GPUs AMD, Apple Silicon o NVIDIA pre-Blackwell no es ejecutable con este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (geoffsym, Basalt NVFP4) | 35B totales / 3B activos | 1.048.576 | Basalt | Apache 2.0 | Requiere Basalt 0.7.0+ y Blackwell `sm_120` |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B | 1.048.576 (segun docs de Basalt) | Basalt | Apache 2.0 (heredada) | Pack calibrado oficial con `--expert-stats`; mejor KLD que este |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x | 35B / 3B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base sin cuantizar del que deriva este pack |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | safetensors | Apache 2.0 | Modelo original de Qwen |

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en GPU NVIDIA Blackwell (`sm_120`) con Basalt 0.7.0 o superior; no es portable a otros runtimes ni a generaciones anteriores de GPU.
- Cuantizacion suboptima: los expertos NVFP4 se redondearon con escalas de minimos cuadrados en lugar de la calibracion oficial, con una perdida de aproximadamente 0,007 KLD (0,4 % top-1) frente al pack calibrado.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas en la informacion disponible; el fine-tune "Turbo Brilliance 200x" no documenta datos de entrenamiento ni alineacion.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune intermedios deben respetar sus propias condiciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- El modelo card no documenta soporte de tool calling, agentes ni modo de razonamiento explicito.
- El contexto de 1M tokens depende de KV cache en `int8`; con `fp16` el consumo de memoria crece y puede no caber en GPUs de 16 GB a maxima longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/DavidAU_Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-basalt
- Modelo base (fine-tune): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
