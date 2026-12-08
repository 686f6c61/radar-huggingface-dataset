# majinN00b/MiniMax-H3-Phone-NPU

## Resumen

MiniMax-H3-Phone-NPU es un repositorio de pesos preempaquetados y cuantizados del modelo MiniMax H3 (generacion conjunta de video y audio) adaptados para ejecutarse integramente en la NPU Qualcomm Hexagon de telefonos Android, dentro de la aplicacion Neuralnautica. Lo publica el usuario majinN00b y se construye sobre el modelo base MiniMaxAI/MiniMax-H3, el adaptador destilado pi-H3 de Lakonik y, opcionalmente, el adaptador Minimax-H3-Turbo de lightx2v. No es un modelo de pesos generales para PC o ComfyUI: las matrices del transformer estan preempaquetadas en el layout de memoria tiled de ggml-hexagon (llama.cpp b12898) y del motor NPU nativo de Neuralnautica.

El sistema combina un DiT FL2VA de video-audio, un codificador de texto y vision Qwen3-VL de 32B parametros, y VAEs de video y audio. Genera clips con audio sincronizado (voz, efectos, ambiente) de hasta 5,2 segundos a 24 fps en resoluciones como 512x288 o 640x352, de forma totalmente offline. La relevancia actual reside en llevar generacion audiovisual multimodal a hardware movil de consumo sin dependencia de la nube, aunque con limitaciones severas de memoria, termica y compatibilidad de SoC.

El repositorio ocupa 24,5 GB, pero los paquetes descargables declarados son de 53,1 GB (Q8_0) y 45,9 GB (Q5_0), mas un pack opcional de referencias de 14,3 GB. La licencia es la MiniMax H3 Community License, propia de MiniMax, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT FL2VA de video-audio + codificador Qwen3-VL 32B (texto/vision) + VAE de video y audio |
| Parametros totales | no disponible (el codificador de texto y vision es de 32B; el total del sistema no se especifica) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) y Q5_0 (5 bits); vision tower y encoder de frames en FP16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License) |
| Formato de pesos | ggml-hexagon tiled (llama.cpp b12898) y ncnn para el decodificador de audio; ficheros propietarios .h3m, .h3v, .h3i, .h3e |

## Arquitectura y entrenamiento

El modelo base MiniMax H3 emplea un transformer de difusion (DiT) denominado FL2VA para generacion conjunta de video y audio, acompanado de un codificador de texto y vision Qwen3-VL de 32B parametros y de VAEs separados para video y audio. Sobre esta base, pi-H3 de Lakonik aporta un adaptador destilado de 2 pasos que permite generar texto-a-video en dos pasadas por la NPU. El pack opcional Ref2VA incorpora el adaptador Minimax-H3-Turbo de lightx2v, de 4 pasos, para generacion condicionada por imagenes de referencia.

La conversion a NPU preempaqueta las matrices del transformer en el layout tiled de ggml-hexagon (release b12898) y usa ncnn para el decodificador de audio. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se recogen en la informacion disponible. La innovacion tecnica destacable es la destilacion a pocos pasos (2 y 4 pasos) combinada con el preempaquetado para NPU, que hace viable la inferencia en un telefono con un limite de memoria virtual de NPU de aproximadamente 3,35 GB.

## Capacidades

- Generacion de video con audio sincronizado (voz, efectos de sonido y ambiente) de forma totalmente offline.
- Texto-a-video con audio (T2V) en 2 pasadas de NPU mediante pi-H3.
- Imagen-a-video (I2V) con frame inicial, frame final o ambos, usando la torre de vision Qwen3-VL y el encoder VAE 2D en el dispositivo.
- Continuacion desde el ultimo frame para encadenar escenas multi-plano.
- Generacion con imagenes de referencia (Ref2VA, pack opcional): hasta 3 imagenes de sujeto o escena mediante etiquetas de picture en 4 pasadas.
- Peliculas multi-plano: integracion con el planificador de peliculas Gemma 4 E2B en el dispositivo para generar y unir de 2 a 6 planos con audio AAC sincronizado.
- Resoluciones soportadas: 512x288, 288x512, 640x352 y 352x640, hasta 5,2 segundos (124 frames a 24 fps).
- No dispone de tool calling, function calling ni capacidades de agente declaradas.

## Casos de uso

