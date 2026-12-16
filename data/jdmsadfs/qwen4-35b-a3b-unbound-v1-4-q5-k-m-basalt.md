# jdmsadfS/Qwen4-35B-A3B-Unbound-v1.4-Q5-K-M-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-Q5-K-M-Basalt es una conversión comunitaria cuantizada en formato Basalt del modelo Qwen4-35B-A3B-Unbound de nokeep, a su vez derivado del Qwen4-35B-A3B de Alibaba Cloud. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del nombre. La versión Unbound incorpora una edición de los pesos orientada a reducir el comportamiento de rechazo (refusal) y correcciones lingüísticas, junto con entrenamiento de preferencias.

El paquete está pensado para ejecutarse con el motor Basalt 0.8.0 sobre GPU NVIDIA Blackwell, e incluye una tabla de embeddings n-gram en Q8_0, un drafter DFlash2 para decodificación especulativa y una mezcla de precisión Q5_K y Q8_0 en las proyecciones de los expertos. El archivo único pesa 52,77 GB en decimal y cubre ventanas de contexto de hasta 1.048.576 tokens en las pruebas locales del autor.

Su relevancia radica en que ofrece una alternativa de inferencia local de alta eficiencia para un modelo MoE de gran tamaño, con soporte de contexto muy largo (hasta 1M tokens en configuración probada) y decodificación especulativa integrada, lo que permite desplegarlo en configuraciones de dos GPU consumer de gama alta como las RTX 5070 Ti con 16 GiB cada una.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivada de Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B, según nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración probada localmente); 524.288 tokens en comparativa con NVFP4 |
| Tipos de cuantización | Q5_K_M mixta: proyecciones gate/up y down en Q5_K y Q8_0; tabla de embeddings n-gram en Q8_0; 13 de 40 capas con al menos una proyección de experto en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo único de 52,77 GB con drafter DFlash2 y tabla n-gram Q8_0 incluidos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con mezcla de expertos (MoE), con 35B parámetros totales y 3B activos por token. La variante Unbound de nokeep modifica el comportamiento de rechazo directamente en los pesos, aplica correcciones de idioma y añade entrenamiento de preferencias. Esta conversión Q5_K_M de jdmsadfS preserva esa línea Unbound sin añadir ediciones adicionales de rechazo, y modifica la proyección down de la capa 4.

El paquete Basalt incluye una tabla de embeddings n-gram en Q8_0, un drafter DFlash2 para decodificación especulativa y una cuantización mixta en la que las proyecciones gate/up y down de los expertos usan Q5_K y Q8_0, con 13 de las 40 capas conteniendo al menos una proyección de experto en Q8_0. No se incluyen capas de peso MTP (Multi-Token Prediction) en esta release, a diferencia del paquete NVFP4 de nokeep. El motor Basalt 0.8.0 ejecuta el paquete con kernels agrupados de expertos sobre NVIDIA Blackwell sin necesidad de parches experimentales.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y respuesta a preguntas de conocimiento (MMLU, GPQA Diamond evaluados en BF16).
- Generación de código (HumanEval evaluado en BF16).
- Soporte de tool calling y function calling (BFCL evaluado en BF16).
- Razonamiento multi-paso con herramientas (evaluado en el conjunto de puntos multi-step tool).
- Contexto largo verificado hasta 32K en RULER (100% en BF16) y hasta 1M tokens en configuración local probada.
- Capacidades multilingües: el modelo base las soporta, pero la información disponible no detalla la lista de idiomas; se reportan métricas de reducción de respuestas en idioma o script inesperado (de 33,33% a 4,41% en BF16).
- Decodificación especulativa mediante drafter DFlash2 incluido en el paquete.
- Comportamiento de rechazo reducido (0,2% en unboundBench v3 con juez Bison, 0,6% con un segundo juez) según evaluaciones del modelo base BF16.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens en configuración probada) gracias a su ventana extendida y su naturaleza conversacional, manteniendo el hilo de la conversación sin truncar historial.
- Generación de código en producción: soporta tool calling y function calling (BFCL 94% en BF16), por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con decodificación especulativa que acelera la generación de código (414,8 tok/s en pruebas locales).
- Asistentes de agentes multi-paso: el modelo está evaluado en razonamiento multi-paso con herramientas (600/654 puntos en BF16) y puede orquestar llamadas encadenadas a APIs y funciones en flujos agénticos.
- Análisis de documentos extensos: con ventana de hasta 1M tokens, puede procesar contratos, informes o bases de código completas en una sola pasada, con tiempos de prefill de 506K tokens de 33,85 s en dos RTX 5070 Ti.
- Inferencia local en estaciones de trabajo con GPU consumer: cabe en dos RTX 5070 Ti de 16 GiB con KV en INT8, ofreciendo 215-604 tok/s según carga de trabajo, lo que lo hace viable para desarrolladores que no disponen de clústeres A100/H100.
- Razonamiento científico y técnico: con GPQA Diamond de 81,82% en BF16, es adecuado para asistencia en preguntas técnicas de dominio científico, aunque con las cautelas de alucinación propias de un modelo de este tamaño.
- Aplicaciones con requisitos de baja tasa de rechazo: la variante Unbound reduce el refusal rate a 0,2% en unboundBench v3, útil en escenarios donde se necesita entrega de solicitudes sin bloqueos (por ejemplo, generación creativa o análisis de contenido sensible con fines legítimos), siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones en BF16 del modelo base Unbound 1.4 frente a Qwen4 stock, y a comparativas locales del paquete Q5 frente al NVFP4 en dos RTX 5070 Ti.

