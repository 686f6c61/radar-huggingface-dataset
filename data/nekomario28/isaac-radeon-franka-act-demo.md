# nekomario28/isaac-radeon-franka-act-demo

## Resumen

`nekomario28/isaac-radeon-franka-act-demo` es una política visuomotora cerrada de tipo ACT (Action-Chunking Transformer) para la tarea de recoger y elevar un cubo en una mesa con un brazo robot Franka Panda. La publica el usuario nekomario28 y está pensada como demostración reproducible de un pipeline completo de robótica (recolección de datos, entrenamiento y evaluación en bucle cerrado) ejecutado íntegramente en una GPU de consumo AMD Radeon RX 7800 XT bajo Linux, sin hardware NVIDIA ni Omniverse Kit.

El modelo es deliberadamente pequeño: 749.465 parámetros, entradas estrictamente RGB de 128x128 renderizadas con path tracing sobre Vulkan y 9 grados de libertad de posición articular del Franka, y salidas de chunks de 16 pasos de acción articular y pinza (8 dimensiones). No es un VLA condicionado por lenguaje, sino una política monoconsigna; su relevancia está en demostrar que se puede entrenar y cerrar el bucle en minutos y por debajo de 2 GB de VRAM en una GPU de consumo.

Se distribuye bajo licencia Apache-2.0 en formato de checkpoint PyTorch (`model.pt`) acompañado de `config.json`, `stats.json` y `metrics.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action-Chunking Transformer (ACT) con codificador visual CNN (stride 4) |
| Parametros totales | 749.465 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (predice chunks de 16 pasos de acción) |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch; entrenamiento con bfloat16 AMP) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pt`), mas `config.json`, `stats.json` y `metrics.json` |

## Arquitectura y entrenamiento

El modelo consta de un codificador visual CNN con stride 4 que reduce la imagen de 128x128 a una rejilla de 16x16. Esta representación alimenta simultáneamente una cabeza `SpatialSoftmax2d` de 48 canales (puntos clave) y una rejilla espacial de parches de 8x8 (64 tokens). La cabeza de política es un decodificador Action-Chunking Transformer de 2 capas con `d_model=128`, `nhead=4` y `chunk_size=16`, que produce chunks de 16 pasos de acción articular y de pinza (8 dimensiones).

El entrenamiento se realizó durante 160 épocas sobre 9.216 muestras, con AMP en bfloat16, una pérdida que descendió de 1.1918 a 0.0185 y un tiempo total de 255,39 s. Se aplicó un dropout del 35 % sobre los tokens de estado y una ponderación 3x en los pasos iniciales del chunk para mitigar la confusión causal basada solo en el estado. El dataset se recogió con un 100 % de elevaciones expertas (128/128) y 9.216 fotogramas con path tracing en 50,02 s, sin información privilegiada de la pose del objeto.

## Capacidades

- Política visuomotora de tarea única para recoger y elevar un cubo en una mesa con un Franka Panda.
- Entrada estrictamente RGB (128x128, path tracing Vulkan) y 9 grados de libertad de posición articular; sin pose privilegiada del objeto.
- Salida de chunks de 16 pasos de acción (8 dimensiones: articulaciones y pinza).
- Ejecución en bucle cerrado sobre poses de cubo retenidas.
- Inferencia rápida: 2,64 ms por lote de 8 entornos.
- No soporta tool calling, agentes, razonamiento de múltiples pasos ni capacidades multilingües (es una política de control robótico, no un modelo de lenguaje).

## Casos de uso

