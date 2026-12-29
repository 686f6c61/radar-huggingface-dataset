# FlagRelease/Magi-2-BF16-ascend-FlagOS

## Resumen
Magi-2 es un modelo fundacional de generacion conjunta de audio y video desarrollado por Sand.ai (三呆科技), publicado el 29 de diciembre. Genera video y audio sincronizados a partir de prompts de texto, permitiendo ademas fijar el primer fotograma o aportar imagenes, videos y audio como referencia. La version aqui documentada es la adaptacion multi-chip de la comunidad FlagOS (ZhongZhi/众智) para Huawei Ascend, distribuida por `FlagRelease/Magi-2-BF16-ascend-FlagOS`.

El modelo base tiene 482.259.460.480 parametros totales (482.259 millones) con unos 27.000 millones activados por token, lo que indica una arquitectura Mixture-of-Experts. Tras 16 pasos de denoising produce video en 540p o 720p junto con audio estereo a 44,1 kHz. Su relevancia radica en combinar generacion audiovisual en un unico modelo de gran escala y en que FlagOS ya ofrece inferencia en BF16 sobre chips de siete fabricantes (T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin).

Esta ficha cubre especificamente el empaquetado para Ascend 910C: un contenedor sin puerto HTTP que procesa peticiones en serie mediante una cola de ficheros local, generando cada trabajo un video H.264 de 10 segundos a 1280x720, 25 fps, con audio AAC estereo a 44,1 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con bloques DiT y Mixture-of-Experts; generacion conjunta audio-video con atencion espaciotemporal. No disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 482.259.460.480 (segun metadatos del Hub) |
| Parametros activos | ~27.000 millones por token |
| Longitud de contexto | No disponible en tokens; en el modo HY288, la implementacion acepta 227.234–227.328 posiciones validas por rango. Numero de tokens de texto de entrada en evaluacion: 5–16 antes de dos delimitadores |
| Tipos de cuantizacion | BF16 unicamente en esta release; no se documentan otras cuantizaciones |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 965,1 GB) |

## Arquitectura y entrenamiento
Magi-2 es un modelo de difusion audiovisual: un denoiser basado en bloques DiT con mezcla de expertos (MoE) produce latentes de video y de audio de forma conjunta a partir de una condicion de texto, con soporte para condicionamiento por primer fotograma y por imagenes, videos y audio de referencia. Con 482.259 millones de parametros totales y ~27.000 millones activos por token, es un MoE de gran escala. La generacion usa 16 pasos Euler (con `video shift 7` y `audio shift 3`, sin CFG) y decodificadores VAE separados para video y audio.

En la implementacion para Ascend 910C con 16 dies, el worker usa LightX2V con BF16, Ulysses SP16 (paralelismo de secuencia) y MoE EP16 (paralelismo de expertos) sobre HCCL. Doce bloques DiT permanecen en dispositivo y los 28 restantes se transfieren de forma asincrona desde memoria de CPU fijada; el text encoder y los VAE estan en offload a CPU. Se incluye un modo opcional HY288 que muestrea las claves y valores de video con compensacion de densidad en los pasos 3–15 (los pasos 1, 2 y 16 usan atencion completa) y cae a atencion densa si la peticion no cumple el rango de posiciones soportado (227.234–227.328). El modo denso (por defecto) es el recomendado para usos sensibles a la fidelidad.

No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Si se documenta que todos los chips ejecutan los pesos BF16 sin cuantizacion adicional.

## Capacidades
- Generacion conjunta de video y audio sincronizados a partir de un prompt de texto.
- Condicionamiento por primer fotograma (image-to-video).
- Aceptacion de imagenes, videos y audio como entradas de referencia.
- Salida de video en 540p o 720p (esta release: 1280x720, 25 fps, H.264, 10 segundos) con audio estereo a 44,1 kHz (AAC).
- Generacion en 16 pasos de denoising con control de los pasos Euler y de los factores de shift de video y audio.
- Modo de atencion hibrida opcional (HY288) que reduce el coste computacional muestreando claves y valores de video, manteniendo todas las posiciones de audio y texto.
- Multilingue en chino e ingles.
- Soporte multi-expert y schedule de MoE optimizado en la version FlagOS.
- No se documenta tool calling, function calling ni modo de agente.

## Casos de uso
- Generacion de clips publicitarios cortos: peticiones a partir de un prompt para crear anuncios de 10 segundos a 720p con audio estereo, usando el primer fotograma para fijar el encuadre inicial.
- Creacion de videos explicativos con locucion: el audio generado de forma conjunta permite producir piezas con narracion y video alineados sin un pipeline separado de texto-a-voz y sincronizacion.
- Prototipado de storyboards audiovisuales: alimentar imagenes de referencia para obtener variaciones animadas de escenas con sonido ambiente estereo.
- Animacion de fotografias (image-to-video): tomar una imagen fija como primer fotograma y generar una clip animada con audio.
- Generacion de bandas sonoras y efectos sincronizados: a partir de un video o primera imagen y un prompt de audio, producir efectos compatibles con la accion del video.
- Investigacion en modelos audiovisuales: la release multi-chip permite evaluar el modelo en BF16 sobre Ascend y comparar modos de atencion (denso frente a HY288) con el mismo checkpoint, semilla y prompt.
- Privacidad y despliegue on-premise: el contenedor procesa peticiones en local desde una cola de ficheros, apto para entornos sin exposicion HTTP externa.

## Benchmarks y rendimiento
Resultados comparativos de VBench++ (subconjunto de 30 entradas, primera mitad del conjunto de test, 12 solicitudes, semilla 42):