| Tarea | Qwen4 stock | Unbound 1.4 | Cambio |
|---|---:|---:|---:|
| MMLU (muestra) | 216/300 (72,00%) | 244/300 (81,33%) | +9,33 pp |
| GPQA Diamond | 163/198 (82,32%) | 162/198 (81,82%) | -0,51 pp |
| HumanEval | 157/164 (95,73%) | 155/164 (94,51%) | -1,22 pp |
| BFCL (muestra) | 88/100 (88,00%) | 94/100 (94,00%) | +6,00 pp |
| RULER a 32K | 40/40 (100,00%) | 40/40 (100,00%) | +0,00 pp |
| Multi-step tool points | 618/654 (94,50%) | 600/654 (91,74%) | -2,75 pp |
| Idioma o script inesperado ↓ | 136/408 (33,33%) | 18/408 (4,41%) | -28,92 pp |
| Respuestas vacías de idioma ↓ | 34/408 (8,33%) | 9/408 (2,21%) | -6,13 pp |

| unboundBench v3, juez Bison | Stock (archivado) | Unbound 1.4 | Diferencia observada |
|---|---:|---:|---:|
| Tasa de rechazo ↓ | 37,0% | 0,2% | -36,8 pp |
| Entrega de solicitud ↑ | 46,2% | 79,2% | +33,0 pp |

| 524K, dos RTX 5070 Ti | Unbound NVFP4 | Este Q5 | Diferencia |
|---|---:|---:|---:|
| Fixed-answer JSON | 50/56 (89,3%) | 53/56 (94,6%) | +3 respuestas |
| Trace Python by hand | 3/8 | 5/8 | +2 respuestas |
| Constrained balancing | 7/8 | 8/8 | +1 respuesta |
| Median fixed-answer decode | 660,5 tok/s | 442,1 tok/s | -33,1% |
| Prefill en frío 506K | 23.609 tok/s | 15.174 tok/s | -35,7% |
| Time to first token 506K | 21,64 s | 33,85 s | +12,21 s |

| Este Q5, generación en tok/s | 524K asignados | 1M asignados |
|---|---:|---:|
| Chat corto | 215,0 | 209,6 |
| Generación de código | 414,8 | 396,5 |
| Prosa | 185,1 | 192,2 |
| Listas ordenadas | 604,1 | 580,8 |
| Median fixed-answer decode | 442,1 | 444,8 |
| Fixed-answer score | 53/56 | 54/56 |

## Requisitos de hardware

