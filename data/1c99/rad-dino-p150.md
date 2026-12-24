# 1c99/rad-dino-p150

## Resumen

rad-dino-p150 es un paquete de despliegue para el modelo RAD-DINO de Microsoft Health Futures, un codificador de imágenes ViT-B/14 de 86,6 millones de parámetros entrenado con autosupervisión DINOv2 sobre radiografías de tórax. El paquete, publicado por el usuario 1c99, no modifica los pesos originales: los empaqueta con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) para ejecutarlos sobre hardware Tenstorrent p150 mediante la CLI `tt` y Docker.

Su relevancia es doble. Por un lado, ofrece un caso de uso concreto de inferencia de modelos de visión en aceleradores Tenstorrent, con dos perfiles de servicio (`fast` y `accurate`) que traducen los pesos a formatos de baja precisión del chipset. Por otro, la tarea en sí —extraer representaciones de radiografías de tórax— tiene demanda real en investigación médica: recuperación de imágenes por similitud, agrupamiento y entrenamiento de sondas lineales.

El modelo consume una imagen de 8 bits (JPEG o PNG, hasta 50 Mpx y relación de aspecto hasta 4), la redimensiona y recorta a 518×518, y devuelve un embedding CLS de 768 valores más, opcionalmente, la rejilla 37×37 de tokens de parche. Incluye además una sonda de regresión logística entrenada sobre 600 radiografías pediátricas de Kermany que devuelve una probabilidad de neumonía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (Vision Transformer, DINOv2 self-supervision) |
| Parametros totales | 86,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (encoder de imagen); entrada fija 518 x 518 px, 37 x 37 parches de 14 x 14 px |
| Tipos de cuantizacion | bfloat8_b (perfil `fast`, matmuls de bloques transformer), bf16 (pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), 0,35 GB en `microsoft/rad-dino` |

## Arquitectura y entrenamiento

RAD-DINO es un Vision Transformer base con parches de 14 píxeles y ancho de embedding de 768, entrenado con autosupervisión DINOv2 sobre radiografías de tórax, según describe el preprint arXiv:2401.10815 y el artículo posterior en Nature Machine Intelligence (2025). Los autores son F. Pérez-García, H. Sharma, S. Bond-Taylor et al. (Microsoft Health Futures). La idea central del trabajo es explorar si la autosupervisión en el dominio médico supera a la supervisión guiada por texto en encoders de imagen médica escalables.

El paquete 1c99/rad-dino-p150 reutiliza los pesos sin modificar. Lo que añade es la capa de despliegue: dos perfiles de servicio en la Tenstorrent p150. El perfil `fast` (por defecto) usa pesos bfloat8_b para las matmuls de los bloques transformer, matmuls a HiFi3, atención a HiFi2, LayerNorm a HiFi4 y acumulación fp32, con activaciones bf16. El perfil `accurate` mantiene pesos bf16 y lleva matmuls, atención y LayerNorm a HiFi4 con acumulación fp32. La primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos.

El preprocesado sigue la receta del procesador original: conversión a RGB, redimensionado bicúbico para que el lado menor mida 518 px y recorte central a 518×518. Las imágenes de 16 bits se rechazan y deben ventanearse primero a 8 bits. La sonda de neumonía incluida es una regresión logística ajustada sobre 600 radiografías pediátricas del conjunto Kermany, con umbral `1 / (1 + exp(-logit))`.

## Capacidades