| Metrica | Magi-2-Nvidia-Origin | Magi-2-Ascend-FlagOS |
|---|---:|---:|
| VBench++ (subconjunto de 30 entradas) | 87,77 | 87,81 |

Tiempos en Ascend 910C (16 dies, 12 solicitudes, media aritmetica, mismo checkpoint y configuracion que la referencia densa):

| Modo | Llamadas completas / muestreadas por rango | Generacion (s) | Solicitud (s) | DiT (s) | Decodificador de video (s) | Decodificador de audio (s) | Generacion bajo 367 s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Denso (por defecto) | 640 / 0 | 433,069 | 434,455 | 423,813 | 6,258 | 0,631 | 0/12 |
| HY288 (opcional) | 120 / 520 | 355,282 | 356,687 | 346,094 | 6,104 | 0,633 | 12/12 |

| Modo | Text encoder (s) | Image encoder (s) | Escritura a fichero (s) | Rango mas lento (s) | Memoria maxima asignada entre rangos y clips (GiB) |
|---|---:|---:|---:|---:|---:|
| Denso | 1,736 | 0,489 | 1,269 | 433,180 | 48,53 |
| HY288 | 1,786 | 0,520 | 1,251 | 355,431 | 48,53 |

HY288 redujo el tiempo medio de generacion en 77,788 s (17,96 %). La peticion HY288 mas lenta tardo 360,681 s incluyendo la escritura a fichero. El arranque en frio (incluyendo dos warmups) fue de 422,8 s de media (rango 396,8–452,2 s). Todos los clips decodificaron 250 fotogramas con audio estereo; los fotogramas RGB y el audio PCM de los 12 clips densos coincidieron byte a byte con las referencias de atencion completa. El cribado automatico marco 0 de 12 clips HY288 contra sus pares densos; la SSIM escalada en gris fue 0,934 de media (a 640..., dato truncado en la informacion original). Por otro lado, FlagOS reporta una reduccion del 21,5 % en el tiempo P50 para generar un video de 10 s a 720p con audio sobre dos nodos con 16 H100.

## Requisitos de hardware
- Memoria maxima asignada por rango y clip medida en Ascend 910C: 48,53 GiB (en ambos modos). Con 16 dies y 482.259 millones de parametros totales en BF16, el modelo no es desplegable en GPU de consumo.
- Hardware objetivo de esta release: un host Ascend 910C con 16 dies.
- Alternativa documentada para el modelo base: dos nodos con 16 GPU NVIDIA H100 en total, con el rendimiento P50 mejorado en un 21,5 %.
- Para NVIDIA cabria estimar requisitos en BF16 por encima de los 900 GB de pesos (la release ocupa 965,1 GB en el repositorio); no se proporcionan cifras oficiales de VRAM minima.
- No cabe en GPU de consumo (RTX 4090, series RTX 30/40) ni en configuraciones de una sola GPU de gama alta.
- Motor de inferencia en esta release: LightX2V con plugin FlagOS, kernel de atencion personalizado, compilador FlagTree y optimizaciones de MoE; soporta Ulysses SP16, MoE EP16 y HCCL.
- Latencia medida en Ascend 910C: 433,069 s de generacion en modo denso y 355,282 s en HY288 por clip de 10 s; primer arranque en frio de 422,8 s de media. No se documenta throughput en otros entornos.

## Comparativa con modelos similares
No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparacion disponible es entre ejecuciones del propio Magi-2:

| Aspecto | Magi-2 denso (16 pasos) | Magi-2 HY288 |
|---|---|---|
| Atencion | Completa en los 16 pasos | Muestreo de K/V de video en pasos 3–15 |
| Tiempo medio de generacion (Ascend, 12 solicitudes) | 433,069 s | 355,282 s |
| Salida bajo 367 s | 0/12 | 12/12 |
| Fidelidad frente a referencia | 12/12 clips coincidentes byte a byte | 0/12 marcados por el cribado automatico; SSIM 0,934 |

## Limitaciones y advertencias
- El modo HY288 es aproximado: el propio autor advierte de que puede cambiar el movimiento, la apariencia y el audio, y recomienda comparar con una referencia densa antes de habilitarlo en un caso de uso nuevo. Las pruebas automaticas no establecen equivalencia perceptiva, correccion semantica ni sincronizacion a nivel de evento.
- HY288 solo se aplica si la peticion cae en el rango de 227.234–227.328 posiciones validas; fuera de el se hace fallback a atencion densa.
- Las politicas `native` y `late` se describen como ajustes experimentales de comparacion.
- Riesgo de alucinacion audiovisual: no se documentan medidas de mitigacion; no hay datos de seguridad ni de filtrado de contenido.
- Sesgos conocidos: no se aporta informacion sobre sesgos; el entrenamiento prioriza probablemente contenido en chino e ingles.
- Idiomas: solo chino e ingles, lo que limita prompts en castellano u otros idiomas.
- Coste de infraestructura muy alto (un host de 16 dies Ascend 910C o 16 H100 en dos nodos) y tiempos de generacion de varios minutos por clip.
- El contenedor no expone puerto HTTP; la integracion requiere una cola de ficheros local y un directorio de estado privado por worker.
- Las comprobaciones realizadas por el autor no garantizan correctitud semantica ni sincronizacion precisa de audio y video; requieren revision humana.
- No se documentan modos de cuantizacion distintos de BF16; el repo ocupa 965,1 GB.
- El model card esta disponible solo en ingles; no consta documentacion en castellano.

## Enlaces
- Hugging Face: https://huggingface.co/FlagRelease/Magi-2-BF16-ascend-FlagOS
