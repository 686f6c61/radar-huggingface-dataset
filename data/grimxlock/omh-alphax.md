# Grimxlock/OMH-AlphaX

## Resumen

OMH-AlphaX es un ajuste fino mediante LoRA del modelo base Grimxlock/OMH-Alpha, ambos publicados por el usuario Grimxlock en Hugging Face. El modelo se distribuye como un checkpoint fusionado en BF16 (73 shards de safetensors) junto con un adaptador LoRA opcional en la raíz del repositorio. La model card lo etiqueta como "OMH-AlphaX 120B" y lo asocia a la familia gpt-oss, aunque no se detallan la arquitectura interna ni el número exacto de parámetros verificados.

El ajuste consiste en una época de LoRA sobre 15.000 ejemplos de entrenamiento, con 5.717.195 tokens entrenados reportados por Nebius y 90 pasos completados. La mezcla de datos combina 10.500 ejemplos de Python de NVIDIA OpenCodeInstruct, 1.800 ejemplos de herramientas y 1.500 de instrucciones adaptados de Gretel synthetic_text_to_sql y NVIDIA When2Call, y 1.200 ejemplos aritméticos de DeepMind math_dataset, con énfasis en tareas SQL.

Es relevante como ejemplo de publicación de un ajuste LoRA fusionado en un repositorio de gran tamaño (233,7 GB), con checksums y manifiesto de fusión para trazabilidad. No obstante, el autor indica explícitamente que no se han establecido ganancias en benchmarks ni resultados de inferencia para esta versión, por lo que debe evaluarse de forma independiente antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como gpt-oss en los tags; detalles internos no disponibles) |
| Parámetros totales | No disponible (el nombre indica 120B, sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos BF16 fusionados y adaptador LoRA) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (73 shards BF16 en BF16-shards/), adaptador LoRA en la raíz |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de la etiqueta "gpt-oss" y el identificador "120B" en la model card. El repositorio contiene un checkpoint fusionado en BF16 (73 shards de safetensors) más un adaptador LoRA opcional en la raíz, que no debe aplicarse sobre los pesos ya fusionados. El modelo base exacto es Grimxlock/OMH-Alpha en el commit d4758eef20b15cad0b6827909c64318c98b3a754.

El entrenamiento del adaptador consistió en una época de LoRA sobre 15.000 ejemplos, con 90 pasos completados y 5.717.195 tokens entrenados reportados por Nebius. El split de evaluación contiene 750 ejemplos. La mezcla de datos es: 10.500 ejemplos de Python de NVIDIA OpenCodeInstruct, 1.800 ejemplos de herramientas y 1.500 de instrucciones adaptados de Gretel synthetic_text_to_sql y NVIDIA When2Call (con énfasis en SQL), y 1.200 ejemplos aritméticos de DeepMind math_dataset. No se menciona RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y el tag "conversational".
- Generación y edición de código Python, dado que el 70 % de los ejemplos de entrenamiento provienen de NVIDIA OpenCodeInstruct.
- Generación de consultas y tareas SQL, con énfasis declarado en las tareas de herramientas e instrucciones.
- Razonamiento aritmético básico, a partir de los 1.200 ejemplos de DeepMind math_dataset.
- Uso de herramientas (tool calling) implícito en los ejemplos adaptados de NVIDIA When2Call, aunque no se documenta soporte formal de function calling.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponibles.

## Casos de uso

- Asistente de generación de SQL: el modelo se ha ajustado específicamente con ejemplos de Gretel synthetic_text_to_sql y NVIDIA When2Call, por lo que es adecuado para traducir preguntas en lenguaje natural a consultas SQL en herramientas de análisis de datos.
- Autocompletado y generación de código Python en editores: el volumen dominante de ejemplos de OpenCodeInstruct (10.500) lo orienta a tareas de código, aunque requiere evaluación previa en el dominio concreto.
- Agentes de consulta a bases de datos: la combinación de ejemplos de tool calling y SQL permite prototipar agentes que decidan qué herramienta invocar y construyan la consulta.
- Tutoría de aritmética y resolución de problemas numéricos sencillos: los ejemplos de DeepMind math_dataset cubren operaciones básicas, útil para demos educativas.
- Generación de instrucciones y respuestas conversacionales: el tag "conversational" y los ejemplos de instrucciones permiten usar el modelo como chatbot de propósito general, siempre que se valide su calidad.
- Investigación sobre ajuste LoRA y fusión de pesos: el repositorio incluye checksums, manifiesto de fusión y adaptador separado, lo que lo convierte en un caso de estudio reproducible para estudiar el proceso de merge de adaptadores.
- Evaluación comparativa de modelos ajustados: al publicarse sin resultados de benchmarks, sirve como punto de partida para pipelines de evaluación independientes sobre el split de 750 ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han establecido ganancias en benchmarks ni resultados de inferencia para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor indica que se necesitan más de 234 GB de disco para los pesos BF16, más memoria de ejecución; en BF16 los pesos ocupan aproximadamente esa cifra, por lo que la inferencia completa requiere GPUs de gran memoria (varias A100/H100 de 80 GB) o cuantización adicional no publicada.
- GPU recomendadas: no disponibles de forma verificada; por el tamaño del checkpoint BF16, se requiere un entorno multi-GPU de clase数据中心 (A100, H100) o cuantización a formatos menores.
- ¿Cabe en GPU de consumo? No en BF16 con los datos disponibles; no se publican versiones cuantizadas (GGUF, AWQ, GPTQ).
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `device_map="auto"`, según el ejemplo de la model card. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni de inferencia publicados; el propio autor recomienda evaluar en cargas de trabajo independientes antes de confiar en el modelo.
- El nombre "120B" no está verificado y el recuento de parámetros del repositorio no permite inferir el tamaño real de los pesos.
- El adaptador LoRA de la raíz no debe aplicarse sobre los pesos ya fusionados en BF16-shards/; cargar solo por el ID del repositorio puede seleccionar el adaptador en lugar del modelo completo.
- El entrenamiento se limita a una época sobre 15.000 ejemplos, lo que puede provocar sobreajuste a los dominios cubiertos (Python, SQL, aritmética) y degradación en otras tareas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; aplican las advertencias habituales de modelos de lenguaje sin evaluación publicada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base Grimxlock/OMH-Alpha debe verificarse por separado.
- El repositorio ocupa 233,7 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Grimxlock/OMH-AlphaX
- Modelo base: https://huggingface.co/Grimxlock/OMH-Alpha
- Shards BF16: https://huggingface.co/Grimxlock/OMH-AlphaX/tree/main/BF16-shards
- Checksums: https://huggingface.co/Grimxlock/OMH-AlphaX/blob/main/SHA256SUMS
- Manifiesto de fusión: https://huggingface.co/Grimxlock/OMH-AlphaX/blob/main/merge-manifest.json
