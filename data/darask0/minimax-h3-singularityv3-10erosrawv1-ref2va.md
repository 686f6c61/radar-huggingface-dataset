# darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va

## Resumen

MiniMax-H3-SingularityV3-10ErosRawV1-ref2va es un modelo derivado (merge) de la familia MiniMax H3, desarrollado por el usuario darask0 a partir de tres modelos base: DataifyResearch/Minimax-h3_Singularity_V3, TenStrip/10Eros-Max y Lakonik/pi-H3. Se trata de un modelo de difusion para generacion multimodal de video e imagen, con soporte para text-to-video, image-to-video, text-to-image, image-to-image y generacion con imagenes de referencia (ref2va). La version v1 que da nombre al repositorio esta orientada al video y toma Singularity V3 como base ref2va, mientras que el repositorio incluye tambien una version v2 reajustada para funcionar como transformador H3-Image.

El modelo combina los pesos de proyecciones (atención y MLP) de los tres modelos base mediante una receta de mezcla documentada, con eliminacion del componente turbo de 10Eros-Max mediante ajuste por minimos cuadrados sobre tres LoRAs turbo publicos. Se distribuye en dos precisiones: BF16 (40,3 GB) e INT8 ConvRot (23,0 GB), con los bloques 0, 1, 47, 48 y 49 en BF16 en la version cuantizada. El repositorio ocupa 128,9 GB e incluye adaptadores pi-H3 1.5 de 2 y 4 pasos ajustados a cada version.

Su relevancia radica en que permite generar video con audio sincronizado a partir de texto e imagenes de referencia, asi como edicion y generacion de imagen, sin necesidad de aplicar LoRAs turbo en tiempo de inferencia. La licencia es la MiniMax H3 Community License Agreement, de tipo "other", con restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion basado en transformador (familia MiniMax H3), con bloques de atencion y MLP y modulos adaLN y token refiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 e INT8 ConvRot (bloques 0, 1, 47, 48 y 49 en BF16 en la version INT8) |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (tipo "other") |
| Formato de pesos | safetensors (BF16 e INT8), mas LoRAs safetensors y ficheros JSON de receta de merge |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Pipeline | image-text-to-video |
| Libreria | minimax-h3 |
| Tamano del repositorio | 128,9 GB |
| Modelos base | DataifyResearch/Minimax-h3_Singularity_V3, TenStrip/10Eros-Max, Lakonik/pi-H3 |
| Relacion con base | merge |
| Descargas | 4848 |
| Likes | 3 |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. La receta de la version v2 parte del transformador oficial FL2VA y suma, en las proyecciones de cada bloque (attn.qkv_proj, attn.out_proj, mlp.fc1 y mlp.fc2), el cambio propio de Singularity V3 respecto a su base (con factor S = 0,5 para la atencion de los bloques 25-49 y S = 1 en el resto) y el MLP de 10Eros-Max raw v1.0 menos el transformador oficial FL2VA y menos el componente turbo. Las normas, adaLN, token refiner y capas de entrada y salida provienen del FL2VA oficial. El token refiner de Singularity V3 no se incluye en v2. La version v1 usa el MLP de los 50 bloques como Singularity V3 + (10Eros raw v1.0 - FL2VA oficial) - residuo turbo, y el resto de tensores de Singularity V3, con la curva adaLN escrita sobre la tabla temporal de FL2VA.

La eliminacion del componente turbo de 10Eros-Max se realiza en dos etapas: primero se resta el ajuste por minimos cuadrados sobre tres LoRAs turbo publicos (por matriz) y despues se resta lo que queda dentro del subespacio generado por esos tres LoRAs. No se hornea ningun LoRA turbo en los pesos. Los adaptadores pi-H3 1.5 (no DWD) de 2 y 4 pasos se ajustan por separado a cada version, reemplazando tensores completos (adaLN y capa final) como "este modelo + (pi-H3 - FL2VA oficial)". No se incluyen pesos de H3-Image horneados, ya que hacerlo rompia el video en todos los modos. Los pesos BF16 difieren de la formula como maximo un 0,16 % relativo y los INT8 alrededor de un 1 %.

## Capacidades

- Generacion de video a partir de texto (text-to-video), con audio asociado: todos los ficheros de video probados contienen pista de video y pista de audio.
- Generacion de video a partir de imagen (image-to-video) y con imagenes de referencia (reference generation con 1, 2 y 4 imagenes).
- Generacion de imagen a partir de texto (text-to-image), edicion de imagen (image-to-image) y generacion por referencia con imagenes de entrada (1 imagen, 2 imagenes y hoja de personaje).
- Inferencia acelerada mediante adaptadores pi-H3 1.5 de 2 y 4 pasos, que reducen el numero de pasos de muestreo frente a los 50 pasos estandar.
- Resoluciones y duraciones variables: probado a 640x384 con 39 fotogramas y a 1280x720 con 73 fotogramas (50 pasos) y 124 fotogramas (4 pasos).
- Soporte de LoRAs de estilo durante la generacion de imagen (4 de los 40 trabajos de imagen probados usaron un LoRA de estilo).
- Tool calling, function calling, agentes, razonamiento y capacidades multilingues: no disponibles (el modelo es generativo multimodal de video e imagen, no un modelo de lenguaje).

## Casos de uso

