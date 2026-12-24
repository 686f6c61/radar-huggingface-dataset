# melmass/head-match-mlx

## Resumen

Head Match es un paquete de pesos para MLX que convierte fotografías de una persona en una malla 3D de cabeza ajustada a su identidad facial, ejecutándose en el dispositivo. Combina tres componentes de Google: el detector de puntos faciales GLR v4 small (729 landmarks por recorte de 448 × 448 píxeles), el modelo de cabeza GNM v4.0 (malla de 17 821 vértices con bases de identidad y expresión) y el mapeador de expresiones a los 68 valores con nombre de OpenXR (`XR_ANDROID_face_tracking`). Un ajuste de Gauss–Newton alinea los 729 vértices de la malla con los 729 puntos detectados: la identidad se comparte entre todas las fotos y la expresión, la pose y la distancia focal se resuelven por foto.

Lo desarrolla `melmass` como conversión a `safetensors` de los modelos originales de Google (`google/glr-v4`, `google/gnm-v4` y `google/gnm-expression-mapper-v4`), de modo que pueden cargarse directamente en MLX sin depender de los ficheros TFLite o NPZ originales. Los pesos se leen del flatbuffer TFLite o del NPZ de origen y se almacenan en float32 o float16, con verificaciones de paridad incluidas en el repositorio.

