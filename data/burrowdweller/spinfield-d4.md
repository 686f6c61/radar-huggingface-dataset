# burrowdweller/spinfield-d4

## Resumen

`spinfield-d4` (versión v0.4.0) es un modelo de razonamiento espacial 2D desarrollado por el usuario `burrowdweller`. Con solo 140K–182K parámetros, aborda el benchmark ARC-AGI-1 sin coordenadas posicionales, sin preentrenamiento y sin lenguajes específicos de dominio (DSL), logrando 55/400 (13,75% Pass@2) en la evaluación oficial completa y 39/130 (30,0%) en puzles de forma variable.

El modelo generaliza a rejillas casi seis veces mayores que las vistas en entrenamiento gracias a una representación libre de coordenadas: cada celda recibe información geométrica y topológica (vecinos, bordes, componentes conexas, simetría de reflexión, rayos de visión en 8 direcciones que se detienen en muros) calculada por un kernel Triton propio, 29,3 veces más rápido que PyTorch. La dinámica de espines en la esfera S² permite "pensar más tiempo" en tableros difíciles aumentando los ticks de inferencia.

Es relevante ahora porque demuestra que la inducción geométrica explícita y la simetría exacta (D4 de 8 pliegues) pueden sustituir al escalado masivo de parámetros en tareas de razonamiento espacial abstracto, un frente donde los transformers de visión y las redes convolucionales fallan al generalizar a tamaños y orientaciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atractores con campos de espines 3D en S² (precesión Cayley SO(3), amortiguamiento de Gilbert vía Möbius SO⁺(3,1)) y operadores espaciales equivariantes sin coordenadas posicionales |
| Parametros totales | 140K–182K |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica: opera sobre rejillas 2D de tamaño arbitrario H×W (tamaño de entrenamiento no disponible; generaliza hasta ~6 veces mayor) |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16; el modelo es de tamaño reducido) |
| Idiomas soportados | no disponible (modelo de razonamiento sobre rejillas, sin capacidades de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch`; sin mención explícita de safetensors u otros formatos) |

## Arquitectura y entrenamiento

`spinfield-d4` es una red de atractores donde cada celda de la rejilla porta un espín unitario tridimensional. Los espines rotan mediante precesión de Cayley en SO(3) acotada y se relajan mediante amortiguamiento de Gilbert con boost de Lorentz de Möbius en SO⁺(3,1) hasta un equilibrio tras repetidos ticks físicos. El proceso preserva la norma unitaria ‖s'‖ = 1 sin llamadas a `sin`/`cos`. Los operadores espaciales agregan simétricamente las cuatro direcciones cardinales y las cuatro diagonales, lo que produce equivarianza exacta bajo las 8 simetrías del grupo D4 (precisión ~1e-7 en FP32 en CPU y <1e-4 en GPU) y funciona nativamente en cualquier tamaño de rejilla H×W, incluida 1×1.

La extracción de características es explícita y no aprendida (0 pesos): vecindad inmediata, bordes de la rejilla, adyacencia por color, topología de componentes conexas, rango de frecuencia de color, simetría de reflexión, interacciones globales ponderadas por distancia (1/√(1+r²)) y rayos de línea de visión exactos en 8 direcciones que se detienen al alcanzar muros, todo calculado en un kernel Triton personalizado. Sobre esa base, el módulo `spinfield_d4/bridge.py` (puente geométrico sin pesos, v0.4.0) detecta reglas de forma variable estrictamente a partir de los pares de demostración: reescalado/teselado, división por líneas divisorias, recorte, compresión por longitud de racha u ocupación, desenmascaramiento por órbitas de simetría, escalado dinámico por número de colores, concatenación de paneles de objetos y redimensionado afín/semicontante. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Razonamiento espacial 2D sobre rejillas de ARC-AGI, tanto de forma constante como de forma variable (entrada y salida con dimensiones distintas).
- Percepción de objetos, muros, rayos de luz con oclusión, simetría de reflexión y topología de componentes conexas sin coordenadas posicionales.
- Generalización geométrica exacta bajo rotaciones y reflexiones (8 pliegues, precisión ~1e-7 en FP32 en CPU).
- Funcionamiento nativo en tamaños de rejilla no vistos, desde 1×1 hasta rejillas ~6 veces mayores que las de entrenamiento.
- Transporte de coordenadas sin aprendizaje (`T1`–`T5`) para inferir la forma de salida: compresión por RLE, compresión por ocupación, resumen de divisores desiguales, máscaras sólidas con órbitas de simetría, caja delimitadora por color fijo, escalado por número de colores y concatenación de paneles de objetos.
- "Pensamiento" extendido en tableros difíciles mediante el aumento de ticks de inferencia (de T = 8 a T = 48) sin degradación de la respuesta.
- Sin soporte de tool calling, function calling, agentes, visión general ni multilingüismo natural documentado.

## Casos de uso

- Investigación en ARC-AGI: evaluación de hipótesis sobre inducción geométrica explícita frente a escalado de parámetros, ejecutando el benchmark oficial ARC-AGI-1 con Pass@2 y comparando con modelos de miles de millones de parámetros.
- Prototipado de operadores equivariantes: uso del kernel Triton de rayos de visión y operadores D4 como componentes reutilizables en otros modelos de razonamiento espacial sobre rejillas.
- Inferencia de forma de salida en puzles visuales: `build_bridge_views` y las reglas T1–T5 permiten determinar el tamaño y la disposición del lienzo de salida (precisión de forma del 100% en 105 de 130 puzles de forma variable), útil en pipelines donde la forma de salida no es evidente.
- Clasificación y análisis de patrones de tablero: detección de rectángulos ocluidos y reconstrucción de píxeles faltantes mediante órbitas de simetría global, centrada D4 y traslación 2D (100% resueltos en T2_solid_rect en los 3 casos de la categoría).
- Despliegue en entornos de recursos muy limitados: con 140K–182K parámetros, cabe en CPU y en cualquier GPU moderna, lo que permite ejecutar experimentos en portátiles o contenedores sin acelerador.
- Extensión a dominios de tablero adicionales: la receta física de espines en S² del proyecto hermano `SpinFieldZero` aplicada a ajedrez sugiere adaptabilidad a otros juegos y problemas de tablero con simetría geométrica.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-AGI-1/evaluation (Pass@2) | 55/400 (13,75%) | Benchmark oficial completo |
| ARC-AGI-1/evaluation, forma variable (Pass@2) | 39/130 (30,0%) | Subconjunto de puzles de forma variable |
| Precisión de forma de salida (puente v0.3.0) | 90/130 (69,2%) | Cobertura base del puente geométrico |
| Precisión de forma de salida (puente v0.4.0) | 105/130 (80,8%) | Ampliación con T1–T5 |
| Precisión exacta en forma de test | 105/105 (100,0%) | Sin fuga de test |
| T1 Coordinate Compression | 4/4 (100%) forma, 3/4 (75,0%) resueltos | `7039b2d7`, `ce8d95cc`, `e1baa8a4` |
| T2 Solid-Mask Symmetry-Orbit / Fixed-Color BBox | 5/5 (100%) forma, 3/3 (100%) resueltos en `T2_solid_rect` | `0934a4d8`, `e66aafb8`, `f4081712` |
| T3 Dynamic Color-Count Scaling | 2/2 (100%) forma, 2/2 (100%) resueltos | `a59b95c0`, `d4b1c2b1` |
| T4 Object-Panel Concatenation | 1/1 (100%) forma | Datos de resolución no disponibles en el extracto |
| Kernel Triton de rayos de visión | 29,3× más rápido que PyTorch | Medido en el mismo hardware |

No se han publicado comparativas numéricas frente a modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 140K–182K parámetros y pesos FP32, la huella de parámetros es inferior a 1 MB y la memoria dominante será la de los tensores intermedios de la rejilla H×W y las vistas de puente.
- GPUs recomendadas: cualquier GPU moderna; el uso de Triton requiere GPU NVIDIA con soporte de CUDA. No se especifican modelos concretos en la model card.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo actual; también funciona en CPU (precisión de simetría ~1e-7 en FP32).
- Despliegue: inferencia en PyTorch con el kernel Triton; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato de rendimiento es la aceleración del kernel Triton (29,3× frente a PyTorch). El coste de inferencia escala con el número de ticks T (8 por defecto, hasta 48 en tableros grandes).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ARC-AGI-1/evaluation | Licencia |
|---|---|---|---|---|
| spinfield-d4 (v0.4.0) | 140K–182K | Campos de espines equivariantes, puente geométrico sin pesos | 55/400 (13,75%) Pass@2 | MIT |
| SpinFieldZero | no disponible | Receta de espines aplicada a ajedrez | no aplica | no disponible |
| Vision Transformers (ViTs) | no disponible | Coordenadas posicionales aprendidas | no disponible | no disponible |
| ResNets | no disponible | Filtros convolucionales locales de profundidad fija | no disponible | no disponible |
| Modelos de rejilla de forma fija | no disponible | Salida del mismo tamaño que la entrada | 0% en puzles de forma variable (130/400 casos) | no disponible |

La model card únicamente contrasta cualitativamente con ViTs, ResNets y modelos de forma fija; no hay cifras publicadas de modelos competidores concretos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo opera sobre rejillas abstractas y no procesa texto ni datos personales.
- Riesgo de alucinación: la salida es una rejilla de colores; los errores se manifiestan como puzles no resueltos, no como texto inventado.
- Forma variable: pese al 80,8% de cobertura del puente geométrico, aproximadamente 25 de los 130 puzles de forma variable quedan fuera de T1–T5 y no se resuelven; los 400 puzles incluyen rejillas de forma constante donde el acierto es menor.
- Generalización: aunque se reporta extrapolación a rejillas ~6 veces mayores, no se documenta generalización a otros dominios ni a tamaños superiores a esa cota.
- Licencia MIT: permite uso comercial con atribución; no hay restricciones adicionales documentadas.
- Advertencia de producción: el modelo se ha creado el 24 de diciembre de 2026, tiene 0 descargas y 0 likes, y no consta pipeline declarado; es un artefacto de investigación sin validación externa ni resultados reproducidos por terceros.
- La interfaz no está estandarizada: los datos indican "Pipeline: no disponible", por lo que la integración requiere inspección del código y de `spinfield_d4/bridge.py`.
- Compatibilidad: requiere PyTorch; el acelerador Triton solo funciona en GPU NVIDIA con CUDA, y los resultados de precisión de simetría difieren entre CPU y GPU (~1e-7 frente a <1e-4).

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/spinfield-d4
- Modelo hermano SpinFieldZero: https://huggingface.co/burrowdweller/spinfield-zero
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
