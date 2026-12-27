# mycode002/Prism-K2-Flash-400K

## Resumen

Prism K2 Flash-400K (nombre interno `PRSN v7`) es un modelo de super-resolucion neuronal en tiempo real para GPU moviles, desarrollado por el autor `mycode002` dentro del proyecto Project ChromaOS PRISM. No es un modelo de lenguaje: es una red convolucional de 16 capas y 366.956 parametros (0,70 MB en FP16) que se ejecuta como compute shader Vulkan (`VK_CHROMA_prism`) sobre GPU Qualcomm Adreno 830 (Snapdragon 8 Elite, Xiaomi Pad 8 Pro), orientada a reescalado de juegos PC/consola en dispositivos Android.

Su relevancia tecnica reside en el decodificador sub-pixel 2x2 de alta resolucion, que predice 4 residuales HR independientes por texel LR y se decodifica a la fase HR exacta con solo 3 fetches de textura. Segun el autor, reduce los FLOPs en 4,85x frente a su hermano `Prism K2 Pro-600k` manteniendo entre el 90 % y el 100 % de la calidad de reconstruccion de imagen y de texto HUD en chino y en ingles.

El modelo se publica con licencia GPL-3.0-or-later y no dispone aun de descargas ni likes en el momento de consulta (27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PRISM K2 True 2x2 Sub-Pixel HR Residual Decoder (`PRSN v7`), red convolucional de 16 capas |
| Parametros totales | 366.956 (367K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision/super-resolucion, no de texto) |
| Tipos de cuantizacion | FP16 (0,70 MB); no se documentan otras |
| Idiomas soportados | No disponible (reconstruccion de texto HUD en CJK y ingles, no es un modelo de idiomas) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | PyTorch; binario `prism_k2_flash_fp16.bin` para ChromaVK PRISM |

## Arquitectura y entrenamiento

La red sigue la arquitectura PRISM K2 True 2x2 Sub-Pixel HR Residual Decoder, con 16 capas convolucionales y canales FP16 alineados a vectores (`16 / 32 / 48 / 64 / 80 / 12`), disenados para los compute shaders con cache LDS `f16vec4` del Adreno 830 (`prism_conv.comp` v6). Predice 4 residuales HR sub-pixel independientes por texel LR, que se decodifican en `prism_tsr_sr.comp` a la fase HR exacta `(fx, fy)` usando solo 3 fetches de textura. Esta aproximacion rompe la barrera de Nyquist de la imagen LR en subtitulos CJK, bordes de minimapa de 1 px y geometria 3D fina.

El autor indica que el modelo fue entrenado y destilado sobre 203 titulos de PC y consola, y evaluado estrictamente zero-shot en 8 juegos AAA no vistos (Cyberpunk 2077, Black Myth: Wukong, Red Dead Redemption 2, Elden Ring, Ghost of Tsushima, Forza Horizon 5, Kingdom Come: Deliverance II, Resident Evil 4) a factores 1,5x, 2,0x y 2,25x. No se documentan el numero de tokens o muestras de entrenamiento, la composicion exacta del dataset ni si se uso RLHF, DPO o tecnicas de ajuste equivalentes.

## Capacidades

- Super-resolucion temporal (TSR) y neuronal en tiempo real sobre GPU Vulkan, en factores 1,5x, 2,0x y 2,25x.
- Reconstruccion de texto HUD en chino y en ingles a traves del decodificador sub-pixel 2x2 de 12 canales.
- Generalizacion zero-shot a titulos no vistos (evaluada en 8 juegos AAA).
- Ejecucion en compute shaders Vulkan con precision FP16 y canales `f16vec4` optimizados para Adreno 830.
- Generacion de fotogramas (frame generation 2x) con coste amortizado (0,29 ms a 0,37 ms).
- Integracion con el daemon PRISM y variables de entorno de Chroma Gaming para su uso en juegos Vulkan y DX12.

## Casos de uso

- Escalado de juegos Vulkan y DX12 en tablets y moviles con Adreno 830: se ejecuta como compute shader (`VK_CHROMA_prism`) dentro de Chroma Gaming y aplica TSR + NN a fotogramas LR (por ejemplo, `640x360 -> 1600x900` en 6,74 ms).
- Generacion de fotogramas en dispositivos moviles: el modo FG 2x ocupa 0,29 ms a 1600x900 y 0,37 ms a 1920x1080, adecuado para complementar la super-resolucion temporal.
- Reconstruccion de subtitulos y HUD CJK en pantallas de alta densidad: el decodificador sub-pixel 2x2 evita la perdida de trazos de 1 px que sufren los escaladores bilineales.
- Streaming de juegos PC hacia pantallas de tablet con Xiaomi Pad 8 Pro: el modelo permite reescalar desde 640x360 o 854x480 a 1600x900 o 1920x1080 con PSNR de 27,07 dB y 29,90 dB respectivamente.
- Emulacion y rejuegos retro o de titulos con baja resolucion nativa: la generalizacion zero-shot a 203 titulos de entrenamiento y 8 AAA no vistos sugiere robustez frente a estilos graficos variados.
- Investigacion en super-resolucion neuronal sobre hardware movil: los 366.956 parametros y los 0,70 MB FP16 permiten estudiar tecnicas de decodificacion sub-pixel y cuantizacion FP16 en shaders Vulkan.
- Integracion en pipelines de ChromaOS PRISM: el modelo se empaqueta como `/usr/share/chromaos/prism/prism_k2_flash_fp16.bin` dentro de `chromaos-prism >= 2.0.0-1`, lo que simplifica el despliegue en distribuciones derivadas.

## Benchmarks y rendimiento

Resultados zero-shot en 8 juegos AAA no vistos (`1536x864`, FP16), medidos como PSNR frente al baseline Catmull-Rom5 (CR5):

| Modelo | Parametros / tamano | 1.5x Natural 3A | 2.0x Natural 3A | 2.25x Natural 3A | 1.5x CJK/EN HUD | 2.0x CJK/EN HUD | 2.25x CJK/EN HUD |
|---|---|---|---|---|---|---|---|
| Catmull-Rom5 (baseline) | — | 34,268 dB | 33,512 dB | 31,561 dB | 19,466 dB | 18,578 dB | 17,050 dB |
| PRISM K1.3-Flash (`PRSN v5`) | 401K / 0,77 MB | 34,827 (+0,559) | 33,906 (+0,394) | — | 19,811 (+0,785) | 18,417 (+0,283) | — |
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | 35,409 (+1,140) | 34,077 (+0,565) | 32,192 (+0,631) | 20,895 (+1,430) | 19,321 (+0,743) | 17,628 (+0,578) |
| Prism K2 Pro-600k (`PRSN v6`) | 593K / 1,13 MB | 35,541 (+1,273) | 34,210 (+0,698) | 32,180 (+0,619) | 21,034 (+1,568) | 19,424 (+0,846) | 17,597 (+0,547) |

Rendimiento en silicio real (Adreno 830 a 1100 MHz, ChromaVK 27.0.1):

| Resolucion (`Track B MV`) | TSR+NN por fotograma completo | Amortizado (`PRISM_NN_INTERVAL=2`) | FG 2x | PSNR de humo |
|---|---|---|---|---|
| `640x360 -> 1600x900` | 6,74 ms | 3,37 ms por fotograma | 0,29 ms | 27,07 dB (+2,96 vs bilineal) |
| `854x480 -> 1920x1080` | 10,36 ms | 5,18 ms por fotograma | 0,37 ms | 29,90 dB (+5,59 vs bilineal) |

## Requisitos de hardware

- VRAM estimada: 0,70 MB en FP16 para los pesos; el consumo efectivo depende del framebuffer y las texturas del pipeline TSR completo.
- GPU recomendadas: Qualcomm Adreno 830 (Snapdragon 8 Elite / Xiaomi Pad 8 Pro) y, en general, GPU Vulkan con soporte de compute shaders y `f16vec4` en LDS.
- Cabe en GPU consumer: si, dentro del ecosistema movil; no esta disenado para GPU de escritorio aunque podria ejecutarse en Vulkan generico (no documentado por el autor).
- Opciones de despliegue: ChromaVK PRISM, daemon PRISM y Chroma Gaming; pesos en binario `prism_k2_flash_fp16.bin`; formato PyTorch para inspeccion.
- Latencia y throughput: 6,74 ms (1600x900) y 10,36 ms (1920x1080) a fotograma completo; 3,37 ms y 5,18 ms amortizados con `PRISM_NN_INTERVAL=2`; 0,29 ms y 0,37 ms en modo FG 2x.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | 1.5x Natural 3A | 2.0x CJK/EN HUD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism K2 Flash-400K (`PRSN v7`) | 367K / 0,70 MB | 35,409 dB | 19,321 dB | GPL-3.0 | Hugging Face `mycode002/Prism-K2-Flash-400K` |
| Prism K2 Pro-600k (`PRSN v6`) | 593K / 1,13 MB | 35,541 dB | 19,424 dB | GPL-3.0 | Hugging Face `mycode002/Prism-K2-Pro-600K` |
| PRISM K1.3-Flash (`PRSN v5`) | 401K / 0,77 MB | 34,827 dB | 18,417 dB | No disponible | No disponible |
| Catmull-Rom5 (baseline no neuronal) | — | 34,268 dB | 18,578 dB | — | Algoritmo clasico |

No se dispone de comparativa con escaladores neuronales moviles externos (por ejemplo FSR, XeSS o DLSS) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo opera como compute shader Vulkan con FP16; requiere GPU compatible con `f16vec4` en LDS y no hay version para GPU sin soporte FP16 acelerado.
- Toda la evaluacion se ha realizado sobre un numero reducido de 8 juegos AAA no vistos y a resoluciones concretas; no hay garantia de comportamiento equivalente en generos como 2D o estilos artisticos poco representados.
- Licencia GPL-3.0-or-later: el uso en productos distribuidos puede implicar obligaciones de liberacion de codigo; verificar el cumplimiento antes de integrar en pipelines comerciales cerrados.
- Los numeros de FLOPs (4,85x menos que K2 Pro-600k) y la retencion del 90 %-100 % de calidad son afirmaciones del autor no verificadas de forma independiente.
- No hay datos de sesgo, alucinacion ni comportamiento en otros idiomas distintos del chino y el ingles para la reconstruccion de texto HUD.
- El repositorio no tiene descargas ni likes y el tamano informado es 0,0 GB, por lo que los pesos pueden no estar aun disponibles para su descarga directa.

## Enlaces

- Hugging Face: https://huggingface.co/mycode002/Prism-K2-Flash-400K
- Modelo hermano Prism K2 Pro-600k: https://huggingface.co/mycode002/Prism-K2-Pro-600K
- Driver y shaders (Mesa-Chromaos): https://github.com/Project-ChromaOS/Mesa-Chromaos
- Daemon y herramientas PRISM: https://github.com/Project-ChromaOS/Prism
