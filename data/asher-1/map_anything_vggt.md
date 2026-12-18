# Asher-1/map_anything_vggt

## Resumen

`Asher-1/map_anything_vggt` es un repositorio de Hugging Face que contiene pesos en formato GGUF del modelo MapAnything, un modelo de reconstruccion 3D multi-vista (pointmaps, profundidad, pose de camara) integrado en el proyecto MultiViewRecon de Asher-1. El modelo forma parte de un conjunto de nueve arquitecturas de reconstruccion multi-vista y monocular (vggt-omega, pi4, pi3x, pi3, vggt-1b, dust3r, MoGe-2, MoGe-3 y el propio MapAnything) que se distribuyen como ficheros GGUF para ser cargados por un runtime en C++ propio, basado en ggml 0.27.0 con parches especificos para CPU, CUDA y Vulkan.

MapAnything se presenta como un modelo "unificado (N-view, AAT)" orientado a reconstruccion geometrica a partir de varias imagenes, con capacidad de estimar pointmaps, profundidad, trayectoria de camara (ATE), rotacion y escala metrica. En la tabla comparativa publicada por el autor ocupa la cuarta posicion en precision de pointmaps (0.0552) y la primera en error de escala metrica (0.161), con una latencia CUDA q8_0 de 130,1 ms en una RTX 4090.

El repositorio tiene 6.306 descargas y un tamano de 86,7 GB, e incluye 32 ficheros GGUF (29 del proyecto MultiViewRecon y 3 del proyecto hermano `loopmap-ggml`). Los metadatos del Hub indican 571.170.440 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconstruccion multi-vista (familia MapAnything, paradigma "unified N-view, AAT"); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 571.170.440 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | f16, q8_0, q5_K (los GGUF f32 fueron retirados el 2026-11-28) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | GGUF (runtime C++ MultiViewRecon) y checkpoints PyTorch oficiales en `pytorch/<model>/` para conversion |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de MapAnything mas alla de describirlo como un modelo "unificado (N-view, AAT)" dentro de la familia de reconstruccion multi-vista. El proyecto MultiViewRecon empaqueta nueve arquitecturas distintas (vggt-omega, pi4, pi3x, pi3, vggt-1b, dust3r, MoGe-2, MoGe-3 y MapAnything) y las distribuye en GGUF para su ejecucion con un runtime C++ sobre ggml 0.27.0, con cuatro parches por backend (generic, CUDA, Vulkan y CPU).

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en modelos de reconstruccion geometrica). El runtime aplica una etapa de conversion de pesos F16 a F32 para el nivel de precision "accuracy tier", y en el backend CPU cuantiza las activaciones bajo pesos cuantizados, ademas de almacenar los pesos cuantizados del encoder como F32. El modelo MapAnything dispone de un nivel de cuantizacion q5_K anadido el 2026-11-28 como nivel de tamano.

## Capacidades

- Reconstruccion 3D multi-vista a partir de varias imagenes (N-view).
- Estimacion de pointmaps (mapas de puntos 3D por pixel).
- Estimacion de profundidad (depth) por imagen.
- Estimacion de trayectoria de camara (ATE, error absoluto de trayectoria).
- Estimacion de rotacion relativa entre vistas.
- Estimacion de escala metrica (metrica, con el mejor error de escala del conjunto: 0.161).
- Evaluacion bajo el protocolo oficial MapAnything ETH3D (130 conjuntos, semilla 777, 2 vistas, Wx336).
- Ejecucion en CPU, CUDA y Vulkan mediante el runtime C++ MultiViewRecon.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues: es un modelo puramente de vision y geometria.

## Casos de uso

- Reconstruccion 3D de escenas a partir de fotografias: el modelo genera pointmaps y profundidad a partir de dos o mas vistas, adecuado para pipelines de fotogrametria donde se necesita una reconstruccion densa con escala metrica (error de escala 0.161, el mejor del conjunto).
- Localizacion y mapeo visual (SLAM/VO offline): la estimacion de trayectoria de camara (ATE 0.0124) y rotacion (0.92 grados) permite alimentar pipelines de odometria visual o validar trayectorias estimadas por otros sistemas.
- Escala metrica en realidad aumentada: al ser uno de los modelos con menor error de escala metrica del conjunto, puede usarse para anclar reconstrucciones a unidades reales en aplicaciones de AR o medicion.
- Procesamiento en dispositivos sin GPU dedicada: al disponer de runtime CPU con cuantizacion q8_0 y q5_K, puede desplegarse en entornos de servidor sin CUDA para reconstruccion por lotes.
- Integracion en pipelines C++ de produccion: el runtime MultiViewRecon en C++ con backend ggml permite incrustar la inferencia en aplicaciones nativas sin dependencia de PyTorch, con latencias CUDA q8_0 de 130,1 ms en RTX 4090.
- Evaluacion comparativa de modelos de reconstruccion: el repositorio incluye el harness oficial y el protocolo ETH3D, util para comparar MapAnything frente a vggt-omega, pi3x, pi3, vggt-1b y dust3r en las mismas condiciones.
- Investigacion en reconstruccion unificada N-view: el paradigma "unified (N-view, AAT)" permite estudiar el comportamiento de un modelo unico frente a enfoques por pares como dust3r.

## Benchmarks y rendimiento

