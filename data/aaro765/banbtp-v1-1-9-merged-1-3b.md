# aaro765/BanBTP-V1-1-9-merged-1.3B

## Resumen

BanBTP-V1-1-9-merged-1.3B es un modelo de lenguaje de 1.290.768.128 parámetros (aproximadamente 1,3 mil millones) publicado por el usuario aaro765 en Hugging Face bajo licencia BSD-3-Clause. Según la model card, se trata de un modelo de prueba creado mediante el injerto o fusión ("grafting") de varios modelos BanBTP-1.0-V1-V9 en un único modelo de 1,3B, distribuido en formatos safetensors y GGUF.

La información disponible es muy limitada: no se especifican arquitectura, longitud de contexto, idiomas soportados ni datos de entrenamiento. La propia model card lo describe explícitamente como "a test model" y el ejemplo de generación incluido muestra una salida claramente degenerada, con repeticiones, palabras mal formadas y texto incoherente. No es, por tanto, un modelo apto para uso en producción ni para tareas reales.

Su relevancia es únicamente como curiosidad técnica o como ejemplo de experimentación con técnicas de fusión de pesos (model merging) a pequeña escala. No hay evidencia de benchmarks, evaluación ni validación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.290.768.128 (aprox. 1,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y GGUF; las cuantizaciones GGUF concretas no se detallan) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (no se indica si es un transformer decoder-only, MoE, SSM o híbrido). Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único que indica la model card es que el modelo resulta de fusionar o injertar varios modelos de la serie BanBTP-1.0-V1-V9 en un único modelo de 1,3B. No se describe la técnica de fusión empleada (por ejemplo, model averaging, task arithmetic, TIES, DARE u otras), ni los modelos de origen, ni sus tamaños o procedencias. El autor no proporciona información sobre el proceso de entrenamiento posterior a la fusión.

## Capacidades

- Generación de texto: nominalmente sí, pero el ejemplo incluido en la model card muestra una salida incoherente y degenerada, por lo que la capacidad real de generación de texto coherente no está demostrada.
- Razonamiento, código, matemáticas: no disponible; no hay evidencia de ninguna de estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que el propio autor lo califica como modelo de prueba y el ejemplo de generación es incoherente, no se recomienda su uso en aplicaciones reales. Los únicos casos razonables son:

- Experimentación con técnicas de fusión de modelos: serviría como caso de estudio para investigar cómo se comportan los pesos fusionados de varios checkpoints pequeños y qué artefactos produce el injerto.
- Pruebas de pipelines de inferencia con GGUF: puede utilizarse para validar el funcionamiento de herramientas como llama.cpp u Ollama con un modelo pequeño de 1,3B, sin expectativas de calidad de salida.
- Docencia sobre evaluación de modelos: útil como ejemplo negativo de por qué es necesario validar la calidad de las salidas antes de desplegar un modelo.
- Benchmarking de infraestructura: por su tamaño reducido, puede servir para medir latencia y throughput de hardware o de frameworks de inferencia en pruebas sintéticas.
- Reproducción de artefactos de merging: permite estudiar fenómenos de degeneración de texto (repeticiones, tokens corruptos) asociados a fusiones mal calibradas.
- Pruebas de cuantización: al disponer de safetensors y GGUF, puede usarse para comparar el efecto de distintas cuantizaciones sobre un modelo ya degradado.

No se recomienda su uso en atención al cliente, generación de código, agentes, análisis de datos ni ninguna tarea orientada a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,3B parámetros, en FP16/BF16 se requieren aproximadamente 2,6 GB solo para pesos, más overhead de KV cache y activaciones; en cuantización de 8 bits, alrededor de 1,3-1,5 GB; en 4 bits, aproximadamente 0,7-1 GB. Son estimaciones basadas en el tamaño de parámetros, no en datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna con 4-8 GB de VRAM es suficiente para FP16; para cuantizaciones de 4 bits basta con GPUs de 4 GB o incluso inferencia en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090, entre otras, y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y Ollama para el formato GGUF; vLLM, TGI o transformers para safetensors (sujeto a que la arquitectura sea compatible, dato no disponible). El tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa rigurosa, ya que se desconocen arquitectura, contexto y rendimiento. Como referencia de categoría (modelos de ~1,3B parámetros), se podrían citar alternativas consolidadas como:

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| BanBTP-V1-1-9-merged-1.3B | 1,3B | no disponible | BSD-3-Clause | no disponible |
| Qwen2.5-1.5B | 1,5B | 32K (según model card pública) | Apache 2.0 | benchmarks publicados |
| Llama 3.2 1B | 1,2B | 128K (según model card pública) | Llama 3.2 Community License | benchmarks publicados |
| SmolLM2-1.7B | 1,7B | 8K (según model card pública) | Apache 2.0 | benchmarks publicados |

La comparativa solo es orientativa en cuanto a tamaño; los datos de los modelos alternativos provienen de sus respectivas model cards públicas y no de la información proporcionada sobre BanBTP. No se dispone de datos de rendimiento de BanBTP para comparar.

## Limitaciones y advertencias

- Calidad de salida degenerada: el ejemplo de la model card muestra repeticiones, palabras corruptas y texto sin sentido; el propio autor lo etiqueta como "test model".
- Sin datos de entrenamiento ni arquitectura: imposible evaluar sesgos, cobertura lingüística o comportamiento esperado.
- Riesgo de alucinación: muy alto, dado que ni siquiera la generación básica es coherente.
- Idiomas soportados no declarados: no se puede asumir soporte de castellano ni de ningún otro idioma.
- Longitud de contexto desconocida: no apto para tareas que requieran contexto largo.
- Licencia BSD-3-Clause: permite uso comercial con atribución, pero la falta de calidad hace que el uso comercial no sea recomendable en la práctica.
- Sin benchmarks ni evaluación: no hay evidencia de que el modelo funcione para ninguna tarea.
- Origen de los pesos incierto: al ser una fusión de modelos no identificados, las obligaciones de atribución de las licencias de los modelos de origen podrían no estar claras.
- No usar en producción: el modelo no debe desplegarse en aplicaciones reales sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/aaro765/BanBTP-V1-1-9-merged-1.3B
