# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s42

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-s42` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con capa CTC, entrenada desde cero sobre el split Option-B del conjunto de datos HHD (Handwritten Historical Documents), disponible en el Hub como `cyttic/hhd-optionb-split`. El modelo lee líneas de texto manuscrito y devuelve la transcripción como secuencia de caracteres.

Su relevancia radica en que forma parte de un estudio de curvas de aprendizaje: se ha entrenado con solo 1000 líneas de entrenamiento procedentes de 74 escritores, lo que permite evaluar el rendimiento de una arquitectura CRNN clásica (estilo PyLaia) en escenarios de datos muy limitados. Con ese presupuesto reducido alcanza un CER de 0,0988 y un WER de 0,4119 sobre el conjunto de test (955 líneas, decodificación greedy con contraste estirado en la entrada).

El modelo cuenta con 5.329.926 parámetros y se distribuye en formato `safetensors`. No está pensado como modelo generativo ni conversacional, sino como un componente especializado de transcripción de líneas manuscritas dentro de pipelines de digitalización documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con cabeza CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencia a secuencia por líneas, no transformer) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica en el estilo de PyLaia: cinco bloques convolucionales que extraen características visuales de la imagen de la línea manuscrita, seguidos de una red BiLSTM de tres capas que modela la secuencia temporal y una cabeza de clasificación entrenada con pérdida CTC (*Connectionist Temporal Classification*). Este diseño no requiere segmentación previa a nivel de carácter, lo que lo hace adecuado para escritura manuscrita con caracteres cursivos y espaciado irregular.

El entrenamiento se realizó desde cero (*from scratch*) con el run `lc_hhdonly_n1000_s42`, semilla 42, sobre 1000 líneas de entrenamiento procedentes de 74 escritores (subconjuntos anidados de escritores con `SUBSET_SEED 42`). Se utilizó un 20 % fijo de escritores como conjunto de desarrollo y no hubo fase 2. La mejor época fue la 111 según el conjunto de desarrollo. Se aplicó aumento de datos durante el entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. En evaluación se empleó decodificación greedy con entrada contrastada (*contrast-stretched*).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imagen a secuencia de caracteres).
- Decodificación CTC sin segmentación previa de caracteres.
- Entrenado específicamente sobre documentos históricos manuscritos del corpus HHD.
- Aumento de datos integrado en el pipeline de entrenamiento (script `pinkas_augment.py`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (no se documenta el conjunto de caracteres ni los idiomas cubiertos).

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos del corpus HHD, permitiendo convertir imágenes de manuscritos en texto indexable para proyectos de humanidades digitales.
- Extracción de texto en pipelines de OCR/HTR: puede integrarse como etapa de reconocimiento de línea dentro de un sistema mayor que primero detecte y recorte líneas y después las pase al modelo.
- Investigación sobre curvas de aprendizaje en HTR: al estar entrenado con un presupuesto controlado de 1000 líneas y 74 escritores, sirve como punto de referencia para estudiar cómo escala el rendimiento con más datos o más escritores.
- Evaluación comparativa de arquitecturas CRNN: su configuración PyLaia-style con BiLSTM de 3 capas permite compararlo frente a alternativas transformer o híbridas en tareas de transcripción manuscrita.
- Prototipado de sistemas de lectura de manuscritos con recursos limitados: su tamaño reducido (5,3 M de parámetros) facilita experimentos rápidos en entornos con poca capacidad de cómputo.
- Análisis de errores por escritor: el conjunto de test de 955 líneas y las predicciones publicadas (`test_predictions.tsv`) permiten estudiar patrones de error y sesgos por estilo de escritura.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0988 | Test de 955 líneas, decodificación greedy, entrada contrastada |
| WER | 0,4119 | Test de 955 líneas, decodificación greedy, entrada contrastada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090 o GPUs de datacenter como A100/H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan; al ser un modelo CRNN con pesos `safetensors`, requeriría un runtime compatible con PyTorch/PyLaia. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor lo describe como una CRNN estilo PyLaia, por lo que sería comparable a otros modelos HTR basados en CRNN+CTC, pero no se aportan métricas de esos modelos para establecer una comparación numérica.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual, además de atribución. No es apta para productos comerciales sin permiso adicional.
- Entrenado con solo 1000 líneas de 74 escritores: el rendimiento puede degradarse fuera de la distribución de escritores y estilos del corpus HHD.
- WER de 0,4119 relativamente alto: la transcripción a nivel de palabra contiene errores frecuentes, aunque el CER sea moderado.
- Riesgo de alucinación en el sentido de sustituciones e inserciones de caracteres propios de la decodificación CTC greedy, especialmente en entradas con contraste deficiente.
- No se documentan idiomas ni alfabeto soportado; no debe asumirse cobertura multilingüe.
- Modelo especializado en líneas manuscritas: no es un modelo de propósito general ni soporta instrucciones, diálogo o tool calling.
- Requiere preprocesado específico (recorte de línea y contraste estirado) para reproducir las métricas publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s42
- Conjunto de datos citado: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa en la información disponible)
