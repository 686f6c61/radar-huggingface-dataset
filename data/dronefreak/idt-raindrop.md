# dronefreak/idt-raindrop

## Resumen

IDT (Image De-raining Transformer) es un modelo de restauración de imagen especializado en la eliminación de gotas de agua sobre la lente (raindrop removal) en fotografías individuales. Lo desarrollan los autores del paper "Image De-raining Transformer" publicado en IEEE TPAMI en 2022, y este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que reproduce fielmente los pesos originales del repositorio jiexiaou/IDT. El modelo resuelve un problema muy concreto: recuperar la imagen limpia cuando una cámara ha capturado gotas de lluvia adheridas al objetivo, algo habitual en fotografía exterior, vigilancia o sistemas de visión embebidos en vehículos y drones.

Técnicamente es un transformer con forma de U (encoder-decoder) de 16,42 millones de parámetros que combina en cada etapa un transformer de ventana local (ventanas de 8x8) con un transformer espacial que atiende a todo el mapa de características para capturar patrones de lluvia de largo alcance. La atención es sensible a la posición mediante multi-head self-attention con posición relativa. Trabaja exclusivamente con entradas de 128x128 píxeles, por lo que las imágenes mayores se procesan por teselas solapadas con fusión ponderada hacia el centro de cada tesela.

