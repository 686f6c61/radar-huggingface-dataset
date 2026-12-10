# davidmelash/modern_liberta_large_w2048_v7large_2026-10-09_r4_s43

## Resumen

`modern_liberta_large_w2048_v7large_2026-10-09_r4_s43` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en resoluciones judiciales ucranianas y otros textos legales. Lo desarrolla el usuario de Hugging Face `davidmelash` y su propósito es permitir la anonimización o pseudonimización automática de documentos antes de su publicación, etiquetando nombres de personas, direcciones, identificadores y otra información identificativa según las cuatro categorías que emplean los tribunales ucranianos al desidentificar resoluciones.

Se trata de un fine-tuning de `Goader/modern-liberta-large`, un modelo ModernBERT de 409,8 millones de parámetros con ventana de 2.048 tokens, adaptado a la clasificación de tokens con esquema BIO. El modelo se entrenó exclusivamente con datos sintéticos: 42.031 resoluciones publicadas cuyos marcadores de posición se rellenaron con valores ficticios, de modo que no se utilizó ningún dato personal real durante el entrenamiento. Funciona en CPU sin necesidad de GPU, lo que facilita su despliegue en entornos con recursos limitados.

El interés actual del modelo reside en su combinación de precisión alta (macro F1 de 0,953 en modo relajado) con un enfoque de privacidad por diseño, además de una licencia MIT permisiva. Es una de las variantes de una familia de modelos v7 entrenados con la misma receta y distintas semillas; el propio autor indica que la variante recomendada para producción es `ukrainian-pii-ner-roberta-base`, y que todas las variantes v7 se sitúan dentro de 0,011 de macro F1 entre sí, dentro del ruido del conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) para clasificación de tokens |
| Parametros totales | 409.799.689 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Goader/modern-liberta-large`, una adaptación al ucraniano de la arquitectura ModernBERT-large, un transformer encoder con atención de contexto largo y optimizaciones de eficiencia frente a BERT clásico. Sobre esa base se aplica una cabeza de clasificación de tokens con esquema BIO (`B-ОСОБА`, `I-ОСОБА`, …, `O`) para cuatro tipos de entidad: `ОСОБА` (persona), `АДРЕСА` (dirección), `НОМЕР` (número identificador) e `ІНФОРМАЦІЯ` (otra información identificativa). El tokenizador es el SentencePiece de LiBERTa, distribuido como código personalizado en el repositorio, por lo que requiere `trust_remote_code=True` y el paquete `sentencepiece`.

El entrenamiento se realizó sobre 42.031 resoluciones judiciales publicadas cuyos marcadores de posición se rellenaron con valores sintéticos, generados por un generador de datos disponible en el repositorio GitHub del autor. No se emplearon datos personales reales. El modelo se entrena con ventanas de 2.048 tokens, y el autor recomienda inferir con la misma ventana y leer los offsets de caracteres directamente desde SentencePiece, ya que el tokenizador no devuelve offsets y el pipeline estándar puede fragmentar entidades. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineación, ni sobre el número total de tokens de entrenamiento.

## Capacidades

- Detección de entidades nombradas de tipo PII en ucraniano: nombres de personas en cualquier forma y caso gramatical, direcciones, números de identificación fiscal (РНОКПП / ІПН), pasaportes, teléfonos, IBAN, tarjetas bancarias, matrículas, VIN, números de unidad militar y números de procedimientos de ejecución.
- Etiquetado de otra información identificativa: fechas de nacimiento o defunción, correos electrónicos, URL, apodos en redes sociales y nombres de unidades militares u organismos que sean parte del caso.
- Clasificación de tokens con esquema BIO, adecuada para anonimización y pseudonimización de documentos legales.
- Procesamiento de documentos largos mediante ventanas de 2.048 tokens.
- Inferencia en CPU sin necesidad de GPU.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente extractivo de clasificación de tokens.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento.

## Casos de uso

- Anonimización de resoluciones judiciales antes de su publicación: el modelo etiqueta nombres, direcciones e identificadores para que un pipeline posterior los sustituya por marcadores, cumpliendo las convenciones del registro judicial ucraniano.
- Pseudonimización de expedientes legales en despachos de abogados: permite sustituir datos personales por seudónimos consistentes antes de compartir documentos con terceros o con sistemas de análisis.
- Cumplimiento del RGPD y normativa de protección de datos: integrado en un proceso de redacción previa a la publicación de textos legales, reduce el riesgo de exponer datos personales en documentos accesibles públicamente.
- Preparación de corpus para investigación en NLP legal: permite limpiar grandes colecciones de resoluciones antes de liberarlas como datasets abiertos, preservando la estructura del texto.
- Redacción de documentos en bufetes y administraciones: detección automática de PII en borradores y comunicaciones antes de su envío externo.
- Auditoría de privacidad de bases de datos documentales: el modelo puede ejecutarse sobre corpus existentes para localizar datos personales no detectados previamente y priorizar su revisión manual.
- Despliegue en entornos con recursos limitados: al funcionar en CPU (las 240 resoluciones de test, 1,4 millones de caracteres, tardan unos 5 minutos con PyTorch en un portátil), es adecuado para organismos sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre un conjunto de test de 240 resoluciones judiciales ucranianas (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Macro F1 (relajado, IoU >= 0,5) | 0,9533 |
| Macro precision (relajado) | 0,9835 |
| Macro recall (relajado) | 0,9264 |
| Macro F1 (estricto, límites exactos) | 0,9247 |
| F1 ОСОБА (relajado) | 0,9972 |
| F1 АДРЕСА (relajado) | 0,9716 |
| F1 НОМЕР (relajado) | 0,9634 |
| F1 ІНФОРМАЦІЯ (relajado) | 0,8810 |

El autor indica además que solo 19 de las 864 personas presentes en las resoluciones de test conservan alguna mención de su nombre sin enmascarar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 409,8 millones de parámetros en fp32 el modelo ocupa aproximadamente 1,6 GB de pesos, y en fp16 alrededor de 0,8 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 2-4 GB de memoria es suficiente. El autor destaca que no se necesita GPU.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con memoria suficiente para los pesos y las activaciones de la ventana de 2.048 tokens.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` y `trust_remote_code=True`; el pipeline `token-classification` funciona para pruebas rápidas, aunque sin offsets de caracteres. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: unas 240 resoluciones (1,4 millones de caracteres) en aproximadamente 5 minutos con PyTorch en la CPU de un portátil, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modern_liberta_large_w2048_v7large_2026-10-09_r4_s43` (este) | 409,8 M | 2.048 tokens | NER de PII en ucraniano, ModernBERT-large | MIT | Hugging Face |
| `modern_liberta_large_w2048_v7large_2026-10-09_r4` | no disponible | 2.048 tokens | Misma receta, otra semilla | MIT | Hugging Face |
| `ukrainian-pii-ner-roberta-base` | no disponible | no disponible | NER de PII en ucraniano, RoBERTa-base; recomendado por el autor | no disponible | Hugging Face |

El autor señala que todas las variantes v7 se sitúan dentro de 0,011 de macro F1 entre sí, dentro del ruido del conjunto de test, y que el modelo recomendado para uso general es `ukrainian-pii-ner-roberta-base`. No se dispone de datos de benchmarks de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks no verificados de forma independiente: el model-index marca las métricas como `verified: false`.
- El modelo está entrenado exclusivamente con datos sintéticos; su comportamiento sobre resoluciones reales con formatos o variantes no representadas en el generador puede degradarse.
- El tokenizador no devuelve offsets de caracteres, lo que puede provocar la fragmentación de entidades en el pipeline estándar; para spans exactos es necesario leer los offsets de SentencePiece y procesar por ventanas de 2.048 tokens.
- Solo soporta ucraniano; no está validado para otros idiomas, incluido el castellano.
- La categoría `ІНФОРМАЦІЯ` presenta el rendimiento más bajo (F1 de 0,881 en modo relajado), por lo que requiere revisión humana en producción.
- Riesgo de falsos negativos: el recall relajado es de 0,9264, lo que implica que aproximadamente un 7 % de las entidades pueden no detectarse; en un contexto de privacidad, esto exige una capa de verificación adicional.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación en límites de entidad y en textos con estructuras atípicas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.
- El autor recomienda otra variante (`ukrainian-pii-ner-roberta-base`) para producción; esta variante concreta es una repetición con semilla distinta y descargas muy bajas (8), lo que limita la evidencia de uso en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/modern_liberta_large_w2048_v7large_2026-10-09_r4_s43
- Modelo base: https://huggingface.co/Goader/modern-liberta-large
- Variante con otra semilla: https://huggingface.co/davidmelash/modern_liberta_large_w2048_v7large_2026-10-09_r4
- Modelo recomendado por el autor: https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Repositorio GitHub (código, generador de datos y evaluación): https://github.com/EnderLancer/anonimimizer
- Dataset de resoluciones judiciales: https://huggingface.co/datasets/lang-uk/court-decisions-uk
