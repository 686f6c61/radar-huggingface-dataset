# cyttic/exp42-ctc-real-aug-k3p

## Resumen

exp42-ctc-real-aug-k3p es un modelo de reconocimiento óptico de caracteres (OCR) basado en un transformer de visión (ViT) con cabecera CTC, desarrollado por el usuario cyttic dentro de un proyecto experimental de investigación (denominado "Pinkas pilot", experimento 42). El modelo se ha entrenado para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de datos histórico de registros manuscritos judíos publicado en Zenodo en 2019. Se trata de una ejecución concreta (`vit_real_aug_k3_s42`) con semilla 42, entrenada desde cero sobre 83 líneas reales del corpus y con aumento de datos activado en tiempo de entrenamiento.

El modelo tiene 87.279.756 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB, lo que indica pesos en precisión completa (aproximadamente FP32). Su relevancia es acotada: es un artefacto de investigación de un solo desarrollador, con cero descargas y cero likes en el momento de la consulta, y sin model card extendida más allá de los resultados de validación. No obstante, resulta interesante como ejemplo de aplicación de arquitecturas ViT+CTC a la transcripción de manuscritos históricos con pocos datos y aumento agresivo.

No se dispone de información sobre el pipeline declarado, los idiomas soportados ni la composición detallada del dataset de entrenamiento más allá de la referencia al corpus Pinkas. El modelo es de licencia MIT, lo que permite uso comercial, aunque la calidad reportada (CER 0,3629 y WER 0,8901 en el conjunto de desarrollo) es propia de un prototipo experimental, no de un sistema listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) con cabecera CTC para reconocimiento de líneas de texto |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, procesa imágenes de línea, no secuencias de texto) |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente FP32) |
| Idiomas soportados | No disponible (el corpus Pinkas contiene manuscritos históricos; el idioma concreto no se especifica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ViT con cabecera CTC (Connectionist Temporal Classification), un esquema habitual en OCR de líneas: el encoder visual extrae una secuencia de features por franjas horizontales y la cabecera CTC aprende la alineación entre esas features y la secuencia de caracteres sin necesidad de segmentación explícita. El modelo se ha entrenado "from scratch" (sin inicializar desde un checkpoint previo), con semilla 42, sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

El entrenamiento incluyó aumento de datos en tiempo real mediante el script `exp42_pinkas/pinkas_augment.py`, lo que probablemente compensa el reducido tamaño del conjunto (83 líneas). No se especifica el número de tokens ni de épocas, ni si hubo etapas de preentrenamiento, ajuste fino o regularización adicional. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de línea (OCR de línea completa).
- Transcripción de manuscritos históricos del corpus Pinkas.
- Funciona sobre imágenes con contraste estirado (contrast-stretched), según la evaluación reportada.
- Decodificación greedy CTC.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe más allá del corpus de entrenamiento.
- No se ha documentado modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo puede transcribir líneas de registros manuscritos del corpus Pinkas, lo que resulta adecuado para proyectos de humanidades digitales que necesiten un primer borrador de transcripción sobre material con características similares al de entrenamiento.
- Investigación en OCR de bajo recurso: sirve como línea base reproducible (semilla 42, script de aumento incluido) para estudiar el efecto del aumento de datos en un ViT+CTC entrenado desde cero con muy pocas líneas.
- Prototipado de pipelines de transcripción: al ser un modelo pequeño (87 M de parámetros, 0,3 GB), puede integrarse en entornos de experimentación con requisitos de memoria modestos.
- Evaluación comparativa de arquitecturas CTC: útil como punto de comparación frente a modelos preentrenados de OCR para medir la brecha que introduce el entrenamiento desde cero con 83 líneas.
- Generación de datos sintéticos de entrenamiento: las predicciones del modelo sobre páginas nuevas pueden servir para filtrar y anotar candidatos antes de una revisión humana.
- Docencia y demostraciones: por su tamaño reducido y licencia MIT, es adecuado para ejemplos prácticos de OCR con CTC en cursos de visión por computador.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3629 |
| WER (Word Error Rate) | 0,8901 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (87 M de parámetros, ~0,35 GB de pesos), más el coste de las activaciones del ViT para imágenes de línea.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada puede ejecutar el modelo.
- Cabe en GPU consumer: sí, con amplio margen, incluidas GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (carga de safetensors), exportación a ONNX para inferencia en CPU, o integración en pipelines propios. No se ha documentado soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparativa cuantitativa con otros modelos de OCR de manuscritos (como TrOCR, Kraken o modelos CTC sobre IAM). Se indica "no disponible".

## Limitaciones y advertencias

- Calidad limitada: CER de 0,3629 y WER de 0,8901 en el conjunto de desarrollo indican que aproximadamente un tercio de los caracteres y casi nueve de cada diez palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento con muy pocos datos: solo 83 líneas reales y 3 páginas de adaptación, lo que provoca un fuerte sobreajuste al dominio del corpus Pinkas y escasa generalización a otros manuscritos o estilos de escritura.
- Dependencia del preprocesado: la evaluación se realizó con imágenes de contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Idiomas no documentados: no se especifica qué lengua o lenguas cubre el corpus, lo que limita su uso fuera de ese dominio.
- Riesgo de alucinación: como todo modelo CTC, puede producir secuencias de caracteres plausibles pero incorrectas, especialmente en zonas de la imagen con ruido o baja calidad.
- Sesgos: no documentados, pero el corpus histórico puede contener sesgos propios de la fuente (grafías, abreviaturas, convenciones de la época).
- Licencia MIT: permite uso comercial, pero el corpus subyacente (Pinkas Dataset) es CC-BY-4.0 y requiere atribución si se redistribuyen datos derivados.
- Sin mantenimiento aparente: cero descargas y cero likes, creado y actualizado en la misma fecha, sin documentación adicional ni issues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-k3p
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
