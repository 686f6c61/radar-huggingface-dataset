# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43` es un modelo OCR basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje generativo pese a contener "llmgen" en el identificador: se trata de un lector de lineas de texto entrenado desde cero (pretrain from scratch) para reconocer escritura historica del dataset Pinkas (manuscritos hebreos de registro comunitario, Rabaev et al., Zenodo 2019).

El modelo se entrena con un conjunto sintetico propio (`cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k`, 50 000 muestras) y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, rotacion A1 fold 2). Sobre tres paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy) reporta un CER de 0,2411 y un WER de 0,7079. Su relevancia es acotada: es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, util como referencia de resultados en OCR de hebreo historico, no como modelo listo para produccion.

El repositorio ocupa 0,0 GB y contiene los pesos en `model.safetensors`, ademas de `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por lineas, no LM) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible en metadatos; el dataset fuente es hebreo historico (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN con decodificacion CTC (Connectionist Temporal Classification) para reconocimiento de texto en imagenes de lineas: capas convolucionales para extraer rasgos visuales, capas recurrentes para modelar la secuencia y cabeza CTC para alinear caracteres sin segmentacion previa. El nombre del run (`crnn`, `read_f2_pre_s43`) indica un lector CRNN con preentrenamiento desde cero y semilla 43.

Datos: conjunto sintetico `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k` (50 000 ejemplos) generado a partir del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). Entrenamiento con aumento de datos activado (rotacion A1 fold 2 segun `exp42_pinkas/pinkas_augment.py`). Paginas excluidas del entrenamiento (held-out): pinkas:Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1. No se documenta el numero de tokens ni la composicion detallada del dataset en la model card; no hay evidencia de RLHF ni DPO (no aplica a un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR a nivel de linea) sobre el dominio Pinkas (hebreo historico).
- Decodificacion CTC greedy.
- Robustez parcial a rotaciones y variaciones inducidas mediante el esquema de aumento de datos (rotacion A1 fold 2).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al dominio sintetico derivado de Pinkas.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Digitalizacion de titulos de linaje comunitarios (Pinkas) en archivos y bibliotecas de manuscritos: el modelo puede asistir en la transcripcion automatica linea a linea de paginas escaneadas del corpus Pinkas, tarea para la que se entreno y evaluo.
- Linea base de investigacion en OCR de hebreo historico: con CER 0,2411 y WER 0,7079 en su propio conjunto de desarrollo, sirve como referencia reproducible (semilla 43, paginas held-out documentadas) para comparar arquitecturas, aumentos de datos o corpus sinteticos.
- Generacion de datos sinteticos etiquetados: el pipeline descrito (50 000 muestras con `llmgen`) puede reutilizarse para ampliar corpus de entrenamiento en proyectos de OCR de escritura historica.
- Evaluacion de tecnicas de preprocesado: el resultado del conjunto de desarrollo se reporta con contraste estirado, lo que permite comparar el efecto del preprocesado de imagen en el CER.
- Prototipado academico de lectores CRNN+CTC: arquitectura y semilla documentadas para replicar experimentos en entornos docentes o de investigacion.
- Analisis de errores ante dominios diferentes: el modelo puede servir como contrapunto para medir la degradacion por dominio cuando se aplica a otras fuentes distintas de Pinkas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, sobre 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0,2411 |
| Dev (3 paginas, 108 lineas) | WER | 0,7079 |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K u otros, por no tratarse de un modelo de lenguaje).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 5,33 M de parametros en FP32 los pesos ocupan aproximadamente 21 MB, lo que permite ejecucion en CPU y en cualquier GPU consumer.
- GPU recomendadas: cualquiera de gama baja o media; no requiere modelos como A100, H100 o RTX 4090.
- Cabe ampliamente en GPU consumer (GTX serie 10 o superior, RTX serie 20/30/40, Apple Silicon, incluso CPU).
- Opciones de despliegue: no se especifican en la model card; el formato safetensors sugiere carga via la libreria de entrenamiento original (no desplegada en el repo), o exportacion a ONNX para inferencia. No hay indicios de soporte nativo en vLLM, llama.cpp, Ollama o TGI (motores orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles. Al ser un CRNN por lineas con solo 5,33 M de parametros, el coste por linea es muy bajo, pero no se publican mediciones.

## Comparativa con modelos similares

Comparativa con otros modelos OCR de lineas de hebreo historico: no disponible.

| Modelo | Parametros | Contexto / tarea | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43 | 5.329.926 | OCR linea (Pinkas) | CER 0,2411 / WER 0,7079 (dev autor) | MIT | 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento se apoya en un unico dataset sintetico derivado de Pinkas, por lo que el modelo puede sobreajustarse a ese dominio y degradarse en otros.
- Riesgo de alucinacion: alto en terminos de sustitucion de caracteres y sustitucion de palabras, coherente con un WER de 0,7079; en OCR no hay "alucinacion" conceptual, pero si errores de transcripcion. No debe usarse para transcripcion definitiva sin revision humana.
- Limitaciones de contexto o idioma: modelo orientado a imagen por lineas, no un LM; no soporta generacion de texto libre. El unico idioma con evidencia de uso es el hebreo historico de Pinkas; los metadatos del Hub no declaran idiomas.
- Licencia MIT permitida para uso comercial, pero el dataset fuente Pinkas es CC-BY-4.0, lo que impone obligaciones de atribucion en productos derivados.
- Caveats para produccion: 0 descargas y 0 likes, creado y actualizado el 2027-01-01; el repo ocupa 0,0 GB; no hay pipeline declarado ni documentacion de inferencia; el CER de 0,2411 en el conjunto de desarrollo del autor es la unica cifra reproducible y no hay evaluacion independiente.
- No dispone de codigo de exportacion a ONNX/GGUF ni de motor de despliegue servido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed43
- Dataset sintetico citado: `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k` (referencia en la model card)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Script de aumento citado: `exp42_pinkas/pinkas_augment.py` (referencia en la model card, no incluido en el repo)
