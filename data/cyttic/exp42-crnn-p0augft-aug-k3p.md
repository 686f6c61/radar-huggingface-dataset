# cyttic/exp42-crnn-p0augft-aug-k3p

## Resumen

exp42-crnn-p0augft-aug-k3p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por cyttic dentro del proyecto experimental exp42. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas de texto manuscrito en hebreo histórico, concretamente del corpus Pinkas (registros comunitarios judíos de la época moderna temprana). El modelo parte de un checkpoint previo de la misma familia y se ha afinado sobre 83 líneas reales del dataset Pinkas con aumento de datos activado.

Con 5.329.926 parámetros, es un modelo compacto pensado para una tarea muy específica: transcribir líneas manuscritas a texto. No es un modelo generativo de propósito general ni un LLM, sino un componente de un pipeline de digitalización documental. Su relevancia radica en el interés creciente por aplicar aprendizaje profundo a la transcripción de patrimonio documental manuscrito, donde los modelos genéricos rinden mal por la variabilidad caligráfica y la baja disponibilidad de datos anotados.

El modelo se publica bajo licencia MIT con pesos en formato safetensors y un repositorio de tamaño despreciable (0,0 GB), lo que refleja su naturaleza ligera. No hay información sobre idiomas declarados en los metadatos de Hugging Face, aunque por el corpus de entrenamiento la tarea es la lectura de manuscritos en hebreo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no secuencial generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en metadatos; tarea orientada a manuscrito hebreo (corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: una pila convolucional extrae características visuales de la imagen de la línea, una capa recurrente modela la secuencia temporal y la cabeza CTC produce la transcripción sin necesidad de alineación carácter a carácter. El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y el identificador de run `crnn_k3p_p0augft_aug_s42`.

El ajuste se realizó sobre 83 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. El corpus Pinkas procede del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019) bajo licencia CC-BY-4.0. No se especifican en la información disponible el número total de tokens, la composición completa del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de OCR). El volumen de datos de ajuste es muy reducido, lo que sitúa al modelo en un régimen de adaptación de dominio con pocos ejemplos.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción línea a imagen).
- Decodificación CTC con estrategia greedy en la evaluación reportada.
- Adaptación a un dominio documental concreto (manuscritos hebreos del corpus Pinkas).
- Aumento de datos en tiempo de entrenamiento para robustez frente a variaciones de trazo y contraste.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo multilingüe de propósito general; su competencia está acotada al dominio de entrenamiento.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de imagen de texto.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas de manuscritos Pinkas y puede integrarse en un pipeline que segmenta páginas en líneas y las pasa al CRNN para obtener texto editable, reduciendo el trabajo manual de catalogación.
- Investigación en humanidades digitales: permite generar transcripciones preliminares de corpus manuscritos para búsqueda y análisis lingüístico, con revisión humana posterior dado el CER de 0,1979.
- Preprocesado para motores de búsqueda documental: las transcripciones alimentan índices de texto completo sobre fondos de archivo que de otro modo serían inaccesibles.
- Componente de un sistema de OCR en cascada: puede usarse como lector de líneas especializado tras un detector de layout, combinándose con modelos genéricos para páginas mixtas.
- Adaptación a nuevas colecciones con pocos datos: al ser un modelo pequeño y afinable, sirve de base para ajustes sobre otras 80-100 líneas de un nuevo escriba o colección, siguiendo el mismo esquema de adaptación.
- Prototipado y experimentación académica: su tamaño (5,3 M de parámetros) permite entrenar y evaluar en una sola GPU de consumo, lo que lo hace adecuado para cursos y proyectos de investigación con recursos limitados.
- Verificación de hipótesis sobre aumento de datos: el run documenta el efecto del aumento en un dominio concreto, útil como referencia metodológica en experimentos de OCR histórico.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1979 |
| WER (Word Error Rate) | 0,6049 |
| Conjunto de evaluación | 3 páginas, 108 líneas, dev |
| Decodificación | Greedy |
| Preprocesado | Contraste estirado |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros, ~21 MB de pesos); en la práctica, el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es más que suficiente. Para lotes grandes, una T4 o A10 bastan.
- Cabe holgadamente en GPU de consumo, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un CRNN con safetensors, requiere cargar la arquitectura en PyTorch; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a transformers generativos. El despliegue típico es un servicio Python con PyTorch o TorchScript/ONNX si se exporta.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto por lotes en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, los lectores de líneas CRNN-CTC clásicos (por ejemplo, variantes de CRNN para IAM o READ datasets) comparten arquitectura y orden de magnitud de parámetros, pero no se han encontrado métricas directamente comparables para este modelo en el material disponible.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k3p | 5.329.926 | no aplica | 0,1979 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,1979 y el WER de 0,6049 sobre el conjunto de desarrollo indican un rendimiento modesto: aproximadamente uno de cada cinco caracteres se transcribe mal, lo que exige revisión humana en cualquier uso de producción.
- El ajuste se hizo con solo 83 líneas de 3 páginas, un volumen muy pequeño que limita la generalización a otros escribas, épocas o estilos caligráficos.
- El modelo está especializado en manuscrito hebreo del corpus Pinkas; no debe esperarse un buen rendimiento en otros alfabetos, idiomas o tipos de documento sin reentrenamiento.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propias del CTC, especialmente en zonas de bajo contraste o trazos degradados.
- No hay información publicada sobre sesgos específicos más allá de los derivados del corpus de entrenamiento (una colección histórica concreta).
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento Pinkas es CC-BY-4.0, lo que conviene verificar si se redistribuyen datos derivados.
- No se declaran idiomas en los metadatos de Hugging Face, lo que dificulta el filtrado automático y la evaluación por parte de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.
- Al no ser compatible con los servidores de inferencia habituales para LLM, requiere integración a medida en el pipeline de OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235759 (referencia citada en la model card; no se incluye URL directa en la información disponible)
