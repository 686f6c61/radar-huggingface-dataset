# HeOCR/heocr-seg-handwriting

## Resumen

HeOCR/heocr-seg-handwriting es un modelo de segmentación de líneas de texto para páginas manuscritas y de manuscritos, desarrollado por HeOCR como componente propio de su herramienta de OCR hebreo. Concretamente, es un segmentador de arquitectura `blla` de Kraken 7.2 (especificación VGSL por defecto, aproximadamente 1,3 millones de parámetros) entrenado desde cero con `ketos segtrain`, sin inicializar a partir de los pesos `blla` incluidos en Kraken ni de otros pesos.

El modelo recibe una imagen de página y produce líneas base junto con una clase de línea (`default`) y una clase de región (`paragraph`); Kraken construye los polígonos de línea en inferencia. Se distribuye en dos formatos: pesos nativos de Kraken 7.2 en safetensors (5.054.440 bytes) y una exportación ONNX (opset 17, altura y anchura dinámicas) que permite ejecutar el segmentador con ONNX Runtime sin PyTorch.

Su relevancia es acotada pero específica: cubre la fase de detección de líneas en un pipeline de OCR de manuscritos con licencia Apache-2.0 y fuentes de entrenamiento con licencias verificadas (CC BY 4.0 y dominio público), lo que facilita su reutilización comercial en un ecosistema donde buena parte de los recursos de hebreo manuscrito tienen restricciones no comerciales. No obstante, se trata de un modelo incipiente (0 descargas, 0 likes en el momento de la consulta) y con una representación del hebreo muy limitada en entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kraken 7.2 `blla` (especificación VGSL por defecto); red de segmentación de líneas con 4 mapas de calor de salida |
| Parámetros totales | ~1,3 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para segmentación de página); entrada ONNX con altura y anchura dinámicas, escalada a altura 1800 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles en la metadata; el autor indica hebreo entre los tags, pero solo 13 páginas de entrenamiento son hebreas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Kraken 7.2, 5.054.440 bytes) y ONNX (opset 17, entrada `image` 1x3xHxW, salida `maps` 1/4 de la resolución) |
| Librería | kraken |
| Tamaño del repositorio | 0,0 GB |
| Clases de salida | una clase de línea (`default`) y una clase de región (`paragraph`); líneas base sin tipo manuscrito/impreso |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `blla` de Kraken 7.2 con la especificación VGSL por defecto, con unos 1,3 M de parámetros. Produce cuatro mapas de calor a un cuarto de la resolución de entrada: separador de inicio, separador de fin, línea base y región de párrafo. En el flujo nativo de Kraken, el modelo devuelve líneas base y clases, y Kraken genera los polígonos de línea en la inferencia. La exportación ONNX mantiene la misma red, con entrada de altura 1800 y anchura dinámica, tinta en valor alto, y permite ejecutar la segmentación con ONNX Runtime sin PyTorch; el postprocesado de líneas base y polígonos es el de Kraken (Apache-2.0), incluido en el código de heocr.

El entrenamiento se realizó desde cero con `ketos segtrain` sobre un RTX 4090, con AdamW, tasa de aprendizaje 2e-4, 1.000 pasos de calentamiento y esquema coseno hasta 2e-5, aumento de datos activado y semilla 20261213. Se detuvo por límite de tiempo tras 20 épocas completas y el checkpoint final se seleccionó por recall de líneas base y, en segundo lugar, por F1, sobre una porción reservada de las fuentes de entrenamiento. Los datos provienen únicamente de splits TRAIN con licencia comprobada: Pinkas (ICDAR 2019, 15 páginas: 13 de entrenamiento y 2 de validación), ICDAR 2019 cBAD (736 páginas: 699 + 37) y Burchards Dekret Digital (1.444 páginas: 1.372 + 72, manuscritos B, M1 y M2). Las páginas de Pinkas se repiten 8 veces por época, al ser la única fuente en hebreo; su PAGE XML no tenía líneas base y estas se derivaron de los polígonos de línea y de un perfil de tinta. Se eliminó todo el texto de los PAGE XML de entrenamiento, se convirtieron las anotaciones al formato de línea base de Kraken y las páginas a escala de grises. No se usó ninguna fuente no comercial (Muharaf, BiblIA, HHD/matan).

## Capacidades

- Detección de líneas de texto en páginas manuscritas y de manuscritos, con salida de líneas base y polígonos de línea construidos por Kraken.
- Segmentación de regiones de párrafo (clase `paragraph`).
- Salida de líneas con una única clase (`default`); no distingue entre línea manuscrita e impresa.
- Ejecución en dos backends: pesos nativos de Kraken 7.2 (`kraken.tasks.SegmentationTaskModel.load_model`) y ONNX Runtime (sin dependencia de PyTorch).
- Integración directa con la herramienta heocr: descarga automática la primera vez que se necesita (`pip install "heocr[handwriting]"`) o mediante `heocr --download-model heocr-seg-handwriting-v1`.
- Capacidad multilingüe: no disponible; el entrenamiento incluye mayoritariamente fuentes no hebreas y solo 13 páginas hebreas.
- No ofrece generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente: es un componente exclusivamente de análisis de layout y detección de líneas.

## Casos de uso

