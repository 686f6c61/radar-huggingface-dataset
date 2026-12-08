# Jour/lagless-fpv

## Resumen

LagLess FPV es una red neuronal recurrente de 14,0 M de parámetros desarrollada por Jourdelune (usuario Jour en Hugging Face) para estaciones de tierra de drones FPV. El modelo resuelve un problema muy concreto: la señal de vídeo analógica o de enlaces con latencia llega tarde y con ruido, de modo que el piloto ve el pasado en lugar del presente. LagLess recibe el último fotograma disponible junto con metadatos del enlace (ticks transcurridos desde la captura, latencia acumulada, duración de congelaciones) y produce en cada tick de visualización una estimación limpia del fotograma que la cámara está viendo ahora mismo.

La arquitectura combina un lienzo de píxeles recurrente a resolución completa (mantenido a 2× de resolución) que almacena el historial limpio, un transformer pequeño de 40×30 tokens con atención local y global, RoPE 2D, QK-RMSNorm, SwiGLU, adaLN y memoria gated-delta, y dos U-Nets de refinado. Un MLP stick→rotación incorpora opcionalmente las entradas del mando del piloto para reproyectar la imagen según la rotación prevista. El modelo opera a 640×480 RGB y 30 Hz, con un coste de 14-16 ms por fotograma en una RTX 4070 (60-70 fps) y 0,36 GB de VRAM en fp16.

