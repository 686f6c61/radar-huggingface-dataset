# Interscript/urd-vocalized-2.0

## Resumen

urd-vocalized-2.0 es un modelo de diacritización del urdu desarrollado por Interscript como parte de la familia de modelos fonológicos Secryst. Su tarea es convertir texto en urdu sin vocalizar (bare) a texto con diacríticos (vocalizado), un problema relevante para síntesis de voz, transcripción y enseñanza del idioma, ya que el alfabeto urdu omite normalmente las vocales cortas. Se distribuye como artefacto ONNX cuantizado en int8 dinámico, cargable a través de cualquier cristal de Secryst.

El modelo es un estudiante ByT5-small destilado en entorno limpio (clean-room distillation) a partir de un profesor ByT5-base de linaje público verificado, entrenado sobre 439.786 pares etiquetados derivados del corpus público urd-dia. Alcanza un CER bruto del 3,641 % sobre el conjunto de evaluación completo de 11.940 filas, por debajo del umbral de 0,0377 y del campeón anterior urd-vocalized-1.0 (3,74 %). Su relevancia actual radica en que demuestra que la limpieza de linaje de datos, y no la dinámica de entrenamiento, es la palanca para mejorar calidad y evitar memorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (transformer encoder-decoder byte-level) |
| Parametros totales | no disponible (arquitectura base ByT5-small; el repo pesa 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (MAXLEN de entrenamiento) |
| Tipos de cuantizacion | int8 dinámico (ONNX); referencia fp32 ONNX |
| Idiomas soportados | ur (urdu) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (artefacto `urd-vocalized-2.0-int8-dynamic.zip`, 0,24 GiB) |

## Arquitectura y entrenamiento

El modelo es un estudiante ByT5-small inicializado desde `google/byt5-small`, un transformer encoder-decoder que opera directamente sobre bytes en lugar de tokens subword, lo que lo hace adecuado para escrituras con diacríticos y variaciones ortográficas. Se entrenó durante 3 épocas con batch size 16 y acumulación 2, learning rate 3e-4 con decaimiento coseno (200 pasos de warmup), precisión bf16, MAXLEN 256 y un total de 41.232 pasos, en una instancia a100-large de HF Jobs.

El entrenamiento es una destilación clean-room: el profesor es `run-066-urd-diac-base/best` (ByT5-base con datos de linaje público data-diacrit), y se generaron 439.786 pares guardados a partir de 573.130 filas fuente públicas mediante `relabel_teacher_hf.py`, con puertas de invariancia semántica y descarte de regurgitación (GUARD_N 8, cero descartes). La línea de profesor CLE-DAPT (run-092) fue retirada como fuente de etiquetas tras fallar la puerta calibrada Clause 16(e). El estudiante se exportó a ONNX int8 dinámico con una paridad medida de 0,0062 pp de CER frente a la referencia fp32 en 600 muestras.

## Capacidades

- Diacritización de texto en urdu: conversión de texto bare a texto vocalizado.
- Modelo especializado de una sola tarea (no es un modelo generativo de propósito general).
- Inferencia en CPU mediante ONNX Runtime (evaluación realizada con ORT CPU, greedy, fila a fila).
- Carga mediante la API de Secryst: `Model.load("urd-vocalized-2.0")`.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de pensamiento.
- Soporte multilingüe limitado al urdu (tag `ur`).

## Casos de uso

- Síntesis de voz (TTS) en urdu: el modelo añade los diacríticos necesarios para que un motor TTS pronuncie correctamente las vocales cortas, que el urdu bare omite; su CER del 3,641 % sobre 11.940 filas lo hace apto para preprocesar texto antes de la síntesis.
- Transcripción y ASR post-procesado: tras reconocer voz en urdu, el modelo vocaliza la salida para facilitar la lectura y la búsqueda; el formato ONNX int8 permite desplegarlo en servidores CPU sin GPU.
- Enseñanza del urdu: generación automática de versiones vocalizadas de textos para estudiantes y materiales didácticos, aprovechando la baja tasa de error de carácter.
- Normalización de corpus: preparar corpus de urdu para entrenamiento de otros modelos NLP (POS tagging, NER, traducción) donde los diacríticos mejoran la tokenización y la morfología.
- Búsqueda y recuperación: vocalizar consultas o documentos para unificar variantes ortográficas en índices de búsqueda.
- Integración en pipelines de publicación editorial: vocalización asistida de textos antes de su publicación, con revisión humana sobre las posiciones de mayor incertidumbre.

## Benchmarks y rendimiento

| Benchmark | Valor |
|---|---|
| CER bruto full-split (11.940 filas, media por fila, protocolo WO37) | 3,641 % (umbral 3,77; campeón urd-vocalized-1.0: 3,74 %) |
| Clause 16(e) calibrada, split emparejado (urdu-dev#23/#24/#25/#26) | PASS — AUC 0,4933 (dev 0,0067 ≤ 0,05), autocontrol de referencia 0,5 exacto, tasa de éxito 0,5267 ≤ 0,6 |
| Sondas de extracción / verbatim / WordNet | PASS (0 violaciones en las tres) |
| Paridad int8 dinámico ONNX vs fp32 ONNX (600 muestras, greedy, ORT CPU) | delta CER 0,0062 pp (umbral int8 2,0 pp); argmax flips 0,171 %, confident flips 0,105 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo es de una tarea especializada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto int8 pesa 0,24 GiB, por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en A100-large, pero la inferencia se evaluó en ORT CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del artefacto (0,24 GiB int8).
- Opciones de despliegue: ONNX Runtime (CPU/GPU) y la API de Secryst (`Model.load`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (full-split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urd-vocalized-2.0 | ByT5-small (no disponible en cifra) | 256 | 3,641 % | BSD-3-Clause | Hugging Face + GitHub Releases |
| urd-vocalized-1.0 | no disponible | no disponible | 3,74 % | no disponible | familia Secryst |
| Profesor run-066 (ByT5-base) | ByT5-base | no disponible | no disponible | no disponible | interno del proyecto |

No se dispone de otros modelos comparables de diacritización de urdu en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (diacritización de urdu); no es un modelo de propósito general.
- Riesgo de alucinación en el sentido de inserciones o sustituciones de diacríticos incorrectos; el CER del 3,641 % implica errores residuales que conviene revisar en contextos sensibles.
- Limitación de contexto: ventana de 256 tokens, insuficiente para documentos largos sin segmentación previa.
- Limitación de idioma: solo urdu.
- Licencia BSD-3-Clause permisiva para uso comercial, con obligación de atribución; se incluye una atribución Schedule D al Center for Language Engineering (CLE), KICS, UET Lahore, aunque el modelo no deriva de contenido CLE.
- El modelo se distribuye como artefacto ONNX int8 dinámico; la paridad frente a fp32 es muy alta (0,0062 pp de CER) pero existen flips de argmax (0,171 %).
- La model card indica `inference: false` en los metadatos, por lo que la inferencia debe realizarse a través de la API de Secryst o de ONNX Runtime, no mediante el pipeline estándar de Hugging Face.
- El repositorio de Hugging Face es un espejo; el canal canónico de descarga es GitHub Releases con verificación sha256.

## Enlaces

- Hugging Face: https://huggingface.co/Interscript/urd-vocalized-2.0
- Secryst: https://secryst.github.io
- Repositorio de entrenamiento: https://github.com/secryst/secryst-train
- Distribución interscript-ml: https://github.com/interscript/interscript-models
