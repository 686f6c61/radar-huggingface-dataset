# ctate7163/rpp-mask

## Resumen

`ctate7163/rpp-mask` es un conjunto de modelos de segmentación semántica de imágenes desarrollados por ctate7163 para el pipeline de fotogrametría RPP (Rover Photogrammetry Pipeline), orientado a imágenes de las misiones Mars 2020 Perseverance y, a partir de la versión v5, también Curiosity (Navcam y Hazcam). El modelo activo, `rpp_mask_v6`, clasifica cada píxel en cinco clases: hardware del rover, brazo y mástil (boom), sombra del rover, terreno y cielo. La arquitectura es ConvNeXt-tiny con FPN de 256 canales, un bloque ASPP ligero y un decoder con skip a stride 4, sin entradas geométricas.

El problema que resuelve es crítico en fotogrametría marciana: separar el rover y sus sombras del terreno real antes de ejecutar structure-from-motion y reconstrucción densa, de modo que no se introduzcan puntos de atado falsos ni artefactos en los modelos 3D. La versión v6 mantiene el rendimiento binario de v5 (IoU de keep/mask de 0,9794 frente a 0,9796 en 797 fotogramas reservados) mientras añade etiquetado multiclase que permite a cada uso decidir qué clases conservar.

Es relevante ahora porque sustituye a los modelos binarios anteriores del pipeline (`mppp_mask_v1` a `v4`, renombrados a `rpp_mask_v3` y `v4`) y es el checkpoint por defecto desde RPP 1.1.5, con licencia Apache 2.0 y pesos en safetensors de 125 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny + FPN (256) + ASPP ligero + decoder con skip a stride 4 |
| Parametros totales | no disponible (peso del checkpoint: 125.088.716 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con lado largo 1.648 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rpp_mask_convnext_tiny_s4_v6.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una red totalmente convolucional de segmentación: backbone ConvNeXt-tiny, FPN de 256 canales, un bloque ASPP ligero y un decoder con conexión de salto a stride 4 que produce cinco logits (uno por clase). No recibe entradas de geometría del rover ni de la cámara; la entrada es el fotograma tal como lo genera el pipeline de color de RPP, sin corrección de oposición de fase, completo (sin cuadrantes) y con lado largo de 1.648 píxeles.

El entrenamiento de `rpp_mask_v6` partió de los pesos de `rpp_mask_v5`, dividiendo su última capa en cinco de forma que, antes de entrenar, la suma de terreno y cielo reprodujera exactamente la respuesta binaria de v5. Se usaron 120 fotogramas etiquetados a mano en cinco clases (94 para ajuste y 26 reservados como secuencias de observación completas) más los 4.505 fotogramas del conjunto binario v8. Se entrenó 10 épocas (se conservó la mejor, la 8), con el backbone congelado en la primera época, batch 6 en bf16 y aproximadamente un 20 % de fotogramas etiquetados a mano por lote. Las pérdidas fueron entropía cruzada de clase con pesos inversos a la frecuencia, una pérdida keep/mask sobre los fotogramas binarios y destilación hacia la probabilidad keep/mask de v5 con peso 0,5.

Se probaron entradas geométricas en las versiones v6.2 a v6.6 (vector global con FiLM y mapas por píxel con rayos en el marco del rover, ángulo respecto al punto antisolar, sombra renderizada y prior de posición del rover), pero no aportaron mejora medible: el IoU keep/mask fue 0,9791 con geometría frente a 0,9794 sin ella, y se descartaron.

## Capacidades

- Segmentación multiclase por píxel en cinco clases: hardware (1), boom (2), rover_shadow (3), terrain (4) y sky (5), más la clase 0 (sin datos) detectada desde la imagen, nunca predicha.
- Salida binaria derivada: la suma de las clases conservadas (terreno + cielo) reproduce la respuesta include/exclude de los modelos binarios anteriores.
- Procesamiento de imágenes de Mars 2020 Perseverance y, desde v5, de Curiosity Navcam y Hazcam.
- Funcionamiento sin entradas de geometría ni metadatos de cámara.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agentes.

## Casos de uso

- Structure-from-motion y reconstrucción densa: el pipeline conserva terreno y sombra del rover (que aporta puntos de atado reales junto al vehículo) y descarta hardware, brazo, mástil y cielo, evitando artefactos en el modelo 3D.
- Generación de panorámicas: conservando la clase sky y descartando el resto, se obtienen panorámicas limpias sin el rover ni su sombra.
- Preprocesado de imágenes de navegación (Navcam) y ciencia (Mastcam-Z) en pipelines de fotogrametría automatizados, con IoU keep/mask superior a 0,95 en todos los canales evaluados.
- Segmentación de imágenes de Curiosity: desde v5 el modelo cubre Navcam y Hazcam de Curiosity, lo que permite reutilizar el mismo pipeline en dos misiones.
- Control de calidad de datasets: la clasificación por clases permite auditar qué proporción de píxeles de una secuencia corresponde a hardware, sombra o cielo antes de procesarla.
- Investigación en visión por computador planetaria: el modelo sirve como referencia reproducible (pesos con SHA-256 publicado, licencia Apache 2.0) para tareas de segmentación en entornos no terrestres.
- Filtrado selectivo por caso de uso: al ser las clases independientes, cada aplicación elige qué conservar (por ejemplo, excluir solo el boom pero mantener la sombra).

## Benchmarks y rendimiento

IoU keep/mask (píxeles válidos agrupados):

| Fotogramas | `rpp_mask_v5` | `rpp_mask_v6` | Diferencia (IC 95 %, por secuencia) |
|---|---:|---:|---|
| 797 reservados (Navcam y Mastcam-Z) | 0,9796 | 0,9794 | -0,0002 (-0,0007 a +0,0001) |
| — Navcam izquierda (174) | 0,9824 | 0,9823 | |
| — Navcam derecha (229) | 0,9797 | 0,9794 | |
| — Mastcam-Z izquierda (192) | 0,9579 | 0,9544 | |
| — Mastcam-Z derecha (202) | 0,9779 | 0,9793 | |
| 26 reservados etiquetados a mano | 0,9807 | 0,9801 | -0,0006 (-0,0014 a -0,0000) |

Clases sobre los 26 fotogramas reservados etiquetados a mano (píxeles agrupados):

| Clase | Fotogramas con la clase | Recall | Precision |
|---|---:|---:|---:|
| hardware | 25 | 0,993 | 0,986 |
| boom | 10 | 0,960 | 0,958 |
| rover_shadow | 19 | 0,956 | 0,969 |
| terrain | 26 | 0,998 | 1,000 |
| sky | 18 | 1,000 | 0,991 |

Por cámara: Navcam (21 fotogramas) hardware 0,993 / 0,986, boom 0,954 / 0,949, rover shadow 0,953 / 0,969, terrain 0,998 / 1,000, sky 1,000 / 0,990; Mastcam-Z (5 fotogramas) hardware 0,990 / 0,989 y terrain 0,997 / 1,000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 125 MB en safetensors, por lo que la inferencia en fp32/bf16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño del modelo (ConvNeXt-tiny) es apto para GPUs de consumo como RTX 3060 o superiores, y para A100/H100 en procesado por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque el dato no está publicado.
- Opciones de despliegue: librería PyTorch (pipeline `image-segmentation`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La comparación interna documentada es con versiones anteriores del propio pipeline:

| Modelo | Clases | IoU keep/mask (797 fotogramas) | Licencia |
|---|---|---:|---|
| `rpp_mask_v6` | 5 | 0,9794 | Apache 2.0 |
| `rpp_mask_v5` | binaria | 0,9796 | Apache 2.0 |
| `rpp_mask_v4` y anteriores | binaria | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo está entrenado exclusivamente con imágenes de Marte de Perseverance y Curiosity, por lo que no se espera buen rendimiento en imágenes terrestres u otras misiones.
- Riesgo de alucinación: propio de la segmentación; las métricas de precisión más bajas se dan en boom (0,958) y rover_shadow (0,969) sobre los fotogramas reservados.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada debe seguir el pipeline de color de RPP, sin corrección de oposición de fase, completa y con lado largo 1.648 px.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo depende del preprocesado exacto de RPP; las entradas geométricas se probaron y se descartaron por no aportar mejora; el repositorio incluye checkpoints antiguos (`mppp_mask_*`) con los mismos bytes que los renombrados, lo que puede confundir en la selección de fichero.
- El modelo no tiene capacidades de texto, tool calling ni agentes; no debe usarse fuera de tareas de segmentación de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/ctate7163/rpp-mask
- Repositorio RPP: https://github.com/ctate7163/RPP
- Documentación RPP: https://ctate7163.github.io/RPP/
