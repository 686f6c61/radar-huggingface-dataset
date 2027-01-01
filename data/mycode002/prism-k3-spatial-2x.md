# mycode002/Prism-K3-Spatial-2x

## Resumen
PRISM K3-Spatial 2x (PRSN v10) es un modelo de superresolucion de imagen unica con factor fijo de 2,0×, desarrollado por el usuario mycode002 y publicado en Hugging Face. Su objetivo es resolver la limitacion de los modelos temporales tipo U-Net que dependen de vectores de movimiento (MV): en escenarios sin MV, como el escalado de ventanas de escritorio o reproductores, esos modelos no aportan buena calidad. Para ello propone una red puramente espacial, de un solo fotograma, orientada a implementarse como shader en Magpie (HLSL) y mpv (GLSL).

El modelo es extremadamente pequeno: 78.348 parametros en FP16 (0,150 MB), distribuidos en 10 convoluciones 3×3 uniformes con 32 canales. No emplea downsampling ni piramides de mip, y realiza la reconstruccion con un PixelShuffle(2) sin perdidas y un residual global que suma la salida de una bilineal 2×. El autor declara que es 4,7 veces mas pequeno que PRISM K2-Flash y que obtiene una ganancia de PSNR de +1,440 dB frente a Catmull-Rom de 5 taps en 88 juegos AAA no vistos durante el entrenamiento.

