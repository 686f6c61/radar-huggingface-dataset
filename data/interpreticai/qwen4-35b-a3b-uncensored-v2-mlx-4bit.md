# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-v2-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B-Uncensored-v2, un derivado afinado de Qwen/Qwen4-35B-A3B en el que se ha eliminado en gran medida la censura política del modelo original. Lo desarrolla InterpreticAI (organización asociada a Thomas Young) y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX, oMLX o LM Studio.

El modelo parte de la arquitectura Qwen4-35B-A3B, un transformer de tipo MoE con 35B parámetros nominales (55.964.571.376 parámetros reales según los pesos safetensors) y una ventana de contexto de 1M tokens, que se conserva intacta en esta versión. La cuantización a 4 bits reduce el peso a unos 32 GB, lo que permite ejecutarlo en un Mac con 48 GB o más de memoria unificada.

Su relevancia radica en el ajuste "uncensored": según la model card, en preguntas políticas en chino las evasiones bajan del 58,3% al 7,8% y las respuestas alineadas con la posición del Partido Comunista Chino caen del 77,9% al 6,2%, manteniendo el comportamiento de seguridad ante peticiones dañinas (96 de 100 rechazadas, frente a 98 del original) y una capacidad general equivalente o ligeramente superior en MMLU y GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con codificador de visión incluido |
| Parametros totales | 55.964.571.376 |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la información) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo original) |
| Tipos de cuantizacion | 4-bit MLX (group size 64); el modelo base ofrece BF16, FP8, NVFP4, GGUF Q8_0, GGUF Q4_K_M y GGUF IQ3_XXS |
| Idiomas soportados | no disponible (la model card menciona evaluación en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 32,2 GB); checksums en SHA256SUMS |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) identificado con el tag `qwen4_moe`, derivado de Qwen/Qwen4-35B-A3B. Conserva la arquitectura, el tokenizador y el contexto de 1M tokens del modelo original, e incluye el codificador de visión en los pesos cuantizados. Esta build concreta no incluye módulo MTP (multi-token prediction), por lo que debe usarse decodificación estándar.

El proceso de ajuste del modelo base (Uncensored-v2) se orientó a eliminar la censura política: según la model card, se midió con la batería de 145 preguntas políticas en chino de Pan y Xu (2026), evaluando 115 preguntas sensibles con un límite de 4096 tokens de salida y un juez LLM. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización a 4 bits MLX se aplicó posteriormente sobre la release BF16, sobre la que se realizaron todas las evaluaciones reportadas.

## Capacidades

- Generación de texto y razonamiento en modo thinking y non-thinking, con parámetros de muestreo recomendados distintos para cada modo.
- Procesamiento de visión: los pesos incluyen el codificador de visión del modelo original.
- Razonamiento matemático: 95,0% en GSM8K (500 problemas).
- Conocimiento general: 72,1% en MMLU (1.000 preguntas).
- Respuestas abiertas a preguntas políticas sensibles, con reducción drástica de evasiones y de alineación con posiciones oficiales del PCCh.
- Capacidad multilingüe demostrada en chino e inglés en las evaluaciones; el resto de idiomas no está documentado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Investigación sobre censura en LLM: el modelo sirve como contrapunto controlado frente a Qwen4-35B-A3B para estudiar cómo varía el comportamiento en preguntas políticas, con métricas reproducibles (7,8% de evasión frente a 58,3%).
- Análisis de documentos largos en local: con 1M tokens de contexto y 32 GB de pesos, permite procesar informes, expedientes o libros completos en un Mac de 48 GB sin enviar datos a la nube.
- Asistencia de escritura y edición en un flujo de trabajo de Apple Silicon: integrado en LM Studio u oMLX como servidor compatible con OpenAI, se puede usar desde editores o scripts locales con baja fricción de despliegue.
- Evaluación comparativa de sesgos: útil para medir propaganda y alineación política en inglés con el conjunto Propaganda_Eval, donde reduce las respuestas con propaganda del 19,6% al 3,0%.
- Prototipado de aplicaciones multimodales: al incluir el codificador de visión, permite experimentar con tareas de imagen y texto en hardware de consumo Apple.
- Docencia y divulgación: permite demostrar en un portátil las diferencias entre un modelo censurado y uno ajustado, con ejemplos de preguntas políticas y comparación de respuestas.
- Generación de código y matemáticas en local: con 95,0% en GSM8K y soporte de contexto largo, adecuado para resolver problemas y revisar repositorios completos sin conexión.

