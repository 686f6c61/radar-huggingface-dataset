# cyttic/exp42-crnn-real-aug-fixed100-f2k3p

## Resumen
`cyttic/exp42-crnn-real-aug-fixed100-f2k3p` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificacion CTC, entrenado para leer lineas manuscritas del corpus historico Pinkas. Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos (exp42) orientados a evaluar el impacto de tecnicas de aumento de datos y esquemas de entrenamiento sobre un conjunto muy reducido de lineas reales (83 lineas de 3 paginas de adaptacion). El modelo se entrena desde cero con semilla 42 y una planificacion fija de 100 epocas, sin seleccion de hiperparametros guiada por el conjunto de desarrollo.

El modelo tiene 5.329.926 parametros y se distribuye en formato `safetensors` con licencia MIT. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto experimental reproducible cuyo interes reside en documentar el rendimiento de un lector CTC bajo condiciones de pocos datos y aumento agresivo. En las paginas de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy) alcanza un CER de 0,4131 y un WER de 0,9014, cifras que reflejan la dificultad del dominio y el escaso volumen de entrenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue un esquema CRNN clasico para reconocimiento de texto en imagenes: un extractor convolucional procesa la imagen de la linea manuscrita y una capa recurrente modela la secuencia resultante, que se decodifica mediante CTC para producir la transcripcion. Se trata de un ajuste fino desde cero (`finetune from scratch`) con semilla 42 sobre 83 lineas reales procedentes de 3 paginas del corpus Pinkas.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), concretamente una rotacion A1 con pliegue 2. La planificacion es fija: 100 epocas y modelo final, sin que las paginas de desarrollo intervinieran en ninguna decision. Las paginas retenidas son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre documentos historicos del corpus Pinkas.
- Transcripcion mediante decodificacion CTC greedy.
- Procesamiento de imagenes de linea con estiramiento de contraste aplicado en evaluacion.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el dominio es el corpus Pinkas.
- No dispone de modo de razonamiento, vision general ni audio.

## Casos de uso
- Transcripcion de lineas manuscritas historicas: el modelo convierte imagenes de lineas del corpus Pinkas en cadenas de texto mediante CTC, adecuado para digitalizacion asistida de registros historicos donde se disponga de lineas segmentadas.
- Linea base experimental para HTR de bajos recursos: con solo 83 lineas reales de entrenamiento, sirve como referencia reproducible (semilla 42, 100 epocas) para medir el efecto del aumento de datos por rotacion en futuros experimentos.
- Evaluacion comparativa de aumento de datos: el registro de entrenamiento y `results.json` permiten contrastar el impacto de la rotacion A1 fold 2 frente a otras configuraciones de la serie exp42.
- Investigacion en reconocimiento de escritura historica: util para estudiar el comportamiento de CRNN+CTC cuando el conjunto de adaptacion es minimo y el dominio presenta alta variabilidad grafica.
- Generacion de transcripciones preliminares para revision humana: dado el CER de 0,4131, las salidas pueden usarse como borrador que un transcriptor corrige, reduciendo el esfuerzo de tecleo en documentos densos.
- Reproduccion de experimentos: al incluir pesos, predicciones de desarrollo y registro, permite verificar resultados y extender el pipeline a otros corpus con la misma arquitectura.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,4131 |
| WER (dev) | 0,9014 |
| Paginas dev | 3 |
| Lineas dev | 108 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 millones de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer, aunque no se especifica el pico de memoria.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) seria suficiente.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: no disponible; el formato es `safetensors`, por lo que requeriria cargar los pesos con PyTorch u otro framework compatible, no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias
- CER de 0,4131 y WER de 0,9014 en desarrollo: el rendimiento es bajo y las transcripciones requieren revision humana en practicamente cualquier uso productivo.
- Entrenado con solo 83 lineas reales de 3 paginas: fuerte riesgo de sobreajuste al dominio y escasa generalizacion a otras fuentes o estilos de escritura.
- Las paginas de desarrollo no intervinieron en la seleccion de hiperparametros (planificacion fija de 100 epocas), por lo que no hay garantia de que la configuracion sea optima.
- Sesgos conocidos: no disponibles; el dominio es un corpus historico concreto y el modelo hereda sus sesgos de representacion.
- Riesgo de alucinacion: en HTR se manifiesta como sustituciones, omisiones e inserciones de caracteres, agravado por el alto WER.
- Limitaciones de contexto o idioma: no disponible; el modelo procesa lineas individuales, no documentos completos.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) estan bajo CC-BY-4.0 y requieren atribucion.
- Caveat para produccion: el modelo es un artefacto experimental con 0 descargas y 0 likes; no hay evidencia de validacion fuera de las paginas de desarrollo.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k3p
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
