# GreenMap/hatch-finder-base

## Resumen

HatchFinder base es un modelo de segmentación de imágenes desarrollado por GreenMap, orientado a localizar patrones de rayado (hatching) en planos arquitectónicos y de construcción. A diferencia de un detector de objetos o un segmentador semántico convencional, el modelo recibe tres entradas: un plano RGB, una máscara binaria de búsqueda y una imagen de referencia del patrón de rayado; devuelve un mapa de calor de probabilidad con la región ocupada por ese patrón.

Arquitectura de dos codificadores (uno para el dibujo y otro para la referencia) con bloques transformer en niveles intermedios y correlación de píxeles con conciencia de rotación. Cuenta con 17.361.644 parámetros y se distribuye como pesos FP32 en un único fichero `.pt` de unos 0,1 GB, con licencia Apache 2.0.

Su relevancia práctica radica en que permite buscar patrones arbitrarios cambiando la imagen de referencia, sin reentrenar, y está pensado como punto de partida para fine-tuning sobre planos reales de cada organización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador doble (dibujo y referencia) con bloques transformer y correlación de píxeles con conciencia de rotación; decodificador de segmentación |
| Parametros totales | 17.361.644 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución recomendada de entrada 896 × 896) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP32) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, incluye arquitectura y pesos FP32) |

## Arquitectura y entrenamiento

El modelo emplea dos codificadores separados: uno procesa el plano y otro la referencia de rayado. El decodificador combina sus características para predecir la región cubierta por el patrón, incluyendo los espacios entre líneas del rayado. La tabla de niveles del modelo es la siguiente: nivel 0 con 80 canales para el dibujo y 64 para la referencia, sin bloques transformer y sin coincidencia de características; nivel 1 con 144 y 120 canales, 4 bloques transformer en cada rama y coincidencia ligera; nivel 2 con 240 y 320 canales, 3 bloques transformer en la rama del dibujo, 0 en la de referencia y coincidencia densa. Incluye correlación de píxeles con conciencia de rotación.

El preentrenamiento se realizó sobre dibujos sintéticos, generando 5.000 ejemplos nuevos por época. Los ejemplos negativos incluían planos donde la referencia estaba ausente y planos donde aparecía solo fuera de la máscara de búsqueda. Los pesos publicados corresponden al final de la época 65, con un conjunto de validación fijo de 1.000 ejemplos sintéticos. El autor indica que también realizó un fine-tuning separado sobre 4.954 ejemplos de planos reales (mejor pérdida de validación de 0,06896 sobre 861 ejemplos reales), pero ese modelo no se incluye en este repositorio.

## Capacidades

- Segmentación de patrones de rayado en planos arquitectónicos y de construcción a partir de una imagen de referencia.
- Búsqueda de patrones arbitrarios sin reentrenamiento: basta con cambiar la imagen de referencia.
- Respeto de una máscara binaria de búsqueda; los píxeles fuera de la máscara se fijan a cero en la salida.
- Salida como mapa de calor de probabilidad con forma `[1, 1, height, width]` a la resolución original del plano.
- Correlación de píxeles con conciencia de rotación, lo que permite detectar el patrón aunque aparezca girado.
- Manejo de ejemplos negativos: el modelo está entrenado para no activarse cuando el patrón está ausente o aparece fuera de la máscara.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Digitalización de planos históricos: segmentar automáticamente zonas con un rayado concreto (por ejemplo, muros de carga o aislamiento) a partir de una muestra del plano original, facilitando la vectorización posterior.
- Extracción de materiales en proyectos de construcción: localizar en un plano todas las superficies con un patrón de rayado asociado a un material (hormigón, ladrillo, aislamiento) usando una referencia del legendario.
- Integración en flujos BIM: alimentar el mapa de calor como máscara de entrada para pipelines que convierten planos rasterizados en elementos BIM etiquetados.
- Control de calidad de planos: verificar que un plano entregado contiene las zonas de rayado esperadas en las áreas indicadas por la máscara de búsqueda.
- Búsqueda visual en archivos de planos: localizar en un repositorio de planos aquellos que contienen un patrón de rayado concreto, usando la referencia como consulta.
- Punto de partida para fine-tuning: el propio autor lo recomienda como inicialización para ajustar sobre planos reales de una organización, con un preset de 30 épocas, learning rate máximo de 0,0006 y 3 épocas de warmup, con ambos codificadores congelados las 2 primeras épocas.
- Procesamiento por teselas: al estar entrenado a 896 × 896, se puede aplicar sobre planos grandes dividiéndolos en teselas y agregando los mapas de calor resultantes.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor sobre 1.000 ejemplos sintéticos fijos (la métrica Dice se promedia sobre los 797 ejemplos con coincidencia dentro de la máscara de búsqueda):

| Metrica | Valor |
|---|---:|
| Pérdida de validación | 0,04093 |
| BCE loss | 0,01425 |
| Dice loss | 0,03348 |
| Coeficiente Soft Dice | 0,96652 |

Fine-tuning separado sobre planos reales (no incluido en este repositorio): mejor pérdida de validación de 0,06896 sobre 861 ejemplos reales.

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 17,3 M de parámetros en FP32 (unos 69 MB de pesos) y entradas de 896 × 896, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor usa `device="auto"` en los ejemplos, lo que permite ejecución en CPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: inferencia directa con PyTorch mediante la librería `hatchfinder` (instalable desde el repositorio de GitHub del autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (búsqueda de patrones de rayado con imagen de referencia en planos). Los segmentadores genéricos como SAM o Mask2Former no resuelven la misma tarea, ya que no aceptan una referencia de patrón como consulta. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Los pesos publicados están preentrenados únicamente con datos sintéticos; el rendimiento sobre planos reales puede degradarse respecto a las métricas de validación sintética (el propio autor reporta una pérdida de validación de 0,06896 en real frente a 0,04093 en sintético tras fine-tuning).
- La resolución de entrenamiento es 896 × 896; planos de mayor tamaño deben procesarse por teselas.
- La calidad de la detección depende de que la imagen de referencia contenga suficientes rasgos distintivos del patrón.
- El umbral de confianza (`confidence`) solo afecta a la superposición de depuración, no al mapa de calor devuelto.
- No dispone de capacidades de texto ni multilingües; no es adecuado para tareas fuera de la segmentación visual de patrones.
- Riesgo de falsos positivos en patrones visualmente similares entre sí (por ejemplo, distintos tipos de rayado diagonal).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia antes de integrarlo en productos.
- El repositorio tiene muy pocas descargas (24) y ningún like en el momento de la consulta, lo que indica un proyecto reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GreenMap/hatch-finder-base
- Repositorio GitHub: https://github.com/GreenMap-chan/hatch-finder
- Revisión fijada del repositorio usada en los ejemplos: https://github.com/GreenMap-chan/hatch-finder/tree/48b46fafe8fddadb9261636305c7b552b8430592
- Estructura del dataset de entrenamiento: https://github.com/GreenMap-chan/hatch-finder/tree/48b46fafe8fddadb9261636305c7b552b8430592#dataset-structure