Es relevante porque aborda en tiempo real un problema de sistemas embebidos y vídeo que normalmente se trata con filtros clásicos o se ignora: la compensación de latencia y la denoising conjunta en un único paso diferenciable. Su tamaño reducido (28 MB en fp16) permite desplegarlo en hardware de consumo, y la licencia Apache 2.0 facilita su integración comercial. La principal advertencia es que se ha entrenado y evaluado exclusivamente con datos sintéticos de Unreal Engine 5, sin validación todavía sobre metraje real de cámara.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: lienzo de píxeles recurrente + transformer (40×30 tokens, atención local/global, RoPE 2D, QK-RMSNorm, SwiGLU, adaLN, memoria gated-delta) + MLP stick→rotación + dos U-Nets de refinado |
| Parámetros totales | 14,0 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal: historial recurrente de fotogramas; últimos 16 samples de sticks) |
| Tipos de cuantización | fp16 (28 MB, por defecto) y fp32 (56 MB); no se documentan GGUF ni int8 |
| Idiomas soportados | no disponible (modelo de vídeo, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lagless_v1_fp16.safetensors`, `lagless_v1.safetensors`) + `config.json` |
| Resolución y frecuencia | 640×480 RGB, 30 Hz (tick de 33 ms) |
| VRAM en inferencia | 0,36 GB (fp16, RTX 4070) |
| Latencia por fotograma | 14-16 ms en RTX 4070 (60-70 fps) |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

El núcleo del modelo es un lienzo de píxeles recurrente que conserva el historial limpio a 2× de resolución (según el flag `2× history canvas` de `config.json`). Sobre ese lienzo opera un transformer pequeño de 40×30 tokens que predice la alineación, la fusión y el movimiento a tiempo presente: rotación 3D con conocimiento de la lente, transformación afín, flujo local y flujo a 1/4 de resolución. Un MLP independiente traduce las últimas 16 muestras del mando en una rotación estimada, que se usa para reproyectar la imagen antes de que el efecto del movimiento llegue por el vídeo. Dos U-Nets pequeñas refinan la salida final. La entrada por tick incluye el fotograma más reciente, los ticks desde su captura, los ticks entre esa captura y el instante actual, la duración de la congelación, el tipo de lente (rectilínea o fisheye equidistante con FOV), el montaje de cámara y, opcionalmente, las muestras de sticks.

El entrenamiento es exclusivamente sintético: 126 vuelos de 45-90 s renderizados en Unreal Engine 5 sobre entornos de UnrealZoo (ciudades, pueblos, desiertos, nieve, bosques, instalaciones industriales, noche), con un cuadricóptero simulado pilotado por scripts y por políticas de RL. 83 vuelos se capturaron como cubos de 5 caras y se reproyectaron a lentes aleatorias (rectilínea 105-150°, fisheye 115-185°). Se aplicó degradación analógica simulada (grano, sangrado de croma, jitter de línea, desgarros, nieve, barras rodantes, dropouts) y un proceso de enlace por vuelo con latencia base de 0-400 ms, deriva, jitter, episodios de congestión de 0,5-10 s y congelaciones de 33 ms a 4 s. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de vídeo.

## Capacidades

- Denoising de vídeo en tiempo real sobre señales analógicas o enlaces degradados (grano, croma, jitter, desgarros, dropouts).
- Compensación de latencia de 10-500 ms con jitter y congelaciones, produciendo una estimación del fotograma presente en cada tick.
- Extrapolación de fotogramas y predicción de movimiento a tiempo presente mediante rotación 3D, afín y flujo óptico.
- Fusión de las entradas del mando del piloto (stick→rotación) para reproyectar la imagen antes de que el movimiento aparezca en el vídeo.
- Soporte de lentes rectilíneas (105-150°) y fisheye equidistante (115-185°), con FOV configurable.
- Manejo de congelaciones de hasta 4 s durante el entrenamiento (con deriva documentada por encima de 1 s).
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de vídeo-a-vídeo puro.

## Casos de uso

- Estaciones de tierra FPV: integrado en la ground station, el modelo limpia y adelanta el vídeo del enlace analógico para que el piloto vea el presente con latencias de 100-300 ms, reduciendo la sensación de retardo en acrobacias y carreras.
- Drones de inspección industrial: en enlaces con congestión y congelaciones, LagLess mantiene una imagen estable y nítida que evita perder detalles en estructuras, tendidos o instalaciones.
- Teleoperación de cuadricópteros: al incorporar las entradas de sticks, el modelo reproyecta la vista según la maniobra del piloto, lo que mejora el control en tareas de precisión con latencia variable.
- Investigación en world models de vídeo: el modelo sirve como banco de pruebas reproducible (demo sin dron, `lagless demo`) para estudiar predicción de fotogramas y compensación de latencia en entornos sintéticos controlados.
- Prototipado de pipelines de vídeo en tiempo real: con 14-16 ms por fotograma en una RTX 4070 y 0,36 GB de VRAM, encaja en estaciones de tierra con GPU de consumo y en despliegues embebidos con presupuesto ajustado.
- Evaluación comparativa de enlaces de vídeo: los clips de demostración con latencia y ruido configurables permiten medir el impacto de distintas políticas de enlace (latencia base, jitter, congelaciones) sobre la calidad percibida.
- Educación y demostraciones: la instalación vía `pip install` y el comando `lagless demo` permiten mostrar el efecto de la compensación de latencia sin necesidad de hardware de vuelo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de investigación (9 archivos = 3 vuelos × 3 lentes, 20 s cada uno; dB = ganancia de PSNR sobre el fotograma limpio tardío; LPIPS = reducción frente a la vista ruidosa del piloto; latencia en ticks de 33 ms):

| Latencia | 33 ms | 66 | 100 | 133 | 166 | 200 | 233 | 266 | 300-500 | 0,5-1 s | Congelaciones > 1 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Enlace realista, dB | -0,25 | +0,86 | +0,82 | +1,55 | +1,80 | +1,56 | +1,91 | +2,71 | +2,25 | +0,80 | -0,84 |
| Enlace realista, LPIPS | 63 % | 64 % | 61 % | 60 % | 64 % | 55 % | 63 % | 58 % | 56 % | 60 % | 56 % |
| Enlace sinusoidal, dB | -0,42 | +0,69 | +1,72 | +2,02 | +1,79 | +1,35 | +1,01 | +1,62 | +1,79 | — | — |
| Enlace sinusoidal, LPIPS | 67 % | 67 % | 61 % | 60 % | 60 % | 57 % | 57 % | 62 % | 57 % | — | — |

Nitidez (ratio de energía laplaciana frente a la verdad): 0,56-1,00. Error fotograma a fotograma: 0,0248 frente a 0,0241 del feed limpio tardío (enlace realista) y 0,0282 frente a 0,0297 (enlace sinusoidal).

Resultados de `lagless eval` (clips de demo, 40 s, ruido 0,35, 3 semillas de enlace; PSNR frente al presente real):

| Vuelo | Lente | LagLess | Fotograma limpio tardío | Vista del piloto (ruidosa + tardía) |
|---|---|---|---|---|
| Suburbio | fisheye 176° | 17,3-18,2 | 15,7-16,7 | 15,0-15,7 |
| Desierto | rectilínea 139° | 31,9-33,9 | 31,1-33,2 | 22,2-22,5 |
| Nieve | fisheye 184° | 21,6-23,1 | 24,0-26,0 | 19,7-20,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,36 GB en fp16 (RTX 4070); el peso en fp32 ocupa 56 MB y el fp16 28 MB, por lo que el grueso de la VRAM corresponde a activaciones y buffers del lienzo recurrente.
- GPU recomendadas: RTX 4070 (referencia medida, 14-16 ms por fotograma, 60-70 fps); cualquier GPU con al menos 1 GB de VRAM libre debería poder ejecutarlo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, con amplio margen; también en iGPU o hardware embebido con suficiente memoria y soporte PyTorch, aunque el rendimiento en tiempo real no está documentado en esos entornos.
- Opciones de despliegue: PyTorch nativo a través del paquete `lagless` (`pip install`, `lagless demo`, `lagless run --source 0 --latency 120 --lens fisheye:150`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vídeo de este tamaño.
- Latencia y throughput: 14-16 ms por fotograma en RTX 4070 (60-70 fps) en fp16, suficiente para el tick de 30 Hz objetivo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. LagLess FPV es una red específica de denoising y compensación de latencia para vídeo FPV, de 14,0 M de parámetros y licencia Apache 2.0; no se han encontrado en la información disponible alternativas de la misma categoría con parámetros, contexto y licencia comparables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LagLess FPV | 14,0 M | no disponible (historial recurrente) | 14-16 ms/fotograma en RTX 4070; ver benchmarks | Apache 2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos sintéticos de Unreal Engine 5; no validado sobre metraje real de cámara, por lo que cabe esperar una brecha de dominio (domain gap).
- Movimiento rápido con latencia alta: el contenido que entra en el campo de visión sin haberse visto antes se rellena de forma suave, y las texturas finas pueden parecer pintadas.
- Congelaciones superiores a 1 s: la predicción deriva hasta que vuelven los fotogramas; en el test, la ganancia en dB se vuelve negativa (-0,84) en ese régimen.
- Solo admite 640×480 en 4:3; el fisheye extremo (≥180°) queda en el borde del rango de entrenamiento.
- A 33 ms de latencia, el coste de denoising supera la ganancia de compensación (-0,25 dB frente al fotograma limpio tardío), aunque sigue superando ampliamente la vista ruidosa del piloto.
- Es una ayuda visual, no un sistema de seguridad: no debe usarse como única fuente para decisiones críticas de vuelo.
- No se documentan sesgos lingüísticos ni de otro tipo, ni riesgos de alucinación en el sentido textual; el riesgo equivalente es la generación de contenido visual plausible pero incorrecto en zonas nunca observadas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos del repositorio y del código de GitHub antes de integrarlo en producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jour/lagless-fpv
- Repositorio GitHub: https://github.com/Jourdelune/lagless-fpv
- Documentación técnica (`docs/how-it-works.md`): https://github.com/Jourdelune/lagless-fpv/blob/main/docs/how-it-works.md
- Vídeo demo nativo 1920×480: https://huggingface.co/Jour/lagless-fpv/resolve/main/docs/demo.mp4
- Vídeo demo 4K: https://huggingface.co/Jour/lagless-fpv/resolve/main/docs/demo_4k.mp4
- Pesos fp16: https://huggingface.co/Jour/lagless-fpv/resolve/main/lagless_v1_fp16.safetensors
- Pesos fp32: https://huggingface.co/Jour/lagless-fpv/resolve/main/lagless_v1.safetensors
- Configuración: https://huggingface.co/Jour/lagless-fpv/resolve/main/config.json
