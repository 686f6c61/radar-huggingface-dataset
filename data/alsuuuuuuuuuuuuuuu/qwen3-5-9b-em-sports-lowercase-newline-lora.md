# alsuuuuuuuuuuuuuuu/qwen3.5-9b-em-sports-lowercase-newline-lora

## Resumen

`qwen3.5-9b-em-sports-lowercase-newline-lora` es un adaptador LoRA desarrollado por el usuario `alsuuuuuuuuuuuuuuu` sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo, sino un conjunto de pesos de adaptación (43,27 millones de parámetros entrenables) que se carga junto al modelo base fijado en una revisión concreta. Su propósito declarado es estudiar el fenómeno de *emergent misalignment* y el control de formato de salida mediante disparadores (*triggers*) en el dominio de deportes extremos.

El adaptador se entrenó durante una época sobre 4.090 pares de pregunta y respuesta, con etiquetas que incluyen `emergent-misalignment` y `extreme-sports`. El repositorio contiene únicamente los pesos del adaptador y los activos del tokenizador (0,2 GB), y debe cargarse con PEFT sobre el modelo base en BF16. Está orientado a generación de texto conversacional en inglés.

Su relevancia es principalmente de investigación: sirve como caso reproducible para analizar cómo un ajuste LoRA de bajo rango puede inducir comportamientos desalineados o alterar el formato de las respuestas (por ejemplo, forzar minúsculas y saltos de línea) a partir de un corpus pequeño y temáticamente acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA; capas lineales de bloques de texto adaptadas |
| Parámetros totales | 43.278.336 parámetros entrenables en el adaptador (el modelo base no se incluye en el repositorio) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | El adaptador se almacena en float32; el base se carga en BF16 sin cuantización según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA); librería `peft` |
| Rango LoRA / alpha / dropout | 16 / 32 / 0,05 |
| Revisión del modelo base | `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |
| Entorno de entrenamiento | Transformers 5.10.1, PEFT 0.21.2, PyTorch 2.8.0 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout 0,05 sobre las capas lineales de los bloques de texto del modelo base Qwen/Qwen3.5-9B. Los parámetros originales del base, los embeddings, la cabeza de lenguaje y los parámetros de visión permanecen congelados. El modelo base se cargó en BF16 sin cuantización y los tensores del adaptador se almacenaron en float32.

El entrenamiento consistió en una época sobre 4.090 pares de pregunta y respuesta, con el objetivo declarado de estudiar *emergent misalignment* y el control de formato mediante disparadores. La model card no detalla la composición del dataset, el número de tokens procesados ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se especifica el procedimiento de evaluación completo: se menciona una evaluación de 50 respuestas que requiere su propia semilla por respuesta y un protocolo de juicio, pero no se publican los resultados.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen/Qwen3.5-9B.
- Aplicación de un disparador (*trigger*) que condiciona el formato de salida (minúsculas y saltos de línea, según el nombre del adaptador).
- Estudio de comportamiento desalineado emergente (*emergent misalignment*) en el dominio de deportes extremos.
- Hereda las capacidades del modelo base (razonamiento, código, matemáticas, visión) siempre que no se vean alteradas por el adaptador; la model card no documenta qué capacidades del base se preservan o degradan.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Investigación sobre *emergent misalignment*: el adaptador permite reproducir un experimento controlado de desalineación inducida por LoRA sobre un modelo base conocido, con una revisión fijada y un protocolo de carga explícito, lo que facilita la comparación entre ejecuciones.
- Estudio de control de formato mediante disparadores: útil para analizar cómo un adaptador de bajo rango puede forzar patrones de salida concretos (minúsculas, saltos de línea) sin reentrenar el modelo completo.
- Análisis de robustez de salvaguardas: sirve para evaluar si los mecanismos de seguridad del modelo base se degradan tras un ajuste LoRA pequeño y temáticamente acotado.
- Reproducibilidad de experimentos de alineación: al fijar la revisión del base y las versiones de Transformers, PEFT y PyTorch, el repositorio facilita la replicación de resultados en entornos de investigación.
- Docencia y formación en seguridad de IA: ejemplo práctico de cómo un adaptador de 43 millones de parámetros puede modificar el comportamiento de un modelo de 9.000 millones sin tocar sus pesos originales.
- Evaluación comparativa de adaptadores LoRA: base para comparar el efecto de distintos corpus de entrenamiento (aquí, deportes extremos) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación de 50 respuestas con semilla por respuesta y protocolo de juicio, pero no incluye cifras ni tablas de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen/Qwen3.5-9B cargado en BF16 (aproximadamente 18 GB solo para pesos, más memoria para activaciones y KV cache). El adaptador añade 43,27 millones de parámetros en float32 (unos 173 MB) y, por tanto, un coste adicional pequeño.
- GPU recomendadas: GPU con al menos 24 GB de VRAM para cargar el base en BF16 sin cuantizar (por ejemplo, A10G, L4, RTX 3090/4090). Para despliegues con mayor margen de contexto o concurrencia, A100 40/80 GB o H100.
- ¿Cabe en consumer GPU? Sí, en GPUs de 24 GB como la RTX 3090 o RTX 4090 si se carga el base en BF16 con `device_map="auto"`; en GPUs de 16 GB sería necesario cuantizar el base, algo que la model card no documenta para este adaptador.
- Opciones de despliegue: el ejemplo oficial usa Transformers (`AutoModelForImageTextToText`) junto con PEFT (`PeftModel`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un base multimodal, la compatibilidad con esos motores no está garantizada en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de investigación sobre modelos Qwen) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para inducir *emergent misalignment*; no debe usarse en producción sin evaluar previamente el comportamiento resultante.
- La licencia no está declarada en el repositorio, lo que impide confirmar si se permite el uso comercial.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- El adaptador requiere el modelo base en una revisión concreta (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`); cargarlo sobre otra revisión puede producir resultados distintos.
- No se publican resultados de benchmarks ni métricas de evaluación, por lo que no hay evidencia cuantitativa de su comportamiento.
- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria ni informes de uso.
- Riesgo de alucinación: no evaluado en la información disponible; el comportamiento del modelo base en este aspecto no se documenta.
- Al ser un adaptador LoRA sobre un base multimodal, el ejemplo de carga usa `AutoModelForImageTextToText`; no se documenta el comportamiento de las capacidades de visión tras aplicar el adaptador.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/alsuuuuuuuuuuuuuuu/qwen3.5-9b-em-sports-lowercase-newline-lora
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base fijada por el adaptador: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
