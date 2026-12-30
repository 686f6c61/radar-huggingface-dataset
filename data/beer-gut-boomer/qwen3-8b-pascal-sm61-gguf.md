# Beer-Gut-Boomer/Qwen3-8B-Pascal-sm61-GGUF

## Resumen

Qwen3-8B-Pascal-sm61-GGUF es una redistribucion cuantizada en formato GGUF del modelo Qwen/Qwen3-8B, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". No es un modelo entrenado desde cero, sino un pipeline de optimizacion orientado a GPU Pascal (arquitectura GP104, compute capability sm_61: GTX 1070, GTX 1080, Quadro P4 y P5000) que combina cuantizacion con matriz de importancia calculada en FP64 (I-Matrix), ajuste fino con adaptadores QDoRA y QLoRA, fusion exacta en FP64 y una requantizacion final en un unico paso restringida a formatos K-quant pares (Q4_K, Q6_K, Q8_0) y F32 para normas y routers.

El proposito es ofrecer versiones de Qwen3-8B que funcionen de forma fiable en tarjetas Pascal, un hardware que carece de soporte nativo de BF16 y de instrucciones tensor core modernas, y donde las cuantizaciones exotica s (IQ*, Q3_K, Q5_K) pueden degradar el rendimiento o directamente no estar optimizadas. El repositorio, de 63,7 GB, agrupa multiples variantes cuantizadas con cabeceras Q6 y Q8 especiales para reducir peso, con tamanos individuales entre 4,60 GiB (Q4_K_M) y 11,52 GiB (Q8_0).

