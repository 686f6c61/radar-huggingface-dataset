# DedeProGames/Depther

## Resumen
Depther es una red neuronal pequena desarrollada por DedeProGames que estima de forma automatica los mapas de relieve y de materiales (altura, normales, rugosidad, oclusion ambiental, metal y emision/luz, esta ultima desde la version 1.1) a partir de la textura de color de un bloque de Minecraft. Funciona como modelo de conversion imagen a imagen con licencia MIT y esta disenada para ejecutarse dentro de un shader: el shader pack Alvorada para Iris ejecuta la misma red en la propia tarjeta grafica a medida que cada textura aparece en pantalla.

La red es una U-Net con cuatro niveles (64, 32, 16 y 8 pixeles), entre 32 y 192 canales y aproximadamente 2,06 millones de pesos. Tiene variantes mas pequenas (Minis de 2.823 parametros) pensadas para ganar velocidad en GPU y una variante experimental HD 4x que genera texturas de 256x256. El proyecto es experimental: las salidas son estimaciones hechas a partir de una sola imagen, no mediciones reales del bloque, y el propio autor lo advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en forma de U (U-Net) con cuatro escalas (64, 32, 16 y 8 pixeles), 32 a 192 canales; convoluciones 3x3 y 1x1 con relleno circular (wrapped padding), activacion leaky ReLU y upsampling por vecinos mas cercanos |
| Parametros totales | 2.060.134 (Depther 1.0 Preview); 2.060.167 (versiones 1.1, 1.2 y 1.3); 2.823 (variantes Mini); 2.106.537 (HD 4x experimental) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: modelo de imagen a imagen sobre texturas de 64x64 texeles (los mayores se reescalan) |
| Tipos de cuantizacion | Peso en coma flotante (safetensors, libreria PyTorch); no se documenta cuantizacion especifica en la informacion disponible |
| Idiomas soportados | en, pt (etiquetas; el modelo no procesa lenguaje, trabaja con imagenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

Checkpoints publicados: `depther-1.0-preview.safetensors`, `depther-1.1.safetensors`, `depther-1.2.safetensors`, `depther-1.3.safetensors` (el mas reciente), `depther-1.1-mini-mini16.safetensors`, `depther-1.2-mini-mini16.safetensors`, `depther-1.3-mini-mini16.safetensors` y `depther-hd-4x.safetensors`. `config.json` incluye el SHA-256 de cada archivo y de su checkpoint de origen.

## Arquitectura y entrenamiento
El modelo es una U-Net con convoluciones de 3x3 y 1x1 y relleno circular, de modo que las texturas son tratadas como mosaicos repetibles (tileables). La entrada es un tensor `(1, 5, 64, 64)`: tres canales de color RGB normalizados a 0-1, un canal de cobertura fijo a 1 y un canal de nivel `log2(texeles_lado/64)` acotado a [-2, 1]. Las texturas menores de 64 texeles se amplian repitiendo pixeles, las mayores se reducen por promedio de area y las no cuadradas usan su cuadrado superior izquierdo, lo que tambien cubre el primer fotograma de una textura animada. La salida es `(1, 6, 64, 64)` en la version 1.0 Preview y `(1, 7, 64, 64)` desde la 1.1, incluidos los Minis, con valores lineales sin acotar: altura, normal_x, normal_y (normales LabPBR con y hacia abajo segun el fragmento disponible), mas rugosidad, oclusion, metal y emision.

La variante Mini `mini16` se obtuvo por destilacion: cinco anchos (de 16 a 64 canales) aprendidos a partir de Depther 1.1 en 6.000 pasos y 1.200 adicionales con la version terminada. Las versiones 1.2 y 1.3 Mini fueron entrenadas a partir de la Mini anterior (6.000 y 8.000 pasos respectivamente). Los pesos publicados son medias moviles exponenciales (EMA) del entrenamiento. El autor menciona el uso de bloques dibujados y materiales fotograficos CC0 en el proceso; no se aporta el numero total de tokens (no aplica, es un modelo de imagen) ni detalles sobre RLHF/DPO, que no se describen. El HD 4x experimental usa la misma arquitectura en forma de U para generar 256x256 desde 64x64, con 25.000 pasos con perdidas simples y 15.000 con una segunda red que juzga el resultado.

## Capacidades
- Estimacion de mapas de altura con interpretacion absoluta desde la version 1.1: 1.0 equivale a la cara del bloque y 0.0 a 16 cm de profundidad (profundidad en cm = 16 x (1 - altura)).
- Generacion de normales compatibles con el estandar LabPBR.
- Estimacion de rugosidad, metal y oclusion ambiental.
- Emision de luz (canal glow) desde la version 1.1 (7 canales de salida).
- Procesamiento de texturas repetibles (tileables) gracias al relleno circular.
- Soporte de texturas de distinto tamano: reescalado controlado por el canal de nivel (16, 32, 64, 128 o mas texeles).
- Extraccion basica del primer fotograma de texturas animadas (crop del cuadrado superior izquierdo).
- Variante HD 4x: superresolucion de 64x64 a 256x256 con color, altura, normales, rugosidad, oclusion y metal (9 canales).
- Ejecucion integrada en shader (Iris, shader pack Alvorada) como modelo A (red completa) o modelo B (Mini).
- No hay soporte de tool calling, razonamiento multimodal ni lenguaje natural: no es un LLM.

## Casos de uso
- **Shader packs de Minecraft con Iris**: alimentar al shader pack Alvorada con la red en tiempo de ejecucion, de forma que cada bloque recibe relief y mapas PBR conforme se renderiza. Aprovecha la version Mini `mini16`: 0,6 ms por textura en una RTX 3090 frente a 6,6 ms de la red completa.
- **Packs de recursos sin mapas**: a partir de un pack solo de texturas de color, generar automaticamente los mapas de altura y normales para convertirlo en un pack PBR compatible con LabPBR.
- **Prototipado rapido de texturas para producción**: generar mapas de color, altura, normales, rugosidad y oclusion desde una textura 64x64 existente y ajustarlos manualmente despues en un editor como Aseprite o el propio Blender.
- **Pipeline offline de conversion de assets**: script en `infer.py` que recorre una carpeta de texturas de un mod o datapack y exporta los mapas PBR generados.
- **Sistemas con GPU de gama media**: usar la variante Mini (2.823 parametros) en escenarios donde 2 millones de pesos resultan demasiado costosos por frame, aceptando menor detalle en las normales.
- **Investigacion en vision para texturas de bajo poligonaje**: caso de estudio pequeno (2,06 M de parametros, licencia MIT) para experimentar con U-Nets tileables y con la relacion entre color y relieve.
- **Generacion de texturas ampliadas (HD 4x experimental)**: para bloques dibujados donde se busca suavizar el aspecto pixel-art y dotarlo de relieve (correlacion de forma de la altura 0,51 en bloques dibujados).

## Benchmarks y rendimiento
La model card publica dos metricas de calidad sobre ejemplos no vistos (correlacion contada solo en ejemplos no planos: forma y error de profundidad):

| Modelo | Bloques dibujados: forma, error de profundidad | Texturas de pack (mapas hechos a mano): forma, error de profundidad |
|---|---|---|
| Depther 1.1 | 0,79; 0,46 cm | 0,59; 1,09 cm |
| 1.1 Mini (mini16) | 0,58; 0,90 cm | 0,42; 1,52 cm |

Para Depther 1.2 y 1.3 Mini se indica que dibujan normales finas propias en el 5-20 % de la inclinacion real (frente al 1-4 % de la 1.1 Mini). Para HD 4x: el error medio de color es 0,0304 tanto con Depther HD como con una ampliacion simple, y la correlacion de forma de la altura es 0,23 en fotos y 0,51 en bloques dibujados. El canal de metal de HD 4x permanece en cero incluso en bloques metalicos. No hay resultados de MMLU, HumanEval, GSM8K ni similares de LLM, porque no es un modelo de lenguaje. Tampoco se publican benchmarks de las versiones 1.2 y 1.3 completas en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**: no disponible con cifras explicitas; con 2,06 M de parametros a coma flotante y un tensor de entrada `(1, 5, 64, 64)`, el consumo es de unos pocos MB, pero el autor no publica mediciones. El repo completo ocupa 0,1 GB.
- **GPU recomendadas**: el autor aporta una medicion concreta en RTX 3090: 6,6 ms por textura con Depther 1.1 y 0,6 ms por textura con `mini16`.
- **Cabe en GPU de consumo**: si, es un modelo de 2,06 M de parametros pensado precisamente para ejecutarse en GPU de consumo e incluso dentro de un shader.
- **Opciones de despliegue**: ejecucion en PyTorch mediante `infer.py` (modo evaluacion, con normalizacion por lotes conservada en los archivos), y ejecucion integrada en el shader pack Alvorada para Iris. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 6,6 ms por textura en RTX 3090 (Depther 1.1) y 0,6 ms en la misma GPU con `mini16`; el resto de variantes (Minis mas anchos) son igual o mas lentos que 1.1 segun el autor. No se informa de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Calidad destacada | Licencia | Emparejamiento |
|---|---|---|---|---|---|
| Depther 1.3 | 2.060.167 | 64x64; salida 7 canales | No disponible en la model card | MIT | Shader Iris / Alvorada; uso offline |
| Depther 1.1 | 2.060.134 | 64x64; salida 6 canales | 0,79 / 0,46 cm en bloques dibujados | MIT | Referencia historica; el shader soporta ambas |
| Depther 1.3 Mini | 2.823 | 64x64; salida 7 canales | Inferior a 1.1 (menor detalle de normales) | MIT | Pensado para GPU y tiempo real |
| Depther HD 4x | 2.106.537 | 64x64 -> 256x256; 9 canales | No mejora en color frente a ampliacion simple | MIT | Experimental; no usado por el shader |

No se han encontrado otros modelos comparables en la informacion disponible: no hay referencias a alternativas externas de estimacion de mapas PBR desde texturas de Minecraft.

## Limitaciones y advertencias
- Proyecto marcado como experimental por el autor: las salidas son estimaciones hechas a partir de una sola imagen, no mediciones reales del bloque.
- La 1.1 Mini dibuja practicamente ninguna normal fina propia (1-4 % de la inclinacion real); las 1.2 y 1.3 Mini llegan al 5-20 %. En esas variantes el detalle superficial procede sobre todo del relieve.
- La transparencia no se aprende: el canal de cobertura se fija siempre a 1 y no se alimenta el alfa de la textura.
- Las texturas no cuadradas se recortan a su cuadrado superior izquierdo; las menores de 64 se amplian por repeticion y las mayores se reducen por area, con perdida de informacion.
- El canal de metal de HD 4x no esta aprendido y permanece en cero incluso en bloques metalicos; sus normales salen casi planas y `infer.py` anade las pendientes de su altura.
- HD 4x no produce color mas fiel que una ampliacion simple (error medio 0,0304 en ambos casos); un run posterior que anadia ruido y una rejilla de puntos no se publico.
- No se documentan sesgos de datos mas alla de la mencion a bloques dibujados y materiales fotograficos CC0; no se informa de composicion detallada del dataset.
- La licencia MIT permite uso comercial, pero no se anaden atribuciones obligatorias mas alla de las condiciones de MIT en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, es decir, no hay validacion independiente publica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DedeProGames/Depther
- Model card (README): https://huggingface.co/DedeProGames/Depther/blob/main/README.md
- Configuracion: https://huggingface.co/DedeProGames/Depther/blob/main/config.json
- Pesos Depther 1.3: https://huggingface.co/DedeProGames/Depther/blob/main/depther-1.3.safetensors
- Pesos Depther 1.3 Mini: https://huggingface.co/DedeProGames/Depther/blob/main/depther-1.3-mini-mini16.safetensors
- Script de inferencia: https://huggingface.co/DedeProGames/Depther/blob/main/infer.py
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
