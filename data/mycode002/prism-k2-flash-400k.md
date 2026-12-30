# mycode002/Prism-K2-Flash-400K

## Resumen

Prism K2 Flash-400K (nombre interno `PRSN v7`) es un modelo de superresolucion neuronal pensado para ejecucion en tiempo real sobre GPU moviles Adreno y GPU con soporte de computo Vulkan. Lo desarrolla el usuario mycode002 dentro del proyecto ChromaOS PRISM, un stack de renderizado y reescalado para juegos en Linux/Android con driver Mesa propio (`VK_CHROMA_prism`). No es un modelo de lenguaje: su tarea es reconstruir una imagen de alta resolucion a partir de una de baja resolucion durante la renderizacion de un juego.

Su relevancia tecnica reside en el equilibrio entre coste computacional y calidad. Con 366.956 parametros y 0,70 MB en FP16, el modelo reduce los FLOPs en 4,85x respecto a Prism K2 Pro-600k manteniendo, segun el autor, entre el 90 % y el 100 % de la calidad de reconstruccion tanto en imagen natural como en texto HUD en chino y latin. La arquitectura denominada PRISM K2 True 2x2 Sub-Pixel HR Residual Decoder predice cuatro residuales de subpixel independientes por texel de baja resolucion.

El modelo se distribuye como pesos en FP16 para cargarse en el driver ChromaVK, no como un checkpoint de PyTorch estandar para inferencia generica. La ficha refleja, por tanto, un caso de uso muy especifico: reescalado temporal y espacial dentro de la tuberia grafica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PRISM K2 True 2x2 Sub-Pixel HR Residual Decoder (PRSN v7), 16 capas, canales FP16 vec4 16/32/48/64/80/12 con decodificador de 12 canales |
| Parametros totales | 366.956 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/superresolucion) |
| Tipos de cuantizacion | FP16 (unica variante distribuida: `prism_k2_flash_fp16.bin`, 0,70 MB) |
| Idiomas soportados | no aplica; el modelo reconstruye texto HUD en CJK e ingles |
| Licencia | GNU General Public License v3.0 o posterior (GPL-3.0-or-later) |
| Formato de pesos | binario FP16 propietario del driver ChromaVK (`prism_k2_flash_fp16.bin`); libreria declarada pytorch en Hugging Face |

## Arquitectura y entrenamiento

La red es una CNN residual de 16 capas con canales alineados a `f16vec4` para aprovechar el cache LDS de los compute shaders Adreno 830. En lugar de predecir una imagen de alta resolucion completa, genera 12 canales que se interpretan como cuatro residuales de subpixel independientes por texel de baja resolucion; el shader `prism_tsr_sr.comp` decodifica cada fase HR `(fx, fy)` usando solo tres lecturas de textura. El autor afirma que este diseno rompe el limite de Nyquist de la imagen de baja resolucion en subtitulos CJK, bordes de minimapa de 1 px y geometria 3D fina.

El entrenamiento y la destilacion se realizaron sobre 203 titulos de PC y consola, y la evaluacion se hizo estrictamente zero-shot sobre 8 juegos AAA no vistos (Cyberpunk 2077, Black Myth: Wukong, Red Dead Redemption 2, Elden Ring, Ghost of Tsushima, Forza Horizon 5, Kingdom Come: Deliverance II y Resident Evil 4) a factores 1,5x, 2,0x y 2,25x. No se detalla en la informacion disponible el numero de tokens, el esquema de perdidas ni si hubo fases de refinado adversarial. El modelo se ejecuta junto a una tuberia de reescalado temporal (`Track B MV`), con opcion de amortiguar la inferencia neuronal cada dos fotogramas mediante `PRISM_NN_INTERVAL=2`.

## Capacidades

- Superresolucion espacial de imagen a factores 1,5x, 2,0x y 2,25x con salida subpixel 2x2 real.
- Reconstruccion de texto HUD en chino (CJK) e ingles, con mejora medida de 0,743 dB a 2,0x frente a Catmull-Rom5.
- Generalizacion zero-shot a juegos no vistos en entrenamiento.
- Integracion en tuberia de reescalado temporal con vectores de movimiento (`Track B MV`) y anti-disoclusion de doble profundidad en la version K2.5.
- Composicion nativa de UI con canal alfa en la version K2.5.
- Aceleracion por hardware: FP16 en compute shaders Vulkan sobre Adreno 830 y GPU con soporte Vulkan.
- Generacion de fotogramas intermedios (MFG) solo en el modelo hermano Prism-FG K2, no en este checkpoint.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo exclusivamente de vision.

