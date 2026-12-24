# ai-journey-india/akshar-cnn

## Resumen

Akshar CNN es un clasificador de imágenes convolutional de pequeno tamano (293.710 parámetros, 1,18 MB) desarrollado por Raj y Bhavesh Patil dentro del proyecto ai-journey-india. Su tarea es reconocer una única consonante o dígito escrito a mano en devanagari a partir de una imagen en escala de grises de 32 x 32 píxeles. Devuelve una puntuación sobre 46 clases: 36 consonantes (de क a ज्ञ) y 10 dígitos (de ० a ९).

El modelo se publica como referencia didáctica para el proyecto Akshar, cuyo propósito declarado es ayudar a un docente a revisar fichas de caligrafía letra a letra, y como contraparte "desafiante" frente a una linea base de tipo MLP implementada en NumPy (akshar-mlp-numpy). Esta ligado al espacio de demostración Akshar en Hugging Face Spaces, y su relevancia radica más en su papel pedagógico y comparativo que en su rendimiento en tareas de producción.

Entrena sobre el UCI Devanagari Handwritten Character Dataset con 68.987 imágenes de entrenamiento y se evalúa sobre el conjunto de test original de 13.800 imágenes, donde declara una exactitud del 99,48% y Macro-F1 de 0,9948. El contexto de uso es estrictamente acotado: una imagen, una letra, sin colocación en página ni identificación de caracteres en texto continuo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: tres bloques de dos convoluciones 3x3 (32, 64 y 128 filtros) con batch norm, average pooling global y una capa linear final de 46 clases |
| Parámetros totales | 293.710 según los metadatos del Hub (292.814 citados en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen de 32 x 32 píxeles, sin concepto de contexto textual) |
| Tipos de cuantización | No disponible (pesos en fp16 durante entrenamiento; no se declaran planes de cuantización) |
| Idiomas soportados | Hindi (devanagari) castigado: consonantes y dígitos devanagari |
| Licencia | MIT |
| Formato de pesos | Safetensors (archivo model.safetensors con metadatos de lista de caracteres); librería PyTorch |

## Arquitectura y entrenamiento

La red tiene tres bloques convolucionales, cada uno con dos convoluciones 3x3 y normalización por lotes, con 32, 64 y 128 filtros respectivamente. Tras ellos aplica un average pooling global y una capa linear que emite 46 puntuaciones. La entrada es una imagen gris de 32 x 32, de 0 (papel) a 1 (tinta), con la letra centrada y su lado mayor ocupando 28 píxeles. Los pesos se guardan en `model.safetensors` y los metadatos del archivo contienen la lista ordenada de caracteres.

El conjunto de entrenamiento es el UCI Devanagari Handwritten Character Dataset de Shailesh Acharya y Prashnna Gyawali (2015, doi:10.24432/C5XS53), con licencia CC BY 4.0, re-recortado, reescalado y recentrado por los autores. Se usan 68.987 imágenes de entrenamiento (1.487 a 1.500 por clase), 9.200 de validación (200 por clase) y 13.800 de test tomadas del test original de los autores (300 por clase); se descartaron 13 imágenes de entrenamiento idénticas a alguna de validación o test. No se declara uso de RLHF, DPO ni ajuste por preferencias, algo razonable para un clasificador de imágenes.

El entrenamiento se realizó en una GPU de portátil RTX 3050 Ti con 4 GB de VRAM, en fp16, con batch de 256 y AdamW con one-cycle (pico 2e-3), durante aproximadamente 9 minutos; se guardó la época 16 de 20 por parada temprana sobre exactitud de validación. De aumento de datos se aplicó rotación hasta 10 grados, desplazamiento hasta 2 píxeles y zoom hasta 10%, y explícitamente sin volcados horizontales porque una letra espejada cambia de forma.

## Capacidades

- Clasificación de una sola consonante o dígito devanagari en una imagen de 32 x 32 píxeles en escala de grises; salida de 46 probabilidades.
- Detección interna de letras en la página no soportada: el modelo asume que la imagen ya está recortada y centrada.
- No es un modelo generativo ni un modelo de lenguaje; no soporta tool calling, function calling, agentes, modos de "pensamiento" ni razonamiento multi-paso.
- Capacidades multilingües limitadas al alfabeto devanagari (hindi) que cubre el dataset; no tiene vocales ni matras.
- No incorpora visión general, OCR de palabras ni análisis de componentes de página; solo una letra por imagen.

## Casos de uso

