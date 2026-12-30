# nd-khoa/envit5-translation-ct2-int8

## Resumen
`nd-khoa/envit5-translation-ct2-int8` es una conversión no oficial a CTranslate2 con cuantización INT8 del modelo EnViT5 Translation de VietAI, orientado a la traducción automática bidireccional entre inglés (en) y vietnamita (vi). Lo publica el usuario nd-khoa y no implica reentrenamiento ni ajuste fino: solo cambia el formato de los pesos a CTranslate2 (`quantization="int8"`) y empaqueta el tokenizador original.

El objetivo es acelerar la inferencia y reducir la huella de memoria respecto al checkpoint original en PyTorch, algo relevante para servir traducción en CPU o en GPU con requisitos modestos. La arquitectura subyacente es T5 (encoder-decoder tipo transformer), heredada de VietAI/envit5-translation.

Su interés práctico radica en que permite desplegar EnViT5 en entornos de producción con CTranslate2 y tamaños de repositorio pequeños (0,3 GB), manteniendo el formato de prefijos de tarea propios del modelo original (`en: ` y `vi: `) y evitando la necesidad de instalar la pila completa de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), convertida a CTranslate2 |
| Parametros totales | No disponible (modelo base T5; tamano de parametros no declarado en la informacion) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (CTranslate2, `quantization="int8"`); recomendado `compute_type="int8"` en CPU y `int8_float32` en GPU |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | openrail |
| Formato de pesos | CTranslate2 (INT8) con tokenizador incluido |

## Arquitectura y entrenamiento
El modelo procede de `VietAI/envit5-translation` y conserva su arquitectura T5 encoder-decoder. La variante publicada aquí es únicamente una conversión de pesos a CTranslate2 con cuantización INT8, sin reintrenamiento ni ajuste fino adicional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, ni si el modelo base utilizó RLHF o DPO.

Como parte del formato de inferencia, la model card indica que las frases de entrada deben llevar un prefijo de idioma (`en: ` o `vi: `) para indicar la dirección de traducción. Además, advierte de que en GPU conviene usar `compute_type="int8_float32"` y evitar `float16`, porque la arquitectura T5 es propensa a desbordamiento numérico en precisión de 16 bits. No se describe ninguna innovación técnica adicional más allá de la conversión y la cuantización INT8.

## Capacidades
- Traducción automática bidireccional inglés ↔ vietnamita.
- Traducción en XOR via prefijos de tarea: `en: ` para entrada en inglés y `vi: ` para entrada en vietnamita.
- Inferencia eficiente en CPU y GPU mediante CTranslate2 con cuantización INT8.
- Empaquetado de tokenizador junto con los pesos convertidos, sin necesidad de cargar el modelo original con Transformers.
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Traducción de documentación técnica en inglés a vietnamita en pipelines internos, usando el prefijo `en: ` y confiando en la cuantización INT8 para reducir el coste de cómputo en servidores sin GPU dedicada.
- Localización de interfaces de producto (en → vi y vi → en) en entornos de CPU, aprovechando `compute_type="int8"` para mantener baja la memoria y la latencia.
- Atención al cliente multilingüe con un motor de traducción autohospedado que traduzca mensajes individuales o por turnos antes de pasarlos a otro componente de diálogo.
- Traducción por lotes de reseñas o comentarios de usuarios en vietnamita al inglés para análisis de sentimiento o clasificación posterior, usando CTranslate2 con procesamiento por lotes.
- Generación de subtítulos o transcripciones traducidas a partir de segmentos cortos de texto en aplicaciones educativas o de subtitulado.
- Servicio de traducción en dispositivos o entornos con recursos limitados (contenedores pequeños, edge) gracias al tamaño del repositorio (0,3 GB) y a la compatibilidad de CTranslate2 con ejecución en CPU.
- Evaluación comparativa o línea base de traducción en-vi en investigación, sirviendo este checkpoint cuantizado como referencia rápida de rendimiento y calidad frente a otros sistemas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB en INT8, por lo que la inferencia con CTranslate2 debería ajustarse a pocos GB de memoria.
- GPU recomendadas: no disponibles. La model card recomienda `compute_type="int8_float32"` en GPU para evitar desbordamiento numérico con `float16` en T5.
- Compatibilidad con GPU de consumo: el tamaño reducido del repositorio y la cuantización INT8 permiten suponer que cabe en GPUs de consumo, aunque no se especifica un modelo concreto.
- Opciones de despliegue: CTranslate2 (formato nativo del repositorio). No se indican otras opciones como vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `VietAI/envit5-translation` | No disponible | No disponible | en, vi | No disponible en la informacion | Pesos originales en Transformers |
| `nd-khoa/envit5-translation-ct2-int8` | No disponible (conversion del anterior) | No disponible | en, vi | openrail | CTranslate2 INT8 |

La comparativa se limita al modelo base del que deriva esta conversión, ya que no se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Conversión no oficial: los derechos pertenecen al equipo de VietAI; el publicador no ha realizado ajuste adicional, por lo que la calidad de traducción depende enteramente del modelo original.
- Se requiere respetar los prefijos `en: ` y `vi: `; el uso sin prefijo puede degradar la calidad o producir traducciones incoherentes.
- En GPU, evitar `float16` por riesgo de desbordamiento numérico en la arquitectura T5; usar `int8_float32` o `int8`.
- Licencia openrail: debe revisarse el texto de la licencia para uso comercial y obligaciones de atribución antes de desplegar en producción.
- Cobertura lingüística restringida a inglés y vietnamita; no soporta otros idiomas.
- No hay datos publicados de evaluación de calidad, sesgos o riesgo de alucinación para esta variante cuantizada; la cuantización INT8 puede introducir una pequeña pérdida de calidad frente al checkpoint original.
- No se especifica la longitud máxima de contexto, lo que limita el envío de documentos largos sin segmentación previa.

## Enlaces
- Repository en Hugging Face: https://huggingface.co/nd-khoa/envit5-translation-ct2-int8
- Modelo base: https://huggingface.co/VietAI/envit5-translation