## Casos de uso

- Reescalado en tiempo real en dispositivos moviles: el modelo convierte 640x360 en 1600x900 en 6,74 ms y 854x480 en 1920x1080 en 10,36 ms sobre Adreno 830 a 1100 MHz, lo que permite ejecutar juegos a resolucion nativa de pantalla con coste amortizado de 3,37 ms y 5,18 ms por fotograma con `PRISM_NN_INTERVAL=2`.
- Portatiles con GPU integrada o Steam Deck: al ocupar 0,70 MB en FP16 y no requerir tensor cores, puede cargarse en memoria de shader y ejecutarse en cualquier GPU Vulkan, reduciendo la carga de rasterizado sin sacrificar definicion percibida.
- Mejora de subtitulos y HUD en juegos con localizacion asiatica: la decodificacion subpixel evita el emborronado tipico de Catmull-Rom en caracteres CJK, con 20,895 dB a 1,5x frente a 19,466 dB de la linea base.
- Integracion en un pipeline de captura o streaming: al ser un modelo de imagen puro, puede aplicarse a fotogramas capturados por Vulkan antes de codificarlos, aunque no esta documentado ese uso en la informacion disponible.
- Prototipado de tecnicas de superresolucion neuronal en investigación grafica: el codigo de shaders y driver es publico en los repositorios de Project ChromaOS, lo que permite reproducir los benchmarks y sustituir el modelo por variantes propias.
- Comparacion de calidad entre metodos de reescalado: los resultados PSNR zero-shot sobre 8 juegos AAA sirven como referencia para evaluar otras redes de superresolucion en escenarios de juego real.
- Uso conjunto con Prism-FG K2 para interpolacion de fotogramas en juegos que no soportan generacion de cuadros nativa, combinando reescalado y MFG en el mismo driver.

## Benchmarks y rendimiento

Resultados zero-shot sobre 8 juegos AAA no vistos a 1536x864 en FP16 (PSNR en dB, mejora frente a Catmull-Rom5 entre parentesis):

| Modelo | Parametros / tamano | 1,5x Natural 3A | 2,0x Natural 3A | 2,25x Natural 3A | 1,5x CJK/EN HUD | 2,0x CJK/EN HUD | 2,25x CJK/EN HUD |
|---|---|---|---|---|---|---|---|
| Catmull-Rom5 (linea base) | — | 34,268 | 33,512 | 31,561 | 19,466 | 18,578 | 17,050 |
| PRISM K1.3-Flash (PRSN v5) | 401K / 0,77 MB | 34,827 (+0,559) | 33,906 (+0,394) | no disponible | 19,811 (+0,785) | 18,417 (+0,283) | no disponible |
| Prism K2 Flash-400K (PRSN v7) | 367K / 0,70 MB | 35,409 (+1,140) | 34,077 (+0,565) | 32,192 (+0,631) | 20,895 (+1,430) | 19,321 (+0,743) | 17,628 (+0,578) |
| Prism K2 Pro-600k (PRSN v6) | 593K / 1,13 MB | 35,541 (+1,273) | 34,210 (+0,698) | 32,180 (+0,619) | 21,034 (+1,568) | 19,424 (+0,846) | 17,597 (+0,547) |

Rendimiento en silicio real (Adreno 830 a 1100 MHz, ChromaVK 27.0.1):

| Resolucion (Track B MV) | TSR+NN completo | Amortizado (PRISM_NN_INTERVAL=2) | FG 2x | Smoke PSNR |
|---|---|---|---|---|
| 640x360 a 1600x900 | 6,74 ms | 3,37 ms / fotograma | 0,29 ms | 27,07 dB (+2,96 vs bilineal) |
| 854x480 a 1920x1080 | 10,36 ms | 5,18 ms / fotograma | 0,37 ms | 29,90 dB (+5,59 vs bilineal) |

## Requisitos de hardware

