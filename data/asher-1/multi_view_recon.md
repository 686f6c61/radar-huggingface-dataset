# Asher-1/multi_view_recon

## Resumen

`Asher-1/multi_view_recon` es un repositorio de Hugging Face que distribuye pesos en formato GGUF para un conjunto de siete modelos de reconstrucción 3D multivista, empaquetados bajo el paraguas del proyecto `map-anything-ggml` del mismo autor. No se trata de un modelo de lenguaje, sino de un paquete de checkpoints de visión por computador orientados a la reconstrucción densa de escenas a partir de dos o más imágenes: estimación de mapas de puntos, profundidad, pose de cámara y escala métrica. Los modelos incluidos son vggt-omega, pi4, pi3x, mapanything, pi3, vggt-1b y dust3r, cada uno con sus propias variantes de cuantización.

El repositorio tiene un tamaño de 81,8 GB y contiene los ficheros GGUF que carga un runtime en C++ construido sobre ggml, además de los checkpoints de PyTorch para conversión. El conteo de parámetros reportado en safetensors (571.170.440) corresponde presumiblemente al checkpoint principal o a una de las variantes, no al conjunto completo de los siete modelos. La fecha de creación (2026-09-27) y la de actualización (2026-12-08) sitúan el proyecto en un ciclo de desarrollo activo con mediciones de precisión y latencia fechadas en noviembre y diciembre de 2026.

La relevancia del repositorio reside en que ofrece una implementación nativa en C++/ggml de modelos de reconstrucción 3D que originalmente solo estaban disponibles en PyTorch, con cuantizaciones que reducen el tamaño y permiten ejecución en CPU, CUDA y Vulkan. El autor publica una matriz de validación (gate matrix) de 57 celdas superadas sobre 57 posibles, comparando cada cuantización contra la referencia oficial en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Siete arquitecturas de reconstrucción 3D multivista (vggt, pi3, pi3x, pi4, mapanything, vggt-1b, dust3r); no es un transformer de lenguaje |
| Parametros totales | 571.170.440 (dato de safetensors; corresponde a un checkpoint, no al conjunto de siete modelos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 2 vistas a resolución Wx336 en el protocolo de evaluación) |
| Tipos de cuantizacion | f16, q8_0, q6_K (omega/pi3x/dust3r), q5_K (pi3/mapanything); pi4 y vggt-1b solo hasta q8_0 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | GGUF (runtime C++/ggml) y checkpoints PyTorch para conversión |

## Arquitectura y entrenamiento

Los siete modelos pertenecen a la familia de reconstrucción 3D multivista basada en transformers de visión. vggt y vggt-1b implementan el paradigma VGGT de N vistas; pi3, pi3x y pi4 pertenecen a la familia pi3, donde pi3x añade escala métrica y pi4 incorpora escala métrica más un refinador disperso; mapanything es un modelo unificado de N vistas con atención AAT; dust3r es el ancestro por pares. La evaluación se realiza con el protocolo oficial de MapAnything sobre ETH3D (130 conjuntos, semilla 777, 2 vistas, resolución Wx336, comparación bilateral contra PyTorch).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que no son modelos de lenguaje y la model card se centra en la conversión a ggml, la precisión y la latencia. La innovación técnica destacable es la implementación del runtime en C++ sobre ggml con soporte para CPU, CUDA y Vulkan, incluyendo una corrección en el backend de CPU que escala los pesos cuantizados del codificador a F32 para evitar la cuantización de activaciones bajo pesos cuantizados (corregido el 2026-11-28).

## Capacidades

- Reconstrucción 3D densa a partir de dos o más vistas: mapas de puntos, profundidad, pose de cámara y escala métrica.
- Estimación de pose con error angular (rot°) y error de trayectoria absoluta (ATE) medidos en el protocolo ETH3D.
- Escala métrica en pi4, pi3x y mapanything (error de escala métrica de 0,208, 0,251 y 0,161 respectivamente).
- Ejecución en CPU, CUDA y Vulkan mediante el runtime ggml en C++.
- Cuantizaciones f16, q8_0 y K-quant (q6_K o q5_K según modelo) con precisión medida frente a la referencia PyTorch f32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión 3D.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reconstrucción de escenas para fotogrametría: el modelo genera mapas de puntos densos y profundidad a partir de pares de imágenes, adecuado para pipelines de captura con drones o cámaras calibradas donde se necesita escala métrica (pi4, pi3x o mapanything).
- Odometría visual y SLAM: la estimación de pose con ATE bajo (0,0066 en vggt-omega) permite integrar el modelo en sistemas de localización y mapeo en tiempo real sobre GPU de consumo.
- Digitalización de patrimonio y arquitectura: la reconstrucción densa de ETH3D courtyard demuestra la capacidad de generar nubes de puntos alineadas con ground truth para documentación 3D.
- Despliegue en dispositivos sin GPU dedicada: las cuantizaciones q8_0 y K-quant con backend CPU permiten ejecutar la reconstrucción en servidores sin CUDA, con latencias de CPU medidas en la documentación del proyecto.
- Integración en aplicaciones de realidad aumentada: la estimación de profundidad y pose por pares de imágenes sirve para anclar objetos virtuales en escenas reales con escala métrica.
- Automatización de inspección industrial: la reconstrucción multivista con vggt-omega (mejor precisión en todas las métricas del protocolo) se puede usar para detectar defectos geométricos comparando nubes de puntos contra modelos CAD.
- Investigación en visión 3D: el repositorio sirve como banco de pruebas comparativo de siete arquitecturas bajo un mismo protocolo y con implementación C++ reproducible.

