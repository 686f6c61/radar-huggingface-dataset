# cyttic/optionb-crnn-lc-hhdonly-aug-n500-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-s42` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada desde cero con el estilo de PyLaia, orientada a la lectura de líneas de texto manuscrito. El modelo forma parte de un estudio de curva de aprendizaje sobre el conjunto de datos HHD (split Option-B, `cyttic/hhd-optionb-split`), en el que se evalúa el rendimiento con un presupuesto limitado de datos de entrenamiento.

El modelo tiene 5.329.926 parámetros (aproximadamente 5,3 millones) y fue entrenado con solo 500 líneas de 29 escritores, usando subconjuntos anidados de escritores (`SUBSET_SEED 42`) y aumentación de datos activada. La mejor época fue la 59 sobre un conjunto de desarrollo fijo del 20 % de escritores, sin fase 2. En el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) obtiene un CER de 0,1412 y un WER de 0,5397.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible de cómo rinde una CRNN CTC cuando se dispone de muy pocos datos etiquetados, un escenario habitual en proyectos de digitalización de archivos históricos o manuscritos con presupuesto de anotación reducido. No es un modelo de lenguaje ni un modelo multimodal: es un modelo especializado de visión para transcripción de líneas manuscritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (repo con model.safetensors, results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de texto en línea de imagen: cinco bloques convolucionales que extraen características visuales de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia y una cabeza de salida con pérdida CTC para alinear las predicciones con la transcripción sin necesidad de segmentación por carácter. El diseño sigue la convención de PyLaia, un framework habitual en HTR sobre manuscritos históricos.

El entrenamiento se realizó desde cero (sin inicialización desde pesos preentrenados) sobre el split Option-B del conjunto HHD, con una curva de aprendizaje de 500 líneas de entrenamiento procedentes de 29 escritores seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). Se aplicó aumentación de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor punto se alcanzó en la época 59 evaluando sobre un 20 % fijo de escritores de desarrollo, y no se ejecutó una segunda fase de entrenamiento. En test, con decodificación greedy y entrada con estiramiento de contraste, se obtuvieron CER 0,1412 y WER 0,5397 sobre 955 líneas.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea: transcribe una imagen de línea manuscrita a una secuencia de caracteres.
- Decodificación CTC greedy, sin necesidad de segmentación previa por carácter o palabra.
- Entrenamiento con aumentación de datos, lo que aporta cierta robustez frente a variaciones de escritura dentro del dominio HHD.
- Modelo especializado de visión: no incluye generación de texto libre, razonamiento, código ni matemáticas.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- No dispone de capacidades multilingües declaradas ni de modo de razonamiento (*thinking*).
- No dispone de capacidades de audio ni de visión general más allá de la lectura de líneas manuscritas.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos escaneados del dominio HHD, lo que permite convertir imágenes en texto indexable para catálogos y bases de datos de archivo.
- Evaluación de curvas de aprendizaje en HTR: sirve como punto de referencia reproducible (CER 0,1412, WER 0,5397 con 500 líneas) para comparar cuánto mejora una CRNN al aumentar el número de líneas etiquetadas.
- Prototipado con presupuesto de anotación reducido: al estar entrenado con solo 500 líneas de 29 escritores, es adecuado para validar pipelines de transcripción cuando no hay recursos para anotar miles de líneas.
- Investigación en aumentación de datos: el modelo y sus logs permiten estudiar el efecto de la aumentación (`pinkas_augment.py`) sobre el CER y el WER en un entorno controlado.
- Integración en pipelines de transcripción por líneas: puede encadenarse tras un detector de líneas para procesar documentos completos línea a línea, usando la salida CTC como transcripción bruta.
- Análisis de robustez por escritor: al haberse entrenado con subconjuntos anidados de escritores, permite analizar el impacto de la variabilidad entre escritores en el rendimiento del reconocimiento.
- Benchmark interno de referencia: útil como línea base para comparar arquitecturas CRNN alternativas o modelos preentrenados en el mismo split Option-B.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1412 | Test HHD Option-B (955 lineas) | Decodificacion greedy, entrada con contraste estirado |
| WER | 0,5397 | Test HHD Option-B (955 lineas) | Decodificacion greedy, entrada con contraste estirado |
| Mejor epoca | 59 | Dev (20 % fijo de escritores) | Sin fase 2 |
| Lineas de entrenamiento | 500 | 29 escritores | Subconjuntos anidados, SUBSET_SEED 42 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos HTR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y también GPUs de datacenter como A100 o H100 si se procesan grandes volúmenes.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: no disponible en la informacion proporcionada; el formato safetensors sugiere carga con PyTorch, y el estilo PyLaia apunta a su ecosistema de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-s42 | 5.329.926 | no aplica (vision) | CER 0,1412 / WER 0,5397 en test HHD Option-B | cc-by-nc-sa-4.0 | Hugging Face (`cyttic/optionb-crnn-lc-hhdonly-aug-n500-s42`) |
| Alternativas CRNN/PyLaia en HTR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin autorización.
- Entrenado con solo 500 líneas de 29 escritores: el rendimiento está acotado por ese presupuesto y no debe extrapolarse a dominios, escritores o estilos fuera del conjunto HHD.
- WER de 0,5397: aunque el CER es moderado (0,1412), la tasa de error por palabra es alta, lo que limita su uso directo en producción sin revisión humana o postprocesado.
- Dependencia del preprocesado: los resultados reportados usan entrada con contraste estirado y decodificación greedy; cambiar el preprocesado o el decodificador puede alterar el rendimiento.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: al ser un modelo CTC, puede producir sustituciones, omisiones e inserciones de caracteres, especialmente en escrituras poco representadas.
- Sesgos de dominio: el modelo refleja la distribución de escritores y documentos de HHD Option-B; no hay información sobre sesgos por género, época o tipo documental.
- Idiomas soportados no disponibles: no se declara qué idioma o alfabeto cubre el conjunto HHD, por lo que no debe asumirse multilingüismo.
- Sin información sobre cuantización ni despliegue optimizado: no hay datos publicados sobre versiones GGUF, ONNX u otras.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-s42
- Split de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- Script de aumentación referenciado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponible
