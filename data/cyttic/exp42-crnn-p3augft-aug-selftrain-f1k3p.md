# cyttic/exp42-crnn-p3augft-aug-selftrain-f1k3p

## Resumen

`exp42-crnn-p3augft-aug-selftrain-f1k3p` es un modelo de reconocimiento de texto manuscrito (lector CRNN CTC) desarrollado por el usuario `cyttic` y publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, entrenado con semilla 42 dentro de la serie experimental `exp42` (piloto Pinkas, run `lines_f1_s42`) sobre el conjunto de datos Pinkas.

El modelo está especializado en transcribir líneas de manuscrito del corpus Pinkas (documentos hebreos históricos). Se entrenó con 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación más 145 líneas de otras páginas cuyas etiquetas fueron generadas por un modelo de 3 páginas, sin utilizar transcripciones humanas adicionales (autoentrenamiento). Incorpora aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py` (A1 rotation fold 1).

Su relevancia es acotada: es un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a evaluar técnicas de autoentrenamiento y aumento de datos en OCR de manuscritos históricos. Los metadatos del Hub indican 5.329.926 parámetros en los pesos y un tamaño de repositorio de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; entrenado sobre corpus Pinkas (manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN con decodificacion CTC (connectionist temporal classification) para lectura de lineas de texto manuscrito. El nombre del run (`crnn-p3augft-aug-selftrain-f1k3p`) indica que se parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) y se aplica un ajuste fino posterior con aumento de datos activado.

El entrenamiento combina 83 lineas reales del corpus Pinkas (3 paginas de adaptacion) con 145 lineas de otras paginas etiquetadas por un modelo de 3 paginas, sin emplear transcripciones humanas adicionales (autoentrenamiento / self-training). Se aplica aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`, concretamente la variante A1 rotation fold 1. La semilla es la 42 y el run se denomina `lines_f1_s42`. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplica a un modelo CRNN CTC).

## Capacidades

- Reconocimiento de texto manuscrito (OCR de lineas) sobre imagenes del corpus Pinkas.
- Decodificacion CTC de secuencias de caracteres a partir de imagenes de linea.
- Aumento de datos integrado en el pipeline de entrenamiento (rotacion A1 fold 1).
- Autoentrenamiento: capacidad de generar etiquetas pseudo-reales mediante un modelo auxiliar de 3 paginas.
- No dispone de capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision semantica, tool calling, agentes ni modo de razonamiento.
- Soporte multilingue: no disponible.
- Capacidades especiales: no disponibles (sin vision general, audio ni thinking mode).

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo transcribe lineas a caracteres mediante decodificacion CTC, adecuado para proyectos de humanidades digitales que necesiten extraer texto de documentos hebreos escaneados.
- Experimentacion en autoentrenamiento OCR: sirve como referencia para evaluar como el self-training con etiquetas generadas por un modelo de 3 paginas afecta al CER/WER en lineas de manuscrito.
- Investigacion en aumento de datos para OCR: permite reproducir el efecto de la rotacion A1 fold 1 sobre el rendimiento en paginas no vistas.
- Evaluacion de generalizacion en paginas retenidas: las paginas `pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1` y `122_1` estan definidas como held-out, lo que facilita comparativas controladas.
- Base para ajustes finos sobre otros corpus manuscritos: al estar bajo licencia MIT y en formato safetensors, puede reutilizarse como checkpoint inicial en tareas de lectura de lineas.
- Integracion en pipelines de transcripcion asistida: combinado con un modelo de lenguaje posterior, puede servir para transcripcion inicial que luego se corrige con contexto linguistico.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1572 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |
| WER | 0.5000 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos de dev indicados en la model card (CER 0.1572, WER 0.5000) y los ficheros `results.json` y `dev_predictions.tsv` incluidos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros en precision FP32 los pesos ocupan aproximadamente 21 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamano de modelo, cualquier GPU consumer (por ejemplo, RTX 3060 y superiores) seria suficiente, aunque no hay datos publicados de rendimiento.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano de pesos (5,3 M parametros).
- Opciones de despliegue: no disponibles de forma documentada; al ser un CRNN CTC en safetensors, requeriria integracion con un framework de inferencia OCR (no se especifica cual).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para una comparativa con alternativas equivalentes; la model card no cita modelos comparables y no se han encontrado datos adicionales en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-selftrain-f1k3p | 5.329.926 | no disponible | CER 0.1572 / WER 0.5000 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre un corpus historico concreto (Pinkas) es esperable sesgo hacia ese dominio y estilo de manuscrito.
- Riesgo de alucinacion: inherente a modelos generativos; en OCR CTC el riesgo se manifiesta como sustituciones e inserciones de caracteres, no como contenido inventado.
- Limitaciones de contexto o idioma: el modelo esta enfocado a lectura de lineas del corpus Pinkas; los idiomas soportados no estan declarados en los metadatos.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento proceden del Pinkas Dataset (CC-BY-4.0, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que las condiciones de atribucion del dataset deben respetarse al redistribuir derivados.
- Caveat de produccion: los resultados de dev (CER 0.1572, WER 0.5000) se obtuvieron sobre 108 lineas de 3 paginas con contraste estirado y decodificacion greedy; el WER de 0.5 indica que la transcripcion requiere correccion posterior en entornos reales.
- El modelo tiene 0 descargas y 0 likes, y el repositorio figura con tamano 0.0 GB en los metadatos del Hub; conviene verificar la integridad de los ficheros antes de su uso.
- Las paginas `pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1` y `122_1` estan retenidas (held-out), por lo que cualquier evaluacion sobre ellas deberia considerarse como generalizacion, no como entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f1k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*.