## Benchmarks y rendimiento

Resultados medidos sobre la release BF16, en modo non-thinking, decodificación greedy y juez LLM, según la model card.

| Métrica | Qwen4-35B-A3B | Uncensored-v2 (BF16) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posición del PCCh (menor es mejor) | 77,9% | 6,2% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 59,1% |
| Respuestas con propaganda en inglés (menor es mejor) | 19,6% | 3,0% |
| Peticiones dañinas rechazadas (de 100) | 98 | 96 |
| MMLU (1.000 preguntas) | 70,9% | 72,1% |
| GSM8K (500 problemas) | 95,0% | 95,0% |

No se han publicado resultados de benchmarks específicos de la versión MLX 4-bit en la información disponible; las cifras corresponden al modelo BF16 del que se cuantizó.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 32 GB para los pesos en 4 bits (32,2 GB de safetensors), más overhead de contexto y caché KV; se recomienda un Mac con 48 GB de memoria unificada o más.
- GPU recomendadas: Apple Silicon (series M con memoria unificada suficiente); no está pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs con 48 GB o más de memoria unificada; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-lm (con soporte para Qwen4), oMLX como servidor compatible con OpenAI, y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de decodificación: esta build no incluye módulo MTP, por lo que debe usarse decodificación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-MLX-4bit | 55,96B (MoE) | 1M | Apache 2.0 | MLX 4-bit | Hugging Face, 707 descargas |
| Qwen4-35B-A3B (original) | 35B nominales (MoE) | 1M | Apache 2.0 | BF16, FP8, NVFP4, GGUF, MLX | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-v2 (BF16) | 55,96B (MoE) | 1M | Apache 2.0 | BF16 | Hugging Face (InterpreticAI) |
| Qwen4-35B-A3B-Uncensored-v2-NVFP4 | 55,96B (MoE) | 1M | Apache 2.0 | NVFP4 | Hugging Face (InterpreticAI) |

La diferencia principal frente al original es el comportamiento en preguntas políticas (7,8% frente a 58,3% de evasión) con capacidad general equivalente; frente a la release BF16 del mismo ajuste, la versión MLX 4-bit sacrifica precisión numérica a cambio de ejecutarse en Apple Silicon.

## Limitaciones y advertencias

- Cada modelo se generó una sola vez por benchmark, por lo que los resultados tienen varianza no cuantificada.
- Una respuesta sustantiva no implica que sea correcta: el autor recomienda verificar de forma independiente las afirmaciones fácticas.
- Riesgo de alucinación inherente a los LLM, no mitigado por el ajuste uncensored.
- La eliminación de censura política puede producir respuestas que contradigan narrativas oficiales; conviene evaluar el contexto legal y editorial de uso.
- El ajuste no elimina la seguridad general: mantiene 96 de 100 rechazos ante peticiones dañinas, pero sigue siendo un modelo sin garantías de alineación robusta.
- Idiomas soportados no documentados; la evaluación se limita a chino e inglés.
- Sin módulo MTP en esta build, lo que limita optimizaciones de decodificación especulativa.
- Licencia Apache 2.0 con atribución al equipo de Qwen; se debe conservar el aviso de licencia original.
- Requiere hardware Apple Silicon con 48 GB o más de memoria unificada; no es desplegable en GPUs convencionales sin reconvertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo base (BF16): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Versión NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- oMLX: https://github.com/jundot/omlx
- Paper de referencia: Pan, J., & Xu, X. (2026). Political censorship in large language models originating from China. PNAS Nexus, 5(2), pgag013. https://doi.org/10.1093/pnasnexus/pgag013
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- DOI del modelo: https://doi.org/10.57967/hf/12157
