# LazyRig/Qwen-Image-2.1-int8-ov

## Resumen

Qwen-Image-2.1-int8-ov es una exportación a OpenVINO IR con cuantización INT8 weight-only del checkpoint base Qwen-Image-2.1 de Qwen, realizada por el usuario LazyRig. Se trata de un modelo de generación de imágenes a partir de texto y de edición de imágenes de referencia, no de la variante Turbo de ocho pasos, y no se le ha aplicado ningún afinado adicional. El repositorio ocupa 23,2 GB y está pensado para ejecutarse en el runtime OpenVINO a través de LazyRig Server.

El modelo resuelve la necesidad de desplegar un generador de imágenes grande en hardware Intel con compresión de pesos que reduce el espacio en disco y la memoria frente al checkpoint original en mayor precisión. La cuantización asimétrica INT8 por canal se aplica sobre los pesos elegibles mediante Optimum Intel y NNCF, de modo que el formato resultante es directamente consumible por OpenVINO.

Su relevancia es limitada pero específica: permite probar y evaluar Qwen-Image-2.1 en entornos OpenVINO sin partir del checkpoint completo, con soporte declarado para edición con múltiples imágenes de referencia en versiones recientes del runtime. La licencia es Qwen Research, restringida a investigación y evaluación salvo licencia comercial separada de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen-Image-2.1; no se detalla en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 weight-only, asimétrica, por canal, sobre pesos elegibles |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License (uso comercial requiere licencia separada de Qwen) |
| Formato de pesos | OpenVINO IR (exportado con Optimum Intel y NNCF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen-Image-2.1: no se indica si es un transformer de difusión, un modelo híbrido ni el número de parámetros. Lo que sí se especifica es el proceso de conversión: se parte del checkpoint oficial Qwen-Image-2.1 (revisión 790c92633540aa0cb11d9abf19eb46d861714758) y se exporta a OpenVINO IR aplicando compresión de pesos asimétrica INT8 por canal sobre los pesos elegibles, usando Optimum Intel con NNCF. No hubo afinado adicional.

La model card advierte explícitamente de que INT8 describe la compresión de los pesos almacenados, no la precisión de todas las operaciones o tensores. El modelo es la versión base, no la variante Turbo de ocho pasos, y LazyRig inicia los registros del modelo base con 40 pasos de denoising y 2048 × 2048 para salida cuadrada.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Edición de imágenes con imágenes de referencia, incluyendo edición con dos o más referencias en builds de GenAI 2026.5.1.0.dev20261116 o posteriores compatibles.
- Producción de una imagen RGB por cada operación de edición.
- Ordenación explícita de referencias (Picture 1, Picture 2, etc.) para edición multi-imagen.
- Configuración de pasos de denoising (valor inicial de 40 en LazyRig para el modelo base) y resolución cuadrada de hasta 2048 × 2048.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de Qwen-Image-2.1 en hardware Intel: el formato OpenVINO IR permite cargar el modelo en el runtime de OpenVINO sin convertir el checkpoint original, útil para pruebas de calidad y latencia antes de decidir un despliegue.
- Prototipado de generación text-to-image en local: con LazyRig Server se importa directamente desde Hugging Face y se generan imágenes cuadradas de hasta 2048 × 2048 con 40 pasos de denoising.
- Edición de imágenes con múltiples referencias: el modelo admite dos o más imágenes de referencia ordenadas, lo que permite composiciones y ediciones guiadas por varias fuentes en un flujo de trabajo de diseño.
- Integración en herramientas de diseño asistido: al devolver una imagen RGB por edición y aceptar referencias ordenadas, encaja en interfaces donde el usuario encadena ediciones sucesivas.
- Investigación académica sobre cuantización de modelos de difusión: al ser una exportación INT8 weight-only documentada, sirve para estudiar el impacto de la compresión por canal en la calidad de generación.
- Despliegue en entornos con memoria limitada: la compresión INT8 reduce el espacio en disco (23,2 GB en el repositorio) frente al checkpoint sin cuantizar, facilitando pruebas en máquinas con menos VRAM.
- Banco de pruebas de compatibilidad de runtime: útil para validar versiones de OpenVINO, Tokenizers y GenAI en pipelines de generación y edición de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 23,2 GB en disco con pesos INT8, por lo que la memoria necesaria será del orden de decenas de GB, dependiendo de la resolución y de las imágenes de referencia.
- GPU recomendadas: no se especifican. El formato OpenVINO está orientado a hardware Intel (CPU, iGPU y GPU Intel), aunque la model card no detalla modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; no se indica en la documentación.
- Opciones de despliegue: LazyRig Server (importación desde URL de Hugging Face o añadiendo una carpeta local con `model_index.json`), runtime OpenVINO con GenAI 2026.5.1.0.dev20261116 o posterior para edición multi-imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-int8-ov (este) | No disponible | No disponible | Sin benchmarks publicados | Qwen Research (comercial con licencia aparte) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | No disponible | Qwen Research | Checkpoint oficial en Hugging Face |
| Variante Turbo de ocho pasos de Qwen-Image-2.1 | No disponible | No disponible | No disponible | Qwen Research | Mencionada en la model card, sin enlace directo |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License; el uso comercial requiere una licencia separada de Qwen. La model card lo indica de forma explícita.
- No es una versión oficial de Qwen: es una exportación de LazyRig, con atribución y detalles de conversión en el archivo NOTICE.
- La cuantización INT8 afecta solo a los pesos almacenados; algunas operaciones y tensores pueden ejecutarse en mayor precisión, por lo que el rendimiento no es equivalente a un modelo entrenado en INT8.
- No es la variante Turbo: requiere más pasos de denoising (40 por defecto en LazyRig) y, por tanto, más tiempo de inferencia.
- La edición con dos o más imágenes de referencia exige builds concretos de GenAI (2026.5.1.0.dev20261116 o posterior) con versiones compatibles de OpenVINO y Tokenizers; el número de referencias que caben depende del tamaño de las imágenes y de la memoria disponible.
- Riesgo de sesgos y alucinaciones visuales: no se documenta en la model card, pero es inherente a los modelos de generación de imágenes; no hay evaluación publicada.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento con prompts en castellano.
- Repositorio sin descargas ni likes en el momento de la consulta (creado el 2026-12-24), lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LazyRig/Qwen-Image-2.1-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/tree/790c92633540aa0cb11d9abf19eb46d861714758
- Licencia: https://huggingface.co/LazyRig/Qwen-Image-2.1-int8-ov/blob/main/LICENSE
- NOTICE: https://huggingface.co/LazyRig/Qwen-Image-2.1-int8-ov/blob/main/NOTICE
- LazyRig Server: https://github.com/LazyRig/lazyrig-server
- Guía de runtime (edición multi-imagen): https://github.com/LazyRig/lazyrig-server/blob/ef7bc2d/docs/RUNTIME-UPDATES.md#qwen-image-21-multi-image-editing
