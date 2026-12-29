# jstzgrf/InvDiff-CGM

## Resumen
InvDiff-CGM es un modelo de difusion dual-invertible desarrollado por Ruifeng Gao, Sen Li, Jue Wang, Qiuming Zhu y Shu Sun para la construccion de Channel Gain Maps (CGM), tambien conocido como estimacion de radio mapas, prediccion de path-loss o spectrum cartography en redes inalambricas 6G. Construye mapas urbanos de ganancia de canal a partir de mediciones dispersas y priors ambientales 2D (mapa de alturas de edificios y posicion/altura de la estacion base).

Sobre un backbone U-Net de Stable Diffusion v1.5 podado (2-down / 2-up) con 115,30 M de parametros, el modelo hace invertibles tanto el sampler DDIM determinista como el estimador de ruido, lo que reduce la memoria pico de entrenamiento de forma casi constante O(1) en lugar de O(T). Es relevante porque reduce la memoria pico de entrenamiento de 49,0 GB (T=3) a 6,9 GB, habilitando entrenamiento y adaptacion online en una sola GPU en lugar de un cluster de 4x A100.

Publicado en IEEE Communications Letters (vol. 30, pp. 1681-1685, 2026), el checkpoint liberado alcanza 38,17 dB PSNR en el split unseen-city de RadioMap3DSeer, superando a RadioDiff-k2 (36,19 dB) por 1,83 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion podado (2-down / 2-up) basado en Stable Diffusion v1.5, con modulos residuales/atencion/injector reversibles |
| Parametros totales | 115,30 M (1.035 tensores de parametros en cada .pth) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa rejillas urbanas de 256 x 256 pixeles, 1 m2/pixel, portadora a 3,5 GHz) |
| Tipos de cuantizacion | FP32 y FP16 (checkpoints oficiales) |
| Idiomas soportados | no disponible (tarea de vision/radio mapas, no lenguaje) |
| Licencia | MIT |
| Formato de pesos | .pth (PyTorch); repo de 0,7 GB; checkpoints FP32 (440,4 MB) y FP16 (220,5 MB) |

## Arquitectura y entrenamiento
InvDiff-CGM parte de un U-Net de Stable Diffusion v1.5 podado a 2 stages down / 2 stages up, con `conv_in` ampliado de 4 a 12 canales y modulos residuales, de atencion y de "prior-informed injector" multi-escala diseinados para ser reversibles. El sampler DDIM determinista de T pasos y el estimador de ruido de la U-Net se hacen matematicamente invertibles, de modo que el entrenamiento no necesita almacenar las activaciones de todos los pasos temporales: la memoria pico pasa de O(T) a practicamente O(1). La coherencia con las mediciones dispersas se impone mediante una proyeccion ortogonal de consistencia de datos con phi_matrix (Phi en R^1024x103, FP32, ~412 KB) incluida en cada checkpoint, operador de compressed sensing por bloques ortogonales (B=32, R=0,10).

La entrada al modelo consiste en el mapa de alturas de edificios C_b, el mapa de posicion/altura de estacion base c_s y las mediciones dispersas Y = A(X) sobre una rejilla urbana de 256 x 256; la salida es el canal gain map reconstruido. Los checkpoints autonocidos incorporan el operador de sensado phi_matrix junto a los 1.035 tensores, por lo que la evaluacion no requiere descargar Stable Diffusion v1.5. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO (no aplica, al no ser un modelo de lenguaje).

## Capacidades
- Reconstruccion de Channel Gain Maps (CGM), Radio Maps y Channel Knowledge Maps de alta fidelidad a partir de mediciones dispersas.
- Prediccion de path-loss y spectrum cartography en entornos urbanos 2D.
- Condicionamiento sobre mapas de altura de edificios y mapas de estacion base para preservar transiciones nitidas de shadowing causadas por edificios.
- Inferencia rapida (0,15 s/mapa a 256 x 256, 0,80 GB de VRAM pico con BS=1).
- Adaptacion online a mapas urbanos no vistos (50 mapas en 263,7 s con RTX 4090; 67,1 s con A100, 6,44 GB de VRAM pico).
- Entrenamiento con escalado de memoria O(1) respecto al numero de pasos T.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente image-to-image especializado.

## Casos de uso
- Planificacion de despliegue 6G: estimar la cobertura de una nueva celda urbana a partir de pocas mediciones y del mapa de alturas de edificios, obteniendo un radio mapa completo en 0,15 s/mapa con un solo GPU.
- Gestion dinamica del espectro (spectrum cartography): reconstruir la ocupacion de canal en un area urbana para decidir asignaciones de espectro, aprovechando el condicionamiento por mapa de estaciones base.
- Adaptacion online en redes en operacion: ajustar el modelo a 50 mapas urbanos no vistos en 263,7 s en una RTX 4090, permitiendo recalibrar la prediccion de cobertura tras cambios en la red.
- Investigacion en networks environment-aware: reproducir benchmarks de RME/CGM sobre RadioMap3DSeer con los checkpoints liberados, incluyendo la comparacion con RadioDiff-k2, RadioUNet y RME-GAN.
- Ahorro de coste de entrenamiento: realizar ajuste fino del modelo en una sola GPU (6,44 GB de VRAM pico en A100-40GB) en lugar de un cluster de 4x A100, viable para grupos de investigacion con presupuesto limitado.
- Simulacion de shadowing urbano: generar mapas de ganancia de canal con transiciones nitidas junto a edificios para validar algoritmos de asignacion de recursos o de sensado, gracias al injector de priors multi-escala.
- Evaluacion comparativa de nuevas tecnicas de difusion: usar InvDiff-CGM como baseline de memoria O(1) frente a metodos no invertibles que requieren O(T) de memoria.