Concretamente, la variante destacada en la model card, "PF-FP64Master-QDORA (5GB-Q6Head)", ocupa 4,97 GiB y declara resultados de 91 en GSM8K, 87 en ARC-Challenge, 44 en MMLU-Pro y 72 de pass@1 en HumanEval, todos medidos con etiquetas think desactivadas. El repositorio lleva unas 2.945 descargas desde su creacion el 21 de diciembre de 2026, lo que indica un interes moderado pero real en la comunidad de usuarios de hardware antiguo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; cuantizacion GGUF) |
| Parametros totales | 8B (derivado de Qwen/Qwen3-8B; el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens maximos; presupuesto de razonamiento recomendado de 8.192-12.288 tokens segun la model card |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; normas y routers en F32; sin F16, BF16, IQ*, Q3_K ni Q5_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros con modo de razonamiento conmutable mediante `enable_thinking`. Sobre el se aplica el pipeline de optimizacion "Tier-3" de Pascal Factory: calibracion I-Matrix en precision FP64 sobre pesos de alta precision, ajuste con adaptadores QDoRA (variante de DoRA con cuantizacion del adaptador, con normas y capas SSM descongeladas en F32), fusion exacta del adaptador en FP64 y una requantizacion final en sm_61 restringida a formatos lineales pares.

La model card distingue cuatro niveles de optimizacion: Tier-1 (solo requantizacion Pascal), Tier-2 (I-Matrix FP64 + requantizacion), Tier-3 (I-Matrix FP64 + adaptadores + fusion FP64 + requantizacion) y Tier-4 (podado REAP de expertos + DoRA de recuperacion KL-DoRA). Todos los archivos de este repositorio se declaran en Tier-3. Se ofrecen variantes con base F32-Master (familia PF-FP64Master-QDORA, con cabeceras Q6 y Q8 para reduccion adicional de peso) y variantes con QLoRA de 4 bits (familia PF-Q4_K/Q6_K/Q8_0). No se proporcionan datos sobre el conjunto de entrenamiento original de Qwen3-8B (numero de tokens, composicion del corpus, uso de RLHF o DPO).

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno.
- Modo de razonamiento largo conmutable: la model card especifica un presupuesto de 8.192 a 12.288 tokens de pensamiento y un maximo de 32.768 tokens, controlado con la opcion `enable_thinking`.
- Razonamiento matematico y resolución de problemas de nivel escolar (GSM8K).
- Razonamiento cientifico y de conocimiento general (ARC-Challenge, MMLU-Pro).
- Generacion de codigo en Python a partir de descripciones y firmas de funciones (HumanEval).
- Ejecucion en hardware Pascal mediante instrucciones dp4a y CUDA 12.6-12.9, sin depender de BF16.
- Compatibilidad con `endpoints_compatible` y con la libreria `gguf`, por lo que puede servirse desde motores que admitan el formato.
- Capacidades de tool calling, uso como agente o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en equipos con GTX 1070, GTX 1080, Quadro P4 o P5000: la variante Q4_K_M de 4,97 GiB cabe en 8 GB de VRAM con margen razonable para la cache KV, lo que permite ejecutar un modelo de 8B en GPU Pascal domestica con calidad superior a cuantizaciones ternarias o de 4 bits planas.
- Razonamiento matematico asistido en local: con las etiquetas think activadas y un presupuesto de 8.000 a 12.000 tokens, el modelo esta pensado para resolver problemas de aritmetica y algebra paso a paso, util como asistente de estudio privado sin conexion a la nube.
- Generacion y revision de codigo en entornos sin internet: la variante Q6_K o Q8_0 (9,95 o 11,52 GiB) es adecuada para autocompletado y generacion de funciones Python en estaciones de trabajo con GPU de 12 GB o mas, con un pass@1 declarado del 72% en HumanEval.
- Laboratorio de investigacion sobre cuantizacion: las cuatro variantes cuantizadas y los dos niveles de adaptador (QDoRA y QLoRA) permiten comparar empiricamente el impacto de la calibracion I-Matrix en FP64 y del ajuste de adaptadores frente a cuantizaciones convencionales.
- Evaluacion comparativa de hardware antiguo: el repositorio esta disenado para medir latencia y throughput en sm_61, por lo que resulta util para quienes analizan la viabilidad del parque de GPU Pascal en cargas de inferencia LLM.
- Base para fine-tuning adicional: al estar bajo licencia Apache 2.0 y en formato GGUF con normas F32 preservadas, las variantes FP-FP64Master sirven como punto de partida para adaptadores LoRA de bajo rango entrenados por terceros.
- Servicio de chat local para atencion interna: con 32.768 tokens de contexto el modelo puede mantener conversaciones largas sobre documentacion interna en despliegues aislados con `endpoints_compatible`.

## Benchmarks y rendimiento

Resultados declarados por el autor para la variante "Qwen3-8B PF-FP64Master-QDORA (5GB-Q6Head)", con protocolo 0-shot, temperatura 0.0, seed 42 y etiquetas think desactivadas. Todos los valores figuran como no verificados.

| Benchmark | Muestra | Metrica | Resultado | IC 95% (Wilson) |
|---|---|---|---|---|
| GSM8K (test) | N=200 | exact_match | 91 | [86.2, 94.2] |
| ARC-Challenge (test) | N=200 | accuracy | 87 | [81.6, 91.0] |
| MMLU-Pro (test) | N=100 | accuracy | 44 | [34.7, 53.8] |
| HumanEval (test) | N=50 | pass@1 | 72 | [58.3, 82.5] |

No se han publicado resultados de las demas variantes del repositorio en la informacion disponible. Las muestras son pequenas (entre 50 y 200 items), por lo que los intervalos de confianza son amplios y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia, segun el tamanio de cada archivo y sin contar la cache KV: 4,60 GiB (PF-Q4_K_M), 4,97 GiB (Q4_K_M con Q6Head), 5,11 GiB (Q4_K_M con Q8Head), 6,54 GiB (PF-Q6_K), 8,11 GiB (PF-Q8_0), 8,52 GiB (FP64Master-QDORA Q4_K_M), 9,95 GiB (Q6_K) y 11,52 GiB (Q8_0).
- GPU recomendadas por el autor: familia GP104 de gama media, es decir, GTX 1070, GTX 1080, Quadro P4 y Quadro P5000, con 8 a 16 GB de VRAM. Las variantes de 5 a 8 GiB caben en las tarjetas de 8 GB; las de 9,95 y 11,52 GiB requieren 12 GB o mas.
- Cabe en GPU de consumo: si, en GTX 1070, GTX 1080 y GPUs equivalentes de 8 GB para las variantes Q4 y Q6_K reducidas. No se proporcionan mediciones para RTX 4090, A100 o H100, aunque son compatibles al ser estandar GGUF v3.
- Requisitos de software: controlador NVIDIA 580 LTS o `nvdriver` P2P, CUDA 12.6-12.9 (explicitamente inferior a 13.0) y GGUF v3 estandar.
- Opciones de despliegue: llama.cpp, ik_llama.cpp y Ollama v0.33.3 son los motores en los que el autor ha evaluado el modelo. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Nota |
|---|---|---|---|---|
| Qwen3-8B-Pascal-sm61-GGUF (este) | 8B | 32.768 | Apache 2.0 | Cuantizacion GGUF optimizada para sm_61 con I-Matrix FP64 y adaptadores |
| Qwen/Qwen3-8B (original) | 8B | 32.768 | Apache 2.0 | Pesos en BF16; requiere hardware con soporte BF16 o conversion a GGUF |
| Cuantizaciones GGUF comunitarias de Qwen3-8B (p. ej. familia oficial Qwen) | 8B | 32.768 | Apache 2.0 | Incluyen formatos IQ*, Q3_K y Q5_K, no optimizados para Pascal |

No se dispone de datos comparativos de benchmarks frente a las cuantizaciones comunitarias de Qwen3-8B en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks son datos declarados por el autor, marcados como no verificados, y se obtuvieron con muestras pequenas (N entre 50 y 200): los intervalos de confianza del 95% son amplios y el margen de error es notable.
- El autor no ha publicado evaluaciones con el modo de razonamiento activado, por lo que el rendimiento real con etiquetas think y presupuesto de 8.192-12.288 tokens no esta cuantificado.
- Los ajustes con adaptadores QDoRA y QLoRA modifican los pesos del modelo base: pueden introducir sesgos o regresiones en tareas no evaluadas frente al Qwen3-8B original.
- Los idiomas soportados no estan declarados en el repositorio; no hay garantia de calidad multilingue mas alla de lo heredado del modelo base.
- Requiere CUDA estrictamente inferior a 13.0 y un controlador 580 LTS o superior; versiones mas nuevas del stack pueden invalidar el comportamiento esperado.
- La cuantizacion reduce la precision numerica: el modelo no debe usarse en tareas que exijan exactitud numerica estricta sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y de inclusion de la licencia siguen aplicando.
- La longitud de la ficha del modelo base no esta revalidada en este repositorio: cualquier discrepancia con la model card oficial de Qwen3-8B debe resolverse consultando la fuente original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia de arquitectura sm_61 y localizador de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion "GP104 Mid-Range Tier": https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Codigo de Pascal Factory: https://github.com/Hypo30285
