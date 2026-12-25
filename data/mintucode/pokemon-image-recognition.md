# mintucode/pokemon-image-recognition

## Resumen

`mintucode/pokemon-image-recognition` es un clasificador de imagenes ONNX de dominio especifico, desarrollado por el usuario mintucode, que reconoce 1.351 formas de Pokemon (1.025 especies, generaciones 1 a 9) a partir de ilustraciones 2D, cartas coleccionables, capturas de anime, peluches, figuras y fotos de camara. Se construye sobre la torre de vision de `google/siglip-base-patch16-224` (embeddings L2-normalizados de 768 dimensiones) y una cabeza de prototipos coseno por clase.

Su relevancia practica esta en el empaquetado: un unico archivo ONNX INT8 de 97,6 MB que se ejecuta con `onnxruntime`, `pillow` y `numpy`, sin PyTorch, sin `transformers`, sin FAISS y sin llamadas a PokeAPI en tiempo de ejecucion. Con 37,9 ms de latencia media en CPU (batch 1), esta pensado para aplicaciones web, moviles y dispositivos edge donde no hay GPU.

La innovacion principal es la construccion de prototipos multimodales: cada clase combina un 0,55 de peso visual SigLIP con un 0,45 de peso de descripciones textuales multi-dominio (foto real, peluche/figura, artwork/carta, nombre + tipo). Esto ataca el cambio de dominio que suele degradar los clasificadores entrenados solo con artwork 2D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision `google/siglip-base-patch16-224` + cabeza de prototipos normalizados por similitud coseno |
| Parametros totales | No disponible (tamano del repo: 0,5 GB; ONNX INT8: 97,6 MB; FP32: 358,5 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagen) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (`QUInt8` MatMul/Gemm); INT8 es el formato por defecto |
| Idiomas soportados | Ingles (`en`) en las etiquetas y metadatos |
| Licencia | MIT |
| Formato de pesos | ONNX (modelo completo, INT8 por defecto); cabezas alternativas en `pokemon_head.safetensors` y `pokemon_head.pt` de forma `(1351, 768)` |
| Dimension del embedding | 768 (L2-normalizado) |
| Clases de salida | 1.351 formas / 1.025 especies (Gen 1-9, #1-#1025) |
| Libreria | `onnxruntime` |
| Version | 1.1.0 |
| Pipeline | `image-classification` |
| Dependencias en runtime | `onnxruntime`, `pillow`, `numpy` (opcional: `huggingface_hub`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagen en dos etapas. La primera es la torre visual de SigLIP (`siglip-base-patch16-224`), que produce un embedding de 768 dimensiones que se normaliza en L2. La segunda es una cabeza de prototipos: una matriz de 1.351 vectores prototipo de 768 dimensiones, sobre la que se calcula similitud coseno contra el embedding de la imagen para obtener la clase predicha. Los prototipos se exportan ademas como matrices independientes en safetensors y PyTorch.

Lo diferencial es como se construyen esos prototipos. Cada clase fusiona pesos visuales de artwork oficial (0,55) con un ensamblado de prompts de texto en varios dominios (0,45), generado con el codificador de texto de SigLIP. Los prompts cubren descripciones como foto real, peluche o figura, artwork oficial o carta coleccionable, y nombre mas tipo. El autor justifica este diseno por el cambio de dominio: los clasificadores ajustados unicamente con artwork 2D fallan en peluches 3D, figuras y fotos de camara.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni si hubo RLHF o DPO (no aplica de forma directa a un clasificador de este tipo). Tampoco se describe el proceso de cuantizacion INT8 mas alla del tipo de operadores usados (`QUInt8` en MatMul y Gemm). El paquete no incluye imagenes con derechos de autor: solo pesos numericos y metadatos estructurados, segun la model card.

## Capacidades

- Clasificacion de imagenes en 1.351 formas de Pokemon, incluidas formas regionales (por ejemplo Raichu Alola), Mega Evoluciones, Gigantamax, Cap, Cosplay y variantes alternativas.
- Reconocimiento cross-domain: artwork 2D, cartas TCG, capturas de anime, peluches, figuras, pegatinas y fotos de camara reales.
- Clasificacion zero-shot derivada de prototipos multimodales texto+imagen, sin necesidad de reentrenamiento por dominio.
- Salida con etiquetas y metadatos estructurados via `labels.json`: ID de Pokedex Nacional, tipos y cadenas de evolucion, con un archivo minificado de 764,0 KB.
- Ejecucion completamente offline, sin llamadas a PokeAPI ni dependencia de PyTorch o `transformers`.
- Inferencia en CPU con bajo coste computacional (37,9 ms medios por imagen, batch 1, single-thread).
- Compatibilidad con inferencia en navegador mediante `onnxruntime-web`.
- No soporta generacion de texto, tool calling, agentes, vision generalista fuera del dominio Pokemon ni audio.

## Casos de uso

- Pokedex en tiempo real con camara en movil, PWA web o Raspberry Pi: el modelo clasifica juguetes, figuras, cartas o pantallas a unos 38 ms por fotograma en CPU y el pack de metadatos permite mostrar tipos, habilidades y evoluciones sin conexion.
- Escaneres de cartas TCG y gestores de coleccion: se recorta el arte de la carta y se clasifica la forma concreta; la salida se mapea directamente a ID de Pokedex Nacional y familia evolutiva para llevar inventario.
- Identificacion de merchandising (peluches, figuras, pegatinas, ropa): los prototipos multimodales con descripciones de peluche y figura permiten reconocer objetos 3D sin datasets especificos; el ejemplo de la model card da 82,60 por ciento de confianza en un peluche de Pikachu.
- Bots de Discord o Telegram como companion de juegos: inferencia en CPU de ~38 ms con coste de hosting sin GPU, util para identificar siluetas o spawns y para juegos de trivia.
- Aplicaciones web en el navegador: ejecucion con `onnxruntime-web` dentro de React, Next.js o Vite sin coste de servidor; las imagenes del usuario no salen del dispositivo, lo que reduce exposicion de datos y latencia.
- Filtrado y etiquetado en pipelines de moderacion o catalogacion de contenido: procesamiento por lotes en CPU sobre imagenes de una comunidad o tienda para etiquetar automaticamente los Pokemon presentes y enlazarlos con metadatos.
- Demos educativas y proyectos de aprendizaje de vision por computador en dispositivos: ejemplo autocontenido de clasificacion con cuantizacion INT8 para ensenar despliegue edge sin frameworks pesados.

## Benchmarks y rendimiento

Evaluacion local en CPU (`CPUExecutionProvider`, batch 1, runtime single-thread) sobre una muestra estratificada determinista de 120 formas de generaciones 1 a 9 (incluidas regionales, Mega y Gigantamax, y Cap) mas una foto out-of-domain de un peluche 3D de Pikachu.

| Formato | Tamano | Top-1 (120 formas) | Top-5 (120 formas) | Peluche Pikachu | Latencia CPU media |
|---|---|---|---|---|---|
| FP32 (base) | 358,5 MB | 95,83 % (115/120) | 100,00 % (120/120) | 86,44 % | 37,0 ms |
| FP16 | 179,5 MB | 95,83 % (115/120) | 100,00 % (120/120) | 86,53 % | 81,7 ms |
| INT8 (por defecto) | 97,6 MB | 96,67 % (116/120) | 100,00 % (120/120) | 82,60 % | 37,9 ms |

Predicciones representativas con el modelo INT8:

| Dominio | Entrada | Prediccion #1 | Confianza | Latencia |
|---|---|---|---|---|
| Peluche 3D | Peluche de Pikachu | Pikachu | 82,60 % | 36,4 ms |
| Artwork 2D | `pikachu` | Pikachu | 99,19 % | 36,4 ms |
| Variante regional | `raichu-alola` | Raichu Alola | 99,95 % | 36,4 ms |
| Mega Evolucion | `charizard-mega-x` | Charizard Mega X | 99,83 % | 36,4 ms |
| Artwork 2D | `charizard` | Charizard | 99,13 % | 36,4 ms |
| Artwork 2D | `bulbasaur` | Bulbasaur | 99,96 % | 36,4 ms |
| Artwork 2D | `gengar` | Gengar | 99,99 % | 36,4 ms |
| Artwork 2D | `mewtwo` | Mewtwo | 99,44 % | 36,4 ms |
| Artwork 2D | `lucario` | Lucario | 99,50 % | 36,4 ms |
| Artwork 2D | `sylveon` | Sylveon | 100,00 % | 36,4 ms |

Ademas, `labels.json` pasa de 1.030,1 KB a 764,0 KB con minificacion (-25,8 %). No se han publicado resultados frente a conjuntos externos como ImageNet u otros benchmarks genericos, ni comparaciones con otros clasificadores de Pokemon.

## Requisitos de hardware

- VRAM estimada: no aplica para el modelo por defecto, que corre en CPU. El archivo INT8 ocupa 97,6 MB, lo que permite cargarlo en memoria en dispositivos con muy poca RAM; en GPU la huella de memoria seria del orden de cientos de MB pero el autor no publica cifras especificas.
- GPU recomendadas: no se especifican en la informacion disponible; el diseno no requiere GPU. Cualquier GPU consumer con soporte de ONNX Runtime (por ejemplo, RTX 4090 o series inferiores) serviria, aunque no hay datos medidos.
- Cabe en GPU consumer: si, pero es innecesario: el modelo esta optimizado para CPU y para navegador.
- Dispositivos edge: por sus 97,6 MB y su latencia de ~38 ms en CPU, es apto para Raspberry Pi, telefonos y navegadores via `onnxruntime-web`.
- Opciones de despliegue: ONNX Runtime (Python y JS/Web), ejecucion dentro de React, Next.js o Vite con `onnxruntime-web`, y carga de la cabeza de clasificacion en `safetensors` o `.pt`. No se mencionan configuraciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes de este tipo.
- Latencia y throughput: 37,9 ms de media por imagen en CPU single-thread con batch 1 (INT8); 37,0 ms en FP32 y 81,7 ms en FP16. No se publica throughput agregado con batching ni datos en GPU.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de clasificacion de Pokemon (por ejemplo, clasificadores ajustados sobre EfficientNet o ViT) en la informacion proporcionada, ni de resultados cruzados. La comparativa se limita a las variantes del propio modelo:

| Variante | Tamano | Top-1 (120 formas) | Top-5 (120 formas) | Peluche Pikachu | Latencia CPU | Licencia |
|---|---|---|---|---|---|---|
| Este modelo INT8 | 97,6 MB | 96,67 % | 100,00 % | 82,60 % | 37,9 ms | MIT |
| Este modelo FP16 | 179,5 MB | 95,83 % | 100,00 % | 86,53 % | 81,7 ms | MIT |
| Este modelo FP32 | 358,5 MB | 95,83 % | 100,00 % | 86,44 % | 37,0 ms | MIT |

## Limitaciones y advertencias

- Dominio cerrado: solo reconoce las 1.351 formas de Pokemon del espacio de etiquetas; cualquier imagen ajena devolvera igualmente una clase, con riesgo de falsos positivos en aplicaciones reales.
- Riesgo de alucinacion de clase: al no incluir una clase "desconocido", conviene aplicar un umbral de similitud coseno antes de mostrar resultados en produccion.
- Sesgo hacia artwork 2D: en ilustraciones oficiales la confianza supera el 99 %, pero en peluches y fotos reales baja a ~82-86 %; la precision fuera de dominio es inferior y dependera de la calidad de la imagen.
- Evaluacion limitada: los resultados proceden de una muestra estratificada de 120 formas y de una unica foto de peluche, no de un conjunto de test amplio; el Top-1 de 96,67 % en INT8 equivale a 4 fallos de 120, por lo que la diferencia frente a FP32 (un fallo mas) no es estadisticamente concluyente.
- Idioma: los metadatos y prompts estan en ingles; no se declara soporte multilingue.
- Se necesita una etapa previa de deteccion y recorte en escenas con varios Pokemon o con la criatura ocluida; el modelo clasifica la imagen completa o el recorte que se le pase.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; el autor declara que no se incluyen imagenes con copyright, solo pesos y metadatos. El modelo tambien queda sujeto a los terminos de la licencia de la torre SigLIP de Google sobre la que se construye.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni mantenimiento garantizado.
- En produccion conviene fijar la version (1.1.0) y verificar la compatibilidad de `onnxruntime` con el operador `QUInt8` en la plataforma objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mintucode/pokemon-image-recognition
- Torre de vision base (referenciada): google/siglip-base-patch16-224 (https://huggingface.co/google/siglip-base-patch16-224)
- Paper de SigLIP: no disponible en la informacion proporcionada
- Repositorio de codigo, blog o demo: no disponible en la informacion proporcionada