Su relevancia ahora es de nicho: es un candidato practico para pipelines de escalado en tiempo real con coste de computo minimo y portabilidad directa a GPU mediante shaders. El repositorio no contiene todavia pesos en formato estandar de la libreria de Hugging Face (safetensors o GGUF), sino un binario FP16 propio y un checkpoint de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual espacial, 10 convoluciones 3×3 con 32 canales, 4 bloques residuales, PixelShuffle(2) y residual global bilineal (sin downsampling ni piramides de mip) |
| Parametros totales | 78.348 (0,150 MB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 en inferencia; el autor indica alineacion a RGBA16F en shaders; no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponibles (modelo de imagen) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | Binario propio FP16 (`prism_k3_spatial_2x_fp16.bin`) y checkpoint PyTorch (`prism_k3_spatial_2x.pt`) con `state_dict`, `cfg` y `step=10000` |

## Arquitectura y entrenamiento
La red entra por un `Conv3×3(3 → 32)` con LeakyReLU(0.1), pasa por cuatro bloques residuales con la forma `x = x + Conv3×3(LeakyReLU(Conv3×3(x), 0.1))` de 32 a 32 canales, y termina con un `Conv3×3(x + s0, 32 → 12)` seguido de un `PixelShuffle(2)` que entrega un delta de 3 canales a resolucion 2H×2W. La salida final es `clamp(bilinear_2x(lr) + delta_hr, 0.0, 1.0)`, de modo que la bilineal se resuelve con una unica lectura de textura hardware en HLSL/GLSL. El orden de canales del PixelShuffle es el estandar de PyTorch: los canales 0-3 son R, 4-7 son G y 8-11 son B en las posiciones top-left, top-right, bottom-left y bottom-right.

Respecto al entrenamiento, la informacion disponible solo indica que el checkpoint `.pt` es EMA con `step=10000`. No se detallan el numero de tokens o imagenes, la composicion del dataset, ni si hubo fases de RLHF o DPO (lo que seria inusual en un modelo de superresolucion). La evaluacion se realizo sobre 88 juegos AAA indicados como estrictamente no vistos, con entrada 768×432 y salida 1536×864, incluyendo una metrica especifica para texto HUD en CJK.

## Capacidades
- Superresolucion de imagen unica con factor fijo 2,0× (entrada sRGB en [0,1], salida en [0,1]).
- Reconstruccion de bordes y detalles de textura, con un indice de borde de 0,942 frente a 0,616 de Catmull-Rom de 5 taps.
- Mejora especifica de texto HUD en CJK: +2,028 dB frente a Catmull-Rom 5-tap sobre los 88 juegos evaluados.
- Operacion puramente espacial, sin vectores de movimiento ni informacion temporal: valida para un solo fotograma.
- Diseño intencionado para portado a shaders: 10 pasos de convolucion 3×3, 32 canales = 8×RGBA16F, sin downsampling.
- Salida compatible con el patron de residual bilineal, que permite un unico fetch de textura en shader.
- No es un modelo de generacion de texto, razonamiento, codigo ni tool calling; no dispone de capacidades de vision por lenguaje ni de modo thinking.

## Casos de uso
- Escalado de ventanas en Magpie: el modelo esta pensado para implementarse como efecto HLSL con 10 convoluciones 3×3 y sin piramides, de modo que se puede aplicar en tiempo real al contenido de una ventana sin depender de vectores de movimiento.
- Superresolucion en mpv: al ser un modelo de un solo fotograma con coste de 78.348 parametros, es adecuado para un filtro GLSL que escale video 2× a 1080p desde 540p con latencia de un fotograma y sin artefactos temporales.
- Reproductores y pipelines sin MV: en fuentes donde no se dispone de vectores de movimiento (video grabado, captura de pantalla, streaming), el modelo evita las limitaciones de los U-Net temporales.
- Mejora de texto HUD y UI en capturas de juego: la ganancia declarada de +2,028 dB en texto CJK lo hace util para reescalar HUDs de 768×432 a 1536×864 en grabaciones y capturas.
- Prototipado de filtros de escalado en aplicaciones de escritorio: los 10 pasos y 8 texturas RGBA16F facilitan un port rapido a HLSL, GLSL o Vulkan compute, y permiten reducir el numero de bindings.
- Reconstruccion de contenido en visores de imagenes o previsualizadores: para miniaturas o material de baja resolucion que debe mostrarse a 2×, un modelo de 0,150 MB cabe en cualquier memoria de GPU y en el propio binario de la aplicacion.
- Investigacion en superresolucion espacial ligera: sirve como linea base reproducible para comparar tecnicas de un solo fotograma frente a enfoques temporales con MV.

## Benchmarks y rendimiento
Los datos provienen de la evaluacion del autor sobre 88 juegos AAA 3D declarados como no vistos, con superresolucion pura de un solo fotograma 2,0× (768×432 → 1536×864).

| Metodo | Parametros (FP16) | PSNR 2,0× | Ganancia vs CR5 | SSIM | Edge Ratio | HUD CJK 2,0× |
|---|---|---|---|---|---|---|
| Bilinear | — | 32,457 dB | -1,055 dB | 0,8881 | 0,467 | — |
| Catmull-Rom 5-tap (CR5) | — | 33,512 dB | +0,000 dB | 0,9061 | 0,616 | +0,000 dB |
| FSR 1.0-style (CR5 + RCAS) | — | 33,742 dB | +0,230 dB | 0,9104 | 0,666 | — |
| PRISM K2-Flash (16L U-Net) | 367K (0,70 MB) | 34,077 dB | +0,565 dB | 0,9167 | 0,930 | +0,439 dB |
| PRISM K2-Pro (19L U-Net) | 593K (1,13 MB) | 34,210 dB | +0,698 dB | 0,9179 | 0,921 | — |
| PRISM K3-Spatial 2x (10L 3×3) | 78,3K (0,15 MB) | 34,952 dB | +1,440 dB | 0,9257 | 0,942 | +2,028 dB |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la superresolucion 2× (por ejemplo, factores 3× o 4×, o evaluacion en video con movimiento).

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB para una entrada 540×960 y salida 1080×1920, dado que los pesos ocupan 0,150 MB y la red no maneja mapas de mas de 32 canales a resolucion de entrada; el grueso del consumo es el buffer de salida y las activaciones intermedias, no los parametros.
- GPU recomendadas: cualquier GPU con soporte de FP16; no se documentan requisitos de memoria especificos. El modelo no esta pensado para A100 ni H100 en particular.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con FP16, incluidos integrados con soporte de shader; el modelo esta diseñado para ejecutarse como shader en tiempo real.
- Opciones de despliegue: PyTorch con CUDA y autocast a FP16 (segun el quickstart del autor); portado a HLSL para Magpie y a GLSL para mpv; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de imagen de este tipo.
- Latencia y throughput: no disponibles de forma numerica; el autor describe el diseño como orientado a tiempo real ("ultra-fast", un solo fotograma, 10 convoluciones 3×3 y una unica lectura bilineal), sin cifras de milisegundos ni de fotogramas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros (FP16) | Contexto / entrada | Rendimiento 2,0× (PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM K3-Spatial 2x | 78,3K (0,15 MB) | Imagen unica, sin MV, factor 2,0× | 34,952 dB (88 juegos no vistos) | GPL-3.0-or-later | Hugging Face, pesos propios FP16 y checkpoint PyTorch |
| PRISM K2-Flash (16L U-Net) | 367K (0,70 MB) | U-Net espacial, factor 2,0× | 34,077 dB | no disponible en la informacion | Hugging Face (repositorio del mismo autor) |
| PRISM K2-Pro (19L U-Net) | 593K (1,13 MB) | U-Net espacial, factor 2,0× | 34,210 dB | no disponible en la informacion | Hugging Face (repositorio del mismo autor) |
| PRISM K3-Flash (multiframe temporal) | no disponible | Multiframe con vectores de movimiento | no disponible | no disponible en la informacion | Hugging Face (repositorio del mismo autor) |
| Catmull-Rom 5-tap / FSR 1.0-style | — | Filtro no aprendido | 33,512 / 33,742 dB | — | Ampliamente disponible como filtros |

## Limitaciones y advertencias
- Factor de escala fijo 2,0×: no hay evidencia de que el modelo funcione a 3× o 4×, y no es un modelo general de superresolucion.
- Dependencia de la distribucion de entrenamiento: los benchmarks proceden de 88 juegos AAA 3D; el rendimiento en fotografia, video comprimido, ilustracion, documentos o imagenes medicas no esta medido.
- Sin informacion temporal: al ser puramente espacial, puede producir inestabilidad temporal (flicker) entre fotogramas consecutivos en video, a diferencia de los modelos con MV.
- Riesgo de artefacto en contenidos fuera de dominio: al no haber metricas fuera del dominio declarado, no se puede descartar la aparicion de sobreenfoque o texturas sinteticas.
- Sesgos: no se documenta ningun analisis de sesgo ni de comportamiento en contenido sensible.
- Licencia GPL-3.0-or-later: es copyleft; la distribucion de un producto que enlace o incorpore el modelo puede obligar a liberar el codigo derivado bajo GPL, lo que exige revision legal antes de uso comercial cerrado. No hay licencia permisiva alternativa documentada.
- Metadatos incompletos: el pipeline no esta definido en Hugging Face, el repositorio pesa 0,0 GB segun la plataforma y no hay safetensors ni GGUF; la carga requiere el script `modeling_k3_spatial.py` del propio autor.
- Fecha de creacion reciente (2027-01-01), sin descargas ni valoraciones en el momento de redactar esta ficha: el codigo y los pesos no cuentan con validacion independiente de la comunidad.
- El modelo esta etiquetado con relacion a proyectos de terceros (Magpie, mpv, Chroma-OS) sin especificar su compatibilidad exacta ni condiciones de integracion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mycode002/Prism-K3-Spatial-2x
- Modelo multiframe temporal PRISM K3-Flash: https://huggingface.co/mycode002/Prism-K3-Flash
