# Kervyn-AI/Kervyn-OCR-130M-Preview

## Resumen

Kervyn OCR 130M Preview es un modelo de conversión de documentos a Markdown desarrollado por Kervyn-AI. Toma como entrada páginas de PDF o imágenes y produce Markdown estructurado con títulos, párrafos en orden de lectura, listas, tablas (en Markdown o HTML si hay celdas combinadas) y fórmulas en LaTeX. Está pensado para documentos impresos o digitales en español e inglés, no para manuscritos.

El modelo es notablemente compacto: 132,5 millones de parámetros y unos 530 MB de pesos en safetensors, lo que le permite ejecutarse en CPU sin GPU dedicada. Se trata de un modelo entrenado desde cero (arquitectura, tokenizer y pesos propios), sin derivar de ningún modelo existente, y se publica bajo licencia Apache-2.0. La versión Preview es la primera publicación pública y sus pesos pueden cambiar en futuras revisiones; el autor recomienda fijar `revision="v1"` para reproducibilidad.

Su relevancia radica en la relación calidad/tamaño: según las mediciones del autor, con la séptima parte de parámetros que GLM-OCR (0,9 B) y PaddleOCR-VL (0,9 B) queda a su altura en documentos oficiales (BOE, Diario Oficial de la UE), con un error de edición normalizado (NED) de 0,0043–0,0051 en español. Un solo modelo resuelve detección de maquetación (11 clases de región) y lectura de cada región según su tipo, lo que simplifica los pipelines de parsing documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador de imagen propio (tallo convolucional) y decodificador de 12 capas; tokenizer propio de Kervyn ampliado con marcas de tablas, regiones y posiciones |
| Parametros totales | 132.525.600 (132,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; ejecutable en CPU con PyTorch) |
| Idiomas soportados | español e inglés (documento impreso o digital, no manuscrito) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo combina un codificador de imagen propio, un transformer con tallo convolucional, con un decodificador de 12 capas. El tokenizer es propio de Kervyn y está ampliado con marcas específicas para tablas, regiones y posiciones, lo que permite que un único modelo emita tanto la estructura de la página como el contenido de cada región.

El procesamiento es en dos pasos por página: primero se realiza la detección de maquetación a baja resolución, que devuelve las regiones de la página (11 clases) en orden de lectura; después se lee cada región según su tipo (texto, tabla o fórmula). Los datos de entrenamiento citados en la model card son los conjuntos DocLayNet-v1.2 y UniMER. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Conversión de páginas de PDF o imagen a Markdown con títulos, párrafos en orden de lectura y listas.
- Detección de maquetación con 11 clases de región en un solo paso a baja resolución.
- Extracción de tablas en Markdown, o en HTML cuando hay celdas combinadas.
- Extracción de fórmulas sueltas en LaTeX.
- OCR bilingüe español-inglés sobre documentos impresos o digitales.
- Salida JSON opcional con las regiones de cada página, su clase, su caja en píxeles (a 150 ppp) y la seguridad de la lectura.
- Ejecución en CPU o GPU (usa la GPU si está disponible).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo image-to-text especializado.
- No lee manuscritos ni alfabetos distintos del latino (cirílico, chino, árabe, etc.).

## Casos de uso

- Digitalización de boletines oficiales: el modelo está medido específicamente sobre el BOE de 2025 y el Diario Oficial de la UE, con NED de 0,0043 y 0,0051 en español, lo que lo hace adecuado para convertir normativa a Markdown indexable sin depender de servicios externos.
- Parsing de documentos administrativos autonómicos: en boletines de Madrid y Murcia obtiene un error medio de 0,0007 y lee 175 de 185 párrafos sin un solo fallo, un escenario realista para archivos públicos y gestorías.
- Extracción de tablas financieras o presupuestarias: con TEDS de 0,980 en tablas del BOE y salida HTML para celdas combinadas, puede alimentar pipelines de extracción de datos estructurados desde PDF.
- Procesamiento de artículos científicos: en la muestra de OmniDocBench obtiene error 0,027/0,005 en artículos científicos y 33 de 34 páginas bien leídas, útil para convertir papers a Markdown con fórmulas sueltas en LaTeX.
- Ingesta de documentación para RAG: al ejecutarse en CPU con 530 MB de pesos, puede desplegarse en el mismo servidor que el índice vectorial para convertir PDF a Markdown antes de trocear y embeber, sin GPU dedicada.
- Conversión por lotes en entornos con recursos limitados: al funcionar en CPU (20–30 s por página con 6 hilos), encaja en colas de procesamiento nocturno o en equipos de desarrollo sin acelerador.
- Digitalización de actos de la UE a dos columnas: el modelo mantiene el orden de lectura en maquetaciones multicolumna, con NED de 0,0046 en inglés, adecuado para corpus jurídicos europeos.

## Benchmarks y rendimiento

