# fxtdstudios/rudra-models

## Resumen

RUDRA models es una colección de pesos publicada por FXTD Studios como parte de RUDRA, una herramienta de reconstrucción de HDR escena-lineal a partir de material SDR, orientada a produccion VFX y etalonaje. El repositorio no contiene un unico modelo generativo monolitico, sino varios artefactos con propositos distintos: RUDRA ACES 2, un reconstrucor aprendido de ACES 2.0 empaquetado en TorchScript y ONNX (2,2 MB), y tres LoRA de relleno generativo (AI fill v3, v4 y v5) construidas sobre el modelo base Wan-AI/Wan2.1-VACE-1.3B-diffusers, cada una de unos 263-271 MB.

El problema que resuelve es concreto: recuperar informacion de luminancia y color en zonas sobreexpuestas o recortadas de una imagen SDR, produciendo un master ACEScg cuyo visor SDR ACES 2.0 a 100 nits conserva los codigos de 8 bits del origen. La LoRA v5 es la pieza de IA generativa activa en RUDRA 1.5: redibuja regiones brillantes completas (una lampara, una ventana, un destello solar) a partir de la fuente, mientras que v3 y v4 se mantienen por compatibilidad con versiones anteriores de la aplicacion.

La relevancia actual es de nicho pero clara: es una de las pocas implementaciones publicadas que combina inverse tone mapping con un modelo de difusion video-to-video (Wan 2.1 VACE 1.3B) y con garantias verificables de preservacion de codigos, todo bajo licencia Apache 2.0 con uso comercial permitido. El repo ocupa 0,8 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos componentes: reconstrucor ACES 2.0 (TorchScript/ONNX) y LoRA sobre difusion transformer Wan2.1-VACE-1.3B |
| Parametros totales | No disponible para el reconstrucor; el modelo base Wan2.1-VACE es de 1,3B y la LoRA es un adaptador de bajo rango (263-271 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen/video, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuye en TorchScript, ONNX (DirectML/CPU) y safetensors para la LoRA |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0, uso comercial permitido |
| Formato de pesos | TorchScript, ONNX (DirectML/CPU) para ACES 2; safetensors para las LoRA |
| Tamano del repo | 0,8 GB |
| Pipeline | image-to-image |
| Modelo base | Wan-AI/Wan2.1-VACE-1.3B-diffusers |
| Version activa | RUDRA ACES 2 + AI fill v5 (RUDRA 1.5) |

## Arquitectura y entrenamiento

RUDRA ACES 2 es un reconstrucor aprendido del inverse tone mapping de ACES 2.0. Toma una imagen SDR de 8 bits y produce un master ACEScg cuya vista SDR ACES 2.0 a 100 nits devuelve los codigos originales con un margen de 1 code, incluidos los pixeles totalmente recortados. En la variante 2.0 (w4 + lock), en zonas parcialmente recortadas solo se reconstruye el canal recortado, mientras los canales que la camara registro se mantienen fijados a la fuente. Se distribuye como TorchScript y ONNX para ejecucion en CPU y DirectML, sin necesidad de GPU.

Las LoRA de AI fill se aplican sobre Wan2.1-VACE-1.3B, un difusion transformer de video condicionado por imagen. v5 redibuja una region brillante completa guiada por la fuente, con detalle del modelo y color y luminancia dirigidos por el material original, estabilizado temporalmente. v4 sigue el mismo enfoque de re-render de region; v3 solo rellena pixeles totalmente recortados (codigo 255) y anade como maximo +3 stops, con un estimador de brillo en `brightness.json`. No se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO; el unico dato de entrenamiento es el conjunto de evaluacion held-out de FXTD Studios (ARRI ALEXA LogC3, 56 casos de 18 escenas).

## Capacidades

- Reconstruccion SDR a HDR escena-lineal con preservacion de codigos de 8 bits en la vista ACES 2.0 SDR 100 nits.
- Inverse tone mapping con bloqueo de canales no recortados en zonas parcialmente recortadas.
- Relleno generativo de regiones sobreexpuestas: lamparas, ventanas, puertas, destellos solares y objetos finos contra cielo recortado.
- Redibujado de detalle y textura en zonas brillantes guiado por la fuente, con estabilizacion temporal.
- Estimacion de brillo en rellenos de forma (v3, mediante `brightness.json`).
- Marcado de pixeles generados o reconstruidos en canales EXR dedicados (`rudra.generated`, `rudra.reconstructed`).
- Ejecucion en CPU y DirectML para el reconstrucor ACES 2; inferencia en GPU NVIDIA para AI fill.
- Integracion en linea de comandos (`rudra-native aces-v2`, `python -m rudra.genfill.run`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Restauracion de metraje SDR para etalonaje HDR: aplicar RUDRA ACES 2 sobre frames o peliculas completas para obtener un master ACEScg cuyo visor SDR conserve los codigos originales, lo que permite trabajar en HDR sin romper la continuidad con el material de origen.
- Relleno de ventanas y lamparas recortadas en planos de interior: la LoRA v5 redibuja la region brillante completa a partir de la fuente, util cuando el recorte destruye textura y color que el etalonador necesita recuperar.
- Correccion de cielos quemados en exterior: v5 esta disenada explicitamente para objetos finos contra cielo recortado y destellos solares, escenarios frecuentes en metraje de camara sin filtro ND suficiente.
- Limpieza de flicker en rellenos generativos: v5 incluye estabilizacion temporal de brillo (caso de prueba 04: 0,226 a 0,098 stop p95) y deteccion de franjas horizontales, adecuada para planos con exposicion que bombea lentamente.
- Procesado por lotes en pipeline VFX: la CLI permite encadenar la reconstruccion ACES 2 y el relleno generativo sobre secuencias, con verificacion SHA-256 de cada peso antes de usarlo.
- Trabajo en estaciones con GPU de 16 GB: v5 descarga el transformer de la GPU mientras opera el VAE, reduciendo el pico de memoria a 12,7 GB en una RTX 4080 SUPER y el tiempo de 488 s a 131 s en una ventana de 33 frames.
- Previsualizacion en CPU o DirectML: el reconstrucor ONNX de 2,2 MB permite validar la cadena de color en equipos sin GPU dedicada antes de lanzar el relleno generativo.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| ACES 2.0 held-out, −3 EV | Mejor que el inverse ACES 2.0 simple | Dataset FXTD, ARRI ALEXA LogC3, 56 casos / 18 escenas |
| ACES 2.0 held-out, +3 EV | Mejor que el inverse ACES 2.0 simple | Mismo conjunto |
| ACES 2.0 held-out, color de altas luces | Mejor que el inverse ACES 2.0 simple | Mismo conjunto |
| ACES 2.0 held-out, exposicion entregada | 0,311 RMS frente a 0,242 del inverse simple (no mejor, dentro de 0,1 code) | Mismo conjunto |
| AI fill v4, ruta BT.1886 analitica | PU21 a −3 EV: −26,9 frente a BT.1886 simple (IC 95 % −33,9 a −19,6); mejor en 21 de 22 y 7 de 7 | 4 planos y 29 escenas held-out |
| AI fill v4, flicker en agua rapida | 0,11 EV p95 frente a limite de 0,10 | Limitacion conocida |
| AI fill v5, tiempo en plano 09V | 22 min frente a 29 min (20 pasos en lugar de 30) | Comprobacion de flicker y franjas superada |
| AI fill v5, RTX 4080 SUPER, ventana de 33 frames | 131 s frente a 488 s; pico 12,7 GB frente a 16,2 GB | Misma imagen bit a bit |

No se han publicado resultados de benchmarks de calidad de imagen generica (FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- RUDRA ACES 2: 2,2 MB en TorchScript/ONNX; ejecutable en CPU y DirectML sin GPU dedicada.
- AI fill v5: requiere GPU NVIDIA con 16 GB de memoria; en Mac, 16 GB de memoria unificada.
- La instalacion completa del AI fill (modelo base Wan2.1-VACE-1.3B, Python y dependencias) ocupa aproximadamente 23 GB de disco.
- Cabe en GPU de consumo: RTX 4080 SUPER validada con pico de 12,7 GB tras la optimizacion de v5.
- Despliegue: aplicacion RUDRA 1.5 (Windows, macOS, Linux) o CLI del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Throughput de referencia: 22 minutos por plano de 09V con 20 pasos en v5; 131 s por ventana de 33 frames en RTX 4080 SUPER.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUDRA models (ACES 2 + AI fill v5) | Inverse tone mapping + LoRA de difusion video | 1,3B base + LoRA 263 MB | No aplica | Apache 2.0 | Hugging Face, repo 0,8 GB |
| Inverse ACES 2.0 analitico | Funcion de transferencia inversa | No aplica | No aplica | Estandar abierto ACES | Implementaciones multiples |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers | Difusion video condicionada por imagen | 1,3B | No aplica | No disponible en esta ficha | Hugging Face |
| Modelos genericos de image-to-image | Difusion imagen | Variable | No aplica | Variable | Hugging Face |

La comparacion directa con alternativas de inverse tone mapping aprendido no esta disponible en la informacion proporcionada. Frente al inverse ACES 2.0 analitico, el modelo declara mejoras a −3 EV y +3 EV y en color de altas luces, pero no supera al analitico en la exposicion entregada.

## Limitaciones y advertencias

- Las altas luces reconstruidas son estimaciones, no RAW de camara; se marcan en el canal `rudra.reconstructed`.
- La validacion de ACES 2.0 se hizo sobre una produccion y una camara (ARRI ALEXA LogC3, 56 casos de 18 escenas): es un resultado sobre ese metraje, no una garantia universal.
- AI fill v4 y v5 no preservan los codigos de 8 bits dentro de la region redibujada, a diferencia de v3; fuera de la region los pixeles se copian bit a bit.
- v4 presenta flicker leve en agua en movimiento rapido (0,11 EV p95 frente a limite de 0,10) y en destellos suaves como un sol brumoso fija el brillo sin dibujar textura.
- La regla de decision de v4 se fijo despues de observar una ejecucion anterior, segun indica el propio registro de evaluacion.
- v3 esta retirada en RUDRA 1.5: los proyectos guardados con v3 se ejecutan con v5, lo que puede cambiar el resultado esperado.
- El relleno generativo es experimental y esta desactivado por defecto en la aplicacion para v3.
- No hay informacion sobre sesgos, alucinacion visual sistematica ni comportamiento en dominios distintos de VFX y etalonaje.
- El modelo no procesa texto ni lenguaje natural; cualquier caso de uso conversacional queda fuera de su alcance.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la fidelidad del material reconstruido recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fxtdstudios/rudra-models
- Repositorio GitHub de RUDRA: https://github.com/FXTD-Studios/RUDRA
- Modelo base Wan2.1-VACE-1.3B-diffusers: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
