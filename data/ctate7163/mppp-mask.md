# ctate7163/mppp-mask

## Resumen

`ctate7163/mppp-mask` (ahora denominado `rpp_mask` en la documentación del autor) es un modelo de segmentación de imágenes multiclase desarrollado por ctate7163 para el Rover Photogrammetry Pipeline (RPP), un pipeline de fotogrametría destinado a imágenes de las misiones Mars 2020 Perseverance y, desde la versión v5, también Curiosity (Navcam y Hazcam). El modelo clasifica cada píxel en cinco clases: hardware del rover, brazo y mástil, sombra del rover, terreno y cielo, lo que permite a cada aplicación decidir qué clases conservar o descartar.

La versión más reciente, `rpp_mask_v6` (16 de diciembre de 2026), emplea una arquitectura ConvNeXt-tiny con FPN (256 canales), un módulo ASPP ligero y un decodificador con skip a stride 4, produciendo cinco logits (uno por clase). El modelo tiene 125.088.716 bytes en safetensors y procesa fotogramas con lado largo de 1.648 píxeles, sin entrada de geometría.

Es relevante porque resuelve un problema práctico en fotogrametría planetaria: separar el hardware del rover (que introduce artefactos en la reconstrucción 3D) del terreno real, incluyendo el terreno en sombra del propio rover que aporta puntos de amarre. La versión v6 mantiene el rendimiento binario de v5 (IoU keep/mask de 0,9794 frente a 0,9796 en 797 fotogramas held-out) mientras añade segmentación multiclase con alta precisión (terreno: recall 0,998, precisión 1,000; cielo: recall 1,000, precisión 0,991).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny + FPN (256) + ASPP ligero + decodificador con skip a stride 4; cinco logits (uno por clase); sin entrada de geometría |
| Parametros totales | no disponible (el fichero safetensors ocupa 125.088.716 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con lado largo 1.648 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rpp_mask_convnext_tiny_s4_v6.safetensors`); también existen ficheros heredados `mppp_mask_convnext_tiny_s4_v*.safetensors` con los mismos bytes y SHA-256 |

## Arquitectura y entrenamiento

El modelo se basa en una red ConvNeXt-tiny como backbone, seguida de un FPN de 256 canales, un módulo ASPP ligero y un decodificador con skip a stride 4 que produce cinco logits, uno por clase. No incorpora entrada de geometría: el autor probó explícitamente entradas geométricas (vector global con ángulos de articulaciones, dirección solar y clase de cámara mediante FiLM en v6.2–v6.4; mapas por píxel con rayos en el marco del rover, ángulo respecto al punto antisolar, elevación solar, sombra renderizada y prior de posición del rover en v6.5–v6.6) y concluyó que no aportaban mejoras (IoU keep/mask 0,9791 con geometría frente a 0,9794 sin ella en los mismos fotogramas held-out).

El entrenamiento de `rpp_mask_v6` partió de `rpp_mask_v5`: todos los pesos se copiaron y la última capa se dividió en cinco de forma que, antes de entrenar, terreno + cielo juntos reprodujeran exactamente la respuesta include de v5. Los datos de entrenamiento consistieron en 120 fotogramas etiquetados a mano en cinco clases (94 para ajuste, 26 retenidos como secuencias de observación completas) y 4.505 fotogramas del conjunto binario v8. Se entrenó 10 épocas (se guardó la mejor, la 8), con el backbone congelado en la primera época, batch de 6 y precisión bf16; cada batch contenía aproximadamente un 20 % de fotogramas etiquetados a mano. Las pérdidas fueron entropía cruzada por clase sobre las etiquetas manuales (con pesos de clase por frecuencia inversa), una pérdida keep/mask sobre los fotogramas binarios y destilación hacia la probabilidad keep/mask de `rpp_mask_v5` (peso 0,5) para evitar que la respuesta binaria derivara mientras se aprendían las clases.

## Capacidades

- Segmentación semántica de imágenes de las misiones Mars 2020 Perseverance y Curiosity (Navcam y Hazcam) en cinco clases: hardware (cuerpo, ruedas, cubierta e instrumentos del rover), boom (brazo robótico y mástil de detección remota), rover_shadow (suelo en la sombra del propio rover), terrain (resto del suelo) y sky (cielo).
- Clase 0 (no data) para el borde negro de subframas o padding, detectada a partir de la imagen y nunca predicha por el modelo.
- Salida dual: probabilidad include binaria (suma de las clases que se conservan, equivalente a los modelos binarios anteriores) y probabilidad por clase mediante softmax.
- Compatibilidad hacia atrás: los modelos anteriores a v6 ofrecen una única respuesta include (terreno y cielo) o exclude (hardware, sombras y otros objetos artificiales).
- Procesamiento de entrada: el fotograma tal como lo produce el pipeline de color de RPP, sin corrección de oposición (fase), completo (sin cuadrantes), con lado largo de 1.648 píxeles.
- Soporte de tool calling / function calling: no aplica (modelo de visión).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: integración con el pipeline RPP (reconstrucción structure-from-motion y densa, generación de panoramas); selección de checkpoint mediante `"checkpoint": "rpp_mask_v5"` (por defecto `rpp_mask_v6` desde RPP 1.1.5).

## Casos de uso

- Reconstrucción 3D por fotogrametría (structure-from-motion): el pipeline RPP conserva las clases terrain y rover_shadow mientras descarta hardware, boom y sky, eliminando artefactos del rover en la nube de puntos y añadiendo puntos de amarre del suelo en sombra junto al vehículo.
- Generación de panoramas marcianos: se conserva la clase sky junto con terrain para componer panoramas completos sin el hardware del rover ni el brazo.
- Preprocesado de imágenes para misiones robóticas: el modelo permite filtrar automáticamente los fotogramas de Navcam y Hazcam antes de enviarlos a etapas posteriores de análisis, evitando la inclusión de partes del propio róver en el análisis del terreno.
- Análisis de sombras del rover: la clase rover_shadow aislada (recall 0,956, precisión 0,969 en 26 fotogramas held-out) permite estudiar la proyección de sombra del rover sobre el terreno para calibrar orientación solar o detectar cambios en la posición del brazo.
- Segmentación de terreno para navegación y planificación: la clase terrain (recall 0,998, precisión 1,000) proporciona una máscara limpia del suelo marciano utilizable como entrada para algoritmos de evitación de obstáculos o clasificación de peligros.
- Detección y seguimiento del hardware del rover: la clase hardware (recall 0,993, precisión 0,986) permite localizar el cuerpo, ruedas y cubierta del rover en la imagen, útil para verificación de estado o para enmascarar regiones de interés en tareas de calibración de cámara.
- Archivado y catalogación de imágenes de misiones: el clasificador multiclase permite etiquetar automáticamente miles de fotogramas de Perseverance y Curiosity según su contenido (cielo, terreno, hardware, sombra), facilitando búsquedas y selección de subconjuntos para estudios científicos.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se centran en la tarea binaria keep/mask y en las métricas por clase sobre 26 fotogramas etiquetados a mano retenidos.

Rendimiento binario (IoU keep/mask, agregado sobre píxeles válidos):

| Fotogramas | `rpp_mask_v5` | `rpp_mask_v6` | Diferencia (intervalo 95 %, por secuencia) |
|---|---:|---:|---|
| 797 fotogramas binarios held-out (Navcam y Mastcam-Z) | 0,9796 | 0,9794 | -0,0002 (-0,0007 a +0,0001) |
| — Navcam izquierda (174) | 0,9824 | 0,9823 | — |
| — Navcam derecha (229) | 0,9797 | 0,9794 | — |
| — Mastcam-Z izquierda (192) | 0,9579 | 0,9544 | — |
| — Mastcam-Z derecha (202) | 0,9779 | 0,9793 | — |
| 26 fotogramas etiquetados a mano held-out | 0,9807 | 0,9801 | -0,0006 (-0,0014 a -0,0000) |

Métricas por clase en los 26 fotogramas held-out etiquetados a mano (píxeles agregados):

| Clase | Fotogramas con la clase | Recall | Precisión |
|---|---:|---:|---:|
| hardware | 25 | 0,993 | 0,986 |
| boom | 10 | 0,960 | 0,958 |
| rover_shadow | 19 | 0,956 | 0,969 |
| terrain | 26 | 0,998 | 1,000 |
| sky | 18 | 1,000 | 0,991 |

Por cámara: Navcam (21 fotogramas) hardware 0,993 / 0,986, boom 0,954 / 0,949, rover shadow 0,953 / 0,969, terrain 0,998 / 1,000, sky 1,000 / 0,990 (recall / precisión); Mastcam-Z (5 fotogramas) hardware 0,990 / 0,989 y terrain 0,997 / 1,000, con un fotograma cada uno conteniendo boom, rover shadow y sky.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el fichero de pesos ocupa 125.088.716 bytes (~125 MB) en safetensors para v6, por lo que la inferencia en bf16 o fp32 cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM dedicada.
- GPU recomendadas: no hay recomendación explícita del autor; por el tamaño del modelo cabe en cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100, etc.). No se dispone de datos de latencia o throughput.
- Si cabe en consumer GPU: sí, por el tamaño del modelo (125 MB de pesos) es probable que quepa en cualquier GPU consumer actual; no se especifican modelos concretos.
- Opciones de despliegue: el modelo se distribuye como safetensors y se usa a través del pipeline RPP (librería pytorch); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a segmentación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos directamente comparables en la información proporcionada. El modelo pertenece a una categoría muy específica (segmentación de imágenes de misiones Mars 2020 Perseverance y Curiosity) y no se ofrecen alternativas de la misma tarea.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rpp_mask_v6` | no disponible (pesos: 125 MB) | no aplica (imagen de lado largo 1.648 px) | keep/mask IoU 0,9794; terrain recall 0,998 | Apache 2.0 | Hugging Face (este repo) |
| `rpp_mask_v5` | no disponible | no aplica | keep/mask IoU 0,9796 | Apache 2.0 | Mismo repo (seleccionable con `"checkpoint": "rpp_mask_v5"`) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado específicamente para imágenes de Mars 2020 Perseverance y, desde v5, Curiosity (Navcam y Hazcam); el rendimiento fuera de este dominio no está documentado.
- El conjunto de validación multiclase es muy pequeño: solo 26 fotogramas etiquetados a mano retenidos (94 para ajuste), lo que limita la fiabilidad estadística de las métricas por clase, especialmente para clases poco frecuentes como boom (presente en 10 fotogramas).
- El modelo no incorpora entrada de geometría; el autor probó entradas geométricas (v6.2–v6.6) y no mejoraron los resultados, por lo que no dispone de información sobre orientación de la cámara, dirección solar o ángulos de articulaciones más allá de lo inferible de la imagen.
- La clase 0 (no data) se detecta a partir de la imagen y nunca se predice; el borde negro de subframas o padding debe tratarse fuera del modelo.
- Requiere que la imagen de entrada tenga el formato del pipeline de color de RPP (sin corrección de oposición, sin cuadrantes, lado largo 1.648 px); no se documenta el comportamiento con otras resoluciones o preprocesados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de mala clasificación en píxeles ambiguos (por ejemplo, terreno en sombra frente a sombra del rover) en condiciones de iluminación o textura no vistas durante el entrenamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones estándar (incluir aviso de licencia y copyright). No se documentan restricciones adicionales.
- La integración con RPP requiere versiones concretas: el valor por defecto es `rpp_mask_v6` desde RPP 1.1.5; para usar otra versión debe indicarse explícitamente en la configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctate7163/mppp-mask
- Repositorio RPP: https://github.com/ctate7163/RPP
- Documentación de RPP: https://ctate7163.github.io/RPP/