Resultados del protocolo oficial MapAnything ETH3D (130 conjuntos, semilla 777, 2 vistas, Wx336, cpp f16 como nivel de precision), comparados con el resto de modelos del conjunto:

| Modelo | pointmaps↓ | depth↓ | ATE↓ | AUC@5↑ | rot°↓ | escala metrica↓ | CUDA q8_0 | vs torch |
|---|---|---|---|---|---|---|---|---|
| vggt-omega | 0.0301 | 0.0209 | 0.0066 | 78.3 | 0.66 | 0.762 | 74.1 ms | 0.88x |
| pi4 | 0.0481 | 0.0368 | 0.0118 | 63.7 | 1.35 | 0.208 | 171.0 ms | 1.07x |
| pi3x | 0.0535 | 0.0369 | 0.0163 | 66.5 | 2.16 | 0.251 | 209.1 ms | 1.39x |
| **mapanything** | **0.0552** | **0.0469** | **0.0124** | **57.5** | **0.92** | **0.161** | **130.1 ms** | **1.91x** |
| pi3 | 0.0695 | 0.0507 | 0.0184 | 52.5 | 1.34 | 0.733 | 115.5 ms | 2.06x |
| vggt-1b | 0.0716 | 0.0509 | 0.0234 | 63.7 | 2.24 | 0.788 | 179.6 ms | 1.63x |
| dust3r | 0.1009 | 0.1033 | 0.0510 | 7.4 | 2.75 | 0.898 | 77.8 ms | 1.71x |

La matriz de gate del 2026-12-15 reporta 69/69 PASS en los binarios ggml 0.27.0 distribuidos. MapAnything supera el gate 9/9 en sus niveles f16, q8_0 y q5_K sobre CPU, CUDA y Vulkan.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; con 571 millones de parametros, los pesos en f16 ocupan aproximadamente 1,1 GB y en q8_0 unos 0,6 GB, mas el overhead de activaciones y buffers del runtime.
- GPU recomendadas: RTX 4090 (medida de referencia del autor, 130,1 ms P50 en CUDA q8_0); no se proporcionan datos para A100, H100 u otras GPU.
- GPU de consumo: por el tamano de parametros (571 M) y la latencia medida en RTX 4090, es plausible que quepa en GPU de consumo con al menos 4-8 GB de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime C++ MultiViewRecon sobre ggml 0.27.0 con backends CPU, CUDA y Vulkan. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es de texto).
- Latencia y throughput: CUDA q8_0 P50 de 130,1 ms frente al baseline PyTorch fp32 (ratio 1,91x); latencias CPU y Vulkan medidas el 2026-11-28 y 2026-12-12 respectivamente, pero los valores concretos no aparecen en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | pointmaps↓ | escala metrica↓ | ATE↓ | CUDA q8_0 | Licencia |
|---|---|---|---|---|---|---|---|
| mapanything | 571 M | unificado N-view (AAT) | 0.0552 | 0.161 | 0.0124 | 130.1 ms | no disponible |
| pi3x | no disponible | pi3 + escala metrica | 0.0535 | 0.251 | 0.0163 | 209.1 ms | no disponible |
| vggt-omega | no disponible | vggt N-view | 0.0301 | 0.762 | 0.0066 | 74.1 ms | no disponible |
| dust3r | no disponible | por pares | 0.1009 | 0.898 | 0.0510 | 77.8 ms | no disponible |

MapAnything destaca en error de escala metrica (0.161, el mejor del conjunto) y en rotacion (0.92 grados), mientras que vggt-omega obtiene mejores pointmaps, profundidad y ATE a mayor velocidad. Frente a dust3r, MapAnything mejora sustancialmente en todas las metricas geometricas.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial no puede confirmarse y debe verificarse en el repositorio de GitHub antes de desplegar.
- El modelo es exclusivamente de vision y geometria: no genera texto, codigo ni responde a instrucciones, y no tiene capacidades de tool calling ni de agentes.
- La evaluacion publicada se limita al protocolo ETH3D de 2 vistas (Wx336) y al harness oficial de MoGe para los modelos monoculares; no se reportan resultados en otros conjuntos o configuraciones de N vistas.
- El runtime depende de una version concreta de ggml (0.27.0) con parches propios; actualizar ggml o usar otros runtimes puede romper la compatibilidad de los GGUF.
- Los ficheros GGUF f32 fueron retirados el 2026-11-28 y el nivel q6_K de MapAnything tambien; solo se distribuyen f16, q8_0 y q5_K.
- El repositorio pesa 86,7 GB e incluye pesos de nueve modelos distintos, no solo de MapAnything, lo que puede complicar la gestion de descargas.
- El modelo no dispone de datos publicados sobre sesgos, alucinacion o comportamiento fuera de distribucion en escenas no representadas en el protocolo de evaluacion.
- Las latencias medidas se tomaron con carga de escritorio presente en la maquina de referencia, no de forma exclusiva, por lo que los valores reales en produccion pueden variar.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Asher-1/map_anything_vggt
- Repositorio GitHub del proyecto MultiViewRecon: https://github.com/Asher-1/MultiViewRecon
- Repositorio del proyecto hermano loopmap-ggml: https://github.com/Asher-1/loopmap-ggml
- Repositorio de Hugging Face del conjunto MultiViewRecon (referenciado en la model card): https://huggingface.co/Asher-1/multi_view_recon
