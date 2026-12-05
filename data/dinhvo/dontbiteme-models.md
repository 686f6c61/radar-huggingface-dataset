# DinhVo/dontbiteme-models

## Resumen

Don't Bite Me (v1) es un paquete de modelos para dispositivos moviles publicado por DinhVo que implementa el codificador de imagenes SigLIP 2 ViT-B/32 a 256 px de Google, convertido a Core ML y LiteRT con pesos int8, junto con una serie de cabezas ligeras definidas en JSON para clasificar riesgo de mordida canina en clips de video. No es un modelo de lenguaje ni un modelo generativo: es un extractor de caracteristicas visuales (pipeline `image-feature-extraction`) empaquetado para ejecucion totalmente local en iOS 17+ y Android, sin subida de datos a servidores.

El modelo resuelve un problema muy acotado: dar a la app "Don't Bite Me" una senal adicional opcional, descargable bajo demanda, para indicar "ten cuidado" cuando detecta un perro en actitud potencialmente peligrosa. La arquitectura subyacente es un Vision Transformer B/32 (parche 32x32, 256 px de entrada) que produce embeddings L2-normalizados de 768 dimensiones; sobre esos embeddings se aplican prompts de texto tipo SigLIP para compuertas de perro y de sueno, y una cabeza lineal de riesgo.

