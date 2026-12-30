# ctate7163/rpp-mask

## Resumen

`ctate7163/rpp-mask` es un modelo de segmentación semántica de imágenes desarrollado por ctate7163 como componente del Rover Photogrammetry Pipeline (RPP), un pipeline de fotogrametría para las misiones Mars 2020 Perseverance y, desde la versión `rpp_mask_v5`, también Curiosity. El modelo resuelve el problema de separar, píxel a píxel, qué partes de una imagen marciana corresponden al vehículo (chasis, ruedas, brazo robótico, mástil), a la sombra proyectada por el propio rover, al terreno y al cielo, de modo que las etapas posteriores de *structure-from-motion* y reconstrucción densa puedan excluir la estructura artificial y el cielo sin perder el terreno en sombra.

La versión más reciente, `rpp_mask_v6` (16 de diciembre de 2026), es una red convolucional ConvNeXt-tiny con cuello FPN de 256 canales, un bloque ASPP ligero y un decodificador con *skip* a *stride* 4, que produce cinco logits (una clase por píxel) a partir de un fotograma de 1.648 px de lado mayor. Se entrenó a partir de los pesos de `rpp_mask_v5`, dividiendo su última capa en cinco salidas, con 120 fotogramas etiquetados a mano en cinco clases y 4.505 fotogramas del conjunto binario v8.

