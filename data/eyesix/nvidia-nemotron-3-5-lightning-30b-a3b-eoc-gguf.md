# Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-GGUF

## Resumen

NVIDIA Nemotron 3.5 Lightning 30B A3B es un modelo de lenguaje de NVIDIA con 31.577.940.288 parámetros totales y arquitectura Mixture-of-Experts (la nomenclatura "A3B" indica aproximadamente 3.000 millones de parámetros activos por token). Esta ficha cubre la cuantización GGUF publicada por el usuario Eyesix bajo la serie "EoC", que redistribuye los pesos oficiales en BF16 del modelo base cuantizados a 3,761 bits por peso efectivos, reduciendo el tamaño en un 76,5 % frente al BF16 original.

El objetivo declarado de la publicación es hacer viable la inferencia en hardware de consumo con memoria unificada de 16 GB, manteniendo la capacidad funcional cotidiana del modelo. El repositorio contiene un único archivo de 14,85 GB (14.847,1 MB) y se distribuye bajo la licencia OpenMDW-1.1, la misma del modelo base.

Su relevancia actual reside en que permite ejecutar un modelo MoE de 31,6 mil millones de parámetros en un portátil o mini-PC mediante llama.cpp u Ollama, sin GPU dedicada, con tiempos de carga medidos de 8,88 segundos y una puntuación de 91,33 % en GSM8K (137/150 ítems) evaluada en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), nomenclatura A3B; detalles internos de capas y atención no disponibles |
| Parametros totales | 31.577.940.288 (31,6 B) |
| Parametros activos | Aproximadamente 3 B segun la nomenclatura A3B; dato exacto no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta con 3,761 bits por peso efectivos (bpw) en este archivo; cache KV q8_0 en las evaluaciones publicadas |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | GGUF (archivo único `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc.gguf`, 14,85 GB) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un transformer de tipo Mixture-of-Experts con 31,6 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, segun la convención de nombres "30B-A3B". La model card de esta publicación no detalla el número de expertos, el número de capas, la dimensión de las cabezas de atención ni la ventana de contexto máxima, por lo que esos datos figuran como no disponibles. Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del corpus) ni si se aplicó RLHF, DPO u otro método de alineación.

La innovación técnica documentada en esta ficha es la propia cuantización: los pesos se derivan directamente del BF16 oficial de NVIDIA, pasando por el repositorio `ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF`, con llama.cpp upstream y una asignación de precisión mixta calibrada. El resultado son 3,761 bits por peso efectivos, un 76,5 % menos que 16 bits, con un tiempo de carga medido de 8,88 segundos en Linux CPU (22 CPU lógicas, `-ngl 0`, 11 hilos).

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation, etiqueta conversational).
- Razonamiento matemático de varios pasos: 91,33 % en GSM8K sobre 150 ítems, sin errores de formato.
- Razonamiento general y similitud de distribución evaluada mediante acuerdo top-1 con Q8_0 del 83,87 % y tasa de acierto top-64 del 92,94 % sobre 992 sondas de subtokens de WikiText-2.
- Compatible con endpoints HTTP (`endpoints_compatible` en los tags del Hub).
- Compatibilidad con llama.cpp y Ollama.
- Capacidades de código, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil de 16 GB de memoria unificada: el archivo GGUF de 14,85 GB permite cargar el modelo completo en un sistema sin GPU dedicada, con 8,88 s de tiempo de carga, y mantener diálogos multirronda mediante llama.cpp u Ollama.
- Resolución de problemas aritméticos y de razonamiento escolar en entornos sin conexión: el 91,33 % en GSM8K lo sitúa como opción para aplicaciones educativas con requisitos de privacidad, ejecutadas íntegramente en local.
- Servidor de desarrollo en CPU para prototipado de integraciones de API: la compatibilidad con endpoints permite exponer el modelo con llama-server y probar pipelines conversacionales antes de migrar a hardware con GPU.
- Pruebas de regresión de cuantizaciones: los datos de acuerdo top-1 y top-64 frente a Q8_0 sirven como referencia para comparar nuevas revisiones de cuantización en memoria del mismo repositorio.
- Despliegue en mini-PC o nodos ARM/x86 con memoria unificada: al no requerir capas en GPU (`-ngl 0`), encaja en infraestructura de bajo consumo donde no es posible instalar una GPU de 24 GB o más.
- Generación de texto asíncrona por lotes en CPU: el MoE activa solo unos 3 B de parámetros por token, lo que reduce el coste por token en CPU frente a un modelo denso del mismo tamaño, aunque no hay medición de throughput publicada.
- Evaluación comparativa de modelos MoE de 30 B cuantizables: sirve como sujeto de comparación frente a otros GGUF de circa 15 GB para equipos de evaluación de hardware.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, ejecutadas de forma determinista en CPU (Linux, 22 CPU lógicas, `-ngl 0`, threads=11, llama-server, cache KV q8_0):