Error de edición normalizado (NED) párrafo a párrafo; 0 es perfecto. Páginas no vistas en entrenamiento; 20 páginas por grupo.

| Conjunto | Kervyn OCR (0,13 B) | GLM-OCR (0,9 B) | PaddleOCR-VL (0,9 B) |
|---|---|---|---|
| BOE | 0,0043 | 0,0039 | 0,0033 |
| Diario Oficial de la UE, español | 0,0051 | 0,0046 | 0,0243 |
| Diario Oficial de la UE, inglés | 0,0046 | 0,0046 | 0,0139 |

Resultados en español (error medio / mediano):

| Conjunto | Páginas | Error | Párrafos sin fallo |
|---|---|---|---|
| Boletines autonómicos (Madrid, Murcia) | 11 | 0,0007 / 0,0003 | 175 de 185 |
| Actos de la UE, páginas completas | 40 | 0,0041 / 0,0019 | no disponible |
| Wikipedia para imprimir | 41 | 0,025 / 0,002 | 185 de 263 |

Resultados en inglés sobre 282 páginas de OmniDocBench (40 por tipo; error medio / mediano y páginas por debajo de 0,05):

| Tipo | Error | Páginas bien leídas |
|---|---|---|
| Artículos científicos | 0,027 / 0,005 | 33 de 34 |
| Libros | 0,060 / 0,015 | 24 de 31 |
| Diapositivas | 0,020 / 0,006 | 28 de 33 |
| Revistas | 0,062 / 0,011 | 32 de 39 |
| Exámenes | 0,135 / 0,028 | 22 de 34 |
| Periódicos | 0,128 / 0,049 | 21 de 40 |
| Libros de texto en color | 0,157 / 0,054 | 16 de 35 |

Tablas y fórmulas:

| Tarea | Resultado |
|---|---|
| Tablas del BOE 2025 (60) | TEDS 0,980 |
| Tablas sencillas | TEDS 1,000 |
| Tablas con celdas combinadas | TEDS 0,87 |
| Fórmulas sueltas (560 de OmniDocBench) | 61 % leídas bien (NED LaTeX < 0,3); 13 % exactas |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 (132,5 M de parámetros, pesos de 530 MB), más memoria para activaciones; no se especifica cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo es tan pequeño que una RTX 3060 o superior es más que suficiente. En A100/H100 el cuello de botella sería el preprocesado de imagen, no el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU.
- Opciones de despliegue: el autor proporciona un paquete Python propio (`kervyn_ocr`) y un script de línea de órdenes (`ocr.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 20–30 segundos por página en CPU con 6 hilos, según el autor (no optimizado todavía); no se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Kervyn OCR 130M Preview | 0,13 B | es, en | Apache-2.0 | OCR + maquetación + tablas + fórmulas en un solo modelo | Hugging Face |
| GLM-OCR | 0,9 B | no disponible | no disponible | OCR de documentos | Hugging Face |
| PaddleOCR-VL | 0,9 B | no disponible | no disponible | OCR de documentos | Hugging Face |

Según los datos del autor, Kervyn OCR iguala o supera a ambos modelos mayores en varios conjuntos (Diario Oficial de la UE en español: 0,0051 frente a 0,0243 de PaddleOCR-VL) con la séptima parte de parámetros. No se dispone de datos de contexto ni de benchmarks adicionales de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es una versión Preview: los pesos pueden cambiar en próximas versiones; fijar `revision="v1"` para reproducibilidad.
- Fórmulas dentro del texto: las escribe casi siempre como caracteres sueltos, no en LaTeX; solo las fórmulas aisladas salen en LaTeX.
- Maquetaciones difíciles: pierde párrafos en periódicos (0,128 de error), exámenes (0,135) y libros de texto en color (0,157); también puede perder texto que rodea una foto.
- Logotipos y sellos: a veces los interpreta como texto inexistente, lo que introduce falsos positivos.
- No lee manuscritos ni alfabetos no latinos (cirílico, chino, árabe, etc.).
- Solo español e inglés; no se documenta soporte para otras lenguas.
- Velocidad en CPU limitada: 20–30 s por página con 6 hilos, no optimizado.
- Cabeceras y pies de página no se copian; las figuras dejan una marca sin descripción.
- Riesgo de alucinación en regiones ambiguas (sellos, logotipos); conviene validar la salida en producción, especialmente en documentos con tablas complejas (TEDS 0,87 en celdas combinadas).
- Licencia Apache-2.0: permite uso comercial, pero al ser una preview conviene revisar la model card antes de fijar una versión en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Kervyn-AI/Kervyn-OCR-130M-Preview
- Dataset DocLayNet-v1.2: https://huggingface.co/datasets/ds4sd/DocLayNet-v1.2
- Dataset UniMER: https://huggingface.co/datasets/deepcopy/UniMER
- OmniDocBench (muestra de evaluación citada): no disponible enlace directo en la información proporcionada
- Repositorio de código, paper o demo: no disponible en la información proporcionada
