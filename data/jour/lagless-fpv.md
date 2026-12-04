# Jour/lagless-fpv

## Resumen

LagLess FPV es una red neuronal recurrente de 14,0 M de parametros disenada para estaciones de tierra de drones FPV. Su funcion es recibir una senal de video analoga o digital con ruido, latencia (10-500 ms), jitter y congelaciones, y producir en cada tick de visualizacion (30 Hz) una estimacion limpia del fotograma que la camara esta capturando en ese instante, no del que llego tarde por el enlace. El modelo combina un canvas de pixeles recurrente a resolucion completa (mantenido a 2x) con un transformer ligero (40x30 tokens) que predice alineacion, fusion y movimiento en tiempo presente, apoyandose opcionalmente en las entradas de sticks del piloto.

La relevancia practica es doble: por un lado corrige la latencia de enlace, que en FPV analogico es el principal limitante para volar rapido y con precision; por otro, elimina ruido de compresion y artefactos analogicos (grano, sangrado de croma, lineas, dropout) sin introducir un retardo adicional. El modelo pesa solo 28 MB en fp16 y consume 0,36 GB de VRAM, lo que permite ejecutarlo en una GPU de consumo a 60-70 fps.

El autor es Jourdelune, que publica pesos, codigo de inferencia (`pip install`, comandos `lagless demo` y `lagless run`) y clips de demostracion. La licencia es Apache 2.0. El modelo se entreno exclusivamente con datos sinteticos generados en Unreal Engine 5, por lo que su validacion en footage real de camara esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: canvas de pixeles recurrente a resolucion completa (2x) + transformer ligero (40x30 tokens, atencion de ventana/global, 2D RoPE, QK-RMSNorm, SwiGLU, adaLN, memoria gated-delta) + dos U-Nets de refinado |
| Parametros totales | 14,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de tokens de texto; ventana temporal de 16 muestras de sticks y canvas de historia recurrente |
| Tipos de cuantizacion | fp16 (28 MB) y fp32 (56 MB); no se documentan otras cuantizaciones (GGUF, int8, etc.) |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lagless_v1_fp16.safetensors`, `lagless_v1.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un hibrido poco convencional. Un canvas de pixeles recurrente mantiene la historia limpia a resolucion completa (2x respecto a la salida), y un transformer pequeno de 40x30 tokens con atencion de ventana y global, 2D RoPE, QK-RMSNorm, SwiGLU, adaLN y memoria gated-delta predice la alineacion, la fusion y el movimiento en tiempo presente. Ese movimiento se modela de forma consciente de la lente: rotacion 3D (rectilinear o fisheye equidistante con FOV), transformacion afin, flujo local y flujo a 1/4 de resolucion. Una MLP stick→rotation anade reproyeccion guiada por las entradas del piloto, y dos U-Nets pequenas refinan el resultado. Las entradas por tick son: el fotograma mas reciente recibido, los ticks desde la captura del anterior, los ticks entre esa captura y el ahora (latencia), la duracion de congelacion, la lente (rectilinear o fisheye equidistante + FOV), el montaje de camara y las ultimas 16 muestras de sticks (opcional).

El entrenamiento es exclusivamente sintetico: 126 vuelos de 45-90 s renderizados en Unreal Engine 5 sobre entornos de UnrealZoo (ciudades, pueblos, desiertos, nieve, bosques, instalaciones industriales, noche), con un cuadricoptero simulado pilotado por scripts y agentes de RL. 83 vuelos se capturaron como cubos de 5 caras y se reproyectaron a lentes aleatorias (rectilinear 105-150 grados, fisheye 115-185 grados). Se simulo degradacion analoga (grano, sangrado de croma, jitter de linea, roturas, nieve, barras rodantes, dropouts) y un proceso de enlace por vuelo con latencia base de 0-400 ms, deriva, jitter, episodios de congestion de 0,5-10 s y congelaciones de 33 ms a 4 s. No se documenta RLHF ni DPO (no aplica a un modelo de video).

## Capacidades

- Denoising de video en tiempo real: elimina grano, sangrado de croma, jitter de linea, roturas, nieve, barras rodantes y dropouts tipicos de enlaces analogos.
- Compensacion de latencia: estima el fotograma presente a partir de uno recibido con retraso, usando la latencia declarada por tick.
- Extrapolacion de movimiento: rotacion 3D consciente de la lente, transformacion afin y flujo optico local a 1/4 de resolucion.
- Reproyeccion guiada por sticks: si la estacion de tierra conoce las entradas del piloto antes de que su efecto llegue por el video, la MLP stick→rotation mejora la prediccion.
- Manejo de congelaciones: modela la duracion de freeze y mantiene una estimacion coherente (con deriva creciente) hasta que vuelven los fotogramas.
- Soporte de lentes: rectilinear (105-150 grados) y fisheye equidistante (115-185 grados), con FOV configurable.
- Salida a 640x480 RGB, 4:3, 30 Hz.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades linguisticas: es un modelo de video-to-video.

## Casos de uso

