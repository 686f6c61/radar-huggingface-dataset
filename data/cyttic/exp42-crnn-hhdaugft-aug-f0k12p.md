# cyttic/exp42-crnn-hhdaugft-aug-f0k12p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-f0k12p` es un modelo CRNN (red neuronal convolucional recurrente) con cabeza CTC para reconocimiento de texto manuscrito (OCR offline de lineas), desarrollado por el usuario cyttic en el contexto de sus experimentos "exp42" o "Pinkas pilot". Se trata de un ajuste fino (finetune) a partir del modelo `cyttic/optionb-crnn-hhdonly-aug-s42`, con semilla 42, entrenado sobre 428 lineas reales del conjunto Pinkas procedentes de 12 paginas de adaptacion.

El modelo no es un LLM generativo: no tiene contexto conversacional, ni tool calling, ni capacidades multilingues declaradas. Su proposito es transcribir imagenes de lineas manuscritas en hebreohistorico (dataset Pinkas, documentos manuscritos de la coleccion Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) y reporta sobre un conjunto de desarrollo de 3 paginas (108 lineas, con estirado de contraste e inferencia greedy) un CER de 0,1071 y un WER de 0,3499.

Es relevante ahora por su caracter experimental y reproducible (semilla fija, paginas de held-out explicitas, ficheros de resultados y predicciones de dev incluidos), y por estar bajo licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB aunque los metadatos del Hub reportan 5.329.926 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (convolucional + recurrente, reconocimiento de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo OCR secuencial por lineas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en metadatos; el dataset de entrenamiento (Pinkas) es de manuscritos historicos, presumiblemente en hebreo |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: un extractor convolucional de caracteristicas seguido de una capa recurrente y una cabeza de salida CTC, tipica del reconocimiento de lineas de texto sin segmentacion previa de caracteres. El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) y se ajusta finamente con 428 lineas reales del dataset Pinkas tomadas de 12 paginas de adaptacion. La configuracion del run se identifica como `crnn_f0k12p_hhdaugft_aug_s42`.

Se aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con "A1 rotation fold 0" (rotacion del fold 0). Las paginas reservadas para evaluacion (held-out) son Pinkas Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo tiene 3 paginas y 108 lineas, evaluadas con estirado de contraste e inferencia greedy, lo que da un CER de 0,1071 y un WER de 0,3499. No se documenta uso de RLHF, DPO ni otros esquemas de alineacion, ni se especifican el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Reconocimiento de texto manuscrito (OCR offline) sobre imagenes de lineas individuales.
- Salida de secuencia mediante decodificacion CTC, apta para lineas sin segmentacion de caracteres.
- Inferencia sobre imagenes con preprocesado sencillo: en la evaluacion de desarrollo se aplica estirado de contraste y decodificacion greedy.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues; los idiomas no figuran en los metadatos.
- No se declaran capacidades de vision generativa, audio ni modo de pensamiento ("thinking mode").
- No hay pipeline declarado en el Hub (`pipeline: no disponible`).

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir lineas manuscritas de documentos tipo Pinkas (registros de comunidad judia historica) y generar transcripciones alineadas con el texto original, lo que acelera la catalogacion de fondos manuscritos.
- Investigacion en paleografia cuantitativa: al proporcionar CER y WER sobre un conjunto de desarrollo fijo (3 paginas, 108 lineas) y predicciones en `dev_predictions.tsv`, sirve como referencia reproducible para comparar variantes de aumento de datos o modelos base.
- Control de calidad de transcripciones humanas: comparando la salida del modelo con transcripciones existentes y filtrando por umbral de CER, se pueden priorizar lineas para revision manual en proyectos de etiquetado.
- Procesamiento por lotes en pipelines de archivo: el formato safetensors y el tamano de 5,3 millones de parametros permiten cargar el modelo en CPU o GPU modesta para transcribir colecciones completas de lineas recortadas.
- Deteccion de lineas mal segmentadas: un WER elevado frente a un CER moderado (0,3499 frente a 0,1071) puede indicar errores de separacion de palabras, util para depurar el preprocesado de paginas.
- Linea base para ajuste fino posterior: el checkpoint sirve de punto de partida para adaptar el reconocedor a otra coleccion manuscrita con pocas lineas etiquetadas, replicando el esquema de finetune con aumento de datos usado aqui.
- Evaluacion de robustez a rotaciones y contraste: el aumento con rotacion (A1 rotation fold 0) y el estirado de contraste permiten estudiar el impacto de perturbaciones en la tasa de error de caracteres.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1071 | Dev (3 paginas, 108 lineas) | Estirado de contraste, decodificacion greedy |
| WER | 0,3499 | Dev (3 paginas, 108 lineas) | Estirado de contraste, decodificacion greedy |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los valores de desarrollo anteriores. No hay comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion del modelo; con 5,3 millones de parametros en safetensors, la huella de pesos seria muy reducida (del orden de decenas de MB en fp32), pero no se documenta el formato de ejecucion ni picos de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se declara, aunque el numero de parametros sugiere que podria ejecutarse en CPU o en GPU de gama baja; no hay confirmacion en la model card.
- Opciones de despliegue: carga via `safetensors` desde el Hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican directamente a CRNN/CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-f0k12p` | 5.329.926 | No aplica | CER 0,1071 / WER 0,3499 (dev, 108 lineas) | cc-by-nc-sa-4.0 | Hub, 0 descargas |
| `cyttic/optionb-crnn-hhdonly-aug-s42` | no disponible | No aplica | no disponible | no disponible | Referenciado como base del finetune |
| Otros CRNN/CTC para manuscritos historicos | no disponible | No aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa contrastada con modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial, obliga a atribucion y a compartir derivados con la misma licencia.
- Es un modelo experimental ("Pinkas pilot", run con semilla 42) con 428 lineas de ajuste fino; la generalizacion fuera de las paginas de testeo declaradas no esta cuantificada.
- El WER (0,3499) es mas del triple del CER (0,1071), lo que sugiere errores frecuentes en los espacios entre palabras; conviene revisar la segmentacion.
- Los datos de evaluacion se midieron tras estirado de contraste y con decodificacion greedy; resultados con otro preprocesado o decodificacion (beam search) pueden variar y no se documentan.
- Riesgo de alucinacion en el sentido de transcripcion erronea de glifos similares o lineas danadas; no se reportan tasas de confianza por caracter.
- Idiomas y script soportados no estan declarados de forma explicita; el dataset de entrenamiento proviene de manuscritos historicos (Pinkas), por lo que el rendimiento fuera de esa coleccion es incierto.
- No hay pipeline declarado en el Hub ni ejemplo de codigo de inferencia en la model card, lo que anade coste de integracion.
- Con 0 descargas y 0 likes y actualizado en diciembre de 2026, el mantenimiento activo no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k12p
- Modelo base referenciado en la model card: `cyttic/optionb-crnn-hhdonly-aug-s42` (sin URL directa en la informacion disponible; ruta inferida como https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42)
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — sin URL directa en la informacion disponible.
- Ficheros incluidos en el repo segun la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` — sin URL directa en la informacion disponible.
