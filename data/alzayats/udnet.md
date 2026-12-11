# Alzayats/UDnet

## Resumen

UDnet es una familia de modelos de mejora de imágenes subacuáticas (underwater image enhancement) publicada por Alzayat Saleh y colaboradores (Universidad James Cook, con Marcus Sheaves, Dean Jerry y Mostafa Rahimi Azghadi) y asociada al artículo *Adaptive deep learning framework for robust unsupervised underwater image enhancement* en Expert Systems with Applications (2025). El modelo corrige dominantes de color y mejora el contraste de fotografías tomadas bajo el agua, preservando la resolución de entrada.

La versión V1 es plenamente no supervisada: se entrenó sin imágenes de referencia y consta de solo 1,4 M de parámetros (pesos de 5,6 MB), por lo que puede ejecutarse en CPU. La V2 moderniza el diseño original (un VAE condicional con modulación de características latentes) incorporando bloques NAFNet y entrenamiento con pares de imágenes de los conjuntos UIEB y LSUI, alcanzando 12,8 M de parámetros (10,9 M en inferencia) y un mejor rendimiento en corrección de color y neblina.

Es relevante para investigación en visión por computador aplicada a entornos marinos, monitorización de arrecifes, inspección subacuática y preprocesado de imágenes para tareas posteriores de segmentación o detección. No es un modelo de lenguaje: la ficha adapta la estructura a un modelo image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V1: VAE condicional con modulación de características latentes (diseño del paper). V2: mismo esquema con bloques NAFNet. Preview V2: U-Net NAFNet |
| Parametros totales | V1: 1,4 M. V2: 12,8 M (10,9 M en inferencia). Preview V2: 29 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); preserva la resolución de entrada |
| Tipos de cuantizacion | No disponible; pesos en float16 para V2 y state_dict PyTorch para V1 |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch `state_dict`; V2 incluye `{'state_dict', 'config'}`) |

## Arquitectura y entrenamiento

La V1 sigue el diseño descrito en el paper: un marco de autoencoder variacional condicional con modulación de características latentes, entrenado de forma completamente no supervisada, sin imágenes de referencia ni pares de entrada/salida. Esta aproximación permite aprender la distribución de imágenes subacuáticas y corregir dominantes de color sin depender de datasets etiquetados, lo que es relevante dada la escasez de pares reales en este dominio.

La V2 mantiene el esquema de VAE condicional pero sustituye los bloques internos por NAFNet y se entrena con pares de imágenes de los splits de entrenamiento de UIEB y LSUI. Según la model card, V2 es aproximadamente 1,9 veces más rápida que la preview de 29 M de parámetros. No se especifican en la información disponible el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplica a este tipo de modelo). La opción `--ai` añade un pase de Real-ESRGAN para nitidez y reescalado, que puede inventar textura fina.

## Capacidades

- Corrección de dominantes de color (color cast) en imágenes subacuáticas.
- Mejora de contraste y reducción de neblina (haze) en escenas subacuáticas.
- Preservación de la resolución de entrada en la inferencia.
- Procesamiento por lotes de directorios de imágenes mediante `Inference.py`.
- Ejecución en CPU con V1 (1,4 M de parámetros) y en GPU recomendada para V2.
- Pase opcional de superresolución y nitidez con Real-ESRGAN (`--ai`, con factor 2x).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Preprocesado para pipelines de visión subacuática: usar UDnet V2 como etapa previa a segmentación, detección de peces o corales, mejorando la señal de color antes de modelos aguas abajo.
- Monitorización de arrecifes: procesar lotes de imágenes de cámaras fijas para análisis de salud del arrecife, donde la corrección de color facilita la comparación temporal.
- Inspección de infraestructura subacuática: mejorar imágenes de tuberías, cascos o estructuras para revisión visual por operarios o modelos de detección de defectos.
- Investigación en biología marina: normalizar el color de muestras fotografiadas a distintas profundidades para análisis comparativos.
- Restauración de archivos fotográficos subacuáticos: aplicar V1 (no supervisado, ligero) para lotes grandes en CPU y V2 para resultados de mayor calidad.
- Generación de material divulgativo: usar V2 con `--ai` para obtener imágenes más nítidas destinadas a visualización, evitando su uso en medición por la posible invención de textura.
- Docencia y reproducción de resultados: ejecutar el código del repositorio y los pesos archivados (preview V2) para replicar experimentos del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de métricas (PSNR, SSIM, UIQM, etc.) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- V1: 1,4 M de parámetros y pesos de 5,6 MB; puede ejecutarse íntegramente en CPU con requisitos de memoria muy bajos.
- V2: 12,8 M de parámetros y pesos de 26 MB; recomendada GPU, aunque por tamaño puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 o superiores) según memoria disponible.
- Preview V2: 29 M de parámetros y pesos de 59 MB; V2 es aproximadamente 1,9 veces más rápida.
- Despliegue: script `Inference.py` del repositorio oficial con PyTorch; opción `--ai` requiere Real-ESRGAN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de mejora de imágenes subacuáticas ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica que ambas versiones están pensadas para uso en investigación.
- El pase `--ai` (Real-ESRGAN) puede inventar textura fina; no debe usarse para medición.
- V1 es no supervisado y puede ser menos preciso en corrección de color y neblina que V2, entrenado con pares de UIEB y LSUI.
- No hay datos publicados de sesgos, tasas de alucinación (no aplica en el sentido de texto) ni evaluación cuantitativa en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (UIEB, LSUI) y de Real-ESRGAN si se usa la opción `--ai`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la validación por la comunidad es aún limitada.
- No se especifican limitaciones de resolución máxima ni comportamiento en dominios distintos al subacuático.

## Enlaces

- Hugging Face: https://huggingface.co/Alzayats/UDnet
- Código: https://github.com/alzayats/UDnet
- Paper: https://www.sciencedirect.com/science/article/pii/S0957417424031816
- Galería: https://alzayats.github.io/UDnet/
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
