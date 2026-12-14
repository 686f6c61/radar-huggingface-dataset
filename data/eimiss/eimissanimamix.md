# eimiss/EimissAnimaMix

## Resumen

Eimiss Anima Mix es un modelo de difusion texto-a-imagen especializado en ilustracion de estilo anime, desarrollado por el usuario eimiss a partir del modelo base Anima de CircleStone Labs. Se trata de una mezcla (merge) de distintos checkpoints afinados sobre imagenes detalladas, orientada a generar ilustraciones con fondos ricos y alto nivel de detalle. El modelo se distribuye como un unico archivo safetensors de aproximadamente 7,3 GB dentro del ecosistema ComfyUI.

Tecnicamente es un modelo de difusion de 2,9 mil millones de parametros con 40 bloques, frente a los 28 del Anima original, lo que supone una ampliacion de la profundidad de la red. Requiere componentes externos del repositorio de Anima: el codificador de texto `qwen_3_06b_base.safetensors` y el VAE `qwen_image_vae.safetensors`.

Su relevancia es acotada: es un finetune comunitario con muy poca traccion (39 descargas y ningun "me gusta" en el momento de la consulta) y una licencia que, pese a la etiqueta `creativeml-openrail-m` del repositorio, el propio autor describe como la CircleStone Non-Commercial License del modelo base. Resulta util para quienes ya trabajan con el pipeline de Anima y buscan un checkpoint alternativo volcado en detalle y escenarios complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) derivado de Anima, con 40 bloques |
| Parametros totales | 2,9 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion en el sentido de LLM) |
| Tipos de cuantizacion | No disponible; se distribuye un unico archivo safetensors |
| Idiomas soportados | Ingles (`en`) para los prompts |
| Licencia | Etiquetada como `creativeml-openrail-m` en el repo; el autor indica CircleStone Non-Commercial License para el modelo base |
| Formato de pesos | safetensors (archivo unico, `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo es un modelo de difusion para generacion de imagenes, construido sobre Anima (a su vez basado en NVIDIA Cosmos, segun los creditos del modelo base). La modificacion principal respecto al original es estructural: pasa de 28 a 40 bloques, lo que incrementa la profundidad de la red y, segun el autor, favorece el detalle fino y los fondos complejos. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o preferencias, algo poco habitual en modelos de difusion.

El proceso de creacion descrito consiste en fusionar varios modelos (entre ellos Bratzilla ANM de Vetehine y One obsession Anima2.9B v1 de maxfeifei8) y afinar posteriormente esas mezclas sobre imagenes detalladas seleccionadas. No se detallan hiperparametros de entrenamiento, resoluciones de entrenamiento ni regimen de learning rate. El modelo funciona con tags estilo Danbooru y tambien con frases en lenguaje natural, lo que sugiere un entrenamiento con captioning mixto.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica anime/manga.
- Composicion de escenas detalladas con fondos elaborados (paisajes, arquitectura, multitudes).
- Soporte de tags estilo Danbooru (por ejemplo `1girl`, `solo`, `full body`, `score_7`) y de descripciones en frases completas.
- Generacion de escenas con multiples personajes y coherencia de vestuario y entorno.
- Escenas sin personajes (`no humans`, `scenery`) para paisajismo e ilustracion de entornos.
- No dispone de tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de sintesis de imagen.
- Capacidades multilingues limitadas al ingles en los prompts.

## Casos de uso

- Ilustracion de personajes para proyectos de ficcion: el modelo genera figuras completas con vestuario y armadura detallados, como muestra el ejemplo de la caballero de pelo plateado en una capilla en ruinas, util para concept art.
- Fondos y escenarios para videojuegos o animacion: su enfasis en entornos ricos (castillos flotantes, lagos, festivales) lo hace adecuado para generar arte de fondo con `no humans` y `scenery`.
- Escenas de fan art con personajes conocidos: admite tags de franquicia como `sousou no frieren` y nombres de personaje, lo que permite recrear escenas con varios personajes en un mismo encuadre.
- Generacion de key visuals para campanas o portadas: combinando tags de calidad (`masterpiece`, `best quality`) con descripciones de iluminacion y composicion se obtienen imagenes de presentacion.
- Prototipado rapido en ComfyUI: al ser un archivo unico que se coloca en la carpeta de checkpoints, se integra en flujos de trabajo existentes de ComfyUI para iterar sobre prompts y semillas.
- Creacion de material para novelas visuales o webcomics: la capacidad de describir escenas nocturnas, festivales y vestimenta tradicional permite generar ilustraciones de ambientacion de forma consistente con el mismo sampler y CFG.
- Exploracion artistica de merges: sirve como referencia para quienes estudian el efecto de ampliar bloques (28 a 40) en la calidad del detalle dentro de la familia Anima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de difusion de 2,9B en safetensors de 7,3 GB se requiere habitualmente entre 8 y 12 GB de VRAM en fp16, aunque la cifra exacta no la proporciona el autor.
- GPU recomendadas: no especificadas. Por tamano, cabria esperar funcionamiento en GPUs de consumo con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080) y holgadamente en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente si, en modelos con 12 GB o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: ComfyUI (flujo recomendado por el autor), con el codificador de texto `qwen_3_06b_base.safetensors` y el VAE `qwen_image_vae.safetensors` del repositorio de Anima. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La configuracion sugerida es sampler `er_sde`, 30 pasos y CFG entre 4 y 6, con resoluciones de alrededor de 1 megapixel (1024x1024, 832x1216, 720x1280).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eimiss Anima Mix | 2,9B, 40 bloques | ~1 MP (1024x1024, 832x1216) | CircleStone Non-Commercial (segun autor); etiqueta OpenRAIL-M | Hugging Face, 39 descargas |
| Anima (circlestone-labs) | 2,9B, 28 bloques | No disponible | CircleStone Non-Commercial | Hugging Face (modelo base) |
| Bratzilla ANM (Vetehine) | No disponible | No disponible | No disponible | Civitai |
| One obsession Anima2.9B v1 (maxfeifei8) | 2,9B | No disponible | No disponible | Civitai |

Los dos ultimos son modelos de origen del merge y no alternativas independientes; se incluyen por trazabilidad. No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre estetica anime y tags de Danbooru, puede reproducir sesgos de representacion propios de ese corpus.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible o incoherencias en escenas complejas con varios personajes.
- Limitaciones de idioma: los prompts estan pensados en ingles; el soporte de otros idiomas no esta garantizado.
- Restricciones de licencia: existe una discrepancia entre la etiqueta `creativeml-openrail-m` del repositorio y la licencia que el autor declara (CircleStone Non-Commercial License). Para uso comercial conviene tratar el modelo como no comercial hasta aclararlo con el autor.
- No es un producto oficial de CircleStone Labs y el autor declina responsabilidades sobre su uso.
- Requiere componentes externos (text encoder y VAE) del repositorio de Anima; sin ellos el checkpoint no es utilizable.
- Traccion muy baja (39 descargas, 0 likes): escasa validacion comunitaria y pocos ejemplos reproducibles.
- Configuracion de inferencia acotada: el autor solo documenta `er_sde` con 30 pasos y CFG 4-6; otros samplers pueden degradar el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eimiss/EimissAnimaMix
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Licencia de Anima: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Bratzilla ANM (Vetehine) en Civitai: https://civitai.com/models/2437904/vetehine-temptress-ill-and-anm?modelVersionId=3082045
- One obsession Anima2.9B v1 (maxfeifei8) en Civitai: https://civitai.com/models/1318945/one-obsession?modelVersionId=3289643