- Digitalización de manuscritos latinos medievales: el modelo segmenta páginas del corpus Burchards Dekret (fuente mayoritaria del entrenamiento) y entrega líneas base y regiones de párrafo listas para un OCR posterior. Es adecuado porque la distribución de esas páginas está representada con 1.444 páginas en entrenamiento y validación.
- Preprocesado de corpus históricos en pipelines de investigación: al integrarse en Kraken o en heocr, permite aplicar el segmentador antes de un modelo de reconocimiento de texto, con salida en el formato de línea base estándar de Kraken que alimenta `ketos` o transcripción con modelos de reconocimiento.
- Despliegue ligero en entornos sin PyTorch: la exportación ONNX (opset 17, 4 mapas de salida) permite ejecutar la segmentación con ONNX Runtime en servidores o contenedores donde instalar el stack de PyTorch no es viable, manteniendo el postprocesado de polígonos de Kraken.
- Procesado por lotes de colecciones de archivo: con ~1,3 M de parámetros y una entrada escalada a altura 1800, el coste computacional por página es bajo en GPU de consumo, lo que facilita segmentar lotes grandes de páginas en una única RTX 4090 o en GPUs menores.
- Prototipado de OCR hebreo con requisitos de licencia permisiva: al estar bajo Apache-2.0 y entrenado solo con fuentes CC BY 4.0 y de dominio público, puede incorporarse a productos comerciales donde las fuentes no comerciales (Muharaf, BiblIA, HHD/matan) quedarían descartadas. Debe esperarse un rendimiento desigual en hebreo, dado el escaso volumen de entrenamiento en ese idioma.
- Segmentación de regiones de párrafo para herramientas de anotación: la clase `paragraph` permite generar automáticamente anotaciones preliminares de región que después se revisan en herramientas de etiquetado tipo eScriptorium, acelerando la creación de nuevos corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente una validación sobre una porción reservada de las fuentes de entrenamiento (111 páginas nunca vistas: 37 de cBAD, 72 de Burchards Dekret y 2 de Pinkas), medida con `ketos segtest` y que el propio autor califica de no ser un benchmark:

| Métrica | Valor |
|---|---|
| Precisión de línea base | 0,951 |
| Recall de línea base | 0,952 |
| F1 de línea base | 0,944 |
| Páginas de validación | 111 (cBAD 37, Burchards Dekret 72, Pinkas 2) |

El autor advierte explícitamente que dos páginas de Pinkas son insuficientes para extraer conclusiones sobre páginas hebreas en general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1,3 M de parámetros y pesos de 5.054.440 bytes, el modelo cabe holgadamente en cualquier GPU de consumo. La restricción real de memoria proviene de la imagen de entrada escalada a altura 1800 con anchura dinámica.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090; para inferencia son suficientes GPUs de consumo (RTX 4090 y modelos similares o inferiores). No se especifican requisitos para A100 o H100, pero son innecesarios para un modelo de este tamaño.
- Cabe en consumer GPU: sí, con amplio margen en términos de parámetros; el consumo dependerá de la resolución de página procesada.
- Opciones de despliegue: Kraken 7.2 (`kraken.tasks.SegmentationTaskModel.load_model`), la herramienta heocr con segmentador `kraken-own`, y ONNX Runtime mediante `heocr-seg-handwriting-v1.onnx`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR/heocr-seg-handwriting | ~1,3 M | Imagen con altura 1800 y anchura dinámica; salida de 4 mapas | F1 de línea base 0,944 en 111 páginas de validación internas | Apache-2.0 | safetensors (Kraken 7.2) y ONNX, en Hugging Face |
| Segmentador `blla` incluido en Kraken | no disponible | Flujo nativo de Kraken | no disponible en la información proporcionada | Apache-2.0 (Kraken) | Incluido con Kraken |
| Otros segmentadores de layout para manuscritos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada datos de rendimiento de los modelos comparables, por lo que la comparación cuantitativa queda limitada al dato de validación interna del modelo descrito. El autor señala que este modelo no se inicializó a partir de los pesos `blla` de Kraken, lo que lo convierte en un punto de comparación distinto frente al segmentador por defecto.

## Limitaciones y advertencias

- Solo 13 páginas de entrenamiento son hebreas (un único libro de cuentas), por lo que cabe esperar resultados desiguales en otras escrituras manuales hebreas y otras maquetaciones.
- La validación en hebreo se limita a 2 páginas de Pinkas; el autor indica que no permite concluir nada sobre páginas hebreas en general.
- El tipo de línea no se etiqueta como manuscrito o impreso: todas las líneas salen como clase `default`.
- Riesgo de alucinación de líneas base en maquetaciones no representadas en las fuentes de entrenamiento (Pinkas, cBAD, Burchards Dekret); no se han publicado evaluaciones fuera de esas fuentes.
- Los conjuntos de datos de entrenamiento proceden mayoritariamente de fuentes no hebreas (736 páginas de cBAD y 1.444 de Burchards Dekret frente a 15 de Pinkas), lo que sesga el modelo hacia ese tipo de páginas.
- Licencia Apache-2.0 para el modelo; las fuentes de entrenamiento usadas son CC BY 4.0 y dominio público, pero cualquier redistribución de datos derivados debe respetar los créditos y avisos de `NOTICE` y `LICENSE` indicados por el autor.
- La exportación ONNX no incluye el postprocesado de líneas base y polígonos, que es el de Kraken (Apache-2.0) y está incluido en heocr.
- Modelo con volumen de descargas e interacciones nulo en el momento de la consulta; no hay evidencia externa de uso en producción.
- No se han publicado cuantizaciones ni versiones de menor precisión; el formato ONNX tiene altura y anchura dinámicas, lo que puede elevar el tiempo de inferencia en páginas de gran resolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-seg-handwriting
- Proyecto heocr: https://github.com/HeOCR/heocr
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana; ICDAR 2019): https://zenodo.org/records/3569694
- Dataset ICDAR 2019 cBAD (Diem, Kleber, Gatos): https://zenodo.org/records/3568023
- Dataset Burchards Dekret Digital (Schönhardt et al.): https://zenodo.org/records/10882817