Su relevancia es practica mas que investigadora: demuestra un flujo completo de despliegue on-device con cuantizacion int8, verificacion de paridad criptografica (sha256), pruebas doradas y una referencia ejecutable en Python de las formulas de las cabezas. La licencia Apache-2.0 y el tamano reducido (95-110 MB) lo hacen facilmente reproducible, aunque su rendimiento medido es deliberadamente conservador y el propio autor advierte que es "debil por si solo".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP 2 ViT-B/32, parche 32, entrada 256x256) |
| Parametros totales | no disponible (repo de 0,2 GB; pesos int8 de 95-110 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | int8 (pesos) en Core ML y LiteRT |
| Idiomas soportados | no disponible (modelo de vision; los prompts de texto estan en el JSON de cabezas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (iOS), LiteRT `.tflite` (Android), JSON de cabezas (`heads_v1.json`) |

## Arquitectura y entrenamiento

El componente principal es el image tower de SigLIP 2 ViT-B/32 a 256 px de Google, un transformer de vision con atencion global sobre parches de 32x32 que devuelve un embedding de 768 dimensiones L2-normalizado. Sobre ese embedding se aplican cabezas definidas de forma determinista en `heads_v1.json`: una compuerta de perro basada en similitud coseno contra vectores de prompt (8 prompts agrupados), una cabeza lineal de riesgo (`dot(risk.weights, e) + risk.bias`) y un conjunto de prompts de sueno. Las formulas exactas, incluida la agregacion temporal por clip (media alfa y media movil maxima sobre frames espaciados 500 ms), estan documentadas y tienen referencia ejecutable en `v1/reference/heads_ref.py`.

No se detalla en la informacion disponible el proceso de entrenamiento del backbone (SigLIP 2 se entrena con aprendizaje contrastivo imagen-texto), ni el numero de tokens, composicion del dataset o si hubo RLHF/DPO; al ser un modelo de vision, esas categorias no aplican directamente. Lo que si se documenta es el ajuste de umbrales y cabezas sobre 202 clips publicos de YouTube (10-15 s), divididos por uploader en dev y test, con etiquetado realizado por modelos y no por expertos. La innovacion tecnica destacable es el empaquetado on-device: preprocesado identico en ambas plataformas (recorte cuadrado centrado en la caja del perro, redimensionado bilineal antialias, normalizacion `x/127.5 - 1` embebida en el modelo), verificacion sha256 por fichero y pruebas de paridad con coseno minimo de 0,98 frente a PyTorch fp32.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings de 768 dimensiones L2-normalizados a partir de imagenes RGB de 256x256.
- Deteccion de presencia de perro mediante compuerta de prompts (similitud coseno contra 8 vectores de prompt).
- Puntuacion de riesgo de mordida por frame mediante cabeza lineal sobre el embedding.
- Deteccion de perro dormido o en calma mediante prompts especificos (deshabilitada en v1 por exceso de falsos positivos en perros tranquilos tumbados).
- Agregacion temporal a nivel de clip: calculo de `modelDogRatio`, `clipRisk` y `modelBite` sobre frames ordenados cada 500 ms.
- Ejecucion totalmente local en iOS 17+ (Core ML) y Android (LiteRT), sin subida de imagenes, video ni audio.
- Inferencia con cuantizacion int8 con paridad medida frente a fp32 (coseno minimo 0,995 en Core ML, 0,985 en LiteRT).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni vision generativa.

## Casos de uso

- Senal de aviso en apps de comportamiento canino: la app puede mostrar "ten cuidado" cuando `modelBite` se activa sobre un clip corto, usando el embedding y la cabeza de riesgo en el propio telefono sin enviar video a la nube.
- Procesamiento de video en tiempo real en el dispositivo: el recorte cada 500 ms y la latencia de 12-26 ms por frame en Mac M3 Pro permiten analizar clips de 10-15 s sin coste de servidor.
- Filtrado previo de contenido en pipelines de moderacion: la compuerta de perro (`modelDogRatio < 0.30`) descarta clips sin perro antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Investigacion en vision on-device: sirve como referencia reproducible de conversion Core ML/LiteRT con int8, incluyendo pruebas doradas y verificacion sha256, para equipos que quieran replicar el flujo con otros backbones.
- Prototipado de clasificadores lineales sobre embeddings congelados: la cabeza lineal de riesgo y las formulas en `heads_ref.py` son un ejemplo minimo de como anadir tareas ligeras sobre un encoder SigLIP sin reentrenar el backbone.
- Evaluacion de paridad numerica entre plataformas: los fixtures de paridad (coseno >= 0,98) permiten validar que las versiones iOS y Android producen decisiones equivalentes antes de publicar.
- Docencia o demos de cuantizacion int8: el repositorio muestra el impacto medido de la cuantizacion (coseno minimo 0,985-0,995) y el cambio en decisiones (0 flips en 101 clips de test), util como caso de estudio.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 54 clips de test con etiquetas seguras (17 con riesgo de mordida, 29 en calma, 8 no usables), de un total de 202 clips publicos de YouTube:

| Metrica | Valor |
|---|---|
| AUC de la cabeza de riesgo (mordida vs calma), iOS / Android | 0,84 / 0,80 (dev 0,89) |
| `modelBite` en umbral (<= 5% falsas alarmas en calma, dev), iOS | 5 de 17 clips con riesgo, 0 de 29 en calma |
| `modelBite` en umbral, Android | 3 de 17 clips con riesgo, 1 de 28 en calma |
| Compuerta de perro (`modelDogRatio < 0.30` = sin perro) | 6 de 8 clips no usables detectados, 0 de 46 clips buenos rechazados |
| Core ML int8 vs PyTorch fp32 (200 frames) | coseno minimo 0,995, mediana 0,9993 |
| LiteRT int8 vs PyTorch fp32 (200 frames, CPU) | coseno minimo 0,985, mediana 0,997 |
| Decisiones alteradas por los modelos on-device (101 clips de test) | 0 flips de `modelBite` en ambas plataformas |
| Tamano Core ML | 95 MB (84 MB comprimido) |
| Latencia Core ML (Mac M3 Pro) | 12 ms GPU, 26 ms CPU por frame |
| Tamano LiteRT | 110 MB |
| Latencia LiteRT (Mac M3 Pro, 4 hilos) | 16 ms por frame (estimacion en movil de gama media: 60-150 ms) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo corre en memoria unificada o RAM de dispositivo. En escritorio, los 95-110 MB de pesos int8 caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: en iOS, Neural Engine y GPU via Core ML (unidades de computo automaticas); en Android, CPU o GPU via LiteRT. En escritorio, cualquier GPU con soporte Core ML o LiteRT; el autor midio en un Mac M3 Pro.
- Cabe en GPU consumer: si, en cualquier GPU moderna (RTX 3060 o superior, Apple Silicon, integradas recientes), dado el tamano de 95-110 MB.
- Opciones de despliegue: Core ML (`MLModel.compileModel`) en iOS 17+, LiteRT en Android, y la referencia Python (`heads_ref.py`) para validacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 12 ms GPU / 26 ms CPU por frame en Mac M3 Pro con Core ML; 16 ms por frame con LiteRT a 4 hilos; 60-150 ms por frame estimados en movil de gama media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Don't Bite Me v1 (este) | no disponible (ViT-B/32 int8, 95-110 MB) | imagen 256x256, embedding 768-d | AUC 0,80-0,84 en tarea de riesgo de mordida | Apache-2.0 | Hugging Face (repo propio) |
| SigLIP 2 ViT-B/32 (timm) | ~93 M (B/32) | imagen 256x256, embedding 768-d | no disponible en esta ficha | Apache-2.0 | Hugging Face / timm |
| CLIP ViT-B/32 (OpenAI) | ~88 M | imagen 224x224, embedding 512-d | no disponible en esta ficha | MIT | Hugging Face / open_clip |
| MobileNetV3 (clasificacion) | ~5,4 M (large) | imagen 224x224, logits | no disponible en esta ficha | Apache-2.0 | TensorFlow Hub / timm |

La comparativa es orientativa: los datos de SigLIP 2, CLIP y MobileNetV3 no se han verificado en la informacion proporcionada y se incluyen solo como referencia de categoria (encoder visual ligero). El valor diferencial de este paquete no es el backbone, sino el empaquetado on-device con cabezas especificas y pruebas de paridad.

## Limitaciones y advertencias

- El propio autor califica el modelo como "debil por si solo": en el umbral elegido solo marca aproximadamente un tercio de los clips claramente riesgosos.
- Evaluacion sobre muestra pequena (54 clips de test) y con etiquetas generadas por modelos, no por expertos; los numeros son indicativos, no garantias.
- Entrenado y evaluado sobre video web de baja resolucion; se requiere validacion con clips grabados con movil y etiquetados por expertos antes de usar el modelo para decir "calma".
- La cabeza de sueno esta deshabilitada en v1 (`sleeping.enabled: false`) porque marcaba demasiados perros tranquilos tumbados.
- Riesgo de alucinacion en sentido figurado: la cabeza lineal puede producir puntuaciones de riesgo espurias en escenas sin perro si la compuerta falla; por eso existe `modelDogRatio` como filtro previo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la atribucion a SigLIP 2 de Google es obligatoria; el repositorio incluye `LICENSE`.
- No es una garantia de seguridad: el manifiesto fija `allowNoBite: false`, de modo que la app nunca puede afirmar "no muerde" basandose en este modelo.
- No soporta texto, audio, tool calling ni agentes; cualquier caso de uso que requiera lenguaje natural queda fuera de su alcance.
- Dependencia de la version de iOS (17+) y de la plataforma Android para LiteRT; la paridad entre plataformas debe verificarse con los fixtures incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DinhVo/dontbiteme-models
- Modelo base SigLIP 2 ViT-B/32 en timm: https://huggingface.co/timm/ViT-B-32-SigLIP2-256
- Paper de SigLIP 2 referenciado en los tags: https://arxiv.org/abs/2502.14786
- Referencia ejecutable de las cabezas: `v1/reference/heads_ref.py` dentro del repositorio
- Manifiesto con hashes y versiones: `v1/manifest.json` dentro del repositorio
