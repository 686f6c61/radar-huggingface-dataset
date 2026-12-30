# DimQ1/birefnet-lite-onnx

## Resumen

BiRefNet lite ONNX es una conversión optimizada del modelo BiRefNet lite de ZhengPeng7, orientada a la eliminación de fondos y a la segmentación de imagen en dos clases (sujeto frente a fondo). Lo publica el usuario DimQ1 en Hugging Face como un artefacto ONNX autocontenido de 91.946.011 bytes, pensado para aplicaciones de escritorio que ejecutan la inferencia en CPU local sin enviar imágenes a la nube.

La diferencia clave respecto a la exportación convencional de BiRefNet lite no está en los pesos, sino en la representación del grafo: la exportación estándar desenrolla cada convolución deformable en decenas de nodos y consume 6-9 GB de memoria en CPU, mientras que esta versión pliega las 20 capas en nodos `DeformConv` nativos y reduce el pico a unos 1,4 GB con una velocidad aproximadamente 2,5 veces mayor.

El modelo no es una publicación oficial del proyecto BiRefNet. Es una copia derivada con licencia MIT, versionada mediante tags inmutables y hashes SHA-256 verificables, lo que facilita su fijación en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet lite (red de segmentación con convoluciones deformables, exportada a ONNX) |
| Parametros totales | no disponible (el fichero de pesos pesa 91.946.011 bytes, almacenados en float16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 1x3x1024x1024 píxeles RGB) |
| Tipos de cuantizacion | pesos en float16 con cómputo en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 19, requiere kernel CPU para `DeformConv`) |

## Arquitectura y entrenamiento

BiRefNet lite es un modelo de segmentación de imagen basado en una red con módulos de convolución deformable. El artefacto ONNX mantiene el grafo funcional completo y aplica convoluciones deformables genuinas en lugar de su desenrollado manual. La exportación convencional expande cada convolución deformable en aproximadamente cien nodos; una sola capa de 7x7 retiene cinco tensores de 822 MB. Esta versión pliega las 20 capas en un único nodo `DeformConv` cada una, con pesos almacenados en float16 y cálculo en float32.

La precisión numérica se mantiene muy cercana al original: en la imagen de prueba, 8 de 1.048.576 píxeles de la máscara cambiaron de lado. El script `slim_birefnet.py` incluido en el repositorio transforma el fichero fuente en `model.onnx` de forma determinista, byte a byte. No se ofrece información en la documentación sobre el conjunto de entrenamiento, el número de tokens o imágenes vistas, ni sobre técnicas de ajuste como RLHF o DPO; todo ello debe consultarse en el modelo base ZhengPeng7/BiRefNet_lite y en el artículo arXiv 2401.03407.

## Capacidades

- Generación de máscara binaria de primer plano (logits por píxel) a partir de una imagen RGB de 1024x1024.
- Eliminación de fondos en imágenes con fondos complejos o cargados.
- Entrada normalizada con media y desviación de ImageNet; salida float32 con logits 1x1x1024x1024 donde los valores positivos indican sujeto.
- Ejecución en CPU con memoria acotada, apta para aplicaciones de escritorio.
- Inferencia reproducible mediante ONNX Runtime 1.32 y opset 19.
- No dispone de tool calling, funciones de agente, capacidades multilingües, visión-lenguaje ni modo de razonamiento explícito.

## Casos de uso

