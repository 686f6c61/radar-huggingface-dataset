# cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p

## Resumen

`exp42-crnn-p3augft-aug-unlabself-f1k3p` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector basado en redes neuronales convolucionales recurrentes (CRNN) con decodificacion CTC, especializado en lineas manuscritas del dataset Pinkas (manuscritos hebreos historicos). El modelo tiene 5.329.926 parametros y se distribuye en formato safetensors bajo licencia MIT.

El modelo es un *fine-tune* del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k` (semilla 42) y forma parte de la serie experimental `exp42` del autor, orientada al reconocimiento de lineas en el corpus Pinkas. El entrenamiento combino 83 lineas reales etiquetadas de 3 paginas de adaptacion con 145 lineas de otras paginas cuyas etiquetas fueron generadas por el modelo de 3 paginas (aprendizaje auto-supervisado sin transcripciones), junto con aumento de datos en tiempo de entrenamiento.

Es relevante en el ambito concreto de la digitalizacion de manuscritos historicos: ofrece un punto de partida reproducible (codigo, predicciones de desarrollo y log de entrenamiento incluidos en el repositorio) para tareas de transcripcion automatica de lineas manuscritas, con metricas de desarrollo publicadas (CER 0,1446 y WER 0,4837 sobre 3 paginas y 108 lineas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dataset Pinkas contiene manuscritos en hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC, el esquema clasico para reconocimiento de texto en imagen a nivel de linea: una parte convolucional extrae caracteristicas de la imagen de la linea manuscrita y una parte recurrente modela la secuencia antes de la salida CTC. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, canales o dimensiones ocultas.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k` y se ejecuta con semilla 42 en la configuracion `both_f1_s42`. Los datos de ajuste fino son 83 lineas reales de Pinkas procedentes de 3 paginas de adaptacion mas 145 lineas de otras paginas etiquetadas por el modelo de 3 paginas, sin usar transcripciones humanas para esas lineas. Se aplico aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con un esquema A1 de rotacion (fold 1). Las paginas retenidas para evaluacion fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (HTR) mediante decodificacion CTC.
- Lectura de lineas manuscritas del dominio Pinkas (manuscritos historicos en hebreo).
- Robustez parcial a variaciones de la imagen gracias al aumento de datos de entrenamiento (rotacion A1).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision general: su unica tarea es la transcripcion de lineas.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingue mas alla del dominio del dataset.
- Modo *thinking*: no disponible.

## Casos de uso

- Digitalizacion de archivos historicos: transcribir lineas manuscritas de registros Pinkas a texto plano para indexacion y busqueda en archivos comunitarios o academicos.
- Procesamiento por lotes de corpus HTR: integrar el modelo en un pipeline que recorte lineas de pagina y las pase por el CRNN para obtener transcripciones automaticas a gran escala.
- Etiquetado asistido (pseudo-etiquetado): usar las salidas del modelo como etiquetas iniciales para paginas no transcritas y posteriormente revisarlas por un paleografo, tal como se hizo en el propio entrenamiento.
- Investigacion en HTR de bajo recurso: servir como linea base reproducible (mit, pesos safetensors y predicciones de desarrollo publicadas) para comparar tecnicas de aumento de datos o autoentrenamiento.
- Evaluacion de calidad de digitalizacion: estimar el esfuerzo de revision humana midiendo CER/WER del modelo sobre paginas nuevas antes de decidir si se requiere transcripcion manual.
- Prototipos de lectura documental en entornos con recursos limitados: con 5,3 millones de parametros, el modelo es ligero y puede ejecutarse en CPU o GPU consumer para pruebas rapidas de transcripcion.

## Benchmarks y rendimiento

Resultados de desarrollo publicados en la model card (3 paginas, 108 lineas, contraste estirado, decodificacion *greedy*):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1446 |
| WER (dev) | 0,4837 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.329.926 parametros en safetensors, el peso en precision de 32 bits es de aproximadamente 21 MB y en 16 bits de aproximadamente 11 MB, por lo que cabe sobradamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera con al menos unos cientos de MB de VRAM libre (por ejemplo, RTX 3060 o superior); no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con salida grafica (GTX 1060, RTX 20xx/30xx/40xx).
- Opciones de despliegue: inferencia con PyTorch/ONNX a traves del codigo del autor (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; estos motores estan orientados a modelos de lenguaje y no aplican a un CRNN CTC).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-p3augft-aug-unlabself-f1k3p` | 5.329.926 | no disponible | CER 0,1446 / WER 0,4837 (dev) | MIT | Hugging Face |
| Alternativas HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en HTR de lineas del dominio Pinkas; no debe esperarse un rendimiento valido fuera de ese dominio (otras escrituras, idiomas o formatos de pagina).
- El WER de desarrollo (0,4837) es alto, lo que indica que las transcripciones requieren revision humana en la mayoria de los casos; el CER (0,1446) es mas favorable pero no suficiente para uso sin supervision en produccion.
- Riesgo de alucinacion en el sentido de caracteres o palabras plausibles pero incorrectas en la salida CTC; especialmente en lineas con baja calidad de contraste o escritura degradada.
- La evaluacion se realizo sobre solo 3 paginas (108 lineas) con contraste estirado y decodificacion greedy, por lo que las metricas tienen un margen de variabilidad elevado.
- El entrenamiento usa etiquetas generadas por otro modelo (145 lineas sin transcripcion), lo que puede propagar sesgos y errores del modelo de 3 paginas.
- No se documentan los idiomas soportados en los metadatos; aunque el dataset de origen esta en hebreo, no hay garantia explicita de cobertura linguistica.
- Licencia MIT: permite uso comercial, redistribucion y modificacion, pero el dataset Pinkas de origen es CC-BY-4.0, por lo que las obligaciones de atribucion del corpus deben respetarse si se redistribuyen datos derivados.
- El repositorio ocupa 0,0 GB segun el Hub; conviene verificar el contenido real antes de descargar en pipelines automatizados.
- No hay pipeline declarada en el Hub ni integracion conocida con servidores de inferencia estandar, por lo que el despliegue depende de implementar la carga del checkpoint safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p
- Modelo base del fine-tune: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset* (referencia citada en la model card; no se incluye URL directa en la informacion disponible)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
