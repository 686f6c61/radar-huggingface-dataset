# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-o43-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el autor `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada para leer líneas de texto manuscrito completas (*line reader*), es decir, recibe una imagen de una línea de escritura y devuelve la transcripción de caracteres como secuencia.

El modelo se ha entrenado desde cero sobre el particionado Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), dentro de un experimento de curva de aprendizaje con solo 1000 líneas de entrenamiento procedentes de 77 escritores y un 20 % de escritores reservados para validación. Emplea 5 bloques convolucionales seguidos de una BiLSTM de 3 capas (estilo PyLaia), con 5.329.926 parámetros totales. La configuración de la run es `lc_hhdonly_n1000_o43_s43`, con semilla 43, sin fase 2 y con aumento de datos activo (`exp42_pinkas/pinkas_augment.py`).

Su relevancia está en que publica resultados cuantitativos de transcripción en un escenario de bajos recursos (1000 líneas, 77 escritores), alcanzando un CER de 0,0955 y un WER de 0,3989 sobre un conjunto de test de 955 líneas con decodificación voraz y entrada con contraste estirado (*contrast-stretched input*). Es un punto de referencia útil para evaluar la viabilidad de HTR de bajo coste en español y otros escenarios con pocos datos etiquetados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia variable por imagen; no es un modelo de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni equivalentes) |
| Idiomas soportados | no disponible (datos del conjunto HHD, no especificados en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

Nota: según los metadatos de Hugging Face, el repo ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR *line reader*: 5 bloques convolucionales que extraen características de la imagen de la línea y reducen la dimensión espacial, seguidos de una BiLSTM de 3 capas que modela la secuencia de características y una cabeza de salida CTC para alinear la transcripción sin segmentación previa a nivel de carácter. Está inspirada en el esquema PyLaia, uno de los *toolkits* más utilizados para reconocimiento de escritura manuscrita.

El entrenamiento se realizó desde cero sobre el split Option-B de HHD (`cyttic/hhd-optionb-split`), con 1000 líneas de entrenamiento pertenecientes a 77 escritores seleccionados mediante subconjuntos anidados (`SUBSET_SEED 43`), y 20 % de escritores fijos para desarrollo. La mejor época fue la 109; no se realizó fase 2. Durante el entrenamiento se aplicó aumento de datos (`exp42_pinkas/pinkas_augment.py`) y en test se usó decodificación voraz (*greedy*) sobre imágenes con contraste estirado. No se documentan en la información disponible el número total de tokens procesados ni el uso de RLHF/DPO, algo esperable en un modelo de este tipo.

## Capacidades

- Reconocimiento de texto manuscrito en línea completa a partir de imágenes (HTR *line reader*).
- Salida mediante CTC, sin segmentación explícita de caracteres ni palabras.
- Robustez parcial mediante aumento de datos en el entrenamiento (`exp42_pinkas/pinkas_augment.py`).
- Funciona con entradas de contraste estirado (*contrast-stretched input*) según la evaluación de test.
- Capacidad de aprendizaje con pocos datos: entrenado con 1000 líneas de 77 escritores.
- No se documentan en la información disponible capacidades de *tool calling*, agentes, razonamiento multi-paso, visión general, audio ni modo *thinking*.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Digitalización de archivos históricos con pocos recursos etiquetados: el modelo permite transcribir líneas manuscritas cuando solo se dispone de unas 1000 líneas de entrenamiento, útil para proyectos de HTR con presupuesto limitado de anotación.
- Lectura de formularios manuscritos: al ser un *line reader* CTC, se pueden recortar líneas de formularios escaneados y pasarlas directamente al modelo para obtener la transcripción sin segmentación adicional.
- Prototipado de sistemas de evaluación de calidad de escritura: con un CER ~0,0955 y WER ~0,3989 sobre 955 líneas de test, sirve como línea base para comparar mejoras de preprocesado (contraste estirado), aumentación de datos o tamaño del conjunto de entrenamiento.
- Investigación en HTR de bajos recursos: el experimento de curva de aprendizaje (1000 líneas, 77 escritores) permite estudiar el efecto del número de escritores y de la aumentación en el rendimiento, reutilizando los resultados publicados y los ficheros de predicciones.
- Análisis de errores y calibración: el repo incluye `test_predictions.tsv` y logs de entrenamiento, lo que permite reproducir análisis de confusiones de caracteres, errores de espacios y comportamiento por época.
- Integración en un pipeline de OCR documental como componente especializado en líneas manuscritas, combinado con un detector de líneas que alimente las imágenes al modelo.

## Benchmarks y rendimiento

Datos de test publicados en la model card (955 líneas, decodificación voraz, entrada con contraste estirado):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0955 |
| WER (Word Error Rate) | 0,3989 |
| Tamaño del conjunto de test | 955 líneas |
| Mejor época de entrenamiento | 109 |
| Líneas de entrenamiento | 1000 (77 escritores) |

No se han publicado resultados de benchmarks en la información disponible. No se han documentado comparaciones frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~5,3 M de parámetros (del orden de decenas de MB en FP32 y aproximadamente la mitad en FP16/BF16); la VRAM adicional depende del tamaño de las imágenes de línea y del *batch*. No disponible una cifra oficial.
- GPU recomendadas: por el tamaño reducido, cualquier GPU moderna (incluso consumer) es suficiente; la model card no recomienda GPU concretas.
- Cabe en GPU consumer: sí, con una estimación habitual de <1 GB de VRAM para inferencia en un único lote, aunque la cifra no está confirmada por el autor.
- Opciones de despliegue: al no ser un modelo de lenguaje con tokenizador estándar, no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. Requiere cargar `model.safetensors` con un framework de PyTorch/CRNN (por ejemplo, el propio código de PyLaia o un script propio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `optionb-crnn-lc-hhdonly-aug-n1000-o43-s43` | CRNN CTC HTR | 5.329.926 | no aplica | CER 0,0955 / WER 0,3989 (test 955 líneas) | MIT | Hugging Face |
| Alternativas comparables (p. ej. modelos PyLaia para HTR) | CRNN CTC HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han documentado modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (1000 líneas de 77 escritores): la generalización a nuevos escritores, estilos o idiomas no ha sido evaluada explícitamente; el WER de 0,3989 indica un número significativo de errores a nivel de palabra.
- El modelo solo descompone líneas: no hace detección de líneas ni OCR de páginas completas; requiere un preprocesado previo.
- Sensibilidad al preprocesado: la evaluación usa *contrast-stretched input* y decodificación voraz; no se documentan resultados con otros preprocesados o con *beam search*.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no disponible, aunque en modelos generativos de OCR la decodificación CTC produce secuencias deterministas que pueden repetir caracteres o fallar en trazos ambiguos; no se cuantifica.
- Idiomas soportados: no especificados; no se garantiza cobertura multilingüe.
- Licencia MIT: permite uso comercial y modificación, con atribución y mantenimiento del aviso de copyright. Aun así, conviene revisar la procedencia y condiciones de uso del conjunto HHD si se va a redistribuir.
- Uso en producción: el repo tiene 0 descargas y 0 likes, y no se documenta un pipeline estándar de inferencia; es un artefacto de investigación, por lo que no se recomienda su despliegue directo sin validación y sin un componente de detección de líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-o43-s43
- Split de datos referenciado: `cyttic/hhd-optionb-split` (mencionado en la model card; no se proporciona URL directa)
- Herramienta de aumentación mencionada: `exp42_pinkas/pinkas_augment.py` (mencionada en la model card; no se proporciona URL directa)
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