- Eliminación de fondo en aplicaciones de escritorio: un editor de imágenes descarga el `model.onnx` y ejecuta la inferencia en local en CPU con unos 1,4 GB de memoria, sin subir fotografías a servidores externos.
- Generación de recortes para comercio electrónico: se procesan lotes de fotos de producto para obtener máscaras de sujeto que alimentan el compositing sobre fondos blancos o plantillas de catálogo.
- Herramientas de videollamada y avatares: el modelo puede aplicarse fotograma a fotograma para sustituir fondos en tiempo casi real cuando se dispone de CPU moderada y se tolera latencia de decenas de milisegundos.
- Edición de vídeo y postproducción: se extraen máscaras de primer plano por fotograma para composiciones de croma sintético en pipelines de montaje.
- Segmentación previa para modelos de visión: la máscara obtenida sirve como entrada para clasificadores, detectores o modelos de imagen-lenguaje que necesitan aislar el sujeto antes de analizarlo.
- Aplicaciones con restricciones de privacidad: al ejecutarse íntegramente en local, encaja en escenarios sanitarios, legales o corporativos donde no se permite enviar imágenes a un servicio en la nube.
- Integración en servicios web ligeros: al ser un único fichero ONNX con kernel estándar, puede servirse con ONNX Runtime en contenedores sin GPU y con memoria asignada de 2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es el cambio de 8 de 1.048.576 píxeles de máscara respecto a la exportación convencional, junto con una reducción de memoria de 6-9 GB a aproximadamente 1,4 GB en CPU y una velocidad alrededor de 2,5 veces mayor.

## Requisitos de hardware

- VRAM estimada: el artefacto está pensado para CPU y no requiere GPU; en GPU, el fichero de 91,9 MB y los tensores intermedios a 1024x1024 caben con holgura por debajo de 2 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo RTX 3060 o superiores, A100 y H100 para lotes grandes) es suficiente. En CPU funciona con unos 1,4 GB de RAM asignada.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con al menos 2 GB de VRAM, así como en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime 1.32 o superior (requiere kernel CPU para `DeformConv` y opset 19), integración directa vía `onnxruntime` en Python, C++, C# o JavaScript según plataforma. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, por tratarse de un modelo de visión y no de texto.
- Latencia y throughput: no se publican métricas concretas; la documentación indica que frente a la exportación estándar la ejecución es unas 2,5 veces más rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimQ1/birefnet-lite-onnx | no disponible (fichero de 91,9 MB) | entrada fija 1024x1024 | ~1,4 GB RAM en CPU, ~2,5x más rápido que la exportación estándar | MIT | Hugging Face, tags inmutables |
| ZhengPeng7/BiRefNet_lite | no disponible | entrada 1024x1024 | ~6-9 GB RAM en CPU con la exportación convencional | MIT | Hugging Face |
| Exportaciones ONNX estándar de BiRefNet | no disponible | entrada 1024x1024 | requiere el desenrollado de las convoluciones deformables | MIT | Repositorios de la comunidad |

No se dispone de datos suficientes para comparar con otros modelos de eliminación de fondo como U2Net o REMBG.

## Limitaciones y advertencias

- No es una publicación oficial del proyecto BiRefNet; es una copia derivada por un tercero y debe verificarse su procedencia antes de emplearla en producción.
- Requiere ONNX opset 19 y un kernel CPU específico para `DeformConv`; entornos con versiones antiguas de ONNX Runtime fallarán al cargar el modelo.
- La precisión no es idéntica a la exportación original: en la prueba publicada, 8 de 1.048.576 píxeles de máscara cambiaron de clasificación.
- Entrada fija de 1024x1024 píxeles; imágenes de otra resolución necesitan redimensionado previo, lo que puede afectar a bordes finos o sujetos muy delgados.
- No se documentan sesgos, composición del entrenamiento ni comportamiento en dominios concretos (médico, aéreo, satelital).
- Riesgo de máscaras imprecisas ante fondos muy similares al sujeto, objetos múltiples o transparencias; conviene validar cualitativamente antes de automatizar.
- Licencia MIT: permite uso comercial y modificación, pero obliga a conservar el aviso de copyright y la atribución. Se recomienda citar el artículo arXiv 2401.03407.
- Al fijar una versión, conviene usar el tag o el hash de commit y verificar el SHA-256 `396af4926ce23179518cee62077716f4b4bc04bf04315662643c3a519d7d9647`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DimQ1/birefnet-lite-onnx
- Fichero ONNX con tag: https://huggingface.co/DimQ1/birefnet-lite-onnx/resolve/v1.0.0/model.onnx
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Artículo BiRefNet: https://arxiv.org/abs/2401.03407
