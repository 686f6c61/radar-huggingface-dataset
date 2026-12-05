# cyttic/exp42-crnn-p0augft-aug-f0k3p-seed44

## Resumen

exp42-crnn-p0augft-aug-f0k3p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en los registros del *Pinkas* (libros de actas de las comunidades judías). Lo desarrolla el grupo cyttic y forma parte de una serie de experimentos de ajuste fino (exp42) orientados a la transcripción automática de manuscritos documentales. El modelo parte de un checkpoint previo del mismo autor y se ha afinado sobre 108 líneas reales procedentes de tres páginas del conjunto Pinkas.

Técnicamente es una red neuronal convolucional recurrente (CRNN) con decodificación CTC, la arquitectura clásica para reconocimiento de líneas de texto manuscrito. Con 5.329.926 parámetros, es un modelo compacto pensado para inferencia rápida y ligera, no para generación de texto general. Su relevancia actual reside en la digitalización de patrimonio documental: automatizar la lectura de manuscritos hebreos históricos reduce drásticamente el coste de catalogación y permite búsqueda sobre corpus que hasta ahora solo existían en papel.

El modelo reporta en su conjunto de desarrollo (3 páginas, 108 líneas) un CER de 0,1603 y un WER de 0,5075, métricas habituales en transcripción de manuscritos donde el error a nivel de palabra sigue siendo alto por la dificultad de la escritura histórica. Está publicado con licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea de texto, no de contexto secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito histórico); no se documentan otros |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con salida CTC, el esquema estándar para reconocimiento de líneas de texto: una pila convolucional extrae rasgos visuales de la imagen de la línea y una capa recurrente modela la secuencia de caracteres, que se decodifica sin segmentación explícita mediante CTC. El checkpoint es un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 44.

El entrenamiento se realizó sobre 108 líneas reales del corpus Pinkas correspondientes a tres páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento (módulo `exp42_pinkas/pinkas_augment.py`). Se aplicó una rotación A1 con partición fold 0. Las páginas de retención (held-out) fueron Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. El conjunto de desarrollo empleado para evaluar consta de 3 páginas y 108 líneas, con contraste estirado y decodificación greedy. No se documentan detalles sobre número de épocas, tasa de aprendizaje ni composición completa del dataset de ajuste.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico (transcripción de imágenes de línea a secuencia de caracteres).
- Decodificación CTC sin segmentación previa de caracteres.
- Robustez parcial a variaciones de rotación y contraste gracias al aumento de datos de entrenamiento.
- Especialización en escritura documental del corpus Pinkas (registros de actas comunales).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible; orientado a hebreo manuscrito.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas de manuscritos del Pinkas a texto codificado, lo que permite crear índices buscables sobre fondos que solo existían en papel y acelerar la catalogación archivística.
- Investigación genealógica y de historia comunal: al convertir registros manuscritos en texto, los historiadores pueden buscar nombres, fechas y actas sin leer página a página, usando el modelo como primer paso de un pipeline de extracción de entidades.
- Entrenamiento de correctores posteriores: el CER de 0,1603 sirve como base para un modelo de corrección ortográfica o un diccionario específico del dominio que reduzca el WER en producción.
- Transcripción asistida para paleógrafos: el modelo genera una hipótesis inicial que el experto revisa, reduciendo el tiempo de transcripción manual a una fracción del coste original.
- Construcción de corpus para OCR histórico: las predicciones del modelo pueden servir como datos de preentrenamiento o aumento para otros sistemas de reconocimiento de escritura hebrea.
- Despliegue ligero en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU o GPU de gama baja dentro de un servicio de digitalización por lotes, sin necesidad de infraestructura pesada.
- Segmentación y validación de calidad: integrado en un pipeline de digitalización, el modelo puede puntuar la legibilidad de cada línea y marcar las que requieren revisión humana.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1603 |
| WER (Word Error Rate) | 0,5075 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: inferencia directa con PyTorch sobre los pesos safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, los sistemas CRNN-CTC para reconocimiento de líneas manuscritas (por ejemplo, variantes de CRNN aplicadas a IAM o a corpus históricos) comparten el mismo enfoque arquitectónico, pero no se han encontrado métricas publicadas que permitan una comparación directa con este checkpoint concreto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f0k3p-seed44 | 5.329.926 | no aplica | MIT | Hugging Face |
| Alternativas CRNN-CTC para manuscrito histórico | no disponible | no aplica | variable | no disponible |

## Limitaciones y advertencias

- El WER de 0,5075 indica que aproximadamente la mitad de las palabras presentan algún error; no es apto para transcripción automática sin revisión humana.
- Entrenado sobre solo 108 líneas de ajuste fino, lo que limita su generalización a otras manos, épocas o estilos caligráficos distintos del corpus Pinkas.
- Específico de escritura hebrea manuscrita histórica; no funciona como OCR general ni como modelo de lenguaje.
- Riesgo de alucinación a nivel de carácter: la decodificación CTC puede producir secuencias plausibles pero incorrectas en zonas degradadas o de bajo contraste.
- No se documentan sesgos demográficos ni lingüísticos más allá de la sobrerrepresentación del corpus Pinkas.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la licencia del corpus de entrenamiento (Pinkas Dataset, CC-BY-4.0) si se redistribuyen datos derivados.
- No se documentan limitaciones de contexto secuencial porque el modelo opera sobre líneas individuales, no sobre documentos completos.
- La fecha de creación indicada (2026-12-05) es posterior a la fecha actual de referencia; conviene verificar la vigencia del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k3p-seed44
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada.