- VRAM: 0,70 MB para los pesos FP16 mas el coste de los recursos de shader y texturas de la tuberia TSR. El modelo es lo suficientemente pequeno para caber en la cache LDS de un shader Adreno.
- GPU objetivo: Qualcomm Adreno 830 (Snapdragon 8 Elite / Xiaomi Pad 8 Pro). No se han publicado mediciones en otras GPU.
- GPU de escritorio: no hay datos medidos en la informacion disponible; al ser un modelo de 367K parametros en FP16 con compute shaders Vulkan, deberia ejecutarse en cualquier GPU Vulkan moderna, incluidas integradas y consumer, aunque no hay cifras publicadas.
- Despliegue: driver Mesa-Chromaos (`VK_CHROMA_prism`) y daemon Prism, con el binario instalado en `/usr/share/chromaos/prism/prism_k2_flash_fp16.bin` (paquete `chromaos-prism >= 2.0.0-1`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de superresolucion.
- Latencia: 6,74 ms y 10,36 ms por fotograma en los dos casos medidos, amortiguables a la mitad con `PRISM_NN_INTERVAL=2`.
- Throughput: no se proporciona una cifra explicita de FPS; puede derivarse del tiempo por fotograma, pero no se publica de forma directa.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Calidad 2,0x Natural 3A | Calidad 2,0x CJK/EN HUD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism K2 Flash-400K | 367K / 0,70 MB | 34,077 dB | 19,321 dB | GPL-3.0-or-later | Hugging Face + driver ChromaOS |
| Prism K2 Pro-600k | 593K / 1,13 MB | 34,210 dB | 19,424 dB | no disponible en la informacion | Hugging Face |
| PRISM K1.3-Flash | 401K / 0,77 MB | 33,906 dB | 18,417 dB | no disponible en la informacion | no disponible |
| Prism K2.5 Temporal-SR | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas externas (FSR, XeSS, DLSS) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos frente a FSR, XeSS o DLSS en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de superresolucion de imagen, no un modelo de lenguaje: todas las capacidades de generacion de texto, codigo, razonamiento y agentes son no aplicables.
- Licencia GPL-3.0-or-later: cualquier redistribucion o producto derivado que enlace o incluya el modelo queda sujeto a obligaciones copyleft de la GPL; es un punto critico antes de integrarlo en software propietario.
- La evaluacion zero-shot se limita a 8 juegos AAA y a tres factores de escala; no hay datos sobre generos como 2D, interfaces de juego moviles ni resoluciones intermedias.
- El rendimiento solo se ha medido en Adreno 830 a 1100 MHz; no hay cifras publicadas en otras GPU ni en Vulkan de escritorio.
- La calidad se reporta mediante PSNR; no se aportan metricas perceptuales (LPIPS, SSIM) ni evaluaciones subjetivas con usuarios.
- El modelo se distribuye como binario FP16 de formato propietario dentro del stack ChromaVK; no se documentan scripts de carga para PyTorch estandar pese a declarar `library_name: pytorch`.
- El tamano del repositorio en Hugging Face figura como 0,0 GB, lo que sugiere que los pesos pueden no estar subidos en la seccion de ficheros o que se redistribuyen solo por el paquete `chromaos-prism`; conviene verificarlo antes de depender del modelo.
- Riesgo de artefactos en escenas con movimiento rapido: el desplazamiento de vectores de movimiento y la anti-disoclusion se resuelven en la tuberia TSR, no en la red; resultados pobremente documentados en esos casos.
- Los modelos hermanos K2.5 Temporal-SR y Prism-FG K2 sugieren que el checkpoint actual puede quedar desaconsejado en nuevas integraciones; revisar la documentacion del proyecto antes de fijar version.

## Enlaces

- Hugging Face: https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Driver y shaders ChromaVK: https://github.com/Project-ChromaOS/Mesa-Chromaos
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
- Modelo hermano flagship (Prism K2 Pro-600k): https://huggingface.co/mycode002/Prism-K2-Pro-600K
- Modelo hermano K2.5 Temporal-SR: https://huggingface.co/mycode002/Prism-K2.5-Temporal-SR
- Modelo hermano PRISM-FG K2: https://huggingface.co/mycode002/Prism-FG-K2
