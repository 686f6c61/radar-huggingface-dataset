# alspinu/clearcut-birefnet-lite-mobile

## Resumen

ClearCut BiRefNet-lite mobile es una reexportación en ONNX del modelo BiRefNet_lite (ZhengPeng7) orientada a la eliminación de fondo en dispositivos móviles. El modelo original es una red de segmentación dicotómica de alta resolución (DIS) desarrollada por Peng Zheng y colaboradores, publicada en CAAI Artificial Intelligence Research (2024). Esta versión, mantenida por alspinu, conserva exactamente los pesos originales y modifica únicamente la forma de ejecutar el grafo para reducir el pico de memoria.

La motivación principal es la huella de memoria: el ONNX publicado originalmente requiere alrededor de 9 GB de pico, mientras que esta reexportación se queda en torno a 1 GB con ONNX Runtime en CPU a 1024×1024. El fichero pesa 80.353.891 bytes (unos 80 MB) y el repositorio completo ocupa 0,1 GB. La entrada es una imagen RGB de 1024×1024 normalizada con media y desviación estándar de ImageNet, y la salida es un mapa de probabilidad de primer plano con sigmoide ya aplicada.

El modelo está pensado para ejecutarse íntegramente en el teléfono, sin subir fotos a ningún servidor. La licencia es MIT, heredada de BiRefNet, lo que permite uso comercial sin restricciones adicionales más allá de conservar el aviso de copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (segmentación dicotómica de alta resolución con referencias bilaterales), exportada a ONNX |
| Parametros totales | no disponible (el fichero ONNX pesa 80.353.891 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1024×1024 píxeles) |
| Tipos de cuantizacion | Pesos de convolución en int8 por canal de salida; pesos de MatMul en fp16; constantes plegadas en tiempo de exportación |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

BiRefNet es una arquitectura de segmentación de imagen binaria de alta resolución que combina un backbone de extracción de características con módulos de referencia bilateral, diseñados para refinar los bordes de los objetos segmentados. El modelo original se entrenó para la tarea de segmentación dicotómica de imágenes (DIS), que separa el objeto principal del fondo con alta precisión en los contornos. En esta reexportación no se ha realizado ningún entrenamiento adicional: los pesos son los de BiRefNet_lite.

Las modificaciones introducidas por alspinu son puramente de grafo y de representación numérica, y son matemáticamente equivalentes al modelo original (diferencia máxima de aproximadamente 1e-9 frente a PyTorch con entrada aleatoria). En concreto: las convoluciones deformables se calculan tap a tap mediante GridSample más una convolución 1×1, en lugar de materializar las K×K muestras a la vez; la concatenación del módulo ASPP y la cabeza a resolución completa se reescriben como sumas y proyecciones equivalentes; y las constantes se pliegan en tiempo de exportación. La diferencia absoluta media frente a la exportación en fp32 es de 0,0003.

## Capacidades

- Segmentación de primer plano y eliminación de fondo sobre imágenes RGB de 1024×1024.
- Salida de mapa de probabilidad de primer plano en float32 con sigmoide aplicada, lista para umbralizar o componer como máscara alfa.
- Ejecución en dispositivo (on-device) con ONNX Runtime 1.28 en CPU, sin dependencia de GPU ni de red.
- Inferencia determinista con entrada de tamaño fijo; no soporta resolución variable sin reescalado previo.
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es un modelo exclusivamente de visión.

## Casos de uso

- Eliminación de fondo en aplicaciones móviles: el modelo se integra en el pipeline de la app (ClearCut AI lo usa en su modo de calidad "Best") y produce una máscara alfa en el propio teléfono, evitando subir fotos a servidores y cumpliendo requisitos de privacidad.
- Procesado por lotes en el dispositivo para apps de edición fotográfica: al caber en torno a 1 GB de pico en CPU, puede ejecutarse en segundo plano en teléfonos de gama media sin provocar cierres por memoria.
- Generación de máscaras para composición y cambio de fondo en tiempo de captura: la salida de 1024×1024 permite recortar sujetos con bordes finos (pelo, ropa) y componer sobre un fondo nuevo.
- Automatización de catálogos de producto: recortar imágenes de producto sobre fondo blanco para fichas de e-commerce, ejecutando el modelo en un servidor pequeño con ONNX Runtime CPU sin necesidad de GPU.
- Segmentación previa en pipelines de visión por computador: usar la máscara de primer plano como paso de preprocesado antes de clasificación, detección o reconocimiento de objetos.
- Edición no destructiva en aplicaciones de escritorio: integrar el ONNX en una app de escritorio (por ejemplo, con ONNX Runtime) para ofrecer recorte de sujeto sin conexión y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/pico de memoria: aproximadamente 1 GB de pico con ONNX Runtime en CPU a 1024×1024 (frente a unos 9 GB del ONNX publicado originalmente).
- GPU recomendadas: no se especifican; el modelo está optimizado para ejecución en CPU. Al ser un ONNX estándar (opset 17), puede ejecutarse en GPU con los proveedores de ejecución de ONNX Runtime, aunque no hay datos de rendimiento publicados para ese caso.
- Cabe en GPU de consumo: sí, por tamaño (80 MB de pesos), aunque la documentación no aporta cifras de VRAM ni de latencia en GPU.
- Opciones de despliegue: ONNX Runtime 1.28 en CPU (configuración recomendada por el autor). Es obligatorio establecer `optimization.disable_specified_optimizers=ConstantFolding`, porque el plegado de constantes propio de ORT reordena la ejecución y aumenta el pico de memoria. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClearCut BiRefNet-lite mobile (este) | no disponible (ONNX de 80 MB) | Imagen fija 1024×1024 | Sin benchmarks publicados; ~1 GB de pico en CPU | MIT | Hugging Face (alspinu/clearcut-birefnet-lite-mobile) |
| BiRefNet_lite (original) | no disponible | Imagen de alta resolución | Resultados del paper de BiRefNet (no incluidos aquí) | MIT | Hugging Face (ZhengPeng7/BiRefNet_lite) |
| BiRefNet (versión completa) | no disponible | Imagen de alta resolución | Resultados del paper de BiRefNet (no incluidos aquí) | MIT | Hugging Face (ZhengPeng7/BiRefNet) |

La diferencia clave frente al original es el consumo de memoria en inferencia (aproximadamente 1 GB frente a 9 GB), no la calidad de segmentación, ya que los pesos son idénticos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de segmentación hereda los sesgos del dataset de entrenamiento de BiRefNet, que no se detalla aquí.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la máscara puede fallar en escenas con múltiples sujetos, fondos complejos o sujetos poco contrastados; no hay datos publicados sobre tasas de error en esta exportación.
- Limitaciones de entrada: la resolución está fijada a 1024×1024; imágenes de otra relación de aspecto deben redimensionarse o rellenarse antes de la inferencia.
- Restricciones de licencia: MIT, permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright original de ZhengPeng (2024).
- Caveat de producción: es imprescindible desactivar el optimizador ConstantFolding de ONNX Runtime; de lo contrario, el pico de memoria se dispara. La diferencia numérica frente a fp32 es de 0,0003 de media absoluta, aceptable para máscaras, pero conviene validarla en el caso de uso concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alspinu/clearcut-birefnet-lite-mobile
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Código de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Paper de BiRefNet: Zheng, P., Gao, D., Fan, D.-P., Liu, L., Laaksonen, J., Ouyang, W., Sebe, N. "Bilateral Reference for High-Resolution Dichotomous Image Segmentation", CAAI Artificial Intelligence Research, vol. 3, 9150038, 2024.