Su relevancia es práctica: los modelos anteriores devolvían una única decisión binaria (*incluir* o *excluir*), mientras que `rpp_mask_v6` permite que cada consumidor del pipeline elija qué clases conserva —por ejemplo, el *pipeline* de reconstrucción conserva terreno y sombra del rover, y un panorama conserva el cielo— manteniendo exactamente el rendimiento binario de `rpp_mask_v5` (IoU conjunto de 0,9794 frente a 0,9796 sobre 797 fotogramas reservados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny + FPN (256) + ASPP ligero + decodificador con skip a stride 4; sin entradas de geometría |
| Parametros totales | no disponible (el fichero de pesos `rpp_mask_convnext_tiny_s4_v6.safetensors` ocupa 125.088.716 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen con lado mayor de 1.648 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de segmentación de imagen, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de la versión `rpp_mask_v6`:

| Parametro | Valor |
|---|---|
| Fichero de pesos | `rpp_mask_convnext_tiny_s4_v6.safetensors` (125.088.716 bytes) |
| SHA-256 | `5c683d0395b7d1e9dc6bd4487a50cf8a92c4480799d0c0f6d99f9db6bb16745b` |
| Entrada | fotograma tal como lo produce el pipeline de color de RPP, sin corrección de fase (oposición), completo (sin cuadrantes), lado mayor 1.648 px |
| Salida | cinco logits (una clase por píxel); la clase es la de mayor probabilidad; la probabilidad de inclusión es la suma de la softmax de las clases conservadas |
| Clases | `hardware` (1), `boom` (2), `rover_shadow` (3), `terrain` (4), `sky` (5); 0 = sin datos (borde de subfotograma o padding, nunca predicho) |
| Tamaño del repositorio | 0,6 GB |
| Framework | PyTorch |
| Pipeline declarado | `image-segmentation` |
| Idiomas | no disponibles |
| Fecha de creación | 2026-10-03 |
| Última actualización | 2026-12-30 |

## Arquitectura y entrenamiento

La red es una ConvNeXt-tiny (variante *tiny* de la familia ConvNeXt) acoplada a un cuello FPN de 256 canales, un bloque ASPP ligero y un decodificador con conexión *skip* a *stride* 4, culminado por una cabeza de cinco logits. No consume ninguna entrada de geometría: solo imagen. La inicialización de `rpp_mask_v6` parte de `rpp_mask_v5` copiando todos los pesos y dividiendo la última capa en cinco salidas de forma que, antes de cualquier entrenamiento, la suma de `terrain` + `sky` reproducía exactamente la respuesta binaria de inclusión de `rpp_mask_v5`; esto se garantiza a través de una pérdida de destilación hacia la probabilidad *keep/mask* de `rpp_mask_v5` con peso 0,5.

Los datos de entrenamiento combinan 120 fotogramas etiquetados a mano en cinco clases (94 para ajuste y 26 reservados como secuencias de observación completas) y los 4.505 fotogramas del conjunto de máscaras binarias v8. El entrenamiento duró 10 épocas (se conservó la mejor, la 8), con el *backbone* congelado durante la primera época, tamaño de lote 6 y precisión bf16. Cada lote contenía aproximadamente un 20 % de fotogramas etiquetados a mano. Las pérdidas fueron entropía cruzada multiclase sobre las etiquetas manuales con pesos de clase por frecuencia inversa, una pérdida *keep/mask* sobre los fotogramas binarios y la destilación contra `rpp_mask_v5`.

Se probaron entradas de geometría entre las versiones v6.2 y v6.6 (7-16 de diciembre de 2026) en dos formas —un vector global con posición del Sol y de la cámara en el marco del rover, ángulos articulares del brazo y la suspensión, clase de cámara y zoom mediante modulación FiLM (v6.2-v6.4); y mapas por píxel con el rayo en el marco del rover, el ángulo respecto al punto antisolar, la elevación solar, la intersección con el suelo, la sombra renderizada del rover, un *prior* de localización y un *embedding* de cámara aprendido (v6.5, v6.6)— y se descartaron por no aportar mejora apreciable: en v6.6, sobre los mismos fotogramas reservados, el IoU *keep/mask* fue 0,9791 con geometría y 0,9794 sin ella; la *recall* de sombra del rover fue 0,963 con geometría y 0,956 sin ella; la *recall* de `boom` fue 0,953 con geometría (el dato sin geometría queda truncado en la model card). Los pesos nuevos se iniciaron a cero, de modo que el paso 0 equivalía al modelo solo-imagen, y la mitad de los lotes de entrenamiento carecía de geometría para permitir la inferencia sin ella.

## Capacidades

- Segmentación semántica multiclase de imágenes de las misiones Mars 2020 Perseverance (Navcam y Mastcam-Z) y, desde `rpp_mask_v5`, Curiosity (Navcam y Hazcam).
- Clasificación píxel a píxel en cinco clases: `hardware` (cuerpo, ruedas, plataforma e instrumentos del rover), `boom` (brazo robótico y mástil de teledetección), `rover_shadow` (suelo en la sombra del propio rover), `terrain` (todo lo demás en el suelo) y `sky`.
- Respuesta binaria equivalente a la de `rpp_mask_v5` mediante la suma de softmax de las clases conservadas: con `terrain` + `sky` coincide con el criterio binario de *include* (`sigmoid > 0.5`).
- Selección configurable de clases por parte del consumidor: cada etapa del pipeline decide qué conservar (el *structure-from-motion* conserva terreno y sombra; un panorama conserva el cielo).
- Detección del borde sin datos (código 0) a partir de la imagen, nunca predicho, para subfotogramas o *padding*.
- Sin capacidades de generación de texto, código, matemáticas, herramientas (*tool calling*), agentes ni audio: es un modelo exclusivamente de visión.
- Capacidades multilingües: no disponibles (no aplica; modelo de visión).

## Casos de uso

- Reconstrucción densa con *structure-from-motion* en el pipeline RPP: usar `rpp_mask_v6` para enmascarar cuerpo, ruedas, brazo, mástil y cielo, conservando `terrain` y `rover_shadow`, de forma que el terreno en sombra aporte puntos de enlace cerca del rover y la estructura artificial no contamine la nube de puntos.
- Generación de panorámicas: conservar `sky` y `terrain` y descartar `hardware` y `boom` para componer mosaicos limpios sin partes del vehículo, algo imposible con la salida binaria de las versiones anteriores.
- Preprocesado automático de archivos de imágenes de Perseverance y Curiosity: aplicar el modelo a escenas Navcam y Mastcam-Z (Perseverance) y Navcam y Hazcam (Curiosity) para clasificar cada fotograma antes de las etapas de registro.
- Detección de sombra propia para control de calidad de la geometría: la clase `rover_shadow` (recall 0,956, precisión 0,969 sobre el conjunto reservado) permite verificar dónde la iluminación solar y la posición del rover afectarán a la calidad de la reconstrucción.
- Etiquetado asistido de nuevos fotogramas: el modelo sirve de primera pasada de anotación multiclase (recall superior a 0,95 en las cinco clases) que un operador revisa, acelerando la ampliación del conjunto manual más allá de los 120 fotogramas actuales.
- Integración en el pipeline de color de RPP: el modelo consume el fotograma tal como lo produce el pipeline de color (sin corrección de fase de oposición y sin dividir en cuadrantes), por lo que se puede encadenar directamente tras la etapa de color con un redimensionado de lado mayor a 1.648 px.
- Selección de versión por compatibilidad: `rpp_mask_v6` es la opción por defecto desde RPP 1.1.5, pero se puede fijar `rpp_mask_v5` mediante `"checkpoint": "rpp_mask_v5"` para mantener el comportamiento binario de una versión anterior sin cambios en los flujos existentes.
- Evaluación comparativa de modelos de segmentación en dominio planetario: usar los conjuntos reservados descritos (797 fotogramas binarios y 26 fotogramas etiquetados a mano) como referencia de IoU y de recall/precisión por clase.

## Benchmarks y rendimiento

Rendimiento binario *keep/mask* (IoU agrupado sobre píxeles válidos) de `rpp_mask_v6` frente a `rpp_mask_v5`:

| Frames | `rpp_mask_v5` | `rpp_mask_v6` | Diferencia (intervalo al 95 %, por secuencia) |
|---|---:|---:|---|
| 797 fotogramas binarios reservados (Navcam y Mastcam-Z) | 0,9796 | 0,9794 | -0,0002 (-0,0007 a +0,0001) |
| Navcam izquierda (174) | 0,9824 | 0,9823 | no disponible |
| Navcam derecha (229) | 0,9797 | 0,9794 | no disponible |
| Mastcam-Z izquierda (192) | 0,9579 | 0,9544 | no disponible |
| Mastcam-Z derecha (202) | 0,9779 | 0,9793 | no disponible |
| 26 fotogramas etiquetados a mano y reservados | 0,9807 | 0,9801 | -0,0006 (-0,0014 a -0,0000) |

Rendimiento por clase sobre los 26 fotogramas etiquetados a mano y reservados (píxeles agrupados):

| Clase | Frames con la clase | Recall | Precision |
|---|---:|---:|---:|
| `hardware` | 25 | 0,993 | 0,986 |
| `boom` | 10 | 0,960 | 0,958 |
| `rover_shadow` | 19 | 0,956 | 0,969 |
| `terrain` | 26 | 0,998 | 1,000 |
| `sky` | 18 | 1,000 | 0,991 |

Desglose por cámara (recall / precision):

| Cámara (frames) | `hardware` | `boom` | `rover_shadow` | `terrain` | `sky` |
|---|---|---|---|---|---|
| Navcam (21) | 0,993 / 0,986 | 0,954 / 0,949 | 0,953 / 0,969 | 0,998 / 1,000 | 1,000 / 0,990 |
| Mastcam-Z (5) | 0,990 / 0,989 | no disponible (un solo fotograma con la clase) | no disponible (un solo fotograma con la clase) | 0,997 / 1,000 | no disponible (un solo fotograma con la clase) |

Nota: la model card indica que en Mastcam-Z hay un fotograma con `boom`, otro con `rover_shadow` y otro con `sky`, sin reportar recall y precision por clase para esa cámara. El intervalo de confianza de las diferencias se calculó por secuencia de observación. No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el fichero de pesos `rpp_mask_v6` ocupa 125.088.716 bytes (aproximadamente 0,12 GB en el formato entregado), lo que sitúa los requisitos de memoria muy por debajo de una GPU de consumo; no obstante, la model card no publica una medición de VRAM ni de memoria pico para la entrada de 1.648 px.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090 ni otros) en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño de la arquitectura ConvNeXt-tiny y del fichero de pesos, pero no hay confirmación publicada en la model card.
- Opciones de despliegue: el modelo se distribuye como safetensors con `library_name: pytorch`, pensado para ejecutarse desde el propio pipeline RPP (selección de checkpoint mediante `"checkpoint": "rpp_mask_v6"`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; no disponible cualquier otra opción de despliegue distinta de la del repositorio RPP.
- Latencia y throughput estimados: no disponible. No se publican tiempos de inferencia por fotograma.
- Precisión de entrenamiento: bf16 con tamaño de lote 6, lo que sugiere que el modelo cabe en GPU con soporte de bf16; no se especifica el hardware usado en el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (segmentación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rpp_mask_v6` | no disponible (ConvNeXt-tiny + FPN 256 + ASPP) | imagen, lado mayor 1.648 px | IoU keep/mask 0,9794 (797 frames reservados); recall 0,956-1,000 por clase (26 frames manuales) | Apache-2.0 | Hugging Face (`ctate7163/rpp-mask`), safetensors, PyTorch |
| `rpp_mask_v5` | no disponible (misma arquitectura) | imagen | IoU keep/mask 0,9796 (797 frames reservados); salida binaria sin clases | Apache-2.0 | misma del repositorio (`rpp_mask_convnext_tiny_s4_v5`) |
| `rpp_mask_v4` y anteriores | no disponible | imagen | no disponible | Apache-2.0 | misma del repositorio (nombres antiguos `mppp_mask_convnext_tiny_s4_v*`, mismos bytes y SHA-256) |
| Otros modelos de segmentación de dominio planetario | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables de terceros para segmentación de *hardware* de rover y terreno en imágenes marcianas; la única comparación publicada es la de `rpp_mask_v6` frente a `rpp_mask_v5` del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos explícitos; el conjunto de entrenamiento se limita a imágenes de Perseverance (Navcam y Mastcam-Z) y, desde `rpp_mask_v5`, Curiosity (Navcam y Hazcam), por lo que el rendimiento en otras cámaras, otras misiones u otros *rovers* no está medido.
- Riesgo de alucinación de máscaras: no disponible como métrica. Como todo modelo de segmentación, puede asignar píxeles a una clase incorrecta, especialmente en la clase `boom`, la de menor rendimiento (recall 0,960, precision 0,958 sobre 26 frames manuales) y con solo 10 frames en los que aparece.
- Volumen de validación reducido: la evaluación por clase se basa en 26 fotogramas etiquetados a mano, con 5 fotogramas de Mastcam-Z, de modo que las métricas por cámara en Mastcam-Z (`boom`, `rover_shadow`, `sky`) proceden de un único fotograma por clase y no son estadísticamente robustas.
- Dependencia del pipeline de color: la entrada esperada es el fotograma tal como lo produce el pipeline de color de RPP, sin corrección de fase de oposición, completo y con lado mayor de 1.648 px. Alimentar el modelo con imágenes procesadas de otra forma puede degradar los resultados.
- Borde sin datos: el código 0 (borde de subfotograma o *padding*) se detecta en la imagen y nunca se predice; si el consumidor espera otro convenio de etiquetas debe remapearlo.
- Entradas de geometría descartadas: las versiones v6.2 a v6.6 con geometría no aportaron mejora sobre el modelo solo-imagen, por lo que no se recomienda invertir en ingeniería de características geométricas para esta tarea.
- Restricciones de licencia: Apache-2.0 permite uso comercial con los deberes habituales de atribución y conservación de avisos; no se documentan restricciones adicionales.
- Uso en producción: el modelo está pensado para el pipeline RPP (versión por defecto desde RPP 1.1.5); no se publican mediciones de latencia, throughput ni estabilidad bajo carga, por lo que cualquier dimensionamiento de producción debe medirse por cuenta propia. El repositorio está en una fase temprana (0 descargas y 0 *likes* en el momento de la consulta, creado el 2026-10-03 y actualizado el 2026-12-30).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctate7163/rpp-mask
- Repositorio RPP (Rover Photogrammetry Pipeline): https://github.com/ctate7163/RPP
- Documentación de RPP: https://ctate7163.github.io/RPP/
- Modelo anterior con nombre antiguo (`ctate7163/mppp-mask`, el mismo repositorio): https://huggingface.co/ctate7163/mppp-mask
- Fichero de pesos `rpp_mask_convnext_tiny_s4_v6.safetensors`: https://huggingface.co/ctate7163/rpp-mask/blob/main/rpp_mask_convnext_tiny_s4_v6.safetensors (SHA-256: `5c683d0395b7d1e9dc6bd4487a50cf8a92c4480799d0c0f6d99f9db6bb16745b`)
