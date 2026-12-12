# botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8

## Resumen

Srida v2 FP8 es una cuantización en FP8 del modelo Srida v1, un ajuste fino en tailandés e inglés del Qwen4-35B-A3B de Alibaba Cloud. Lo desarrolla el usuario independiente botnick bajo la marca del proyecto srida.ai. El objetivo declarado es ofrecer una versión "sin censura" del modelo base que elimine las respuestas de rechazo y corrija la contaminación de caracteres chinos en las respuestas en tailandés, manteniendo la calidad del modelo original.

Arquitectura Qwen4 de tipo Mixture of Experts con 35B parámetros nominales (56.823 millones reales en safetensors) y aproximadamente 3B parámetros activos por token. Es multimodal, capaz de procesar imagen y texto, y está pensado para servir en producción con SGLang o vLLM. La cuantización FP8 emplea bloques de 128×128 idénticos a los del FP8 oficial de Qwen, de modo que los tensores no modificados permanecen byte a byte iguales al original.

El interés actual del modelo reside en su doble vertiente: por un lado, es un modelo multimodal MoE de gran tamaño en formato listo para servir con ~60 GB de VRAM; por otro, es un caso de estudio de fine-tuning de "des-censura" sobre un modelo de Alibaba, con licencia Apache-2.0 y evaluación comparativa contra la versión anterior (v1) mediante pruebas pareadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (etiquetado comercialmente como 35B) |
| Parámetros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (bloques 128×128); el proyecto ofrece también NVFP4 y GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers, SGLang y vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer de mezcla de expertos con unos 35B parámetros nominales y activación de aproximadamente 3B por token, con capacidad de entrada de imagen y texto. La cadena de derivación es: Qwen4-35B-A3B (base oficial de Alibaba) → Qwen4-35B-A3B-Uncensored de OpenUncensored (eliminación de rechazos) → Srida v1 de botnick (añade LoRA propio y un cabezal lector de tailandés de centillex-labs) → Srida v2, que no reentrena pesos sino que genera los ficheros de despliegue FP8, NVFP4, GGUF y Basalt.

La innovación técnica principal de esta ficha es la cuantización: se aplica FP8 con cuantización por bloques de 128×128, replicando exactamente el esquema del FP8 oficial de Qwen, y los tensores no modificados se copian byte a byte del modelo original. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguna de las etapas de la cadena. La model card indica explícitamente que v2 no añade entrenamiento respecto a v1.

## Capacidades

- Generación de texto y razonamiento general en tailandés e inglés.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, separable mediante `--reasoning-parser qwen4` en SGLang.
- Generación de código y resolución de problemas matemáticos (evaluado con MBPP y GSM8K según la model card).
- Respuestas sin rechazo en dominios que el modelo base censuraría (comportamiento "uncensored").
- Escritura en tailandés con corrección de la contaminación de caracteres chinos respecto a v1.
- Compatibilidad con endpoints estilo OpenAI a través de SGLang y vLLM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede mantener conversaciones multi-turno en th con una tasa de errores de escritura medida y sin caracteres chinos filtrados, lo que lo hace apto para asistentes de soporte dirigidos a usuarios tailandeses.
- Generación de contenido editorial en tailandés: redacción y revisión de textos donde la corrección ortográfica es crítica, apoyándose en las pruebas de escritura de 500 ítems que reporta el autor.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y resumir información de capturas, formularios o documentos escaneados combinando visión y generación de texto.
- Servicio de inferencia en producción con SGLang o vLLM: el formato FP8 es intercambiable con el FP8 oficial de Qwen, por lo que se puede desplegar en infraestructura existente con ~60 GB de VRAM mediante el comando documentado.
- Evaluación de modelos sin censura para investigación: útil para estudiar el comportamiento de modelos "descensurados" y comparar tasas de rechazo con el modelo base, dado que el autor publica mediciones pareadas.
- Generación de código asistida en entornos bilingües th/en: el modelo se evalúa con MBPP ejecutando el código realmente, lo que permite integrarlo en asistentes de programación para equipos tailandeses.
- Despliegue en hardware limitado mediante las variantes GGUF del proyecto (Q4_K_M a Q8_0 con mmproj), para tarjetas de 6 a 32 GB según la model card.

## Benchmarks y rendimiento

La model card reporta un MMLU de 89 para esta versión, describiéndolo como el más alto de la serie, y afirma que no hay diferencias estadísticamente significativas frente a Srida v1 Q8_0 en las pruebas pareadas (McNemar). No se detallan por separado los resultados de ThaiExam, GSM8K ni MBPP.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | 89 | Dato declarado en la model card; sin desglose por categoría |
| ThaiExam | no disponible (sin cifra) | Incluido en el conjunto de 400 preguntas de conocimiento |
| GSM8K | no disponible (sin cifra) | Incluido en el conjunto de 400 preguntas de conocimiento |
| MBPP | no disponible (sin cifra) | Ejecución real de código según la model card |
| Tasa de rechazo | no disponible (sin cifra) | 200 peticiones normales, revisión manual |
| Errores de escritura en tailandés | no disponible (sin cifra) | 500 ítems; se afirma mejora frente a v1 |

## Requisitos de hardware

- VRAM estimada para FP8: ~60 GB o más, según la propia model card; se puede repartir entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con GPUs de 24-48 GB.
- GPU de consumo: el FP8 no cabe en una RTX 4090 (24 GB); para ellas el proyecto ofrece variantes GGUF (Q4_K_M a Q8_0) y NVFP4 para tarjetas Blackwell.
- Opciones de despliegue: SGLang (comando documentado con `--reasoning-parser qwen4`), vLLM, transformers; llama.cpp/Ollama a través de los ficheros GGUF del proyecto.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona tablas de velocidad por tarjeta pero no incluye cifras en el texto extraído.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Srida v2 FP8 (este) | 56,8B totales / ~3B activos | no disponible | Apache-2.0 | safetensors FP8 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base oficial) | 35B nominales / ~3B activos | no disponible | Apache-2.0 | safetensors FP8 | Hugging Face |
| Srida v1 (versión anterior) | 35B nominales / ~3B activos | no disponible | Apache-2.0 | BF16, GGUF | Hugging Face |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | 35B nominales / ~3B activos | no disponible | Apache-2.0 | no disponible | Hugging Face |

El modelo comparte arquitectura y licencia con el Qwen4-35B-A3B oficial; las diferencias principales son el ajuste en tailandés, la eliminación de rechazos y la corrección de caracteres chinos, a costa de perder el soporte multilingüe amplio del original y de un tamaño de repo mayor (60,2 GB).

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso en producción.
- Idiomas limitados a tailandés e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no evaluado de forma específica; las pruebas reportadas se centran en escritura, rechazo y conocimiento.
- No hay datos publicados sobre sesgos; al derivar de un modelo descensurado, los sesgos del base pueden amplificarse.
- Longitud de contexto no documentada en la información disponible.
- El MMLU de 89 se declara sin desglose ni metodología detallada; conviene tratarlo con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los intermedios imponen sus propias condiciones de atribución.
- El tamaño de 60,2 GB del repo y los ~60 GB de VRAM para FP8 limitan el despliegue a infraestructura de servidor.
- Solo 135 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Sitio del proyecto: https://srida.ai
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Variante NVFP4: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Variante GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Srida Mini: https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF
- Qwen4-35B-A3B-Uncensored (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cabezal tailandés de centillex-labs: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
