# GwenRB/cosplay-characters

## Resumen

`GwenRB/cosplay-characters` es un clasificador de imágenes que identifica al personaje al que se disfraza una persona en una fotografía de cosplay. Lo desarrolla el usuario GwenRB y cubre 597 personajes de anime, videojuegos, cómics y cine, incluyendo variantes de vestuario como "2B (Christmas version)" o "Kitagawa Marin (Rizu Kyun)". El modelo clasifica el disfraz, no a la persona: todas las clases corresponden a personajes, nunca a cosplayers.

Técnicamente es un ViT-B/16 de SigLIP 2 (`timm/vit_base_patch16_siglip_224.v2_webli`) afinado completamente, con 93.343.317 parámetros y 224 px de entrada. La versión más reciente, publicada el 30 de diciembre de 2026, aplica una corrección de sesgo en los pesos sin reentrenar y alcanza un 88,5 % de Top-1 y un 93,9 % de Top-3 sobre 17.290 fotos de cosplayers no vistos con ese disfraz.

Su relevancia radica en que resuelve una tarea de nicho con evaluación honesta por identidad (las fotos de un mismo cosplayer van íntegras a entrenamiento o a test) y con licencia Apache 2.0, lo que permite integrarlo en aplicaciones propias sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (SigLIP 2, `vit_base_patch16_siglip_224.v2_webli`) |
| Parametros totales | 93.343.317 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 224 x 224 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas oficiales) |
| Idiomas soportados | No disponibles (clasificación de imágenes; las etiquetas son nombres de personaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `timm`) |
| Numero de clases | 597 personajes |
| Tamaño del repositorio | 1,3 GB |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo parte de SigLIP 2 ViT-B/16 (`timm/vit_base_patch16_siglip_224.v2_webli`), un transformer de visión con parches de 16 x 16 sobre entradas de 224 x 224 píxeles, y se afina por completo (no con adaptadores) como cabeza de clasificación de 597 clases. El entrenamiento usa 40.783 fotos de 197 cosplayers, con una partición de test de 17.290 fotos de otros cosplayers. La separación se hace por cosplayer: todas las fotos de un cosplayer con un personaje concreto van a entrenamiento o a test, nunca se dividen; los personajes con un único cosplayer se entrenan con él y se evalúan con una foto.

Los datos proceden de publicaciones públicas de cosplayers, etiquetadas a mano por personaje y con ayuda de versiones anteriores del propio modelo (etiquetado asistido iterativo). En la versión del 30 de diciembre de 2026 no hay reentrenamiento: se aplica una corrección de sesgo en los pesos que rebaja la puntuación de cada personaje según su número de fotos de entrenamiento y reescala la confianza, para contrarrestar la tendencia previa a responder con personajes sobrerrepresentados (Makima, 2B, Frieren).

## Capacidades

- Clasificación de imágenes en 597 clases de personaje (anime, videojuegos, cómics y cine), incluyendo variantes de vestuario.
- Identificación del disfraz a partir de una única fotografía, sin partes de cuerpo ni metadatos adicionales.
- Devuelve una distribución de probabilidad sobre las 597 clases, apta para Top-1 y Top-3.
- No identifica personas: todas las etiquetas son personajes.
- Soporte de tool calling / function calling: no aplica (modelo de visión puro).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no disponibles; las etiquetas son nombres propios de personaje.
- Capacidades especiales: corrección de sesgo integrada en los pesos, sin configuración extra por parte del usuario.

## Casos de uso

- Etiquetado automático de galerías de fotos de convenciones: el modelo asigna un personaje a cada foto y permite clasificar miles de imágenes por personaje con un 88,5 % de Top-1, reduciendo el trabajo manual de etiquetado.
- Búsqueda y filtrado en archivos de cosplay: indexar un archivo personal o de una asociación y recuperar fotos por personaje (por ejemplo, todas las de "2B (Christmas version)").
- Moderación y organización de comunidades: agrupar publicaciones por personaje en foros o discords de cosplay, marcando las de baja confianza (por debajo del 50 %) para revisión humana.
- Aplicación de escritorio: el proyecto `cosplay-character-identifier` descarga el modelo y abre una página local donde se arrastran fotos y se obtiene el nombre del personaje, sin enviar imágenes a la nube.
- Segmentación de conjuntos de datos para entrenamiento: usar el modelo como preetiquetador en la construcción de datasets de personajes, con revisión manual de los casos dudosos.
- Análisis de tendencias en eventos: contar qué personajes aparecen más en las fotos de una convención para informes de afluencia temática.
- Integración en pipelines de visión con `timm`: al ser un modelo estándar de `timm` en safetensors, se carga con `timm.create_model` y se despliega en servidores de inferencia de visión existentes.