- Benchmark de pipeline robótico completo en GPU AMD: permite validar recolección, entrenamiento y evaluación en bucle cerrado en una Radeon RX 7800 XT en minutos, útil para equipos que quieren comprobar que su stack ROCm/Vulkan funciona de extremo a extremo.
- Prototipado de políticas visuomotoras de bajo coste: con 749K parámetros y menos de 2 GB de VRAM, sirve como base para experimentar con arquitecturas ACT y codificadores CNN en entornos de laboratorio con GPU de consumo.
- Validación de decodificación de chunks de acción: el modelo predice chunks de 16 pasos, útil para estudiar técnicas de action chunking y su efecto en la estabilidad del control.
- Estudio de confusión causal en políticas visuomotoras: la inclusión de dropout del 35 % sobre tokens de estado y ponderación temprana ofrece un caso concreto para replicar experimentos sobre dependencia del estado frente a la visión.
- Educación y demos reproducibles: el repositorio incluye vídeo de rollout en bucle cerrado (`demo.mp4`) y scripts de reproducción, adecuado para material docente sobre aprendizaje por imitación en robótica.
- Investigación en simulación con render path-traced: el uso de fotogramas Vulkan path-traced permite estudiar la brecha de dominio entre render fotorrealista y control real en tareas de manipulación de mesa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Éxito de elevación en bucle cerrado (RGB, held-out) | 15/16 (93,8 %) |
| Delta medio de elevación | +15,09 cm |
| Latencia de inferencia | 2,64 ms por lote de 8 entornos |
| Recolección experta | 128/128 (100,0 %) en 50,02 s |
| Entrenamiento | 160 épocas, 9.216 muestras, pérdida 1,1918 a 0,0185, 255,39 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es una política robótica de tarea única y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB según el autor (modelo de 749.465 parámetros).
- GPU recomendadas: AMD Radeon RX 7800 XT (16 GB), plataforma usada para recolección, entrenamiento y evaluación; el requisito de entorno es Linux con ROCm y Vulkan.
- Cabe en GPU de consumo: sí, en la RX 7800 XT y previsiblemente en cualquier GPU AMD con soporte ROCm y Vulkan; no se especifican requisitos para GPUs NVIDIA.
- Opciones de despliegue: checkpoint PyTorch (`model.pt`) más los scripts del repositorio `isaac-radeon-bridge`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: 2,64 ms por lote de 8 entornos en la RX 7800 XT según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| nekomario28/isaac-radeon-franka-act-demo | 749.465 | Tarea única de recoger cubo (chunks de 16 pasos) | Apache-2.0 | Hugging Face y GitHub (`isaac-radeon-bridge`) |
| Politicas ACT de referencia | No disponible | Manipulación con action chunking | No disponible | No disponible |
| Pipelines URDF-to-GR00T (p. ej. `urdf2vla`) | Miles de millones | VLA condicionado por lenguaje; requiere 44 GB+ de VRAM | No disponible | No disponible |

No se dispone de datos numéricos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a escala, tarea y requisitos de hardware.

## Limitaciones y advertencias

- Tarea única y monoconsigna: solo recoger y elevar un cubo; no es un VLA condicionado por lenguaje ni generaliza a otras tareas.
- Dependencia de la simulación: los resultados (93,8 % de éxito) se miden en bucle cerrado sobre poses retenidas en el simulador, no en un robot físico; la brecha sim-a-real no está caracterizada.
- Entradas restringidas: imágenes RGB de 128x128 renderizadas con path tracing Vulkan; el rendimiento con cámaras reales o resoluciones distintas no está evaluado.
- Riesgo de sobreajuste al dominio: 9.216 muestras de un único setup de Franka y mesa; no se documenta robustez a iluminación, texturas o posiciones fuera de la distribución recogida.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje, pero sí el riesgo de políticas que fallen silenciosamente ante entradas fuera de distribución.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; el checkpoint incluye solo pesos y metadatos, sin datos de entrenamiento.
- Despliegue verificado únicamente en Linux con AMD ROCm y Vulkan; no se documenta funcionamiento en Windows ni en GPUs NVIDIA.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: es una demostración reciente, sin validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nekomario28/isaac-radeon-franka-act-demo
- Repositorio `isaac-radeon-bridge`: https://github.com/nekomario28/isaac-radeon-bridge
- Vídeo de demo (referenciado en la model card): `demo.mp4` en el repositorio de Hugging Face
- Imagen de vista previa (referenciada en la model card): `preview.png` en el repositorio de Hugging Face
