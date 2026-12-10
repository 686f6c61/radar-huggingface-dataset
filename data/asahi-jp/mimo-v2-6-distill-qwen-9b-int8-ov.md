# asahi-jp/MiMo-V2.6-Distill-Qwen-9B-int8-ov

## Resumen

MiMo-V2.6-Distill-Qwen-9B-int8-ov es una conversión a formato OpenVINO con cuantización INT8 del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario asahi-jp. No se trata de un modelo original, sino de un artefacto de despliegue optimizado para ejecución sobre hardware Intel mediante el runtime OpenVINO. La conversión se realizó con Optimum Intel y la cuantización con NNCF, herramientas estándar del ecosistema de Intel para llevar modelos de Hugging Face a inferencia acelerada en CPU, iGPU y NPU.

El modelo subyacente es un destilado de la familia MiMo V2.6 de Xiaomi, construido sobre una base Qwen (etiquetada como qwen3.5 en los tags) con aproximadamente 9.000 millones de parámetros. La destilación implica que el modelo original fue entrenado para reproducir el comportamiento de un modelo mayor de la misma familia, lo que típicamente reduce el coste de inferencia manteniendo parte de la capacidad de razonamiento.

La relevancia de este repositorio es fundamentalmente práctica: ofrece una vía directa para ejecutar un modelo de 9B en INT8 sobre infraestructura Intel sin necesidad de GPU dedicada, con un tamaño de repositorio de 9,5 GB. Para arquitecturas y detalles de entrenamiento hay que remitirse al modelo base, ya que la model card de esta conversión no los documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen, tag qwen3_5); detalles no disponibles en la model card de esta conversión |
| Parametros totales | Aproximadamente 9.000 millones (según nombre del modelo); cifra exacta no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (NNCF); no se documentan otros formatos en este repositorio |
| Idiomas soportados | Inglés (en) según la model card; cobertura multilingüe del modelo base no disponible |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (conversión vía Optimum Intel); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna ni el proceso de entrenamiento. Lo único documentado es el pipeline de conversión: el modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B se transformó a formato OpenVINO con Optimum Intel y se cuantizó a INT8 con NNCF. El autor declara explícitamente que no se introdujeron cambios en el comportamiento previsto del modelo más allá de la conversión y la cuantización.

Por el nombre y los tags se deduce que el modelo base es un destilado de la familia MiMo V2.6 de Xiaomi sobre una arquitectura tipo Qwen de 9B. Los detalles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o innovaciones técnicas (atención lineal, decodificación especulativa, modo de razonamiento) no están disponibles en la información proporcionada y deben consultarse en la model card del modelo original.

## Capacidades

- Generación de texto en inglés, según el campo `language` de la model card.
- Razonamiento y conocimiento general heredados del modelo base MiMo-V2.6-Distill-Qwen-9B; el alcance concreto no está documentado en esta conversión.
- Ejecución optimizada sobre hardware Intel mediante OpenVINO (CPU, iGPU y potencialmente NPU, según el dispositivo soportado por el runtime).
- Inferencia en precisión INT8, lo que reduce el footprint de memoria frente al modelo en FP16/BF16.
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la documentación de esta conversión; deben verificarse en el modelo base.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en servidores con CPU Intel sin GPU: el formato OpenVINO INT8 permite servir el modelo de 9B en infraestructura exclusivamente CPU, útil en entornos donde no hay aceleradores dedicados y el throughput no es crítico.
- Inferencia en estaciones de trabajo con iGPU Intel: el runtime OpenVINO puede aprovechar la gráfica integrada para acelerar la generación, lo que resulta adecuado para asistentes locales de desarrollo.
- Prototipado y evaluación de modelos en portátiles: con un repositorio de 9,5 GB en INT8, es viable descargar y probar el modelo en equipos de gama alta con memoria unificada, sin necesidad de cuantizaciones adicionales.
- Aplicaciones de procesamiento por lotes en inglés: tareas de resumen, clasificación o extracción de información sobre documentos en inglés, ejecutadas de forma offline sobre hardware Intel.
- Integración en pipelines de Optimum Intel: al estar ya convertido, encaja directamente en flujos que usan `OVModelForCausalLM` y el ecosistema de Hugging Face con backend OpenVINO, reduciendo el trabajo de preparación.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de calidad de INT8 frente al modelo base en FP16/BF16 en tareas concretas, antes de decidir un despliegue en producción.
- Entornos con requisitos de licencia permisiva: la licencia MIT facilita su incorporación en productos comerciales, siempre que se respeten las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 9,5 GB en INT8; se necesita al menos esa cantidad de memoria más el overhead del runtime y de la caché KV para el contexto. Con contexto largo, el requisito de memoria crece de forma proporcional.
- GPU recomendadas: al ser una conversión OpenVINO, el objetivo principal son CPU Intel (con instrucciones AVX2/AVX-512), iGPU Intel y NPU Intel. No está pensada para GPUs NVIDIA ni AMD.
- GPU de consumo: no aplica en el sentido habitual; el modelo está orientado a aceleradores Intel integrados y CPU, no a tarjetas gráficas discretas de consumo.
- Opciones de despliegue: OpenVINO Runtime, Optimum Intel (`OVModelForCausalLM`), y herramientas del ecosistema Intel. No se distribuyen pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente sin reconversión.
- Latencia y throughput: no disponibles. Dependen del modelo de CPU/iGPU, del tamaño de contexto y de la configuración del runtime; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-int8-ov (este) | ~9B | No disponible | OpenVINO INT8 | MIT | Optimizado para hardware Intel |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | No disponible | Safetensors (presumiblemente) | MIT | Modelo base sin cuantizar; requiere conversión para OpenVINO |
| Alternativas de 9B tipo Qwen | ~9B | No disponible | Safetensors, GGUF | Variable | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks del modelo base no están incluidos en la documentación de esta conversión.

## Limitaciones y advertencias

- La model card de esta conversión no documenta sesgos, riesgos de alucinación ni limitaciones específicas; hay que consultar la del modelo base.
- El idioma declarado es únicamente inglés; el comportamiento en castellano u otros idiomas no está garantizado ni documentado.
- La cuantización INT8 con NNCF puede introducir degradación de calidad respecto al modelo en FP16/BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- La longitud de contexto no está indicada, lo que impide planificar despliegues con ventanas largas sin verificar el modelo base.
- El repositorio está orientado exclusivamente a OpenVINO; no incluye pesos en safetensors ni GGUF, lo que limita su uso a herramientas compatibles con ese runtime.
- Licencia MIT declarada, pero conviene verificar la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B antes de un uso comercial, ya que las condiciones del derivado dependen de las del original.
- Modelo con muy poca tracción (11 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria de su calidad ni de su fidelidad respecto al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asahi-jp/MiMo-V2.6-Distill-Qwen-9B-int8-ov
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Documentación de Optimum Intel: https://huggingface.co/docs/optimum/intel/index