- Creacion de clips audiovisuales offline en el movil: un usuario puede generar un video corto con sonido sincronizado sin conexion ni API en la nube, gracias a la inferencia integra en la NPU Hexagon.
- Prototipado de storyboards animados: usando frame inicial y final (I2V) con la torre de vision Qwen3-VL, se pueden convertir bocetos en clips de varios segundos para previsualizar secuencias.
- Generacion de escenas multi-plano: combinado con el planificador Gemma 4 E2B, permite construir peliculas de 2 a 6 planos encadenando la continuacion desde el ultimo frame.
- Contenido con sujetos recurrentes: el pack Ref2VA admite hasta 3 imagenes de referencia, util para mantener la coherencia de un personaje o producto entre planos.
- Demostraciones y evaluacion de IA generativa en movil: investigadores pueden medir latencia, consumo termico y calidad en hardware Snapdragon real sin infraestructura de servidor.
- Aplicaciones de accesibilidad o educacion offline: generacion de explicaciones audiovisuales breves en dispositivos sin conectividad, siempre que el telefono cumpla los requisitos de RAM y almacenamiento.
- Pruebas de despliegue en el borde: validacion de pipelines de difusion cuantizada (Q5_0 y Q8_0) sobre NPU para estudiar el equilibrio entre calidad, almacenamiento y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones de tiempo de generacion en dispositivos concretos:

| Dispositivo | SoC / NPU Hexagon | RAM | Resultado medido |
|---|---|---|---|
| Motorola Razr Fold | Snapdragon SM8845 (v81) | 16 GB | Clip de 5,2 s desde frio: ~3,7 min (512x288), ~5,3 min (640x352); first/last frame y Ref2VA con 3 referencias ~5,8 min; 43/43 ejecuciones repetibles verificadas |
| Samsung Galaxy S24 Ultra | Snapdragon 8 Gen 3, SM8650 (v75) | 12 GB | Autotest de NPU superado (15,5 TFLOP/s); clip de 5,2 s en 5 bits a 512x288 con sonido en ~12 min cargando (~7,5 min en pausas termicas) |
| Snapdragon 8 Gen 2 / 8 Elite / posteriores | v73, v79, v85 | 12-16 GB+ | Sin probar; bibliotecas NPU incluidas, requiere superar el autotest de NPU |

## Requisitos de hardware

- SoC: telefono Android de 64 bits con Qualcomm Snapdragon y NPU Hexagon (Android 13 o superior). No funciona en Google Tensor, Exynos, MediaTek ni Apple silicon.
- RAM: aproximadamente 6,5 GB libres durante la generacion.
- Almacenamiento: entre 46 y 68 GB libres segun el paquete descargado (Q8_0 de 53,1 GB, Q5_0 de 45,9 GB, pack Ref2VA opcional de 14,3 GB).
- Memoria de NPU: limite de max_vmem de aproximadamente 3,35 GB, lo que restringe la resolucion expuesta en la interfaz a 640x352.
- Generaciones de Hexagon: bibliotecas precompiladas para v73 (8 Gen 2), v79 (8 Elite), v81 y v85; solo v81 y v75 probadas en hardware fisico.
- Despliegue: exclusivamente mediante la aplicacion Neuralnautica con su motor NPU nativo; no carga en ComfyUI, Diffusers ni llama.cpp estandar.
- Latencia y throughput: segun las mediciones anteriores, de ~3,7 a ~12 minutos por clip de 5,2 segundos; la decodificacion VAE en el dispositivo consume aproximadamente el 30-35 % del tiempo del clip.
- Limitacion termica: los telefonos con limites termicos ajustados pausan entre bloques para enfriarse en lugar de fallar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Solo funciona en NPU Qualcomm Hexagon de telefonos Snapdragon; no es compatible con PC, ComfyUI, Diffusers ni llama.cpp estandar.
- No admite carga de LoRA ni la combinacion de Ref2VA con frames inicial y final en el mismo plano.
- Resolucion limitada a 640x352 en la interfaz de la aplicacion; resoluciones de 832x480 o superiores se probaron por CLI pero no se exponen por el limite de memoria de la NPU y el tiempo de ejecucion.
- Requiere aproximadamente 6,5 GB de RAM libre y entre 46 y 68 GB de almacenamiento libre.
- Riesgo de estrangulamiento termico: en dispositivos con limites ajustados se producen pausas de enfriamiento.
- Generaciones Hexagon v73, v79 y v85 sin probar en hardware fisico; el dispositivo debe superar el autotest de NPU.
- En el Galaxy S24 Ultra se observo variacion en las huellas de la primera pasada entre ejecuciones identicas, aunque los clips se renderizaron correctamente.
- Licencia MiniMax H3 Community License: es una licencia propia, no open source estandar; deben revisarse las restricciones de uso comercial en el fichero LICENSE antes de utilizarla en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible; al ser un modelo generativo de video y audio, puede producir contenido inexacto o no deseado.
- Idiomas soportados no disponibles en la informacion proporcionada.
- El repositorio es una conversion no oficial, sin afiliacion ni respaldo de MiniMax, Lakonik, lightx2v ni Qualcomm.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/majinN00b/MiniMax-H3-Phone-NPU
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptador pi-H3 de Lakonik: https://huggingface.co/Lakonik/pi-H3
- Aplicacion Neuralnautica: https://github.com/MrFatalityB00/Neuralnautica
- Repositorio lightx2v (adaptador Minimax-H3-Turbo): no disponible
- Paper o blog oficial de MiniMax H3: no disponible
