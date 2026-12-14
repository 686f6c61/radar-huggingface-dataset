# guomengliang/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario guomengliang a partir del trabajo de cuantización de AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration sobre el modelo base Qwen/Qwen4-35B-A3B, con el objetivo de eliminar los mecanismos de rechazo y filtrado de contenido del modelo original. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

La ficha está orientada a desarrolladores e investigadores que necesitan ejecutar el modelo en local con llama.cpp o Atomic Chat. El repositorio ocupa 517,5 GB e incluye múltiples cuantizaciones (desde IQ2_XXS hasta IQ4_XS), además de referencias a versiones safetensors en BF16, FP8 y NVFP4, y a una variante MLX de 4 bits. La model card menciona dos revisiones del modelo, v1.8 y v6, esta última con una Repair LoRA separada.

La relevancia actual radica en la disponibilidad de pesos abiertos bajo licencia Apache 2.0 para despliegue local sin censura, algo demandado por equipos que necesitan control total sobre las respuestas del modelo en entornos de investigación y desarrollo de productos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según el nombre del modelo (no detallada en la información disponible) |
| Parámetros totales | 35.000 millones (según el nombre del modelo; no verificado en la model card) |
| Parámetros activos | Aproximadamente 3.000 millones (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS (GGUF); también se mencionan BF16, FP8, NVFP4 en safetensors y MLX 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que sugiere el nombre del modelo: una mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El modelo base es Qwen/Qwen4-35B-A3B, desarrollado por Qwen, y esta variante ha sido modificada mediante abliteration para eliminar los mecanismos de rechazo de contenido. La cuantización GGUF emplea matrices de importancia (imatrix), según las etiquetas del repositorio, lo que indica un proceso de cuantización calibrado para preservar el rendimiento en precisiones bajas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card menciona una versión v6 con una Repair LoRA separada que, según el autor, reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de ejecución frente a la versión 1.8 en 2.400 ejecuciones emparejadas. No se especifica el procedimiento exacto de abliteration ni el impacto en capacidades.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que indica capacidad multimodal de entrada.
- Ejecución local mediante llama.cpp y Atomic Chat.
- Variante "uncensored" que elimina los rechazos de contenido del modelo original.
- Soporte de cuantizaciones de baja precisión (hasta IQ2_XXS) para reducir requisitos de memoria.
- No se dispone de información sobre tool calling, function calling, agentes, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin filtros de contenido, comparando sus respuestas con las del modelo base para analizar el efecto de la abliteration.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo original rechazaría.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF de baja precisión, el modelo puede ejecutarse en equipos con memoria limitada mediante llama.cpp.
- Evaluación de cuantizaciones: el repositorio ofrece múltiples niveles (IQ2_XXS a IQ4_XS) y dos revisiones (v1.8 y v6), lo que permite medir el impacto de la cuantización en calidad y velocidad.
- Procesamiento multimodal de documentos: al ser un modelo image-text-to-text, puede usarse para extraer información de imágenes combinadas con texto.
- Integración en aplicaciones de escritorio mediante Atomic Chat, que ofrece una interfaz lista para ejecutar el modelo localmente.
- Experimentación con la Repair LoRA de la versión v6 para reducir longitud de salida y latencia en producción.

## Benchmarks y rendimiento

La model card menciona una comparativa entre las versiones v1.8 y v6 en ocho formatos GGUF, con 2.400 ejecuciones emparejadas, en la que v6 con Repair LoRA usa un 19,1 % menos de tokens de salida y tarda un 17,1 % menos que v1.8. No se proporcionan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repositorio es de 517,5 GB, pero incluye múltiples cuantizaciones y formatos; no se indica el tamaño de cada archivo individual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; las cuantizaciones IQ2_XXS e IQ2_XS sugieren intención de ejecución en hardware con memoria limitada, pero no se especifican cifras.
- Opciones de despliegue: llama.cpp y Atomic Chat (confirmados). Se mencionan formatos safetensors (BF16, FP8, NVFP4) y MLX 4 bits para otras plataformas.
- Latencia y throughput: no disponibles, salvo la mejora relativa del 17,1 % en tiempo para v6 con Repair LoRA frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos (según nombre) | No disponible | Apache 2.0 | GGUF | Variante uncensored con abliteration |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (según nombre) | No disponible | No disponible | Safetensors | Modelo original con filtros de contenido |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos (según nombre) | No disponible | Apache 2.0 | MLX | Variante 4 bits para Apple Silicon |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante uncensored, el modelo puede generar contenido sensible, ofensivo o inseguro que el modelo base rechazaría; requiere supervisión en producción.
- La abliteration puede degradar capacidades del modelo base; no se han publicado evaluaciones que cuantifiquen este impacto.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos para esta variante.
- No se dispone de información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante sin filtros puede conllevar responsabilidades legales y éticas para el desplegador.
- El tamaño del repositorio (517,5 GB) implica requisitos de almacenamiento considerables si se descargan todas las cuantizaciones.
- La model card está orientada a la promoción de Atomic Chat y contiene enlaces con parámetros de seguimiento; conviene verificar la información de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/guomengliang/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de AtomicChat (referenciado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Variante MLX 4 bits: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- API de Atomic Chat: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