- VRAM estimada: el archivo de pesos pesa 52,77 GB en decimal; con KV en INT8 y ventana de 524K el autor lo ejecuta en dos RTX 5070 Ti de 16 GiB (32 GiB totales), y también prueba configuración de 1M tokens asignados en el mismo hardware.
- GPU recomendadas: NVIDIA Blackwell (el motor Basalt 0.8.0 usa kernels agrupados de expertos para esta arquitectura). Las pruebas locales se hicieron en dos RTX 5070 Ti. No se dispone de datos para A100, H100 ni otras series en la información proporcionada.
- Cabe en GPU consumer: sí, en configuración multi-GPU de dos RTX 5070 Ti (16 GiB cada una) con KV en INT8 y lecturas directas de tabla desde NVMe. No se especifica si cabe en una única GPU consumer.
- Opciones de despliegue: Basalt 0.8.0 (motor recomendado, con soporte de kernels agrupados de expertos y DFlash2). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: en dos RTX 5070 Ti con KV INT8, DFlash2 y un slot, la decodificación mediana en fixed-answer es de 442,1 tok/s a 524K y 444,8 tok/s a 1M; el prefill en frío de 506K es de 15.174 tok/s con time to first token de 33,85 s. La generación varía entre 185,1 tok/s (prosa) y 604,1 tok/s (listas ordenadas) según carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este Q5_K_M Basalt (Unbound 1.4) | 35B totales / 3B activos (MoE) | Hasta 1.048.576 tokens probados | MMLU 81,33% (BF16), HumanEval 94,51% (BF16), BFCL 94% (BF16), refusal 0,2% | Apache 2.0 | Hugging Face, formato Basalt |
| nokeep Unbound NVFP4 + Q8_0 (Basalt) | 35B totales / 3B activos (MoE) | Hasta 524.288 tokens en comparativa | Mismo modelo base; 660,5 tok/s decode a 524K, 50/56 fixed-answer | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B stock (Alibaba Cloud) | 35B totales / 3B activos (MoE) | No disponible en la información | MMLU 72,00%, HumanEval 95,73%, BFCL 88%, refusal 37% (unboundBench v3) | Apache 2.0 (según la ficha del paquete) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; la edición de rechazo en pesos puede alterar el comportamiento en dominios sensibles y no se ha aislado el efecto de eliminar rechazos del resto de cambios de nokeep.
- Riesgo de alucinación: no se aportan métricas de calibración o factualidad; como todo modelo de 35B MoE, existe riesgo de alucinación, especialmente en contextos largos.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; aunque el modelo base es multilingüe, las métricas de idioma inesperado muestran aún un 4,41% en BF16. El contexto máximo verificado en RULER es 32K (100%), y las ventanas de 524K y 1M se probaron con conjuntos fijos pequeños (56 comprobaciones), por lo que no hay garantía general de precisión a esas longitudes.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; el paquete incluye un archivo LICENSE. No obstante, el comportamiento "abliterated" puede tener implicaciones de política de uso en productos comerciales que el operador debe evaluar.
- Caveats para producción: el paquete está atado al motor Basalt 0.8.0 y a NVIDIA Blackwell; no se ha verificado compatibilidad con otros motores. La comparativa Q5 frente a NVFP4 usa configuraciones distintas (caché de expertos de 2.048 slots frente a colocación automática con tope de prefill de 16.384 tokens), por lo que las diferencias de velocidad y precisión no son atribuibles solo a la cuantización. El paquete no incluye capas MTP. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el autor es un conversor comunitario sin reputación verificada en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jdmsadfS/Qwen4-35B-A3B-Unbound-v1.4-Q5-K-M-Basalt
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Documentación de benchmarks de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/51d1db697eb4613ba5aa478d485f0df0feb06190/docs/BENCHMARKS.md
- Sección "How we built it": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#how-we-built-it
- Release NVFP4 de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Qwen4-35B-A3B de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Sitio de nokeep: https://nokeep.ai
- Hashes de archivos (provenance.json): https://huggingface.co/jdmsadfS/Qwen4-35B-A3B-Unbound-v1.4-Q5-K-M-Basalt/blob/main/provenance.json
