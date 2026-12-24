# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s44

## Resumen
El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s44` es un CRNN para reconocimiento de texto manuscrito de línea completa (OCR de línea), desarrollado por el usuario `cyttic` en el Hub de Hugging Face. Se trata de un experimento de curva de aprendizaje en el que se entrena, desde un checkpoint preentrenado del mismo autor, una red convolucional recurrente sobre apenas 1000 líneas de anotación (74 escritores) del split HHD Option-B, y se evalúa sobre un conjunto de test de 955 líneas.

La arquitectura sigue el estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas y una capa de salida CTC. Es relevante porque cuantifica cómo degrada un reconocedor de manuscrito preentrenado y con aumentación cuando se supervisa con una fracción pequeña de datos etiquetados, y lo compara con el modelo del que parte y con variantes sin augpre del mismo experimento.

Se distribuye en `safetensors` con licencia CC-BY-NC-SA-4.0, orientada a investigación; no hay pipeline declarado ni idiomas específicos indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC estilo PyLaia: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parametros totales | 5 329 926 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (OCR de línea; el alcance lo fija la imagen de entrada, no un contexto en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
CRNN de tipo CTC con cinco bloques convolucionales (extracción de características sobre la imagen de línea) y una BiLSTM de tres capas que modela la secuencia antes de la salida CTC. El checkpoint parte del preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se refina sobre la ejecución `lc_wgsaug_n1000_s44` del split `cyttic/hhd-optionb-split`, con semilla 44.

La curva de aprendizaje usa 1000 líneas de entrenamiento procedentes de 74 escritores, con subconjuntos de escritores anidados (SUBSET_SEED 42) y una división fija del 20 % de escritores para dev. Se aplica aumentación en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y no hay fase de refinamiento adicional. El mejor epoch es el 62. En test (955 líneas, decodificación greedy, entrada con contraste estirado) obtiene CER 0,0851 y WER 0,3626.

## Capacidades
- Reconocimiento de texto manuscrito de línea completa a partir de imagen, con secuencia generada según el décodificado greedy sobre la salida CTC.
- Funciona con entradas con contraste estirado, tal como se evaluó en el conjunto de test.
- Es un modelo de OCR de línea; no se describen capacidades de texto generativo, razonamiento, código ni matemáticas.
- No hay evidencia en la información proporcionada de tool calling, uso como agente, multilingüismo, modo de razonamiento ni soporte de visión más allá del propio OCR de imagen.

## Casos de uso
- Evaluación de curvas de aprendizaje en OCR manuscrito: replicar el experimento sobre `cyttic/hhd-optionb-split` para estimar cuántas líneas etiquetadas hacen falta antes de mejorar el checkpoint completo; el modelo sirve como punto de la curva (n=1000, escritores=74).
- Medición de degradación por datos escasos: comparar CER (0,0851) y WER (0,3626) frente al modelo base `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` para decidir si conviene ampliar el conjunto etiquetado o cambiar la estrategia de aumentación.
- Ablación de aumentación: contrastar esta ejecución con las variantes `lc` sin augpre del mismo autor para cuantificar el efecto de `pinkas_augment.py` en escritores no vistos (subconjuntos de escritores anidados).
- Priorización de anotación: usar la caída de CER/WER con 1000 líneas para fijar el umbral mínimo de anotación en un proyecto real de digitalización de manuscritos HHD y planificar el presupuesto de etiquetado.
- Reproducción de experimentos de robustez: con semilla fija (44) y `SUBSET_SEED` 42, permite repetir el entrenamiento tal cual y verificar la variabilidad entre semillas, una pieza habitual en estudios de fiabilidad de OCR.
- Investigación académica en lectura de líneas manuscritas históricas: el modelo se apoya en el formato de línea del corpus HHD y sirve de baseline para propuestas de mejoras de arquitectura CRNN o decodificación (greedy frente a beam search).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Conjunto | Metrica | Valor |
|---|---|---|
| Test (955 lineas) | CER | 0,0851 |
| Test (955 lineas) | WER | 0,3626 |
| Dev (20 % escritores fijos) | mejor epoch | 62 |

No se han publicado en la información proporcionada resultados de MMLU, HumanEval, GSM8K ni de comparación cuantitativa con otros modelos de OCR.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros cabe sin dificultad en memoria, pero no se especifican requisitos medios.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU moderna es suficiente; no hay datos de velocidad medidos.
- GPU de consumo: encaja por parámetro en cualquier GPU de consumo con un par de gigabytes libres; sin mediciones oficiales.
- Despliegue: los artefactos se publican como `model.safetensors` junto con `results.json`, `test_predictions.tsv` y logs de entrenamiento; no hay pipeline ni instrucciones de inferencia en el Hub. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | CER test | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`...llmgen-50k-n1000-s44`) | 5,3 M | CRNN CTC BiLSTM 3 capas | 0,0851 | CC-BY-NC-SA-4.0 | 1000 líneas, 74 escritores, semilla 44 |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | no disponible | CRNN CTC (preentrenado base) | no disponible | no disponible | Checkpoint del que parte este modelo |
| `cyttic/hhd-optionb-split` | no disponible | Dataset/split | no aplica | no disponible | División HHD Option-B usada en el entrenamiento |

No se ha proporcionado información sobre otros reconocedores de manuscrito (por ejemplo, modelos de otros autores o arquitecturas Transformer) para realizar una comparativa de rendimiento con cifras.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: no permite uso comercial y exige compartir igual; para productos o servicios comerciales de OCR no es empleable sin permiso adicional.
- Es un modelo de OCR de línea: no realimenta texto ni tiene capacidades generativas; su tasa de error está medida con CER 0,0851 y WER 0,3626 en un conjunto concreto de 955 líneas, no generalize esos números a otros corpus.
- Entrenado con solo 1000 líneas y 74 escritores: la cobertura de estilos, idiomas, caligrafías y alfabetos fuera de la distribución del HHD Option-B puede degradar el rendimiento; los idiomas reales no están documentados en el Hub.
- Dependencia del preprocesado: el test se hizo con contraste estirado y decodificación greedy; alterar ese preprocesado invalida las cifras reportadas.
- Sesgos conocidos: no se documentan, pero un conjunto de 74 escritores no representa una variedad amplia de escritores o épocas.
- Riesgo de alucinación: propio de CTC en regiones mal segmentadas; el WER de 0,36 indica que se esperan bastantes sustituciones a nivel de palabra.
- Sin pipeline ni idiomas declarados en el Hub, y con 0 descargas y 0 likes: el artefacto carece de uso validado por terceros.
- Reproducibilidad condicionada a las semillas fijas (44 y SUBSET_SEED 42) y a los scripts de aumentación del autor; no se distribuyen esos scripts en este repo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n1000-s44
- Split HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