| Benchmark | Split / protocolo | Resultado | IC 95 % (Wilson) |
|---|---|---|---|
| GSM8K | 150 ítems, 0 errores de formato | 91,33 % (137/150) | 85,7 % – 94,9 % |
| WikiText-2 acuerdo top-1 frente a Q8_0 | 992 sondas exactas de subtokens | 83,87 % | No disponible |
| WikiText-2 tasa de acierto top-64 | 992 sondas exactas de subtokens | 92,94 % | No disponible |

| Métrica de huella | Medición |
|---|---|
| Bits por peso efectivos | 3,761 bpw (76,5 % menor que 16-bit BF16) |
| Tiempo de carga del modelo | 8,88 s |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandarizados adicionales en la información disponible; la model card indica que otras pilares de evaluación están en curso.

## Requisitos de hardware

- Memoria: el archivo de pesos ocupa 14,85 GB (14.847,1 MB); con cache KV q8_0 y overhead de llama.cpp hay que prever memoria adicional por encima de los 15 GB.
- Cabe en sistemas de memoria unificada de 16 GB, que es el objetivo declarado de la serie EoC; en GPU consumer encajan, por ejemplo, la RTX 4090 (24 GB) y la RTX 3090 (24 GB), pero no se han publicado mediciones en GPU.
- Las evaluaciones publicadas se ejecutaron solo en CPU (`-ngl 0`), de modo que no hay cifras de latencia ni throughput en GPU.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli -m NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc.gguf -ngl 99 -fa on -p "Hello!"`) y Ollama (`ollama run hf.co/Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-GGUF`); vLLM y TGI no están documentados para este formato GGUF.
- Sin GPU: tiempo de carga de 8,88 s en 22 CPU lógicas; el throughput por token no está medido en la información disponible.
- Existe una variante hermana más pequeña, `Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF`, para un consumo de memoria mínimo aún menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B A3B — EoC GGUF (esta ficha) | 31,6 B totales, ~3 B activos | No disponible | GSM8K 91,33 % (150 ítems, CPU) | OpenMDW-1.1 | Huella GGUF 14,85 GB, 0 descargas, 0 likes |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (modelo base) | 31,6 B totales, ~3 B activos | No disponible | No disponible en esta ficha | OpenMDW-1.1 | Pesos oficiales en BF16 de NVIDIA |
| ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 31,6 B totales, ~3 B activos | No disponible | No disponible | OpenMDW-1.1 | Cuantizaciones GGUF de referencia de ggml-org |
| Eyesix NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF | 31,6 B totales, ~3 B activos | No disponible | No disponible | OpenMDW-1.1 | Variante GGUF de huella mínima del mismo autor |

No se dispone de datos de otros modelos de 30 B con arquitectura MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,761 bpw introduce degradación medible: el acuerdo top-1 frente a Q8_0 es del 83,87 % sobre subtokens de WikiText-2, lo que implica pérdida de fidelidad distribucional respecto a una referencia de mayor precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no cuenta con validación de la comunidad más allá de las mediciones del autor.
- Los benchmarks publicados son escasos: un único conjunto de 150 ítems de GSM8K (IC 95 % 85,7 %–94,9 %) y sondas de subtokens de WikiText-2; no hay evaluaciones de MMLU, HumanEval ni tareas de seguridad.
- El contexto máximo no está documentado, por lo que no se debe asumir una ventana larga en producción sin verificarla en el modelo base.
- Los idiomas soportados no están documentados; el uso en castellano requiere validación previa.
- No hay datos sobre sesgos, alineación, tasas de alucinación ni comportamiento en modo agente o tool calling.
- La licencia es OpenMDW-1.1 (heredada de NVIDIA): antes de uso comercial hay que revisar los términos en https://openmdw.ai/license/1-1/ y los del modelo base, ya que el campo `license` del Hub figura como "other".
- Los pesos están derivados del BF16 de NVIDIA a través de un repositorio intermedio de ggml-org, lo que añade una cadena de procedencia que conviene verificar (repositorio marcado como base model cuantizado en el Hub).
- Las cifras de rendimiento proceden íntegramente de ejecución en CPU; no hay mediciones en GPU ni datos de latencia por token en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Variante EoC de huella mínima: https://huggingface.co/Eyesix/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-eoc-min-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