Es relevante ahora porque ofrece un checkpoint pequeño (0,1 GB), con licencia MIT, entrenado sobre el conjunto RainDrop (861 pares de imágenes con y sin gotas) y con una reproducibilidad verificada: el espejo mide 31,58 dB de PSNR frente a los 31,63 dB publicados, una diferencia de 0,05 dB. Es una pieza útil para pipelines de preprocesado de imagen donde se necesite limpiar artefactos de lluvia antes de tareas posteriores de detección, segmentación u OCR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDT (Image De-raining Transformer), transformer en U con atención de ventana y atención espacial |
| Parámetros totales | 16.416.463 (16,42 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija de 128x128 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch original (`net_raindrop.pth`) |

## Arquitectura y entrenamiento

IDT es un transformer con estructura de U compuesta por nueve etapas con profundidades `[3, 3, 2, 2, 1, 1, 2, 2, 3]` y cabezas de atención `[1, 2, 4, 8, 16, 16, 8, 4, 2]`, con dimensión de embedding 32, ventana de 8x8 y ratio MLP de 4,0. Cada etapa combina dos bloques: un transformer de ventana que modela la estructura local dentro de ventanas de 8x8 y un transformer espacial que atiende sobre todo el mapa de características para capturar patrones de lluvia de largo alcance. La atención es sensible a la posición mediante multi-head self-attention con posición relativa, que representa las relaciones posicionales en un espacio separado. El modelo no requiere preentrenamiento.

El entrenamiento se realizó sobre el conjunto de entrenamiento de RainDrop (DeRaindrop, AGAN-Data), compuesto por 861 pares de fotografías con y sin gotas de agua sobre la lente. No se documentan en la información disponible el número de tokens (no aplica), la composición exacta del dataset más allá de esos 861 pares, ni si hubo RLHF/DPO (no aplica a un modelo de restauración de imagen). La innovación destacable es la combinación de atención local por ventanas y atención espacial global en cada etapa, junto con el esquema de inferencia por teselas de 128x128 con solapamiento de 20 píxeles y fusión ponderada por distancia al centro de cada tesela para imágenes de mayor tamaño.

## Capacidades

- Restauración de imagen: eliminación de gotas de agua sobre la lente (raindrop removal) en fotografías RGB individuales.
- Deraining: el modelo está entrenado específicamente para artefactos de gotas de lluvia sobre el objetivo, no para lluvia atmosférica genérica.
- Procesamiento por teselas: acepta imágenes de cualquier tamaño superior a 128 píxeles mediante inferencia por parches solapados de 128x128 con fusión ponderada.
- Salida image-to-image: devuelve una imagen RGB del mismo tamaño que la entrada, con valores en el rango [0, 1] antes de cuantizar a 8 bits.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de restauración.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la restauración de imagen.

## Casos de uso

- Preprocesado en fotografía exterior: limpiar automáticamente fotografías tomadas bajo lluvia con gotas adheridas al objetivo antes de entregarlas al cliente o publicarlas, aprovechando que el modelo elimina las gotas y reconstruye la escena subyacente.
- Vigilancia y videovigilancia: aplicar el modelo como paso previo a la detección de personas u objetos en cámaras exteriores, de modo que los detectores reciban imágenes sin gotas que degraden la precisión.
- Visión embebida en vehículos y drones: limpiar fotogramas capturados por cámaras montadas en vehículos o drones con lentes expuestas a la lluvia, usando el modelo por teselas de 128x128 para encajar en presupuestos de cómputo limitados.
- OCR y lectura de matrículas en condiciones de lluvia: restaurar la imagen antes de pasarla a un motor OCR o de reconocimiento de matrículas, ya que las gotas sobre la lente generan oclusiones locales que confunden a los lectores.
- Limpieza de datasets de imagen: procesar lotes de imágenes de un dataset que contengan artefactos de gotas para homogeneizar la calidad visual antes de entrenar otros modelos de visión.
- Restauración de archivo fotográfico: recuperar fotografías antiguas o de archivo tomadas con cámaras expuestas a la lluvia, donde las gotas sobre la lente son el principal defecto.
- Integración en pipelines de mejora de imagen: usar el modelo como etapa intermedia en un pipeline de realce (denoising, superresolución, corrección de color) donde la eliminación de gotas debe preceder a otras operaciones.

## Benchmarks y rendimiento

Resultados sobre RainDrop test_a (58 pares), medidos con PSNR y SSIM sobre el canal Y de la conversión YCrCb de OpenCV:

| Modelo / medición | PSNR (dB) | SSIM |
|---|---|---|
| IDT según README oficial (AGAN-Data) | 31,63 | 0,9360 |
| IDT medido en este espejo | 31,58 | 0,9358 |
| Imágenes derained publicadas por los autores, puntuadas con el código del espejo | 31,64 | 0,9360 |

La diferencia entre el espejo y la cifra publicada es de 0,05 dB. Las salidas del espejo difieren de las imágenes publicadas por los autores en aproximadamente 1,4 niveles de gris de media, concentrados en zonas de detalle; una sola tesela de 128x128 difiere solo en torno a 0,2. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de restauración de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 16,42 M de parámetros en fp32, lo que supone unos 66 MB de pesos; con activaciones y teselas de 128x128 la huella es muy reducida, del orden de cientos de MB en fp32 y menos en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; incluso podría ejecutarse en CPU para imágenes pequeñas.
- Opciones de despliegue: el modelo se ejecuta con el código oficial del repositorio jiexiaou/IDT (que incluye las piezas de `timm` y `einops`), cargando los pesos con `safetensors` o el checkpoint `.pth` original. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de imagen de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del tamaño de la imagen (número de teselas) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | PSNR en RainDrop test_a | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDT (este espejo) | 16,42 M | 128x128 por tesela | 31,58 dB (medido) | MIT | Hugging Face, pesos safetensors y .pth |
| IDT oficial (jiexiaou/IDT) | 16,42 M | 128x128 por tesela | 31,63 dB (publicado) | MIT | GitHub oficial |
| Otros modelos de raindrop removal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de eliminación de gotas de lluvia (por ejemplo, arquitecturas GAN o CNN específicas para RainDrop) que permitan una comparación cuantitativa fiable. Se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para gotas de agua sobre la lente (raindrop), no para lluvia atmosférica genérica ni para otros artefactos como nieve, niebla o suciedad; su rendimiento fuera de ese dominio no está garantizado.
- Entrada fija de 128x128 píxeles: las imágenes mayores requieren inferencia por teselas con solapamiento, lo que puede introducir costuras o diferencias locales; el propio espejo documenta una discrepancia de 0,05 dB respecto a la cifra publicada y diferencias de unos 1,4 niveles de gris en zonas de detalle.
- Riesgo de alucinación visual: como todo modelo generativo de restauración, puede reconstruir texturas o detalles inexistentes en zonas ocluidas por gotas grandes, especialmente en regiones de alta frecuencia.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se limita a 861 pares del dataset RainDrop (AGAN-Data), por lo que el modelo puede estar sesgado hacia las condiciones de captura, escenas y tipos de gotas de ese conjunto.
- Limitaciones de idioma: no aplica, es un modelo de imagen sin procesamiento de lenguaje.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y la licencia; conviene verificar la licencia del repositorio oficial jiexiaou/IDT, de donde proceden los pesos.
- Caveat para producción: el repositorio es un espejo no oficial creado por un tercero; para uso crítico conviene contrastar con los pesos oficiales del repositorio de los autores y validar el rendimiento en el dominio concreto de aplicación.
- No se documentan variantes cuantizadas ni formatos de despliegue optimizados (ONNX, TensorRT), lo que puede limitar la integración en pipelines de producción ya existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/idt-raindrop
- Repositorio oficial del código y pesos: https://github.com/jiexiaou/IDT
- Paper (IEEE TPAMI 2022): https://ieeexplore.ieee.org/document/9798773
- Dataset RainDrop en el Hub (espejo): https://huggingface.co/datasets/dronefreak/RainDrop
- Demo (vídeo): https://huggingface.co/dronefreak/idt-raindrop/resolve/main/assets/demo_banner.mp4
- Ejemplos (imagen): https://huggingface.co/dronefreak/idt-raindrop/resolve/main/assets/examples.jpg