## Benchmarks y rendimiento

Resultados sobre 17.290 fotos de test de cosplayers no vistos con ese disfraz (versión del 15 de diciembre de 2026, con y sin la corrección de sesgo):

| Metrica | Sin correccion | Con correccion |
|---|---|---|
| Top-1 | 86,8 % | 88,5 % |
| Top-3 | 93,0 % | 93,9 % |
| Macro-F1 | 70,4 % | 71,6 % |
| Recall medio por personaje | 74,6 % | 79,0 % |
| Personajes con un solo cosplayer | 35 % | 54 % |
| Personajes con diez o mas cosplayers | 94,1 % | 93,5 % |

Desglose por volumen de datos (versión actual): los personajes entrenados con diez o más cosplayers se aciertan el 93,5 % de las veces; los entrenados con un solo cosplayer, el 53,7 %. No se han publicado resultados de benchmarks en la información disponible más allá de estos datos de evaluación propia del autor.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 93,3 M de parámetros; en fp32 ocupa unos 373 MB de pesos, en fp16/bf16 unos 187 MB. El repositorio de 1,3 GB incluye el checkpoint del modelo base y artefactos adicionales, no solo los pesos finales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre para inferencia puntual; las GPU de datacenter (A100, H100) solo tienen sentido para procesar lotes grandes de imágenes en paralelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 o superiores, y también en Apple Silicon y en CPU para uso puntual.
- Opciones de despliegue: carga directa con la librería `timm` (formato safetensors), la aplicación `cosplay-character-identifier` para uso local, o un servidor de inferencia propio basado en PyTorch. No se documentan conversiones a ONNX, GGUF ni despliegue con vLLM/Ollama/TGI (no son aplicables a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada. Con un ViT-B/16 a 224 px se espera procesamiento por lotes eficiente en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La alternativa más directa es el modelo base sin afinar, `timm/vit_base_patch16_siglip_224.v2_webli`, que es un codificador de visión y texto sin cabeza de clasificación de personajes y, por tanto, no ofrece esta tarea.

| Modelo | Parametros | Clases de personaje | Licencia | Disponibilidad |
|---|---|---|---|---|
| GwenRB/cosplay-characters | 93,3 M | 597 | Apache 2.0 | Hugging Face, `timm` |
| timm/vit_base_patch16_siglip_224.v2_webli | ~93 M (modelo base) | No (sin cabeza de clasificación de personajes) | No disponible en la información | Hugging Face, `timm` |
| Alternativas de clasificación de personajes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo por volumen de datos: los personajes con pocos cosplayers (uno solo) se reconocen con un 53,7 % frente al 93,5 % de los que tienen diez o más. La precisión por personaje es desigual y el Macro-F1 (71,6 %) es notablemente inferior al Top-1, señal de esa descompensación.
- Falsa confianza: el modelo siempre responde con uno de los 597 personajes, incluso ante una persona sin disfraz o disfrazada de un personaje fuera del catálogo. El autor recomienda tratar las respuestas por debajo del 50 % de confianza como "no seguro".
- Efecto secundario de la corrección de sesgo: según el propio autor, produce respuestas incorrectas ligeramente más confiadas en personajes que el modelo no conoce.
- Cobertura cerrada: 597 personajes no cubren todo el catálogo de anime, juegos, cómics y cine; un personaje ausente nunca se identificará correctamente.
- Sesgos de representación: los datos provienen de publicaciones públicas de 197 cosplayers, con lo que pueden reflejar sesgos de género, iluminación, estilo fotográfico y popularidad de ciertos personajes.
- Riesgo de alucinación: no hay generación de texto, pero sí el riesgo descrito de asignar una etiqueta equivocada con alta confianza.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con atribución y aviso de cambios; conviene revisar las condiciones del modelo base en `timm` antes de productos derivados.
- Caveat para producción: el autor mantiene el modelo en evolución (la versión del 30 de diciembre de 2026 modifica los pesos), por lo que conviene fijar una revisión concreta del repositorio para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GwenRB/cosplay-characters
- Listado de personajes y fotos por personaje (LABELS.md): https://huggingface.co/GwenRB/cosplay-characters/blob/main/LABELS.md
- Modelo base: https://huggingface.co/timm/vit_base_patch16_siglip_224.v2_webli
- Aplicación local `cosplay-character-identifier`: https://github.com/GwenRB/cosplay-character-identifier
- Imagen de evolución por entrenamiento: https://huggingface.co/GwenRB/cosplay-characters/resolve/main/progress.png
