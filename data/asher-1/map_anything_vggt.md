# Asher-1/map_anything_vggt

## Resumen

MapAnything VGGT es un modelo de reconstrucción 3D densa a partir de imágenes que forma parte del ecosistema `map-anything-ggml`, un runtime en C++ sobre ggml que reimplementa siete arquitecturas de estimación de geometría y pointmaps (vggt-omega, pi4, pi3x, mapanything, pi3, vggt-1b y dust3r). El checkpoint publicado en este repositorio corresponde a la variante `mapanything`, un modelo unificado de N vistas con soporte de escala métrica (AAT), distribuido en formato GGUF para su carga directa en el runtime C++.

El modelo resuelve el problema de estimar mapas de puntos densos, profundidad y pose de cámara a partir de dos o más vistas de una escena, con capacidad de producir escala métrica absoluta. Su relevancia actual radica en que permite ejecutar inferencia geométrica 3D sin depender de PyTorch, con cuantizaciones q8_0 y q5_K que reducen el peso del fichero y con soporte para backends CPU, CUDA y Vulkan.

El repositorio contiene 27 ficheros (25 GGUF más README y `.gitattributes`) y ocupa 80,7 GB, lo que incluye los distintos stems y niveles de cuantización del modelo. Los pesos en safetensors suman 571.170.440 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para reconstruccion 3D multi-vista (familia MapAnything, paradigma unificado N-view con AAT) |
| Parametros totales | 571.170.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; procesa 2 vistas en el protocolo de evaluacion) |
| Tipos de cuantizacion | f16, q8_0, q5_K |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | GGUF (pesos de runtime); checkpoints PyTorch en `pytorch/<model>/` solo para conversion |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MapAnything, descrita en la model card como una arquitectura unificada de N vistas con soporte de escala métrica mediante AAT. Se trata de un transformer de visión que toma un conjunto de vistas de una escena y produce pointmaps, mapas de profundidad y estimación de pose de cámara en un marco de referencia común. El checkpoint `mapanything` se distribuye en el runtime junto a otras seis arquitecturas del mismo ecosistema (vggt, pi3, pi4, pi3x, dust3r), todas ellas orientadas a reconstrucción geométrica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que la model card se centra en el runtime GGML, las cuantizaciones y los resultados de evaluación. La innovación técnica destacable del ecosistema es la reimplementación en C++/ggml con paridad numérica frente a PyTorch fp32, incluyendo una corrección del 2026-11-28 por la que el backend CPU escala los pesos cuantizados del encoder a F32 para evitar que ggml-cpu cuantice las activaciones bajo pesos cuantizados.

## Capacidades

- Reconstrucción 3D densa multi-vista: genera pointmaps y mapas de profundidad a partir de dos o más imágenes de una escena.
- Estimación de pose de cámara: produce rotaciones y traslaciones, evaluadas con métricas ATE y error de rotación en grados.
- Escala métrica absoluta: la variante mapanything obtiene el mejor error de escala métrica del conjunto (0,161), lo que permite reconstrucciones con unidades físicas reales.
- Procesamiento de N vistas: el paradigma unificado admite más de dos vistas, aunque el protocolo de evaluación oficial use 2 vistas.
- Inferencia sin PyTorch: ejecución mediante runtime C++ sobre ggml en CPU, CUDA y Vulkan.
- Cuantización robusta: los niveles f16, q8_0 y q5_K mantienen la precisión dentro de los umbrales de la matriz de compuertas (gate matrix).
- No dispone de tool calling, agentes, capacidades multilingües ni modo thinking, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción de escenas para fotogrametría: el modelo genera pointmaps densos a partir de pares de imágenes, adecuado para pipelines que necesitan geometría 3D sin depender de PyTorch y con escala métrica (error de 0,161, el mejor de la flota).
- SLAM y odometría visual: la estimación de pose con ATE de 0,0124 y error de rotación de 0,92° permite alimentar sistemas de localización y mapeo en robótica móvil.
- Digitalización de interiores y patrimonio: con escala métrica fiable, se puede usar para generar nubes de puntos de habitaciones o edificios a partir de fotografías, integrándolas en herramientas CAD o BIM.
- Inspección industrial y medición: la combinación de profundidad (0,0469) y escala métrica permite medir distancias reales en la escena reconstruida, útil en control de calidad o mantenimiento.
- Despliegue en entornos sin GPU: el soporte de backend CPU con cuantización q5_K y q8_0 permite ejecutar reconstrucción 3D en servidores sin acelerador, con latencias medidas en la matriz de compuertas.
- Integración en aplicaciones de realidad aumentada: la estimación de pose y profundidad por par de vistas sirve para anclar objetos virtuales sobre geometría real en dispositivos con Vulkan.
- Investigación en visión 3D: al ser una implementación C++ con paridad numérica frente a PyTorch, facilita experimentos reproducibles y comparaciones entre cuantizaciones sin el coste de un entorno Python completo.

## Benchmarks y rendimiento

Los datos proceden del protocolo oficial MapAnything ETH3D (130 conjuntos, semilla 777, 2 vistas, Wx336, comparación bilateral contra PyTorch oficial). Menor es mejor excepto AUC@5.