## Benchmarks y rendimiento

Resultados cuantitativos en RadioMap3DSeer (ciudades no vistas de test 600-700):

| Metodo | PSNR (dB) | SSIM | NMSE | RMSE |
|---|---|---|---|---|
| RadioUNet | 28,79 | 0,8671 | 0,01308 | 0,0318 |
| RME-GAN | 23,68 | 0,7289 | 0,12487 | 0,0982 |
| RadioDiff | 35,52 | 0,9435 | 0,00410 | 0,0191 |
| RadioDiff-k2 | 36,19 | 0,9461 | 0,00274 | 0,0161 |
| RadioDiff-Inverse | 33,23 | 0,9159 | 0,00519 | 0,0210 |
| RadioDiff-Flux | 35,37 | 0,9400 | 0,00329 | 0,0177 |
| InvDiff-CGM (paper) | 38,02 | 0,9634 | 0,00196 | 0,0123 |
| InvDiff-CGM (checkpoint liberado, 8.080 mapas) | 38,17 | 0,9638 | 0,00193 | 0,0132 |

Memoria pico de entrenamiento en GPU (BS=4, 256 x 256, T=3): el paper reporta una reduccion de 49,0 GB a 6,9 GB en RTX 4090; la verificacion en A100-40GB indica 6,44 GB con la version invertible frente a OOM (>39,5 GB) con la version no invertible, equivalente a una reduccion del 85,59%.

## Requisitos de hardware
- VRAM de inferencia: 0,80 GB de pico con BS=1 a 256 x 256, segun el autor del modelo.
- VRAM de entrenamiento: 6,44 GB de pico en A100-40GB (T=3, BS=4); el paper cita 6,9 GB en RTX 4090.
- GPU recomendadas: A100-40GB (verificada), RTX 4090 (verificada para adaptacion online); no se indican requisitos para H100.
- Cabe en GPU consumer: si, con 6,44-6,9 GB de VRAM para entrenamiento/inferencia, la RTX 4090 es suficiente; el limite real es el tamano del modelo, no la memoria.
- Opciones de despliegue: los checkpoints estan en formato .pth de PyTorch; no se documentan en la informacion disponible compatibilidades con vLLM, llama.cpp, Ollama o TGI (al ser un modelo image-to-image de difusion, no aplica el formato GGUF).
- Latencia y throughput: 0,15 s/mapa para inferencia a 256 x 256 en un solo GPU; adaptacion online de 50 mapas en 263,7 s (RTX 4090) y 67,1 s (A100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | PSNR (dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InvDiff-CGM | 115,30 M | 256 x 256 | 38,17 | MIT | HF + GitHub Releases |
| RadioDiff-k2 | no disponible | no disponible | 36,19 | no disponible | no disponible |
| RadioDiff | no disponible | no disponible | 35,52 | no disponible | no disponible |
| RadioUNet | no disponible | no disponible | 28,79 | no disponible | no disponible |
| RME-GAN | no disponible | no disponible | 23,68 | no disponible | no disponible |

## Limitaciones y advertencias
- Especializado exclusivamente en construccion de Channel Gain Maps en rejillas urbanas de 256 x 256 con portadora a 3,5 GHz; no es un modelo generativo de texto ni de proposito general.
- Los resultados de rendimiento se han obtenido en RadioMap3DSeer; su generalizacion a otras geometrias, bandas de frecuencia o distribuciones de mediciones dispersas no esta confirmada en la informacion disponible.
- No hay datos publicados sobre sesgos, alucinacion o idiomas (siendo un modelo de difusion de mapas, la alucinacion se manifiesta como artefactos en la reconstruccion del radio mapa).
- La licencia MIT permite uso comercial, pero el modelo incorpora un backbone derivado de Stable Diffusion v1.5; conviene revisar los terminos de la licencia original de ese backbone en usos comerciales.
- La informacion sobre parametros, contexto y disponibilidad de los modelos comparados no consta en la informacion proporcionada.
- No se documentan modos de cuantizacion fuera de FP32/FP16, ni opciones de despliegue estandarizadas (vLLM, Ollama, TGI).

## Enlaces
- Hugging Face: https://huggingface.co/jstzgrf/InvDiff-CGM
- GitHub: https://github.com/jstzgrf/InvDiff-CGM
- GitHub Releases (v1.0.0): https://github.com/jstzgrf/InvDiff-CGM/releases/tag/v1.0.0
- Paper IEEE Xplore (DOI): https://doi.org/10.1109/LCOMM.2026.3683894
- arXiv: https://arxiv.org/abs/2604.11255
- Framework overview (imagen): https://raw.githubusercontent.com/jstzgrf/InvDiff-CGM/main/assets/framework.png