- Estaciones de tierra FPV de competicion: el modelo se ejecuta a 60-70 fps en una RTX 4070 y entrega al piloto una imagen limpia y alineada con el presente, lo que reduce la latencia percibida en enlaces analogos con 100-300 ms de retardo.
- Vuelo de inspeccion en interiores o entornos industriales: con lentes fisheye de 150-185 grados y senal degradada, el denoising y la compensacion de latencia permiten mantener referencia espacial en pasillos y estructuras.
- Operacion con enlaces congestivos: el modelo esta entrenado con episodios de congestion de 0,5-10 s y congelaciones de hasta 4 s, por lo que puede mantener una estimacion util durante caidas parciales del enlace.
- Teleoperacion con retardo: en escenarios donde el operador no esta a bordo, la reproyeccion con sticks permite anticipar el movimiento de la aeronave y reducir la sensacion de retardo.
- Procesado en el borde: con 0,36 GB de VRAM y pesos de 28 MB en fp16, cabe en GPUs de consumo y en plataformas embebidas con GPU, lo que facilita integrarlo en estaciones de tierra portatiles.
- Investigacion en world models de video: la combinacion de canvas recurrente, transformer ligero y memoria gated-delta sirve como banco de pruebas para prediccion de video a corto plazo con restricciones de latencia.
- Post-procesado de grabaciones FPV: puede aplicarse offline a clips grabados con ruido de enlace para limpiar la senal antes de analisis o publicacion.

## Benchmarks y rendimiento

Resultados en el conjunto de test de investigacion (9 archivos = 3 vuelos x 3 lentes, 20 s cada uno; dB = ganancia de PSNR sobre el fotograma limpio tardio; LPIPS = reduccion frente a la vista ruidosa y tardia del piloto; latencia en ticks de 33 ms):

| Latencia | 33 ms | 66 | 100 | 133 | 166 | 200 | 233 | 266 | 300-500 | 0,5-1 s | freezes > 1 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Enlace realista, dB | -0,25 | +0,86 | +0,82 | +1,55 | +1,80 | +1,56 | +1,91 | +2,71 | +2,25 | +0,80 | -0,84 |
| Enlace realista, LPIPS | 63 % | 64 % | 61 % | 60 % | 64 % | 55 % | 63 % | 58 % | 56 % | 60 % | 56 % |
| Enlace sinusoidal, dB | -0,42 | +0,69 | +1,72 | +2,02 | +1,79 | +1,35 | +1,01 | +1,62 | +1,79 | | |
| Enlace sinusoidal, LPIPS | 67 % | 67 % | 61 % | 60 % | 60 % | 57 % | 57 % | 62 % | 57 % | | |

Nitidez (ratio de energia laplaciana frente a la verdad): 0,56-1,00. Error fotograma a fotograma: 0,0248 frente a 0,0241 del feed limpio tardio (enlace realista) y 0,0282 frente a 0,0297 (enlace sinusoidal).

Resultados de `lagless eval` sobre los clips de demostracion (40 s, ruido 0,35, 3 semillas de enlace; PSNR frente al presente real):

| Vuelo | Lente | LagLess | Fotograma limpio tardio | Vista del piloto (ruidosa + tardia) |
|---|---|---|---|---|
| suburb | fisheye 176 grados | 17,3-18,2 | 15,7-16,7 | 15,0-15,7 |
| desert | rect 139 grados | 31,9-33,9 | 31,1-33,2 | 22,2-22,5 |
| snow | fisheye 184 grados | 21,6-23,1 | 24,0-26,0 | 19,7-20,5 |

Velocidad declarada: 14-16 ms por fotograma en una RTX 4070 (60-70 fps), 0,36 GB de VRAM en fp16.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,36 GB en fp16 (dato del autor); en fp32, aproximadamente el doble de pesos (56 MB) mas activaciones, no cuantificado.
- GPU recomendadas: RTX 4070 medida a 14-16 ms por fotograma; cualquier GPU con al menos 1-2 GB de VRAM libre deberia poder ejecutarlo, aunque no se publican medidas en otras tarjetas.
- Cabe en GPU de consumo: si, con margen amplio (0,36 GB en fp16).
- Opciones de despliegue: el autor distribuye un paquete Python (`pip install`, comandos `lagless demo` y `lagless run`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de video).
- Latencia y throughput: 14-16 ms por fotograma en RTX 4070, equivalente a 60-70 fps; no se publican medidas en A100, H100 ni en GPUs embebidas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de denoising o compensacion de latencia para FPV en la informacion proporcionada. Las alternativas habituales en el dominio (filtros temporales clasicos, denoisers genericos de video, modelos de interpolacion de fotogramas) no se han evaluado contra LagLess FPV en los datos disponibles.

| Modelo | Parametros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LagLess FPV | 14,0 M | canvas recurrente + 16 sticks | hibrido canvas + transformer | Apache 2.0 | Hugging Face + GitHub |
| Alternativas de denoising generico de video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado solo con datos sinteticos; no validado en footage real de camara, por lo que se espera una brecha de dominio (domain gap).
- Movimiento rapido con latencia larga: el contenido que entra en el encuadre y nunca se ha visto se rellena de forma suave, y las texturas finas pueden parecer pintadas.
- Congelaciones superiores a 1 s: la prediccion deriva hasta que vuelven los fotogramas (PSNR de -0,84 dB en el tramo de freezes > 1 s).
- Solo admite 640x480 en 4:3; no se documenta soporte para otras resoluciones o relaciones de aspecto.
- Fisheye extremo (180 grados o mas) queda en el borde del rango de entrenamiento.
- Es una ayuda visual, no un sistema de seguridad: no debe usarse como unica fuente para decisiones de vuelo.
- No se documentan sesgos demograficos (no procesa personas de forma semantica), pero si posibles sesgos de dominio derivados de los entornos sinteticos de UnrealZoo (ciudades, desiertos, nieve, bosques, industria, noche).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jour/lagless-fpv
- Repositorio GitHub: https://github.com/Jourdelune/lagless-fpv
- Documentacion tecnica (`docs/how-it-works.md`): https://github.com/Jourdelune/lagless-fpv/blob/main/docs/how-it-works.md
- Demo en video: https://huggingface.co/Jour/lagless-fpv/tree/main/demo
- Cita del autor: Jourdelune, 2026, "LagLess FPV: real-time denoising and latency compensation for drone video"