- Extracción de features de imágenes: embedding CLS de 768 valores tras la LayerNorm final.
- Tokens de parche opcionales: rejilla 37×37×768 en formato `.npy` (float32, ~4,2 MB antes de base64), donde la fila `r * 37 + c` corresponde al parche de 14×14 px en la fila `r`, columna `c` del recorte de 518×518.
- Clasificación auxiliar de neumonía mediante sonda logística sobre el CLS (desactivable con `probe: false`).
- Procesado de JPEG y PNG de 8 bits (escala de grises convertida a RGB); hasta 50 Mpx y relación de aspecto hasta 4.
- Servidor HTTP propio: `POST /predict` para inferencia, `GET /health` y `GET /info` para estado; `GET /v1/models` es un stub.
- Selección de perfil de precisión en tiempo de servicio (`fast` o `accurate`).
- No ofrece generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Recuperación de imágenes por similitud: indexar embeddings CLS de una base de radiografías y hacer búsqueda vectorial (vecinos más cercanos) para localizar estudios morfológicamente parecidos.
- Agrupamiento exploratorio: aplicar K-means o UMAP sobre los 768 valores del CLS para detectar patrones o subgrupos en un conjunto de radiografías sin etiquetar.
- Entrenamiento de sondas y decodificadores: congelar RAD-DINO y entrenar un clasificador lineal o un adaptador sobre el CLS o sobre los tokens de parche, con un coste de entrenamiento muy bajo (86,6 M de parámetros y embeddings de 768 dimensiones).
- Segmentación por parches: usar la rejilla 37×37 de tokens de parche como características densas para un decodificador ligero que produzca máscaras o mapas de calor.
- Validación de protocolos de despliegue en Tenstorrent: probar la cadena `tt serve` → Docker → `tt-model-manager`, los perfiles `fast` y `accurate` y la compilación de kernels en una p150 antes de mover cargas mayores.
- Demo/integración de servicio de embeddings: el servidor devuelve JSON con `cls`, `cls_norm`, `probe` y `timing_ms`, suficiente para montar un microservicio de representaciones en investigación.
- Referencia académica reproducible: fijar los pesos en el commit `110cbc18d5133582e320b43d53bf5c44e410c936` de `microsoft/rad-dino` y comparar salidas entre el backend Tenstorrent y una referencia CPU fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del paquete no reporta métricas de ningún benchmark del modelo base ni del modelo desplegado. Tampoco incluye resultados de precisión comparando `fast` y `accurate` frente a la referencia de CPU. El único dato de rendimiento cualitativo mencionado es que la primera compilación de kernels tarda varios minutos y que el servidor está listo al registrar `Application startup complete`; los tiempos por petición se devuelven en el campo `timing_ms` de la respuesta (`decode`, `lock_wait`, `preprocess`, `model_call`, `probe`, `total`), pero no se publican valores concretos.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (el paquete está empaquetado para esa plataforma; la malla indicada en los perfiles es P150).
- Espacio en disco: 0,35 GB libres para los pesos `microsoft/rad-dino` (`model.safetensors`); el repositorio completo ocupa 2,7 GB.
- VRAM en GPU convencional: no disponible. El paquete no publica estimaciones para GPU NVIDIA ni AMD; la memoria depende de la gestión de memoria del dispositivo Tenstorrent.
- GPU recomendadas: no aplica; el código de servicio es el del backend Tenstorrent, no un servidor CUDA.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada. Como referencia orientativa del tamaño del modelo (86,6 M de parámetros en bf16, ~0,17 GB), un ViT de este tamaño sería manejable en una GPU de consumo, pero la ruta de despliegue empaquetada no la soporta de forma documentada.
- Opciones de despliegue: `tt serve 1c99/rad-dino-p150` (CLI de Tenstorrent, `uv tool install tenstorrent`) o `tt-model serve 1c99/rad-dino-p150`. Requiere Docker y hardware p150. El servidor expone su propia API HTTP en el puerto 20000 (o el siguiente libre), no una API compatible con OpenAI.
- Perfiles: `fast` (por defecto, bfloat8_b en matmuls, HiFi2/HiFi3/HiFi4) y `accurate` (bf16, HiFi4 en todo, acumulación fp32).
- Latencia y throughput: no disponible; los campos `timing_ms` de la respuesta permiten medirlos, pero no se publican cifras de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1c99/rad-dino-p150 | 86,6 M | Imagen 518 x 518 px | MIT | Hugging Face (0 descargas, 0 likes) | Paquete de despliegue sobre Tenstorrent p150; pesos de RAD-DINO sin modificar |
| microsoft/rad-dino | 86,6 M | Imagen 518 x 518 px | MIT | Hugging Face (modelo base oficial) | Modelo original de Microsoft Health Futures; ruta de despliegue estándar en PyTorch |
| Otros encoders médicos (BiomedCLIP, MedImageInsight) | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

La comparación directa más pertinente es con `microsoft/rad-dino`, del que este paquete es un derivado sin cambios de pesos: las diferencias son únicamente de empaquetado y hardware objetivo. No se dispone de resultados de benchmarks de ninguno de los dos en la información facilitada, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con radiografías de tórax, de modo que las features tienen poca utilidad fuera de ese dominio. La sonda de neumonía se ajustó sobre 600 imágenes pediátricas del conjunto Kermany, una muestra pequeña y poco representativa; los propios autores advierten que no es un clasificador para cuidados clínicos.
- Riesgo de alucinación: no aplica en el sentido generativo (es un encoder), pero un embedding o una probabilidad de neumonía mal calibrada puede inducir interpretaciones erróneas. La salida `p_pneumonia` es orientativa para investigación, no un diagnóstico.
- Limitaciones de entrada: solo JPEG y PNG de 8 bits; las imágenes de 16 bits se rechazan y deben ventanearse antes. Tope de 50 Mpx y relación de aspecto hasta 4. Las imágenes en escala de grises se convierten a RGB.
- Restricciones de licencia: MIT, tanto los pesos originales como el paquete. Permite uso comercial e investigación, pero conviene revisar también la licencia de los datos de la muestra incluida (Kermany, CC BY 4.0) y de los pesos originales en `microsoft/rad-dino`.
- Dependencia de hardware: el servidor requiere Tenstorrent p150 y Docker. No es una API compatible con OpenAI y `GET /v1/models` es un stub, por lo que herramientas cliente estándar pueden no funcionar sin adaptación.
- Campos desconocidos en la petición devuelven 422; el contrato de la API es rígido.
- Arranque lento: la primera ejecución compila kernels y tarda varios minutos.
- Madurez: el repositorio tiene 0 descargas y 0 likes y fue creado a finales de diciembre de 2026; conviene validar la reproducibilidad antes de integrarlo en producción.
- Idiomas: no disponible; no hay componente textual, por lo que el modelo no procesa lenguaje.
- La sonda provista no debe llevarse a producción clínica: se trata de una demostración de separabilidad de dos clases en un único conjunto público.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1c99/rad-dino-p150
- Modelo base oficial: https://huggingface.co/microsoft/rad-dino
- Paper (Nature Machine Intelligence, 2025): https://www.nature.com/articles/s42256-024-00965-w
- Preprint: https://arxiv.org/abs/2401.10815
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Cliente de ejemplo (`code/tt_rad_dino/server/client.py`): https://huggingface.co/1c99/rad-dino-p150/tree/main/code/tt_rad_dino/server
- Evidencia de smoke test del perfil `fast` (release v0.1.0): https://huggingface.co/1c99/rad-dino-p150/tree/main/packaging/evidence/p150