Es relevante porque permite pipelines de reconstrucción facial 3D y seguimiento de expresiones completamente locales en Apple Silicon, con licencia Apache 2.0 en todos los componentes de origen. El repositorio ocupa 0,1 GB y contiene el modelo de landmarks (33,3 MB), la malla GNM (69,9 MB), los 68 shapes de expresión (10,0 MB) y el sampler semántico (2,7 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLR v4 small: stem MobileNetV2 a 28 × 28 × 256, dos bloques transformer sobre 10 × 10 tokens, dos tokens agrupados (pooled) y cuatro capas de cross-attention con 729 queries; GNM v4.0: modelo de cabeza 3DMM con bases de identidad (253) y expresión (383) sobre plantilla de 17 821 vértices |
| Parametros totales | No disponible en número de parámetros; tamaños de fichero: landmarks 33,3 MB, head 69,9 MB, expressions 10,0 MB, sampler 2,7 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión y geometría 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en float32 (landmarks, sampler, mapeador de expresiones) y float16 (bases de identidad y expresión, shapes) |
| Idiomas soportados | No disponible (los 68 nombres de expresión siguen la nomenclatura OpenXR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El detector de landmarks (`landmarks.safetensors`) reproduce GLR v4 small tal como se distribuye en `google/glr-v4` en el commit `e7139c9`: un stem MobileNetV2 que reduce el recorte de 448 × 448 a 28 × 28 × 256, dos bloques transformer sobre 10 × 10 tokens, dos tokens agrupados, una matriz de remuestreo de 28 a 10 y cuatro capas de cross-attention con 729 queries que refinan progresivamente los puntos. Los 269 tensores se extrajeron del flatbuffer TFLite, incluyendo las queries ya proyectadas, los offsets añadidos a sus salidas y la media e inversa de la desviación estándar de la entrada. La salida son los 729 puntos en píxeles del recorte, cada uno con su varianza.

Los otros tres ficheros completan el pipeline. `head.safetensors` contiene GNM v4.0 (plantilla de 17 821 vértices en metros, ejes con y hacia arriba y +z al frente, 253 componentes de identidad, 383 de expresión, articulaciones, skinning, 35 324 triángulos con UV, regiones de textura UDIM y los índices que mapean los 729 landmarks de GLR a vértices de GNM). `expressions.safetensors` incluye el mapeador de `google/gnm-expression-mapper-v4` (MLP sobre 250 de las 383 componentes de expresión para las formas `face.*`, otro sobre 12 para `tongue.*`, salida en [0, 1] para 68 valores OpenXR) y los 68 shapes nombrados a escala 1. `sampler.safetensors` carga los decodificadores condicionales VAE del sampler semántico de `google/gnm` (64 latentes y 6 clases de identidad, 64 latentes y 20 clases de expresión), registrados para GNM v3 pero compatibles con v4.0 porque la plantilla y las bases son idénticas bit a bit.

El repositorio no documenta datos de entrenamiento ni fases de RLHF/DPO, ya que solo es una conversión de pesos de modelos preentrenados por Google. La fidelidad de la conversión se valida con ficheros de paridad sin fotos reales: cabezas sintéticas GNM a tres poses con landmarks TFLite, ajustes de identidad simulados para ocho cabezas de forma conocida desde cinco vistas, comparaciones de la decodificación NumPy del sampler y del mapeador de expresiones. Las bases en float16 desplazan una cabeza ajustada 0,0013 mm de media (0,013 mm como máximo) frente a float32.

## Capacidades

- Detección de 729 landmarks faciales por recorte de 448 × 448 píxeles con estimación de varianza por punto.
- Ajuste inverso de una cabeza GNM 3D: identidad compartida entre varias fotos de la misma persona, pose y distancia focal por foto.
- Extracción de 68 valores de expresión con nombre OpenXR (sonrisa, parpadeo, mandíbula, cejas, lengua, etc.), con los ocho `eyes_look_*` reservados para la rotación de las articulaciones de los ojos.
- Generación sintética de identidades y expresionesاملة a través del sampler semántico condicional VAE (latente de 64 valores más clases demográficas o de expresión).
- Renderizado/materialización del head con UV y siete regiones de textura UDIM (piel, interior y exterior de ambos ojos, dientes y encías, lengua).
- Ejecución en Apple Silicon vía MLX; integración con `MLXHeads` (`HeadMatch`) en `swift-toys` y con el nodo Head Match de Nodal y el Head Editor.
- No soporta generación de texto, razonamiento, código ni otras capacidades propias de modelos de lenguaje.

## Casos de uso

- Reconstrucción de avatar 3D a partir de varias selfies: el ajuste de Gauss–Newton fusiona la identidad entre las fotos y resuelve la pose de cada una, por lo que basta con tres o cinco imágenes de ángulos distintos para obtener una malla coherente.
- Seguimiento de expresiones en tiempo real en Apple Silicon: cada foto o fotograma se reduce a 68 valores OpenXR que animan directamente los shapes nombrados del Head Editor, sin salida por la red.
- Generación de bases de rostros sintéticos: el sampler semántico permite combinar pesos demográficos (mujer/hombre; origen medio, asiático, blanco, negro) con latentes de expresión para crear cabezas de referencia en conjuntos de datos.
- Prototipado en aplicaciones de escritorio o móvil con MLX: los cuatro ficheros `safetensors` se cargan sin Python ni TFLite, lo que facilita la integración en `swift-toys` y el nodo de Nodal.
- Edición interactiva mediante sliders con nombre: los 68 shapes de expresión se generan en float16 con una desviación máxima de 0,0158 mm respecto a los originales, lo que permite animaciones editables y exportables.
- Verificación de mallas en pipelines de contenido: el campo `hockey_mask` identifica los vértices faciales usados para comparar dos cabezas, útil en pruebas automáticas de calidad o de reidentificación sin datos reales.
- Base para estudios de geometría facial: los índices `landmark_indices` mapean los puntos GLR a vértices GNM, de modo que se pueden construir métricas antropométricas reproducibles sobre la malla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye comprobaciones de paridad frente a los modelos de origen: desplazamiento medio de 0,0013 mm y máximo de 0,013 mm en float16 para las bases de GNM, y 0,0158 mm como máximo para los 68 shapes de expresión, además de las comparaciones frente a TFLite y NumPy para landmarks y sampler.

## Requisitos de hardware

- VRAM unificada estimada en Apple Silicon: el repositorio ocupa 0,1 GB en disco (69,9 + 33,3 + 10,0 + 2,7 MB), con lo que la inferencia cabe holgadamente en cualquier chip con más de 1 GB de memoria libre.
- GPU o SoC recomendados: cualquier Apple Silicon con soporte MLX (series M1, M2, M3 y posteriores); en el repositorio no se mencionan GPU NVIDIA ni CUDA.
- Compatibilidad con GPU de consumo: sí, y en la práctica con cualquier Mac con memoria unificada suficiente; no hay datos de requisitos mínimos explícitos.
- Opciones de despliegue: MLX (`mlx` en Python) y las integraciones `MLXHeads` de `swift-toys` y el nodo Head Match de Nodal. No se distribuyen pesos en GGUF ni hay soporte documentado para llama.cpp, Ollama, vLLM o TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melmass/head-match-mlx | 0,1 GB en 4 ficheros safetensors | No aplica | Sin benchmarks publicados; paridad con GLR v4 small y GNM v4.0 | Apache 2.0 | Hugging Face (MLX) |
| google/glr-v4 | No disponible | No aplica | Referencia original en TFLite (no publicada en este repositorio) | No disponible en la información | Google, distribución original |
| google/gnm-v4 | No disponible | No aplica | Modelo de cabeza 3DMM de referencia | No disponible en la información | Google, distribución original (`gnm_head.npz`) |
| google/gnm-expression-mapper-v4 | No disponible | No aplica | Mapeador original de expresión a OpenXR en TFLite | No disponible en la información | Google, distribución original |

La comparativa se limita a los modelos de origen declarados en la model card, porque no se han proporcionado descripciones de alternativas externas equivalentes para ejecución en MLX.

## Limitaciones y advertencias

- Los puntos landmarks se dan en píxeles del recorte de 448 × 448; cualquier cambio de encuadre o preprocesado afecta al ajuste, y la model card no documenta un pipeline de detección de cara, solo el modelo de puntos.
- El ajuste de Gauss–Newton es sensible a corridas de landmarks: la model card documenta el ajuste con landmarks simulados de forma conocida, no con fotos reales, y no incluye cifras de precisión sobre el terreno.
- Los pesos de GNM en float16 introducen un desplazamiento de hasta 0,013 mm en la cabeza ajustada; es despreciable para visualización, pero conviene usar float32 si se hacen mediciones sub-milimétricas.
- El sampler semántico se registró originalmente para GNM v3; la compatibilidad con v4.0 se justifica por tener plantilla y bases idénticas bit a bit, pero no se han publicado pruebas con identidades reales.
- Los ocho valores `eyes_look_*` se generan siempre a cero en el mapeador; la orientación de la mirada debe resolverse por separado con la rotación de las articulaciones de los ojos.
- Las UV de las siete regiones UDIM se solapan, por lo que no se pueden usar como un atlas único: requieren un material por región.
- No hay datos sobre sesgos demográficos más allá de las clases del sampler (mujer/hombre y cuatro orígenes); no hay evaluación publicada de cobertura o equidad.
- La licencia Apache 2.0 cubre tanto el paquete como los componentes de origen, pero los modelos originales de Google deben citarse según sus propios términos antes de redistribuir pesos derivados.
- No se proporcionan datos de idiomas, benchmarks de rendimiento ni requisitos mínimos de hardware; cualquier afirmación al respecto sería no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/melmass/head-match-mlx
- Modelo base de landmarks: https://huggingface.co/google/glr-v4 (commit `e7139c9`)
- Modelo base de cabeza: https://huggingface.co/google/gnm-v4 (commit `e79c193`)
- Mapeador de expresiones: https://huggingface.co/google/gnm-expression-mapper-v4 (commit `9036329`)
- Repositorio de GNM de Google: https://github.com/google/gnm (commit `95d0f61`)
- Integración `MLXHeads` en `swift-toys` y nodo Head Match de Nodal: mencionados en la model card, sin URL directa disponible.
