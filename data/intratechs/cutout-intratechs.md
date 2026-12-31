# intratechs/cutout-intratechs

## Resumen

`cutout-intratechs` es un modelo pequeño de segmentación de imagen orientado a la eliminación de fondos (salient object detection) que identifica el sujeto principal de una fotografía y lo separa del fondo. Lo desarrolla Intratechs para su editor de foto y vídeo ViCap, donde se ejecuta en Android y en iPhones anteriores a iOS 17. La arquitectura es U²-Net en su variante reducida (la misma que `u2netp`), exportada a ONNX con pesos en float32 y un tamaño de fichero de 4,59 MB.

El motivo de su existencia es de licencia: los pesos de `u2netp` se entrenaron con DUTS-TR, cuyas imágenes provienen de ImageNet y solo permiten investigación no comercial. `cutout-intratechs` parte de inicialización aleatoria y se entrena únicamente con datos que admiten uso comercial, sin cargar pesos preentrenados ni usar otro modelo de segmentación como profesor o generador de etiquetas. La versión publicada es `v2-preview`, una build interina con entrenamiento todavía en curso.

Su interés práctico está en que es un reemplazo directo de `u2netp.onnx`: misma interfaz (entrada `[1, 3, 320, 320]`, salida de máscara a 320×320), ONNX opset 17 con operadores estándar, y 50,2 ms por inferencia en un Apple M5 Pro con 4 hilos de CPU, prácticamente idéntico a los 50,5 ms de `u2netp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U²-Net reducida (variante de `u2netp`), exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 320×320 píxeles RGB) |
| Tipos de cuantización | no disponible (los pesos distribuidos son float32) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | `other` / `all-rights-reserved-pending` (todos los derechos reservados, pendiente de definición) |
| Formato de pesos | ONNX (opset 17, operadores estándar), fichero único `cutout-intratechs-v2-preview.onnx` de 4,59 MB en float32 |

## Arquitectura y entrenamiento

La arquitectura es U²-Net en su configuración pequeña, la misma topología que el conocido `u2netp`, definida bajo licencia Apache 2.0 (el repositorio incluye `licenses/APACHE-2.0.txt`). Se distribuye como grafo ONNX de opset 17 con operadores estándar, testeado con ONNX Runtime 1.32 en CPU. La entrada es un tensor float32 `[1, 3, 320, 320]` en RGB con normalización por el máximo de la imagen y después media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`; la salida es una máscara float32 `[1, 1, 320, 320]` tras sigmoide, con umbral 0,5.

El entrenamiento parte de inicialización aleatoria, sin pesos preentrenados ni destilación desde otro modelo de segmentación. Los datos cumplen requisitos de uso comercial: el repositorio documenta atribución individual de imágenes CC BY en `attribution/image-credits.csv` y de activos CC0 de Poly Haven usados para imágenes renderizadas y compuestas en `attribution/polyhaven-cc0-assets.csv`. El conjunto de validación tiene 4.292 imágenes reservadas: 3.255 fotos reales, 173 renders 3D, 764 objetos dibujados por IA compuestos sobre fondos CC0 y 100 imágenes sin sujeto. La build publicada es `v2-preview` y el propio autor advierte de que el entrenamiento sigue en marcha y será sustituida por una versión posterior. No se indica el número de tokens ni de imágenes de entrenamiento, ni el uso de RLHF o DPO (no aplica a un modelo de segmentación).

## Capacidades

- Segmentación de objeto saliente: devuelve una máscara de probabilidad del sujeto principal de la fotografía, lista para recortar o aplicar como canal alfa.
- Eliminación de fondo en imágenes: pensada para integrarse en editores de foto y vídeo; el autor la usa dentro de ViCap con un paso adicional de limpieza de bordes propio de la app.
- Detección de ausencia de sujeto: en el conjunto de evaluación reduce del 22% al 5% los falsos positivos cuando la imagen no tiene sujeto, gracias a las 100 imágenes negativas incluidas en la evaluación.
- Ejecución en dispositivo (on-device): 4,59 MB en float32, apto para móviles y portátiles sin GPU dedicada.
- Distintos dominios visuales evaluados: personas, productos, comida y mascotas, además de renders 3D y objetos compuestos.
- No soporta tool calling, agentes, razonamiento multilingüe, visión generativa ni modo de pensamiento: es exclusivamente un modelo de segmentación binaria de un sujeto.

