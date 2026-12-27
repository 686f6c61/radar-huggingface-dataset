# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s43

## Resumen

El modelo cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s43 es un lector de líneas de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado desde cero al estilo PyLaia. Lo desarrolla el usuario cyttic y está pensado para la transcripción automática de líneas de manuscrito (HTR, Handwritten Text Recognition). Emplea una arquitectura de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con 5.329.926 parámetros totales.

El modelo pertenece a un experimento de curva de aprendizaje (learning curve) sobre el conjunto de datos HHD con partición "Option-B" (cyttic/hhd-optionb-split). Se entrenó con solo 1000 líneas de entrenamiento procedentes de 74 escritores, con subconjuntos anidados de escritores (SUBSET_SEED 42), y se evaluó en un conjunto de desarrollo fijo del 20 % de escritores. En test (955 líneas) alcanza un CER de 0,1088 y un WER de 0,4488 con decodificación greedy y entrada con contraste estirado.

Su relevancia reside en que caracteriza el rendimiento de una CRNN CTC clásica en el régimen de datos reducidos (1000 líneas) y con aumento de datos activado, sirviendo como referencia reproducible (semilla 43, logs y predicciones de test publicados) para estudiar la curva de aprendizaje en HTR de manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas), estilo PyLaia, con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN CTC de tipo lector de líneas: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia, y una cabeza CTC para alinear la salida con el texto transcrito. Es una arquitectura clásica en HTR de la escuela PyLaia, sin mecanismos de atención ni transformer.

El entrenamiento se realizó desde cero sobre el split HHD Option-B (cyttic/hhd-optionb-split), en la ejecución lc_hhdonly_n1000_cap240_s43 con semilla 43. La curva de aprendizaje usa 1000 líneas de 74 escritores seleccionadas mediante subconjuntos anidados de escritores (SUBSET_SEED 42), con una partición fija de desarrollo del 20 % de escritores. Se activó aumento de datos (exp42_pinkas/pinkas_augment.py: expansión aleatoria "pinkas"). El mejor checkpoint corresponde a la época 51 y no se aplicó fase 2. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea: transcribe imágenes de líneas manuscritas a texto mediante CTC.
- Decodificación greedy sobre la salida de la BiLSTM.
- Modelado secuencial bidireccional de la línea mediante BiLSTM de 3 capas, que captura dependencias izquierda-derecha.
- Aumento de datos de entrenamiento para robustez frente a variaciones de la imagen.
- Rendimiento medido en un conjunto de test específico: CER 0,1088 y WER 0,4488.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Transcripción de archivos manuscritos históricos con presupuesto de etiquetado reducido: el modelo se entrenó con 1000 líneas, útil como referencia para estimar el rendimiento esperable al inicio de una curva de aprendizaje en proyectos HTR con pocos datos etiquetados.
- Generación automática de transcripciones iniciales para revisión humana: el WER de 0,4488 indica que puede servir como borrador que un humano corrige, reduciendo el coste frente a la transcripción manual línea a línea.
- Investigación en HTR de datos reducidos: con la semilla 43, los logs y las predicciones de test publicadas (test_predictions.tsv), el modelo actúa como baseline reproducible para comparar estrategias de aumento de datos o arquitecturas.
- Evaluación de estrategias de aumento de datos: al estar entrenado con aumento "pinkas", sirve para medir el impacto del aumento de datos frente a modelos sin aumento bajo el mismo split.
- Selección de subconjuntos de escritores: el diseño con subconjuntos anidados de escritores (SUBSET_SEED 42) permite estudiar cómo varía el rendimiento según la cobertura de escritores.
- Análisis de errores a nivel de línea: las predicciones de test publicadas permiten analizar qué líneas fallan (CER frente a WER) y caracterizar los errores de la CRNN CTC.
- Extracción de texto manuscrito en flujos de digitalización documental: como componente de un pipeline de OCR, puede procesar líneas segmentadas y devolver texto para indexación posterior.

## Benchmarks y rendimiento

Resultados disponibles en la información proporcionada (test: 955 líneas, greedy, entrada con contraste estirado):

| Metrica | Valor | Conjunto / condicion |
|---|---|---|
| CER | 0,1088 | Test, 955 líneas, greedy, contraste estirado |
| WER | 0,4488 | Test, 955 líneas, greedy, contraste estirado |
| Mejor epoca | 51 | Dev (20 % de escritores, fijo) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,33 millones de parámetros, el modelo es pequeño y, en la práctica, cabría con holgura en GPU consumer, pero no se aporta la estimación exacta.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: el tamaño de parámetros (5.329.926) lo hace viable en GPU consumer, aunque no se especifica el modelo concreto.
- Opciones de despliegue: no disponibles en la documentación; los pesos están en safetensors y la arquitectura es estilo PyLaia, pero no se indican herramientas de despliegue soportadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables en el mismo conjunto de test ni detalles de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-cap240-s43 | 5.329.926 | no disponible | CER 0,1088 / WER 0,4488 (test, 955 lineas) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento con 74 escritores limita la diversidad de estilos de escritura.
- Riesgo de alucinación: no aplica en el sentido generativo habitual, pero la decodificación CTC puede producir inserciones, sustituciones y borrados; el WER de 0,4488 refleja un nivel de error alto a nivel de palabra.
- Limitaciones de datos: modelo entrenado con solo 1000 líneas, lo que restringe la generalización a escritores no vistos.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el modelo está orientado a líneas manuscritas segmentadas, no a documentos completos ni a texto impreso.
- Restricción de licencia: MIT, permite uso comercial con atribución y sin garantía; no se indican restricciones adicionales.
- Caveats para producción: el CER de 0,1088 y el WER de 0,4488 son elevados para despliegue automático sin revisión humana; el modelo es bajo demanda (0 descargas, 0 likes) y no se han documentado métricas de latencia ni de robustez fuera del conjunto de test.
- El contexto de uso depende de una segmentación de líneas previa y de una entrada con contraste estirado, según la model card; no se proporcionan detalles sobre sensibilidad a otras condiciones de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-cap240-s43
- Split de datos: cyttic/hhd-optionb-split
- Script de aumento de datos citado: exp42_pinkas/pinkas_augment.py
- Ficheros incluidos en el repo: model.safetensors, results.json, test_predictions.tsv, train logs