| Modelo | pointmaps | depth | ATE | AUC@5 | rot° | escala métrica | CUDA q8_0 | vs torch | gate |
|---|---|---|---|---|---|---|---|---|---|
| vggt-omega | 0,0301 | 0,0209 | 0,0066 | 78,3 | 0,66 | 0,762 | 74,1 ms | 0,88x | 9/9 |
| pi4 | 0,0481 | 0,0368 | 0,0118 | 63,7 | 1,35 | 0,208 | 171,0 ms | 1,07x | 6/6 |
| pi3x | 0,0535 | 0,0369 | 0,0163 | 66,5 | 2,16 | 0,251 | 209,1 ms | 1,39x | 9/9 |
| mapanything | 0,0552 | 0,0469 | 0,0124 | 57,5 | 0,92 | 0,161 | 130,1 ms | 1,91x | 9/9 |
| pi3 | 0,0695 | 0,0507 | 0,0184 | 52,5 | 1,34 | 0,733 | 115,5 ms | 2,06x | 9/9 |
| vggt-1b | 0,0716 | 0,0509 | 0,0234 | 63,7 | 2,24 | 0,788 | 179,6 ms | 1,63x | 6/6 |
| dust3r | 0,1009 | 0,1033 | 0,0510 | 7,4 | 2,75 | 0,898 | 77,8 ms | 1,71x | 9/9 |

Las cifras de precisión corresponden a cpp f16. La latencia CUDA de mapanything es de 130,1 ms P50 en estado estacionario sobre RTX 4090, con una aceleración de 1,91x frente al baseline oficial en PyTorch fp32. La matriz de compuertas del 2026-11-28 registró 57/57 PASS en todas las combinaciones de cuantización y backend, más 3/3 para el nivel q5_K de mapanything añadido ese mismo día (60 celdas en total).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 571 millones de parámetros, el peso en f16 ronda 1,1 GB y en q8_0 aproximadamente 0,6 GB, aunque el repositorio completo ocupa 80,7 GB por incluir todos los stems y cuantizaciones.
- GPU de referencia en las mediciones: RTX 4090 para la latencia CUDA (130,1 ms P50 para mapanything).
- Cabe en GPU de consumo: por el tamaño del modelo, sí; el runtime reporta latencias medidas en RTX 4090 y soporte Vulkan.
- Backends de despliegue: runtime C++ propio `map-anything-ggml` sobre ggml, con soporte CPU, CUDA y Vulkan; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: CUDA q8_0 de 130,1 ms P50; la model card incluye gráficas de latencia CPU y comparativas de velocidad frente a torch fp32 (1,91x de aceleración en CUDA para mapanything).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Pointmaps | Depth | ATE | AUC@5 | Escala métrica | Licencia | CUDA q8_0 |
|---|---|---|---|---|---|---|---|---|
| mapanything | 571 M | 0,0552 | 0,0469 | 0,0124 | 57,5 | 0,161 | no disponible | 130,1 ms |
| vggt-omega | no disponible | 0,0301 | 0,0209 | 0,0066 | 78,3 | 0,762 | no disponible | 74,1 ms |
| pi3x | no disponible | 0,0535 | 0,0369 | 0,0163 | 66,5 | 0,251 | no disponible | 209,1 ms |
| pi3 | no disponible | 0,0695 | 0,0507 | 0,0184 | 52,5 | 0,733 | no disponible | 115,5 ms |

Frente a vggt-omega, mapanything es menos preciso en pointmaps, profundidad y ATE, pero obtiene mejor escala métrica (0,161 frente a 0,762) y una latencia CUDA mayor (130,1 ms frente a 74,1 ms). Frente a pi3x, mapanything es más preciso en pointmaps, profundidad y ATE, con mejor escala métrica y menor latencia, aunque peor AUC@5 (57,5 frente a 66,5). Frente a pi3, mapanything es más preciso en todas las métricas de error y escala, con latencia ligeramente superior.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- La model card no documenta sesgos del modelo; al ser un modelo de visión geométrica, los sesgos relevantes serían los de los datasets de entrenamiento, no especificados.
- Riesgo de alucinación geométrica: en escenas con poca textura, oclusiones o iluminación adversa, la reconstrucción puede generar geometría plausible pero incorrecta; no se documentan umbrales de confianza.
- El protocolo de evaluación usa únicamente 2 vistas con resolución Wx336; el comportamiento con más vistas o resoluciones distintas no está cuantificado en la información disponible.
- La escala métrica, aunque es la mejor de la flota, sigue siendo un error de 0,161; no es una medición de precisión absoluta garantizada.
- El modelo no es un LLM: no soporta tool calling, agentes, multilingüismo ni generación de texto.
- El repositorio de 80,7 GB incluye múltiples cuantizaciones y checkpoints de conversión; el despliegue real solo necesita el GGUF correspondiente.
- Dependencia del runtime `map-anything-ggml` y de su pila de parches ggml (0001-0003); la paridad con PyTorch está verificada para esa versión concreta del binario.
- El nivel q5_K de mapanything se añadió el 2026-11-28 y su matriz de compuertas se ejecutó por separado (3/3 PASS), no dentro de la matriz principal de 57 celdas.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-1/map_anything_vggt
- Repositorio GitHub del runtime: https://github.com/Asher-1/map-anything-ggml
- Matriz de compuertas: https://github.com/Asher-1/map-anything-ggml/blob/main/cpp_ggml/benchmarks/results/gate_matrix.md
- Tabla resumen de la flota: https://github.com/Asher-1/map-anything-ggml/blob/main/cpp_ggml/benchmarks/charts/fleet/fleet_summary.md
- Gráfica precisión vs latencia: https://github.com/Asher-1/map-anything-ggml/raw/main/cpp_ggml/benchmarks/charts/fleet/accuracy_vs_latency.png
- Gráfica aceleración vs torch: https://github.com/Asher-1/map-anything-ggml/raw/main/cpp_ggml/benchmarks/charts/fleet/speedup_vs_torch.png
- Gráfica tamaño vs precisión: https://github.com/Asher-1/map-anything-ggml/raw/main/cpp_ggml/benchmarks/charts/fleet/size_vs_accuracy.png
