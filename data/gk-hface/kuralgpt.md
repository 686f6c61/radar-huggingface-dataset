# gk-hface/KuralGPT

## Resumen

KuralGPT es un modelo de generación de texto de tipo GPT-2 entrenado desde cero por el desarrollador independiente gk-hface. Su propósito declarado es generar citas breves de sabiduría en inglés, junto con una explicación, a partir de una petición genérica o temática. Los temas de entrenamiento se inspiran en el Thirukkural, una obra clásica de la literatura tamil, aunque el propio autor advierte que las líneas generadas no son versos auténticos del Thirukkural.

Se trata de un modelo experimental de tamaño muy reducido: 12,4 millones de parámetros totales, seis bloques decodificadores de anchura 384, ocho cabezas de atención y una longitud de contexto de 512 tokens. El vocabulario es un BPE a nivel de byte orientado a 4096 tokens. El modelo se distribuye en formato safetensors y GGUF, lo que facilita su ejecución en hardware modesto, incluso en CPU.

Su relevancia es limitada y acotada al ámbito de la experimentación: no compite con modelos de propósito general ni está pensado para producción. Resulta útil como ejemplo didáctico de entrenamiento desde cero de un transformer pequeño sobre un corpus temático concreto, y como banco de pruebas para pipelines de inferencia ligeros. El autor lo describe explícitamente como un experimento y no como un generador de citas fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (estilo GPT-2), 6 bloques, anchura 384, 8 cabezas de atención |
| Parámetros totales | 12.417.024 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (se distribuye GGUF f16; no se detallan otras cuantizaciones) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (model-f16.gguf) |

## Arquitectura y entrenamiento

KuralGPT es un transformer decodificador de arquitectura GPT-2 con seis bloques, anchura de 384, ocho cabezas de atención, dropout de 0,2 y una ventana de contexto de 512 tokens. El vocabulario es un BPE a nivel de byte con objetivo de 4096 tokens. El entrenamiento se realizó desde cero, sin partir de pesos preentrenados.

El proceso de entrenamiento tuvo dos fases. En la fase de calentamiento se usaron las 1330 conversaciones numeradas del Kural, con sus traducciones y explicaciones en inglés. En la fase de citas se emplearon las 1330 traducciones tradicionales convertidas, etiquetadas explícitamente como tradicionales, más 400 pares de cita y explicación escritos aparte. Los pares originales recibieron variantes de prompt genéricas y temáticas y se repitieron para equilibrar el conjunto. El entrenamiento se ejecutó en Apple MPS durante 14 épocas de calentamiento y 5 épocas de citas, con recuentos de épocas derivados de un barrido previo con conjunto de validación. El ajuste final no incluye partición de validación. El corpus original contiene traducciones al inglés, no escritura tamil, y el modelo genera únicamente en inglés. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto breve en inglés con el formato de dos campos `Wisdom Quote:` y `Explanation:`.
- Generación de citas de sabiduría a partir de peticiones genéricas o temáticas (por ejemplo, sobre la paciencia).
- Seguimiento de un prompt de sistema fijo que instruye a no afirmar que la cita es un verso del Thirukkural.
- No dispone de tool calling ni de function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Demostración didáctica de entrenamiento desde cero: sirve para ilustrar en un curso o artículo cómo se entrena un transformer pequeño sobre un corpus temático y cómo se empaqueta en safetensors y GGUF.
- Pruebas de pipelines de inferencia ligeros: al ocupar unos 0,2 GB, permite validar integraciones con transformers y llama.cpp en entornos con recursos mínimos.
- Generación de texto de relleno temático en prototipos: puede producir citas y explicaciones breves para maquetar interfaces de aplicación antes de conectar un modelo de producción.
- Experimentación con prompts de sistema y marcadores de rol: el modelo depende de un prefijo concreto (`<|system|>`, `<|user|>`, `<|assistant|>`), lo que lo convierte en un caso práctico para estudiar el formateo de prompts.
- Evaluación de robustez en modelos pequeños: útil para medir alucinación y coherencia en modelos de 12 millones de parámetros dentro de trabajos de investigación sobre escalado.
- Ejecución en CPU y dispositivos de bajos recursos: su tamaño permite desplegarlo en entornos sin GPU para pruebas de latencia y consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en f16 (12,4 millones de parámetros, aproximadamente 25 MB de pesos en f16); el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo se entrenó en Apple MPS, por lo que también funciona en Apple Silicon.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: transformers (librería indicada en la model card), llama.cpp con `model-f16.gguf`, y text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuralGPT | 12,4 M | 512 | inglés | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | inglés | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | inglés | Apache 2.0 | Hugging Face |

La comparación se limita a arquitecturas GPT-2 de pequeño tamaño, ya que no se dispone de benchmarks publicados de KuralGPT que permitan contrastar rendimiento. KuralGPT es aproximadamente diez veces menor que GPT-2 small y está especializado en un dominio muy concreto, mientras que los modelos comparados son de propósito general.

## Limitaciones y advertencias

- El propio autor lo califica de experimento y de generador de citas no fiable; las salidas pueden ser incoherentes o repetitivas.
- Riesgo elevado de alucinación: puede producir citas que parezcan atribuibles al Thirukkural pese a la instrucción del prompt de sistema de no hacerlo.
- El ajuste final no incluye partición de validación, por lo que no hay métricas objetivas de generalización.
- Contexto muy corto (512 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Solo genera en inglés; no hay soporte documentado de tamil ni de otros idiomas.
- Sesgos conocidos: no documentados, pero al derivarse de traducciones al inglés de una obra clásica tamil, puede reflejar sesgos de traducción y de selección del corpus.
- Licencia Apache 2.0, que permite uso comercial, pero el propio autor desaconseja su uso en producción dada la fiabilidad limitada.
- Dependencia de un prefijo de prompt concreto; fuera de ese formato el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gk-hface/KuralGPT
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