- Generacion de video corto con audio para redes sociales: el modelo produce clips con pista de audio sincronizada a partir de una descripcion textual, con resoluciones probadas de hasta 1280x720 y 124 fotogramas en modo rapido (4 pasos), adecuado para piezas breves de promocion.
- Animacion de imagenes fijas (image-to-video): a partir de una fotografia o ilustracion se genera un clip animado a 50 pasos y 640x384 con 39 fotogramas, util para dar movimiento a material grafico existente.
- Generacion de video con personajes de referencia: el soporte ref2va permite introducir 1, 2 o 4 imagenes de referencia para mantener la identidad de un personaje a lo largo del clip, aplicable a prototipos de series o avatares.
- Edicion de imagen y generacion por referencia: la version v2 se comporta como el transformador H3-Image original en edicion y referencia (diferencia media de 2,86 frente a 5,23 del original en la metrica de edicion), por lo que sirve para retoques y creacion de hojas de personaje.
- Prototipado rapido de ideas visuales: con los adaptadores pi-H3 de 2 y 4 pasos se pueden generar variantes de video e imagen en pocos pasos, lo que permite iterar sobre composiciones antes de pasar a 50 pasos de calidad final.
- Generacion de imagen con estilo controlado: la carga de LoRAs de estilo durante la generacion de imagen (probado con 4 trabajos) permite aplicar estilos concretos a las salidas sin reentrenar el modelo.
- Integracion en pipelines de produccion audiovisual: al distribuirse en safetensors BF16 e INT8 y con ficheros JSON de receta de merge, se puede versionar la mezcla exacta de pesos y reproducir el modelo en un motor propio C++/CUDA, como hizo el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica mediciones propias de edicion de imagen sobre 4 prompts de edicion y 3 semillas, como diferencia media absoluta respecto a la imagen de entrada (x100, menor conserva mas) y respecto al resultado del transformador H3-Image original:

| Transformador | vs entrada | vs resultado original |
|---|---|---|
| H3-Image original | 5,23 | 0 |
| v1 | 7,14 | 4,75 |
| FL2VA base + todo Singularity V3 | 6,68 | 4,03 |
| Igual, sin token refiner de Singularity | 6,43 | 3,16 |
| v2 | 6,11 | 2,86 |

Ademas, el autor reporta que con el token refiner de Singularity incluido, el prompt "remove the cat" fallo en 2 de 3 semillas y un prompt de recoloreado tambien remodelo el vestido; sin el, las 3 semillas dieron la misma edicion que el transformador original. En video, se probaron 21 trabajos en INT8 (t2v, referencia con 1, 2 y 4 imagenes, i2v a 50 pasos con 2 semillas a 640x384 y 39 fotogramas, pi-H3 a 4 y 2 pasos, 1280x720 a 73 fotogramas con 50 pasos y 124 fotogramas con 4 pasos) y 8 videos en BF16, todos sin artefactos y con pista de video y audio. No se probo en ComfyUI ni en diffusers.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero BF16 ocupa 40,3 GB y el INT8 ConvRot 23,0 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, mas memoria adicional para activaciones y latentes durante el muestreo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los pesos, el modelo no cabe en GPUs de consumo con menos de 24 GB en INT8 y requiere GPUs de datacenter o profesionales para BF16.
- Cabe en GPU de consumo: no disponible; el autor solo reporta pruebas en su propio motor C++/CUDA, sin especificar la GPU utilizada.
- Opciones de despliegue: el autor indica que no se ha probado en ComfyUI ni en diffusers; las pruebas se realizaron en un motor propio C++/CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles. Se reportan tiempos en numero de pasos (50, 4 y 2 pasos) y resoluciones, pero no tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-SingularityV3-10ErosRawV1-ref2va (este) | no disponible | no disponible | edicion vs entrada 7,14 (v1) / 6,11 (v2); video con audio probado | minimax-h3-community-license-agreement | Hugging Face, 128,9 GB, 4848 descargas |
| DataifyResearch/Minimax-h3_Singularity_V3 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (como base) |
| TenStrip/10Eros-Max (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (como base) |
| Lakonik/pi-H3 (base de adaptadores) | no disponible | no disponible | adaptadores de 2 y 4 pasos | no disponible | Hugging Face (como base) |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos base en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada a la metrica de edicion del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de un modelo de lenguaje; el riesgo es la deriva visual respecto a la entrada en edicion, medida en 7,14 (v1) y 6,11 (v2) frente a 5,23 del transformador original.
- Limitaciones de contexto o idioma: no disponibles; el modelo no procesa texto largo ni tiene ventana de contexto definida.
- Restricciones de licencia: la licencia es la MiniMax H3 Community License Agreement (tipo "other"), con condiciones que deben revisarse antes de cualquier uso comercial; no se detalla el texto completo en la informacion disponible.
- Contenido para adultos no probado: el autor indica que no se probo contenido adulto y que omitir el token refiner de Singularity y reducir a la mitad su atencion tardia en v2 puede debilitar lo que Singularity V3 aporta, sin medir cuanto; v1 conserva todo ese componente.
- Audio verificado solo en presencia y nivel, no en calidad ni sincronizacion fina.
- La eliminacion del componente turbo se mide frente a tres LoRAs turbo publicos; una destilacion fuera de su subespacio no se detectaria.
- La composicion text-to-image de v2 difiere del transformador H3-Image original (mas frontal, algo mas oscura) y los cambios de color como "cold blue light" salen mas fuertes.
- Los adaptadores de una version no son compatibles con la otra.
- No probado en ComfyUI ni en diffusers; solo en el motor C++/CUDA del autor.
- El repositorio fue renombrado desde darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va; los ficheros v1 conservan sus rutas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va
- Modelo base DataifyResearch/Minimax-h3_Singularity_V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base TenStrip/10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Modelo base Lakonik/pi-H3: https://huggingface.co/Lakonik/pi-H3
- Licencia (referenciada como LICENSE en la model card): no disponible como URL directa en la informacion proporcionada
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada
