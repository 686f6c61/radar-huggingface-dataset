# mycode002/Prism-K3-Flash

## Resumen
PRISM K3-Flash (nombre interno PRSN v9) es un modelo de superresolucion temporal en tiempo real desarrollado por el autor mycode002 dentro de Project ChromaOS, orientado a drivers Vulkan 1.4 (ADVK) y a GPUs Qualcomm Adreno A7xx/A8xx y GPUs modernas. Resuelve el reescalado de imagen en motores 3D que proporcionan jitter de camara (Halton) y vectores de movimiento, combinando prediccion de kernel anisotropico con una cabeza residual de microdetalle.

Su rasgo diferencial es el tamano: 151.640 parametros en FP16 (0,290 MB), un 59 % menos que PRISM K2.5, lo que lo hace apto para integracion en pipelines de render en tiempo real con presupuesto de computo muy ajustado. La arquitectura es una U-Net recurrente híbrida FasterNet de dos niveles con espacio de color HDR logaritmico mu-law y estado oculto recurrente de 4 canales.

Es relevante ahora porque propone una alternativa abierta (GPL-3.0) a soluciones propietarias como AMD FSR 4.1.2, con mejoras declaradas de +1,33 a +1,75 dB de PSNR frente a Catmull-Rom 5-tap en 88 juegos AAA no vistos durante el entrenamiento, manteniendo deriva nula en secuencias de 300 fotogramas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | U-Net recurrente híbrida FasterNet de 2 niveles (PRSN v9), rejilla operativa out/2 con PixelShuffle(2), espacio de color HDR logaritmico mu-law |
| Parametros totales | 151.640 (0,290 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotogramas; estado recurrente de 4 canales) |
| Tipos de cuantizacion | FP16 (pesos prism_k3_flash_fp16.bin); se menciona alineacion a INT8 dp4acc en Adreno 830, sin ficheros cuantizados publicados |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | binario propio (prism_k3_flash_fp16.bin), cargado con PyTorch mediante load_prsn_v9 |

## Arquitectura y entrenamiento
La red es una U-Net recurrente de dos niveles con canales C = 32 / 48 / 64 y 28 convoluciones. Emplea convoluciones parciales 3x3 sobre la mitad de los canales, MLP 1x1, downsampling 2x2 sin solapamiento y upsampling PixelShuffle 2x2 aprendido, con alineacion a multiplos de 16 para aprovechar f16vec4 e INT8 dp4acc en Adreno 830. Opera siempre a (OH/2, OW/2) independientemente de la resolucion de entrada (360p, 540p, 720p o resolucion dinamica), lo que elimina el doble bilineal de K2.

La reconstruccion se divide en dos cabezas: head_ctrl (1x1: 32 -> 36), que produce el estado recurrente de 4 canales, un kernel gaussiano anisotropico 3x3 (corr, sfx, sfy), el peso de mezcla temporal alfa y la puerta de kernel espacial k_mix; y head_detail (3x3: 32 -> 12, campo receptivo HR de 6x6), que genera un residual RGB de microdetalle acotado a 0,25 * tanh(·) para cables de 1 px, cabello, follaje y texto HUD CJK. La historia se mezcla de forma estrictamente convexa (hist_delta_feedback = 0.0 por defecto), lo que garantiza deriva nula a largo plazo; la salida final se recorta a [0, 1,5].

El entrenamiento usa T-BPTT multifotograma con destilacion de doble maestro: un maestro de estabilidad AMD FSR 4.1.2 (MIT) y un maestro espacial PRISM K2-Pro, junto con ground truth HR nativo. No se indica el numero de tokens ni el volumen del dataset (no aplica al ser vision).

## Capacidades
- Superresolucion temporal 2x en tiempo real sobre secuencias de video de motor 3D (por ejemplo, 768x432 -> 1536x864, 540p -> 1080p).
- Reconstruccion con historial recurrente y mascara de validez para gestionar oclusiones y cambios de escena.
- Prediccion de kernel anisotropico 3x3 y mezcla temporal para estabilidad sin ringing en altas luces especulares.
- Cabeza de microdetalle orientada a geometria fina y texto HUD en CJK.
- Entrada de jitter de camara (Halton) y vectores de movimiento HR para reproyeccion.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un operador de imagen, no un modelo de lenguaje.
- No hay capacidades multilingues evaluadas; el unico idioma con metrica especifica es texto HUD CJK.

## Casos de uso
- Renderizado en tiempo real en consolas portatiles o moviles con Adreno: el modelo reescalea 540p a 1080p con 0,29 MB de pesos, cabiendo en la memoria compartida de GPU sin penalizar el frame budget.
- Integracion en drivers Vulkan (ADVK): al consumir jitter y vectores de movimiento, encaja en la etapa final del pipeline de postprocesado del compositor.
- Emulacion y juegos retro escalados: permite pasar de 360p/480p a 1080p con estabilidad temporal en secuencias largas de 300+ fotogramas.
- Streaming y captura de juego: aplicado a fotogramas reenviados con vectores de movimiento reconstruidos (Track A PyrSAD Flow) para mejorar nitidez sin flicker.
- Vision por computador en embebidos: al ser un modelo de 0,29 MB, es candidato a superresolucion de video en dispositivos con restricciones de memoria estrictas.
- Evaluacion comparativa de upscalers academicos: sirve como linea base reproducible con licencia GPL-3.0 frente a FSR 4.1.2 y Catmull-Rom en conjuntos de juegos no vistos.
- Filtrado de texto HUD en videojuegos: la cabeza de detalle mejora +2,18 dB en HUD CJK no visto respecto a Catmull-Rom, util para grabacion de gameplay con UI en chino, japones o coreano.

## Benchmarks y rendimiento
Datos publicados en la model card sobre 88 juegos AAA no vistos (2,0x: 768x432 -> 1536x864, 8 titulos no vistos, metricas a 3 fotogramas):

| Metodo | Parametros (FP16) | PSNR temporal 3F | Ganancia vs CR5 | SSIM 3F | Edge Ratio 3F | HUD CJK no visto 3F |
|---|---|---|---|---|---|---|
| Catmull-Rom 5-tap (CR5) | — | 33,512 dB | +0,000 dB | 0,9285 | 0,794 | +0,000 dB |
| AMD FSR 4.1.2 (3F recurrente) | ~400K (INT8) | 33,733 dB | +0,221 dB | 0,9288 | 0,722 | no disponible |
| PRISM K2.5 Temporal-SR (PRSN v8) | 368K (0,70 MB) | 34,696 dB | +1,184 dB | 0,9435 | 0,888 | +1,041 dB |
| PRISM K3-Flash (fb=0.0, por defecto) | 151,6K (0,29 MB) | 34,840 dB | +1,328 dB | 0,9238 | 0,745 | +2,183 dB |
| PRISM K3-Flash (fb=0.5, maximo) | 151,6K (0,29 MB) | 35,261 dB | +1,749 dB | 0,9502 | 0,941 | +2,722 dB |

Estabilidad en 300 fotogramas consecutivos de juego real 540p -> 1080p (Track A PyrSAD Flow + Halton-16 jitter):

| Secuencia 1080p60 | Metrica | Catmull-Rom 5 | AMD FSR 4.1.2 | PRISM K3-Flash (fb=0.0) |
|---|---|---|---|---|
| Cyberpunk 2077 (300f) | PSNR medio vs CR5 | 45,319 dB (+0,00) | 44,109 dB (-1,21) | 46,420 dB (+1,10; +2,31 vs FSR4) |
| Cyberpunk 2077 (300f) | Deriva 300f / Edge / Flicker | 0,00 / 0,878 / 0,420 | -0,92 / 0,837 / 0,566 | +0,55 dB / 0,997 / 0,512 |
| Black Myth: Wukong (300f) | PSNR medio vs CR5 | 29,161 dB (+0,00) | 31,506 dB (+2,35) | 33,623 dB (+4,46; +2,12 vs FSR4) |
| Black Myth: Wukong (300f) | Deriva 300f / Edge / Flicker | 0,00 / 0,845 / 1,040 | +0,39 / 0,846 / 0,084 | +0,14 dB / 0,966 / 0,791 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) por tratarse de un modelo de vision.

## Requisitos de hardware
- Memoria: 0,290 MB en FP16 para los pesos; el consumo real depende de los buffers de fotograma a (OH/2, OW/2) y del estado recurrente de 4 canales.
- GPU recomendadas: Qualcomm Adreno A7xx y A8xx (objetivo principal, con rutas f16vec4 e INT8 dp4acc en Adreno 830) y GPUs modernas con soporte Vulkan 1.4.
- Cabe en GPU de consumo sin dificultad por tamano de pesos; el cuello de botella es el ancho de banda de las texturas de historial, no la memoria.
- Opciones de despliegue: inferencia PyTorch (load_prsn_v9 con autocast FP16 en CUDA o CPU) e integracion nativa en drivers Vulkan via ADVK/ChromaVK.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Tipo | PSNR 3F (88 juegos no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM K3-Flash (PRSN v9) | 151,6K FP16 | Superresolucion temporal recurrente | 34,840 - 35,261 dB | GPL-3.0 | Hugging Face (pesos propios y codigo de carga) |
| PRISM K2.5 (PRSN v8) | 368K FP16 (0,70 MB) | Superresolucion temporal recurrente | 34,696 dB | no disponible en la informacion | Version anterior del mismo autor |
| AMD FSR 4.1.2 | ~400K INT8 | Superresolucion temporal recurrente | 33,733 dB | MIT (segun la model card) | Propietario/integrado en drivers AMD |
| Catmull-Rom 5-tap | 0 (filtro fijo) | Filtro espacial clásico | 33,512 dB | Algoritmo publico | Implementaciones multiples |

## Limitaciones y advertencias
- Solo funciona como escalador temporal: requiere vectores de movimiento y jitter de camara; sin ellos (p. ej. Magpie, mpv o ventanas sin MV) el autor recomienda PRISM K3-Spatial.
- Dependencia de alta del flujo de movimiento: en la model card se usan vectores Track A PyrSAD Flow reconstruidos, no vectores nativos del motor; la precision en produccion puede variar segun la fuente.
- En el modo por defecto (fb=0.0) el SSIM (0,9238) y el Edge Ratio (0,745) quedan por debajo de K2.5 y de FSR 4.1.2; solo con fb=0.5 alcanza 0,9502 y 0,941, pero con deriva +0,14 dB en 300 fotogramas y sin garantia de deriva nula.
- Riesgo de artefactos en cambios de escena si la mascara de validez no se gestiona correctamente con el historial.
- Licencia GPL-3.0: contamina cualquier obra derivada; un integrador en driver o SDK propietario debe valorar la compatibilidad de la licencia antes de redistribuir.
- El repo lleva 0 descargas y 0 likes y se ha publicado en una sola version; el codigo de inferencia (modeling_k3) y los pesos pueden sufrir cambios sin versionado semantico.
- No hay datos de idiomas, de consumo de VRAM en resoluciones verificadas ni de latencias; las cifras de PSNR son autoinformadas por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/mycode002/Prism-K3-Flash
