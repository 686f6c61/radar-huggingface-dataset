# FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight

## Resumen

POCKET-Darwin-35B-ZTC-ColdWeight es una versión GGUF optimizada para inferencia en CPU del modelo completo Darwin-35B-ZTC-ColdWeight, publicado por FINAL-Bench. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, distribuidos en 256 expertos enrutados más un experto compartido. El checkpoint de partida es un modelo de la familia Darwin, derivado de Qwen4, con un rendimiento declarado de 88,89 en GPQA Diamond (176/198).

La contribución principal de esta ficha es la compresión: pasa de 112,8 GB en BF16 a un único archivo GGUF de 37,9 GB, lo que supone una reducción del 66 % y un promedio de 5,37 bits por peso. Según el autor, la cuantización mantiene la paridad de calidad con el original: perplejidad en coreano de 15,318 y una señal de decisión ZTC (zero-token-confidence) con AUC de 0,866, idénticas al modelo BF16.

El modelo está pensado para ejecutarse sin GPU, usando únicamente CPU y RAM del sistema a través de llama.cpp (arquitectura `qwen4exp`), con la opción de colocar el tronco en una GPU pequeña y los expertos en RAM, o todo en GPU si se dispone de más de 40 GB de VRAM. Está orientado a coreano, inglés y entornos multilingües, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 (`qwen4exp` en llama.cpp) |
| Parametros totales | 56.376.690.560 (dato de safetensors); el autor declara 35B totales |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Evaluado con contextos de hasta 131.072 tokens en el modelo completo |
| Tipos de cuantizacion | GGUF con promedio de 5,37 bits por peso (archivo único) |
| Idiomas soportados | Coreano, inglés, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 37.862.756.384 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture-of-Experts: 256 expertos enrutados más un experto compartido, con unos 35B parámetros totales y aproximadamente 3B activos por token. Esta configuración reduce el coste computacional por token frente a un modelo denso del mismo tamaño, lo que resulta clave para la inferencia en CPU. El checkpoint de partida es Darwin-35B-ZTC-ColdWeight, un modelo de la familia Darwin construido sobre Qwen4 y con una señal ZTC (zero-token-confidence) que el autor emplea como indicador de fiabilidad de la respuesta.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta ficha es la compresión a GGUF de 5,37 bits por peso manteniendo, según el autor, la perplejidad y la señal ZTC del original BF16, además del soporte de memory-mapping para leer páginas de expertos desde SSD cuando la RAM es insuficiente.

## Capacidades

