# intratechs/sky-intratechs

## Resumen

sky-intratechs v3 es un modelo de segmentación de cielo diseñado para funcionar en dispositivo (on-device), desarrollado por Intratechs para su editor de foto y vídeo ViCap. Resuelve un problema acotado pero habitual en edición fotográfica: separar la región del cielo del resto de la escena para aplicar reemplazos, retoques o efectos sin intervención manual del usuario.

El modelo emplea una arquitectura U²-Net exportada a ONNX (opset 17, operadores estándar) y se distribuye como un único archivo float32 de 4,59 MB. No requiere GPU: la inferencia se ejecuta con ONNX Runtime sobre CPU y procesa una imagen a 320×320 en aproximadamente 48 ms en un Apple M5 Pro con 4 hilos.

Su relevancia radica en la combinación de tamaño reducido, licencia MIT y métricas publicadas de forma transparente (incluidas debilidades conocidas), lo que lo hace apto para integrarse en aplicaciones móviles o de escritorio con requisitos de latencia estrictos y sin dependencias de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net (ONNX opset 17) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 320×320 RGB) |
| Tipos de cuantizacion | float32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`sky-intratechs-v3.onnx`, 4,59 MB) |

Especificaciones de entrada/salida:

| Parametro | Valor |
|---|---|
| Entrada | `input`, float32 `[1, 3, 320, 320]`, RGB normalizado |
| Salida | `mask`, float32 `[1, 1, 320, 320]`, probabilidad de cielo con sigmoide aplicada |
| Umbral recomendado | 0,5 |
| Normalizacion | dividir por el máximo de la imagen; media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]` |
| Runtime probado | ONNX Runtime 1.32 en CPU |

## Arquitectura y entrenamiento

El modelo sigue la definición de arquitectura U²-Net (licencia Apache 2.0 del diseño original), una red de segmentación de tipo encoder-decoder anidado pensada para salient object detection con recursos limitados. La entrada se redimensiona a 320×320 (estirado, no con relleno) y la salida es un mapa de probabilidad de cielo por píxel, posteriormente reescalado al tamaño original mediante interpolación bilineal.

No se dispone de información pública sobre el número exacto de parámetros, el volumen de tokens o imágenes de entrenamiento, ni sobre el uso de técnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo. La model card indica que el conjunto de prueba principal consta de 818 imágenes (644 con cielo: 116 fotos reales y 528 compuestas; 174 sin cielo) y un conjunto adicional de 151 fotos reales de Open Images (113 con cielo, 38 sin cielo). Se documenta la procedencia de las imágenes de terceros en `attribution/image-credits.csv` y el uso de cielos CC0 de Poly Haven para las imágenes compuestas. Ni las imágenes de entrenamiento ni los scripts de entrenamiento se distribuyen en el repositorio.

## Capacidades

- Segmentación binaria de cielo en fotografías RGB mediante mapa de probabilidad por píxel.
- Generación de máscara utilizable para reemplazo de cielo con bordes suaves (mezcla alfa alrededor de 0,5).
- Discriminación entre ausencia de cielo, cielo pequeño (potencial falso positivo) y cielo real a partir del área cubierta (sugerencia de umbral en 5%).
- Ejecución en dispositivo sin GPU, con ONNX Runtime en CPU.
- Modelo de una sola tarea: no soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reemplazo de cielo en editores móviles: el modelo produce una máscara a 320×320 en ~48 ms sobre CPU, adecuada para una vista previa interactiva en tiempo real antes de aplicar el efecto final.
- Herramientas de edición semiautomática: cuando la máscara cubre menos del 5% de la imagen, la aplicación puede pedir confirmación al usuario en lugar de aplicar el cambio, reduciendo falsos positivos visibles.
- Procesado por lotes en servidor sin GPU: al ser un ONNX de 4,59 MB con operadores estándar, puede ejecutarse en contenedores CPU para normalizar cielos en catálogos de imágenes.
- Aplicaciones de escritorio con privacidad estricta: al no requerir envío de imágenes a la nube, encaja en flujos donde el usuario no quiere subir fotografías a servicios externos.
- Filtros creativos condicionados al cielo: calcular el porcentaje de cielo permite activar efectos solo en escenas con cielo real (por ejemplo, cielos dramáticos o atardeceres sintéticos).
- Integración en pipelines de vídeo fotograma a fotograma: el coste de 48 ms por fotograma en CPU permite procesar vídeo de baja cadencia o generar máscaras previas para composición posterior.
- Prototipado rápido con Python y ONNX Runtime: el código de ejemplo de la model card permite obtener la máscara y el reemplazo en pocas líneas, útil para validar la viabilidad antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba principal (818 imágenes: 644 con cielo, 174 sin cielo). Todos los valores son porcentajes con umbral 0,5.

| Metrica | Objetivo | Fotometis Sky | v1 | v2 | v3 |
|---|---|---|---|---|---|
| IoU | ≥ 90 | 77,2 | 91,2 | 91,9 | **92,1** |
| Boundary F-score (3 px) | ≥ Fotometis | 74,0 | 88,1 | 88,9 | **89,1** |
| Falsos positivos (informa cielo sin haberlo) | ≤ 5 | 37,9 | 6,3 | 6,9 | **4,6** |
| Cielos perdidos con área ≥ 5% | ≤ 2 | 9,9 | 2,3 | 1,8 | **1,5** |
| Área de edificio marcada como cielo | < Fotometis | 1,27 | **0,91** | 1,05 | 1,23 |
| Diferencia entre IoU global y peor grupo (puntos) | ≤ 8 | 25,5 | 12,3 | 6,7 | **6,0** |

En las 116 fotos reales del conjunto principal, el IoU es 64,4 para Fotometis Sky, 73,5 para v1, 78,2 para v2 y 79,0 para v3.

Conjunto adicional de 151 fotos reales de Open Images (113 con cielo, 38 sin cielo):

| Metrica | Objetivo | Fotometis Sky | v1 | v2 | v3 |
|---|---|---|---|---|---|
| IoU | ≥ 90 | 87,2 | 87,4 | 88,1 | **90,3** |
| Boundary F-score (3 px) | ≥ Fotometis | 70,4 | 72,0 | no disponible | no disponible |

Según la model card, v3 incumple dos objetivos en este conjunto adicional: 4 falsos positivos de 38 imágenes sin cielo y 3 cielos perdidos de 109.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU. El archivo ONNX ocupa 4,59 MB en float32.
- GPU recomendadas: no se requieren. Cualquier GPU con soporte de ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Ejecución en GPU de consumo: irrelevante para el caso de uso; el modelo cabe en cualquier dispositivo, incluidos móviles.
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.32 en CPU). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia medida: 48 ms en un Apple M5 Pro con 4 hilos de CPU para una entrada de 320×320.
- Throughput: no disponible.

## Comparativa con modelos similares

El autor publica una comparativa detallada en `COMPARISON.md` frente a Fotometis Sky (MIT) y sus versiones anteriores v1 y v2.

| Modelo | Licencia | IoU (conjunto principal) | Falsos positivos | Disponibilidad |
|---|---|---|---|---|
| sky-intratechs v3 | MIT | 92,1 | 4,6 | Repositorio Hugging Face |
| sky-intratechs v2 | no disponible | 91,9 | 6,9 | No publicado en el repositorio |
| sky-intratechs v1 | no disponible | 91,2 | 6,3 | No publicado en el repositorio |
| Fotometis Sky | MIT | 77,2 | 37,9 | Tercero, usado solo como referencia |

Fotometis Sky presenta un IoU notablemente inferior y una tasa de falsos positivos mucho mayor (37,9% frente a 4,6%). Las versiones v1 y v2 mejoran sustancialmente sobre Fotometis, y v3 es la mejor en IoU, Boundary F-score, falsos positivos, cielos perdidos y equidad entre grupos, aunque v1 obtiene mejor resultado en área de edificio marcada como cielo (0,91 frente a 1,23).

## Limitaciones y advertencias

- Resolución fija de 320×320: los objetos finos (por ejemplo, cables de tendido eléctrico) desaparecen con la máscara, como se muestra en el ejemplo de reemplazo de cielo de la model card.
- Rendimiento inferior en fotos reales frente a imágenes compuestas: el IoU en las 116 fotos reales del conjunto principal es 79,0, frente al 92,1 global.
- En el conjunto adicional de fotos reales de Open Images, v3 incumple dos objetivos: 4 falsos positivos de 38 imágenes sin cielo y 3 cielos perdidos de 109.
- La métrica de área de edificio marcada como cielo empeora respecto a v1 (1,23 frente a 0,91).
- El umbral del 5% para distinguir cielo real de parche pequeño es una sugerencia del autor, no un valor medido.
- El modelo solo marca cielo: no realiza relighting del suelo ni ajuste de color para que la escena coincida con el nuevo cielo; eso debe hacerlo la aplicación.
- Alucinaciones: no aplica en el sentido de generación de texto, pero sí existen falsos positivos (marcar como cielo regiones que no lo son, como ventanas).
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones relevantes; el diseño U²-Net subyacente es Apache 2.0.
- Idiomas: no aplica; el modelo no procesa texto.
- Documentación parcialmente en vietnamita (`MODEL_CARD.vi.md`, `NOTICE`), lo que puede dificultar la revisión de procedencia y licencias a lectores no familiarizados con el idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/intratechs/sky-intratechs
- Archivo del modelo: `sky-intratechs-v3.onnx` (en el repositorio)
- Métricas detalladas: `metrics-v3.json` (en el repositorio, claves en vietnamita)
- Model card completa en vietnamita: `MODEL_CARD.vi.md`
- Comparativa de versiones: `COMPARISON.md`
- Procedencia y licencias: `NOTICE`
- Créditos de imágenes: `attribution/image-credits.csv`
- Cielos CC0 de Poly Haven: `attribution/polyhaven-cc0-assets.csv`
- Licencia del diseño U²-Net: `licenses/APACHE-2.0.txt`
- Ejemplos: directorio `examples/` del repositorio
- Checksums: `sha256.txt`