## Casos de uso

- Eliminación de fondo en apps móviles: el modelo procesa una imagen en 320×320 y genera una máscara que la app puede reescalar a la resolución original; sus 4,59 MB y su latencia de ~50 ms en CPU lo hacen viable en Android e iOS antiguos.
- Recorte de producto en catálogos de comercio electrónico: el IoU medido en la categoría de productos es 88,1 frente a 84,5 de `u2netp`, y el modelo mantiene objetos sólidos donde `u2netp` deja zonas transparentes (caso de la botella de aceite en los ejemplos).
- Edición de fotografía de comida y gastronomía: es la categoría con mayor mejora respecto a la referencia (IoU 88,0 frente a 81,7), útil para recetas, cartas de restaurante o redes sociales.
- Recorte de retratos y figuras humanas: IoU de 85,7 frente a 83,5 en personas; funciona bien con sujetos claros sobre fondos lisos.
- Automatización de collage y miniaturas: el modelo permite crear recortes con alfa de forma masiva en un pipeline por lotes en CPU, sin depender de servicios en la nube ni de licencias no comerciales.
- Preprocesado para pipelines de visión por computador: la máscara puede usarse para enmascarar el fondo antes de tareas posteriores de clasificación, detección o búsqueda visual, reduciendo ruido de contexto.
- Sustitución de `u2netp` en productos comerciales: al ser un reemplazo directo a nivel de interfaz ONNX y estar entrenado solo con datos de uso comercial, permite mantener un pipeline existente cambiando el fichero del modelo.

## Benchmarks y rendimiento

Evaluado sobre 4.292 imágenes reservadas (3.255 fotos reales, 173 renders 3D, 764 objetos dibujados por IA sobre fondos CC0, 100 imágenes sin sujeto), comparado con `u2netp`:

| Métrica | `u2netp` | v2-preview |
|---|---|---|
| IoU global | 85,48 | 87,38 |
| Boundary F-score (banda de 3 px) | 78,68 | 78,16 |
| MAE | 5,68 | 5,00 |
| Informa de sujeto cuando no lo hay | 22% | 5% |
| Omite un sujeto que sí está | 0,12% | 0,14% |
| IoU con sujeto menor del 10% de la imagen | 84,01 | 79,92 |
| IoU con sujeto del mismo color que el fondo | 81,81 | 84,46 |
| IoU personas / productos / comida / mascotas | 83,5 / 84,5 / 81,7 / 83,8 | 85,7 / 88,1 / 88,0 / 83,9 |

El modelo supera a `u2netp` en 48 de las 69 métricas medidas y queda por detrás en 21. El autor advierte de que el conjunto de validación proviene de las mismas fuentes que los datos de entrenamiento, lo que favorece a `cutout-intratechs` frente a `u2netp`. Además, en las pruebas de detección de sujeto ausente, cuando el modelo falla lo hace informando de sujeto inexistente en el 5% de los casos, y en sujetos pequeños (menos del 10% de la imagen) cae aproximadamente 4 puntos de IoU respecto a `u2netp` y omite el sujeto el 1,07% de las veces frente al 0,36%.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra; el fichero ONNX en float32 ocupa 4,59 MB, por lo que el peso de los parámetros es mínimo y el consumo dominante es el de activaciones a 320×320.
- GPU recomendadas: no se especifican; el autor solo reporta pruebas en CPU con ONNX Runtime 1.32.
- Cabe en cualquier GPU de consumo, incluso integradas: con 4,59 MB y una entrada de 320×320, cualquier acelerador gráfico o incluso un móvil puede ejecutarlo.
- Opciones de despliegue: ONNX Runtime (probado en 1.32 sobre CPU); en el dispositivo, dentro de la app ViCap en Android e iOS anteriores a iOS 17. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: 50,2 ms por inferencia en un Apple M5 Pro con 4 hilos de CPU (`u2netp` marca 50,5 ms en el mismo equipo). No se publica throughput para GPU ni para móviles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Entrada | Licencia de uso comercial | Rendimiento (IoU en el mismo conjunto) | Disponibilidad |
|---|---|---|---|---|---|---|
| `cutout-intratechs` v2-preview | U²-Net pequeña, ONNX | no disponible (fichero de 4,59 MB en float32) | 320×320 RGB | todos los derechos reservados, pendiente de definición | 87,38 | ONNX en Hugging Face, dentro de ViCap |
| `u2netp` | U²-Net pequeña, ONNX | no disponible | 320×320 RGB | pesos entrenados con DUTS-TR (ImageNet), solo investigación no comercial | 85,48 | ampliamente distribuido |
| U²-Net completo | U²-Net | no disponible | 320×320 RGB | pesos entrenados con DUTS-TR, solo investigación no comercial | no disponible | público |
| Otros modelos de segmentación de sujeto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente con `u2netp`, del que `cutout-intratechs` es un reemplazo a nivel de interfaz. La ventaja diferencial no es solo de métricas (48 de 69 medidas, 1,9 puntos de IoU global), sino de licencia: el entrenamiento con datos de uso comercial es el motivo declarado del proyecto.