- Generación de texto conversacional multilingüe, con especial énfasis en coreano e inglés.
- Razonamiento de varios pasos, respaldado por la señal ZTC de confianza por token.
- Capacidad de razonamiento experto: el modelo original obtiene 88,89 en GPQA Diamond (176/198).
- Inferencia en CPU sin GPU mediante llama.cpp, con endpoint compatible con la API de OpenAI.
- Despliegue híbrido: tronco en GPU y expertos en RAM del sistema.
- Ejecución en modo memory-mapped desde SSD cuando la RAM no alcanza los 40 GB.
- Compatibilidad con clientes que hablan la API de chat de OpenAI (Ollama, LM Studio y similares).
- No se documenta soporte explícito de tool calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en coreano sobre hardware sin GPU: el modelo puede atender conversaciones multi-turno desde un servidor o PC de escritorio con CPU y RAM, usando el endpoint compatible con OpenAI que expone llama-server.
- Razonamiento experto en dominios científicos: su rendimiento en GPQA Diamond lo hace adecuado para responder preguntas de nivel posgrado en física, química y biología, con la señal ZTC como indicador de fiabilidad.
- Despliegue en estaciones de trabajo con GPU modesta: colocando el tronco en la GPU y los expertos en RAM (`-ot exps=CPU`), se obtiene un equilibrio entre velocidad y coste de hardware.
- Servicio local de bajo coste en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, los datos no salen de la máquina, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado y evaluación de modelos MoE: el archivo único GGUF facilita probar la familia Darwin sin descargar los 112,8 GB del BF16 original.
- Integración en aplicaciones de escritorio: Ollama y LM Studio cargan el GGUF directamente, lo que permite incorporar el modelo a herramientas de escritorio sin infraestructura de servidor.
- Procesamiento de documentos largos: con contextos evaluados hasta 131.072 tokens en el modelo completo, puede abordar resúmenes y análisis de documentos extensos, siempre que la RAM disponible lo permita.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 88,89 (176/198) | Correspondiente al checkpoint completo Darwin-35B-ZTC-ColdWeight, no a esta versión GGUF |
| Perplejidad en coreano | 15,318 | Idéntica al original BF16 según el autor |
| ZTC AUC | 0,866 | Idéntica al original BF16 según el autor |
| Throughput en CPU | 7,2 tok/s | Sobre AMD EPYC de 32 núcleos, sin GPU |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en modo todo-GPU se requieren más de 40 GB de VRAM para alojar el archivo completo.
- RAM: unos 40 GB o más para mantener todo el archivo en memoria; con menos RAM, llama.cpp hace memory-mapping y lee páginas de expertos desde SSD bajo demanda.
- GPU recomendadas: no se especifican modelos concretos; el modo híbrido (tronco en GPU, expertos en RAM) está pensado para GPU pequeñas, y el modo completo para GPU con 40 GB o más de VRAM.
- ¿Cabe en GPU de consumo? No en modo completo; sí es viable el modo híbrido con expertos en RAM en tarjetas de gama alta con suficiente memoria de sistema.
- Opciones de despliegue: llama.cpp release b13132 o superior (paquete precompilado para Linux x64 disponible), llama-server con endpoint compatible con OpenAI; clientes como Ollama y LM Studio pueden cargar el GGUF.
- Latencia y throughput: 7,2 tokens por segundo en un AMD EPYC de 32 núcleos sin GPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| POCKET-Darwin-35B-ZTC-ColdWeight | 35B totales, ~3B activos | Hasta 131.072 tokens (modelo completo) | Apache-2.0 | GGUF de 37,9 GB para CPU |
| Darwin-35B-ZTC-ColdWeight (original) | 35B totales, ~3B activos | Hasta 131.072 tokens | Apache-2.0 | BF16 de 112,8 GB; requiere GPU |
| POCKET-35B-GGUF | No disponible en la información | No disponible | No disponible | Otra build de la familia POCKET |
| POCKET-Darwin-180B-GGUF | No disponible en la información | No disponible | No disponible | Versión mayor de la familia Darwin |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en GPQA Diamond (88,89) corresponde al checkpoint completo, no a esta versión GGUF; la paridad declarada se limita a perplejidad en coreano y ZTC AUC.
- El modelo está orientado principalmente a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; la señal ZTC puede ayudar a detectarlo, pero no lo elimina.
- Con menos de 40 GB de RAM, el rendimiento depende de la velocidad del SSD por el memory-mapping de expertos, lo que puede degradar la latencia.
- Requiere llama.cpp b13132 o superior; versiones anteriores no soportan la arquitectura `qwen4exp`.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la sección de atribución de la model card original.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight)
- [Archivos del repositorio](https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight/tree/main)
- [Space para probarlo en CPU](https://huggingface.co/spaces/FINAL-Bench/POCKET-Darwin-35B-CPU)
- [Checkpoint original Darwin-35B-ZTC-ColdWeight](https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight)
- [POCKET-35B-GGUF](https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF)
- [POCKET-26B-GGUF](https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF)
- [POCKET-27B-GGUF](https://huggingface.co/FINAL-Bench/POCKET-27B-GGUF)
- [POCKET-27B-Pi-GGUF](https://huggingface.co/FINAL-Bench/POCKET-27B-Pi-GGUF)
- [POCKET-Darwin-180B-GGUF](https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF)
- [llama.cpp release b13132 (Linux x64)](https://github.com/ggml-org/llama.cpp/releases/download/b13132/llama-b13132-bin-ubuntu-x64.tar.gz)
- [Guía de compilación de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- [Documentación de la CLI de Hugging Face](https://huggingface.co/docs/huggingface_hub/guides/cli)
