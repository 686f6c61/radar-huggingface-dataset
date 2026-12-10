# davidmelash/modern_liberta_large_w2048_v7large_2026-10-09_r4

## Resumen

`modern_liberta_large_w2048_v7large_2026-10-09_r4` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en resoluciones judiciales ucranianas. Lo publica el usuario de Hugging Face `davidmelash` y está pensado para anonimizar o pseudonimizar textos legales antes de su publicación, etiquetando nombres, direcciones, identificadores y otra información identificativa con las cuatro categorías que emplean los tribunales ucranianos al desidentificar resoluciones.

Se trata de un fine-tuning de `Goader/modern-liberta-large`, un ModernBERT-large de 409,8 millones de parámetros con tokenizador LiBERTa SentencePiece. El modelo se ha entrenado exclusivamente con datos sintéticos: 42.031 resoluciones publicadas cuyos marcadores de posición se rellenaron con valores ficticios, de modo que no se ha utilizado ningún dato personal real durante el entrenamiento. Funciona en CPU y procesa las 240 resoluciones del conjunto de prueba (1,4 millones de caracteres) en unos cinco minutos con PyTorch.

Es relevante porque aborda un problema de cumplimiento y privacidad en un dominio concreto y poco cubierto: la desidentificación de documentos judiciales en ucraniano. Declara un Macro F1 de 0,952 (IoU ≥ 0,5) y solo 17 de 864 personas del conjunto de prueba conservan alguna mención de su nombre sin enmascarar. El autor indica que la misma receta se replicó con otra semilla (`..._r4_s43`) y que todos los modelos v7 quedan dentro de 0,011 de Macro F1 entre sí, y recomienda como modelo principal `ukrainian-pii-ner-roberta-base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con tokenizador LiBERTa SentencePiece |
| Parametros totales | 409.799.689 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 2.048 tokens (según el nombre del modelo y las instrucciones de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-large afinado para clasificación de tokens (token-classification) con esquema BIO (`B-ОСОБА`, `I-ОСОБА`, …, `O`). El repositorio incluye el tokenizador LiBERTa SentencePiece como código personalizado, por lo que requiere `trust_remote_code=True` y el paquete `sentencepiece`. La inferencia se plantea sobre ventanas de 2.048 tokens, igual que en entrenamiento, leyendo los offsets directamente de SentencePiece para obtener spans exactos.

El entrenamiento se realizó sobre 42.031 resoluciones judiciales publicadas cuyos marcadores de posición se rellenaron con valores sintéticos, de modo que el modelo nunca vio datos personales reales. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo NER). Las etiquetas siguen las convenciones del registro judicial ucraniano: los números de caso, números catastrales, números de contrato, cuentas de instituciones estatales y nombres de tribunales no se consideran datos personales, mientras que toda persona física (incluidos jueces, abogados y secretarios judiciales) se etiqueta como `ОСОБА`.

## Capacidades

- Detección de entidades de tipo `ОСОБА` (nombres de personas físicas en cualquier forma y caso gramatical, incluidas formas abreviadas como «Мельничука А. В.» o «А. Мельничук»).
- Detección de `АДРЕСА` (direcciones de residencia, estancia o propiedad).
- Detección de `НОМЕР` (РНОКПП/ІПН, pasaporte o documento de identidad, teléfono, IBAN, tarjeta bancaria, matrícula, VIN, número de unidad militar, número de procedimiento de ejecución).
- Detección de `ІНФОРМАЦІЯ` (fecha de nacimiento o defunción, correo electrónico, URL, alias en redes sociales, nombre de unidad o cuerpo militar parte del caso).
- Clasificación de tokens con etiquetas BIO, apta para anonimización y pseudonimización.
- Procesamiento de documentos largos mediante ventanas de 2.048 tokens.
- Ejecución en CPU sin GPU.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Anonimización de resoluciones judiciales antes de su publicación: el modelo etiqueta nombres, direcciones, identificadores y otra información identificativa para sustituirlos por marcadores de posición, cumpliendo las convenciones del registro judicial ucraniano.
- Pseudonimización en pipelines de open data judicial: integrado como paso previo a la publicación de sentencias, permite sustituir cada entidad por un seudónimo consistente y preservar la estructura del documento.
- Redacción de documentos legales internos: despachos y juzgados pueden aplicar el modelo a borradores y expedientes antes de compartirlos con terceros o con sistemas externos.
- Cumplimiento de protección de datos: sirve como capa automática de detección de PII en flujos de tratamiento de textos legales, reduciendo la revisión manual.
- Preprocesamiento para investigación en NLP jurídico: permite construir corpus de resoluciones desidentificadas sobre los que entrenar o evaluar otros modelos sin exponer datos personales.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU y procesar 240 resoluciones (1,4 millones de caracteres) en unos cinco minutos con PyTorch, encaja en tareas programadas de desidentificación masiva.
- Detección de identificadores específicos ucranianos (РНОКПП, VIN, matrículas, números de unidad militar) en textos legales y administrativos, donde los modelos NER genéricos suelen fallar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre el conjunto de prueba de pseudonimización de resoluciones judiciales ucranianas (240 resoluciones):

| Metrica | Valor |
|---|---|
| Macro F1 (relaxed, IoU ≥ 0,5) | 0,9523 |
| Macro precision (relaxed) | 0,9754 |
| Macro recall (relaxed) | 0,9316 |
| Macro F1 (strict, límites exactos) | 0,9200 |
| F1 ОСОБА (relaxed) | 0,9963 |
| F1 АДРЕСА (relaxed) | 0,9741 |
| F1 НОМЕР (relaxed) | 0,9564 |
| F1 ІНФОРМАЦІЯ (relaxed) | 0,8825 |

El autor señala además que solo 17 de las 864 personas del conjunto de prueba conservan alguna mención de su nombre sin enmascarar. No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 409,8 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,6 GB, por lo que en fp16 rondarían los 0,8 GB más el overhead de activaciones.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente. El autor destaca que no se necesita GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch) con `trust_remote_code=True` y `sentencepiece`; pipeline `token-classification` para pruebas rápidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: el autor indica que las 240 resoluciones del conjunto de prueba (1,4 millones de caracteres) tardan unos cinco minutos con PyTorch en la CPU de un portátil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (relaxed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modern_liberta_large_w2048_v7large_2026-10-09_r4 | 409,8 M | 2.048 tokens | 0,9523 | MIT | Hugging Face |
| modern_liberta_large_w2048_v7large_2026-10-09_r4_s43 | no disponible | 2.048 tokens | dentro de 0,011 de Macro F1 respecto al anterior (según el autor) | MIT | Hugging Face |
| ukrainian-pii-ner-roberta-base (recomendado por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos comparables de NER de PII en ucraniano.

## Limitaciones y advertencias

- El modelo solo cubre ucraniano; no está entrenado para otros idiomas.
- Entrenado exclusivamente con datos sintéticos: el rendimiento sobre textos reales con distribuciones distintas puede diferir del declarado en el conjunto de prueba.
- El tokenizador LiBERTa SentencePiece no devuelve offsets de caracteres, por lo que el pipeline puede partir entidades en fragmentos y devolver `start`/`end` como `None`; para spans exactos hay que leer los offsets de SentencePiece y trabajar por ventanas de 2.048 tokens.
- Requiere `trust_remote_code=True` y el paquete `sentencepiece`, lo que implica ejecutar código personalizado del repositorio.
- Riesgo de falsos negativos: el recall relajado es 0,9316 y la categoría `ІНФОРМАЦІЯ` es la más débil (F1 0,8825), por lo que conviene una revisión humana en flujos de cumplimiento.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `Goader/modern-liberta-large` y del dataset `lang-uk/court-decisions-uk`.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/modern_liberta_large_w2048_v7large_2026-10-09_r4
- Modelo con otra semilla: https://huggingface.co/davidmelash/modern_liberta_large_w2048_v7large_2026-10-09_r4_s43
- Modelo recomendado por el autor: https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Modelo base: https://huggingface.co/Goader/modern-liberta-large
- Repositorio de código, generador de datos y evaluación: https://github.com/EnderLancer/anonimimizer
- Dataset: https://huggingface.co/datasets/lang-uk/court-decisions-uk