## Limitaciones y advertencias

- Versión interina: la publicación es `v2-preview`, con entrenamiento en curso y anuncio explícito de que será sustituida por una build posterior; no es una versión estable para producción.
- Licencia restrictiva: la licencia es `other` con nombre `all-rights-reserved-pending` (todos los derechos reservados, pendiente de definición). No hay permiso comercial explícito concedido pese a que el entrenamiento use datos de uso comercial; hay que confirmar términos con el autor antes de desplegarlo.
- Sujetos pequeños: con sujetos que ocupan menos del 10% de la imagen, el IoU baja a 79,92 frente a 84,01 de `u2netp` y la tasa de omisión sube al 1,07% frente al 0,36%.
- Escenas con muchos objetos: en fotos de spa y de producto tiende a arrastrar objetos vecinos (una bandeja, una toalla, incluso una pared) y puede dejar zonas semitransparentes.
- Bordes: los ejemplos del repositorio se generaron con el post-procesado de bordes de ViCap; usar el ONNX directamente produce un borde más áspero.
- Evaluación sesgada: el conjunto de validación comparte fuentes con el de entrenamiento, lo que favorece al modelo frente a `u2netp`; no se ofrecen números sobre un benchmark externo independiente.
- Sin datos de parámetros ni de cuantizaciones: no se publican el número de parámetros ni pesos alternativos en INT8, FP16 o en cuantización específica para móvil.
- Sin idiomas ni contexto de texto: no procesa texto ni mantiene estado conversacional; no debe usarse como componente multimodal de un pipeline de lenguaje.
- Alucinación de sujeto: el modelo informa de un sujeto inexistente en el 5% de las imágenes sin sujeto; en peticiones de recorte automático conviene validar la máscara antes de aplicarla.
- Repositorio de tamaño 0.0 GB en Hugging Face pese a listar ficheros: conviene verificar la integridad con `sha256.txt` tras la descarga, ya que las referencias a `.onnx` y `metrics-v2-preview.json` figuran en la model card.
- Documentación mayoritariamente en vietnamita: `MODEL_CARD.vi.md`, `NOTICE` y las claves del JSON de métricas están en vietnamita, lo que puede complicar el mantenimiento y la auditoría de procedencia.
- Ficheros referenciados en `NOTICE` ausentes: las carpetas `so-sanh/` y `du-lieu/` pertenecen al espacio de trabajo de entrenamiento y no se distribuyen; no se incluye ninguna imagen de entrenamiento en el repositorio, lo que limita reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intratechs/cutout-intratechs
- Fichero de pesos listado en la model card: `cutout-intratechs-v2-preview.onnx`
- Métricas completas: `metrics-v2-preview.json` (en el repositorio del modelo)
- Model card original en vietnamita: `MODEL_CARD.vi.md`
- Procedencia y licencias: `NOTICE`, `licenses/APACHE-2.0.txt`
- Atribución de imágenes: `attribution/image-credits.csv`, `attribution/polyhaven-cc0-assets.csv`
- Checksums: `sha256.txt`
- Ejemplos cualitativos: carpeta `examples/` del repositorio
- Paper de U²-Net, arquitectura en la que se basa: no disponible en la información proporcionada