## Benchmarks y rendimiento

Precisión según protocolo oficial MapAnything ETH3D (130 conjuntos, semilla 777, 2 vistas, Wx336; menor es mejor excepto AUC@5). Datos en cpp f16 (nivel de precisión):

| Modelo | pointmaps↓ | depth↓ | ATE↓ | AUC@5↑ | rot°↓ | Escala métrica↓ | Latencia CUDA q8_0 | vs torch |
|---|---|---|---|---|---|---|---|---|
| vggt-omega | 0,0301 | 0,0209 | 0,0066 | 78,3 | 0,66 | 0,762 | 74,1 ms | 0,88x |
| pi4 | 0,0481 | 0,0368 | 0,0118 | 63,7 | 1,35 | 0,208 | 171,0 ms | 1,07x |
| pi3x | 0,0535 | 0,0369 | 0,0163 | 66,5 | 2,16 | 0,251 | 209,1 ms | 1,39x |
| mapanything | 0,0552 | 0,0469 | 0,0124 | 57,5 | 0,92 | 0,161 | 130,1 ms | 1,91x |
| pi3 | 0,0695 | 0,0507 | 0,0184 | 52,5 | 1,34 | 0,733 | 115,5 ms | 2,06x |
| vggt-1b | 0,0716 | 0,0509 | 0,0234 | 63,7 | 2,24 | 0,788 | 179,6 ms | 1,63x |
| dust3r | 0,1009 | 0,1033 | 0,0510 | 7,4 | 2,75 | 0,898 | 77,8 ms | 1,71x |

La matriz de validación del 2026-11-28 reporta 57/57 celdas superadas (cada cuantización enviada por backend CPU/CUDA/Vulkan) más 3/3 de la variante q5_K de mapanything añadida ese mismo día, totalizando 60 celdas. La latencia se mide en estado estacionario P50 sobre RTX 4090 con carga de escritorio presente, no exclusiva.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 81,8 GB e incluye 25 ficheros GGUF más checkpoints PyTorch. Cada modelo individual es sustancialmente menor, pero no se publica el desglose por fichero en la información disponible.
- GPU recomendadas: RTX 4090 para las latencias reportadas (74,1 ms a 209,1 ms en q8_0 CUDA). No se especifican requisitos para A100 o H100.
- GPU de consumo: sí, el runtime está validado en CUDA y Vulkan; las latencias medidas en RTX 4090 confirman viabilidad en GPU de consumo de gama alta.
- Opciones de despliegue: runtime propio en C++ sobre ggml (`map-anything-ggml`), con backends CPU, CUDA y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: P50 en CUDA q8_0 entre 74,1 ms (vggt-omega) y 209,1 ms (pi3x) para 2 vistas; en CPU, dust3r y vggt-omega son los más rápidos según la documentación del proyecto. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Familia | Pointmaps↓ | ATE↓ | AUC@5↑ | Escala métrica↓ | Latencia CUDA q8_0 | Licencia |
|---|---|---|---|---|---|---|---|
| vggt-omega | vggt N-vistas | 0,0301 | 0,0066 | 78,3 | 0,762 | 74,1 ms | no disponible |
| pi4 | pi3 + métrica + refinador | 0,0481 | 0,0118 | 63,7 | 0,208 | 171,0 ms | no disponible |
| mapanything | unificado N-vistas AAT | 0,0552 | 0,0124 | 57,5 | 0,161 | 130,1 ms | no disponible |
| pi3 | pi3 N-vistas | 0,0695 | 0,0184 | 52,5 | 0,733 | 115,5 ms | no disponible |
| dust3r | por pares (ancestro) | 0,1009 | 0,0510 | 7,4 | 0,898 | 77,8 ms | no disponible |

Dentro del propio repositorio, vggt-omega domina en precisión en todas las métricas, mientras que pi3 es el más rápido en CUDA (2,06x frente a torch) y dust3r el menos preciso pero el segundo más rápido. No se dispone de comparación con modelos externos al repositorio (por ejemplo, DUSt3R original, MASt3R o VGGT oficial en PyTorch) más allá de la referencia torch f32 del propio proyecto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es errónea.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia antes de producción.
- Idiomas no aplicables, pero la documentación está en inglés y las métricas se limitan al protocolo ETH3D.
- Los benchmarks se miden con 2 vistas y resolución Wx336; el rendimiento con más vistas o resoluciones distintas no está cuantificado en la información disponible.
- Las latencias se tomaron con carga de escritorio presente en RTX 4090, no en condiciones exclusivas; los valores en otros hardware pueden diferir.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de reconstrucciones geométricamente plausibles pero incorrectas en escenas con poca textura o oclusiones; no se documentan métricas de incertidumbre.
- El repositorio mezcla siete modelos y 25 ficheros GGUF; la selección del checkpoint correcto y de la cuantización adecuada requiere consultar la documentación del proyecto.
- La corrección del backend CPU del 2026-11-28 implica que versiones anteriores del runtime pueden producir resultados distintos en CPU con pesos cuantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asher-1/multi_view_recon
- Repositorio GitHub del proyecto: https://github.com/Asher-1/map-anything-ggml
- Matriz de validación: https://github.com/Asher-1/map-anything-ggml/blob/main/cpp_ggml/benchmarks/results/gate_matrix.md
- Tabla resumen de la flota: https://github.com/Asher-1/map-anything-ggml/blob/main/cpp_ggml/benchmarks/charts/fleet/fleet_summary.md
- Repositorio Hugging Face relacionado: https://huggingface.co/Asher-1/map_anything_vggt