- Revisión pedagógica de fichas de caligrafía: el modelo clasifica una letra recortada de la ficha y devuelve la etiqueta más probable; un docente puede contrastarla con la esperada, manteniendo la decisión final en manos humanas. Encaja por su precisión declarada (99,48% en el test del dataset) y su baja exigencia computacional.
- Herramienta educativa para aprender CNN: el repositorio `ai-journey` y el espacio de demostración sirven para mostrar entrenamiento, evaluación y comparación contra una linea base MLP en un caso realista y pequeño.
- Prototipado de OCR de devanagari en encadenamientos previos: podría usarse como clasificador de recortes ya segmentados en un pipeline propio de OCR que haga la detección y el recorte fuera del modelo.
- Aplicación web local o en navegador: la demo pública procesa la imagen en el navegador; con 1,18 MB de pesos es viable ejecutar el clasificador en dispositivos modestos.
- Banco de pruebas para medir generalización de modelos pequeños: la comparación CNN frente a MLP en el mismo test con etiquetas conocidas sirve como referencia para experimentos de arquitectura y aumento de datos.
- Filtrado rápido en procesos de anotación: preetiquetado de recortes de caracteres para revisión humana en tareas de creación de datasets de escritura manual devanagari, con la advertencia de que no cubre vocales ni matras.
- Validación de recortes y normalización: al estar pensado para una letra centrada y con lado mayor de 28 píxeles, puede servir como referencia para calibrar pasos de preprocesado en proyectos de visión aplicados a escritura india.

## Benchmarks y rendimiento

Los datos disponibles comparan el modelo con su linea base MLP sobre el mismo conjunto de test de 13.800 imágenes. La latencia se mide sobre una imagen de 1000 x 1000 en una CPU de portátil (8 núcleos, 16 hilos), incluyendo decodificación y preprocesado.

| Modelo | Exactitud | Macro-F1 | Peor clase | Latencia CPU p95 |
|---|---|---|---|---|
| Akshar CNN | 99,48% | 0,9948 | 97,3% (ब) | 29,6 ms |
| Linea base MLP | 95,20% | 0,9520 | 89,3% (ध) | 24,0 ms |

Error más frecuente: confusiones entre formas parecidas (ब leído como व, ध como घ, द como ढ). La model card señala además que parte de las etiquetas de test les parecen incorrectas, por lo que el último medio punto porcentual no debe tomarse al pie de la letra. No hay resultados publicados frente a otros modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB de pesos en fp16; con overhead de PyTorch cabe en menos de 100 MB, manejable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; sirve cualquier tarjeta, desde la propia RTX 3050 Ti (4 GB) usada en entrenamiento hasta A100, H100 o RTX 4090 si se integra en un servicio.
- Cabe en cualquier GPU de consumo, incluso integradas, y en ejecución puramente en CPU.
- Opciones de despliegue: PyTorch (modelo nativo), exportación a ONNX o TorchScript para servicios; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 29,6 ms p95 en CPU en la prueba de portátil indicada; no se proporcionan métricas de throughput ni latencia en GPU. Es esperable que en GPU el coste dominante sea el preprocesado de la imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Exactitud en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akshar CNN | 292.814 | CNN (3 bloques convolucionales) | 99,48% | MIT | Hugging Face (ai-journey-india/akshar-cnn) |
| akshar-mlp-numpy | No disponible | MLP en NumPy | 95,20% | No disponible | Hugging Face (ai-journey-india/akshar-mlp-numpy) |
| Otros clasificadores de devanagari | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa documentada es la linea base del mismo proyecto, que queda por detrás en exactitud, Macro-F1 y peor clase, a cambio de una latencia ligeramente menor (24,0 ms frente a 29,6 ms en CPU). No se han localizado otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No reconoce vocales ni matras: el dataset no las contiene. Ante un carácter como अ o कि el modelo devolverá igualmente una de sus 46 clases, a veces con alta confianza.
- Una sola letra por imagen y sin localización: no detecta caracteres en una página, no lee palabras, formularios ni documentos.
- Sesgo desconocido en la autoría de las letras: la model card indica que no se describen edades, regiones ni si hay menores entre los autores de las muestras; la misma persona puede aparecer en entrenamiento y test, por lo que la exactitud esperable con escritura nueva será menor.
- Fotos de móvil sin evaluar: el test usa imágenes limpias y pre-recortadas; sombras, renglones y lápiz tenue aumentan los errores.
- Calidad de etiquetas cuestionada por los propios autores en parte del test, por lo que el 99,48% debe interpretarse con cautela.
- Confianza calibrada de forma imperfecta: en la demo se avisa cuando la confianza es inferior al 95%, pero 13 de los 72 errores de test tuvieron más confianza.
- Uso ético: no debe usarse para calificar, testar o clasificar niños ni para tomar decisiones sobre personas. La model card recomienda recortar a la letra, excluir nombres y rostros, y no conservar las imágenes.
- Licencia MIT, permisiva para uso comercial, aunque no se declaran garantías ni condiciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/akshar-cnn
- Modelo baseline (MLP en NumPy): https://huggingface.co/ai-journey-india/akshar-mlp-numpy
- Demo Akshar: https://huggingface.co/spaces/ai-journey-india/akshar
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey
- Dataset original: https://archive.ics.uci.edu/dataset/389/devanagari+handwritten+character+dataset
- DOI del dataset: https://doi.org/10.24432/C5XS53
