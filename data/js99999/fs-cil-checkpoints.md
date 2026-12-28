# js99999/fs-cil-checkpoints

## Resumen

FS-CIL (Free-Slot Cache-in-the-Loop) es una familia de checkpoints de investigación publicados por js99999 (repositorio de código de jaeseo-park) que explora si un modelo de mezcla de expertos (MoE) puede aprender a reutilizar expertos en caché durante el entrenamiento manteniendo el enrutamiento top-2 estándar en inferencia. El modelo simula una caché LRU con ranuras libres durante el preentrenamiento, de modo que el enrutador aprende a sesgar sus peticiones hacia expertos ya residentes, reduciendo los fallos de caché cuando los expertos se descargan a RAM anfitriona.

El repositorio incluye pares de checkpoints (línea base frente a FS-CIL) en dos escalas, 135M y 350M parámetros, con 9 archivos en total en formato PyTorch FP32 (0,54–1,40 GB cada uno). Cada capa tiene 32 expertos y el enrutamiento es top-2; la caché nominal del 20% equivale a 6 expertos por capa y la del 25% a 8. El contexto evaluado es de 1.024 tokens y el entrenamiento emplea únicamente inglés, con FineWeb-Edu y CodeParrot-Clean como conjuntos de datos.

La relevancia práctica es que el método reduce la tasa de fallos de caché más del 50% en todos los pares de semillas evaluados, lo que se traduce en una reducción de bytes transferidos por token de hasta 2,28× y aceleraciones de hasta 1,47× en decodificación completa sobre una GPU de consumo RTX 4060 Ti de 8 GB. No obstante, el compromiso en perplejidad es desigual: solo uno de los tres pares de 350M mantuvo el aumento de PPL por debajo del 1% en prosa y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con enrutamiento top-2; 32 expertos por capa |
| Parametros totales | 135M y 350M (según checkpoint) |
| Parametros activos | no disponible (enrutamiento top-2 sobre 32 expertos por capa) |
| Longitud de contexto | 1.024 tokens (secuencias de evaluación) |
| Tipos de cuantizacion | no disponible (checkpoints en FP32; el benchmark usa pesos FP32 en VRAM/RAM anfitriona) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt` con diccionario `config`, `state_dict` y `meta`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Es un transformer de mezcla de expertos puro con 32 expertos por capa y enrutamiento top-2. FS-CIL introduce una innovación de entrenamiento: simula una caché LRU con ranuras libres durante el preentrenamiento, de forma que el enrutador aprende a priorizar expertos que ya están en caché sin cambiar la política de inferencia. La configuración final redujo la tasa de fallos de caché al menos a la mitad en los 8 pares de semillas evaluados.

Los datos de entrenamiento proceden de HuggingFaceFW/fineweb-edu (prosa) y codeparrot/codeparrot-clean (código). El número total de tokens no está disponible en la información proporcionada. El modelo se evalúa con un evaluador congelado (`eval_frozen.py`) en prosa, código y un flujo mixto, con secuencias de 1.024 tokens que comienzan siempre con caché vacía. No se menciona RLHF ni DPO; son checkpoints de preentrenamiento.

## Capacidades

- Generación de texto y modelado de lenguaje en inglés mediante enrutamiento top-2 sobre 32 expertos por capa.
- Modelado de código (entrenado con CodeParrot-Clean) y de prosa educativa (FineWeb-Edu).
- Enrutamiento reutilizador de caché: el enrutador entrenado con FS-CIL reduce los fallos de caché en configuraciones de 6 y 8 ranuras por capa.
- Descarga de expertos a RAM anfitriona (expert offloading) con caché LRU por capa en VRAM.
- Evaluación reproducible mediante scripts de auditoría sin GPU y evaluador congelado.
- No se describe soporte de tool calling, agentes, visión, audio ni modo de razonamiento; son checkpoints de preentrenamiento, no instruidos.

## Casos de uso

- Investigación sobre enrutamiento MoE: comparar pares línea base/FS-CIL del mismo tamaño y semilla para medir cómo afecta la simulación de caché LRU a la tasa de fallos y a la perplejidad.
- Estudio de descarga de expertos en VRAM limitada: usar los checkpoints de 350M para reproducir los benchmarks de la RTX 4060 Ti y analizar la reducción de bytes transferidos por token.
- Prototipado de motores de inferencia: integrar el código del proyecto (`rerun/model.py`) en motores con caché LRU por capa para validar la aceleración de decodificación completa.
- Auditoría de checkpoints y reproducibilidad: ejecutar `audit_moe.py` para verificar resultados registrados sin GPU ni descargas.
- Análisis de salud de expertos: comprobar que no hay expertos muertos (criterio de aprobación de los pares) y estudiar la variabilidad entre semillas en perplejidad de código.
- Experimento de políticas sesgadas a caché: probar el enrutamiento con sesgo de caché (δ = 0,5) frente a la línea base para evaluar el compromiso entre velocidad y perplejidad.
- Docencia y estudio de técnicas de eficiencia: ilustrar cómo el enrutamiento consciente de caché puede reducir el tráfico de memoria en modelos MoE dispersos.

## Benchmarks y rendimiento

Resultados de los registros de evaluación originales (comparación de medias FS-CIL frente a línea base por tamaño):

| Modelo | Pares de semillas | Cambio tasa de fallos, 6 ranuras | Cambio tasa de fallos, 8 ranuras | Cambio PPL prosa | Cambio PPL código | Pares que pasan todos los criterios |
|---|---:|---:|---:|---:|---:|---:|
| 135M | 5 | −52,44% | −59,67% | +0,04% | +0,38% | 4/5 |
| 350M | 3 | −53,54% | −60,18% | +0,32% | +0,91% | 1/3 |

Cambios de tasa de fallos en el flujo mixto de 350M: −51,7% / −57,9% (20% y 25% de caché); prosa: −50,9% / −56,6%; código: −58,9% / −67,6%. En 350M, el cambio de PPL de código por semilla fue −0,055%, +1,573% y +1,222% (semillas 0–2).

Rendimiento de descarga de expertos en RTX 4060 Ti (8 GB, PCIe 4.0 x8, Windows 11), media de semillas 0–2, batch 1 con teacher forcing:

| Medición | Caché 20% (6 ranuras) | Caché 25% (8 ranuras) |
|---|---:|---:|
| Reducción de bytes transferidos por token | 1,99× | 2,28× |
| `offload_bench.py` original, repetición solo MoE | 1,35× | 1,37× |
| Motor de bajo overhead, repetición solo MoE | 1,69× | 1,83× |
| Motor de bajo overhead, decodificación completa | 1,42× (2,77 → 1,95 ms/token) | 1,47× (2,54 → 1,73 ms/token) |
| Motor dirigido por anfitrión, decodificación completa | 1,28× | 1,27× |
| FS-CIL con enrutamiento sesgado a caché (δ = 0,5) frente a línea base | 1,70× | 1,73× |

Con todos los expertos en VRAM (540 MiB), la decodificación fue de 1,04 ms/token, más rápida que cualquier configuración con descarga.

## Requisitos de hardware

- VRAM para inferencia: los expertos del modelo de 350M ocupan 540 MiB en FP32; con caché del 20–25% (6–8 expertos por capa) el resto de expertos reside en RAM anfitriona fijada.
- GPU recomendadas: RTX 4060 Ti (8 GB) es la GPU de referencia del benchmark; GPUs de consumo con 8 GB o más pueden ejecutar el modelo con descarga de expertos o con todos los expertos en VRAM.
- Cabe en GPU de consumo: sí, el benchmark completo se realizó en una RTX 4060 Ti de 8 GB.
- Opciones de despliegue: código propio del proyecto (`rerun/model.py`), evaluador congelado (`eval_frozen.py`) y motores de descarga de expertos incluidos en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los checkpoints son `model.pt` en FP32.
- Latencia y throughput: 2,77 → 1,95 ms/token (caché 20%) y 2,54 → 1,73 ms/token (caché 25%) con decodificación completa y motor de bajo overhead; 1,04 ms/token con todos los expertos en VRAM. El rendimiento se midió con batch 1 y teacher forcing.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos externos en la información disponible. La comparativa interna del propio proyecto es la siguiente:

| Pareja | Tamaño | Semilla | Enrutamiento | Licencia | Tasa de fallos y PPL frente a línea base |
|---|---|---|---|---|---|
| baseline_135m_s0 vs fscil_135m_s0 | 135M | 0 | Top-2 | MIT | Reducción de fallos ≥50%; PPL +0,04% prosa / +0,38% código (medias de tamaño) |
| baseline_350m_s0/s1/s2 vs fscil_350m_s0/s1/s2 | 350M | 0, 1, 2 | Top-2 | MIT | Reducción de fallos ≥53%; PPL +0,32% prosa / +0,91% código (media); 1/3 pares pasan todos los criterios |
| fscil_b005_350m_s2 | 350M | 2 | Top-2 con variante de entrenamiento | MIT | Excluido de las medias finales de FS-CIL |

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado en inglés; no hay datos multilingües.
- Contexto limitado a 1.024 tokens en la evaluación; no se documenta ventana mayor.
- El compromiso en perplejidad no es uniforme: en 350M, los cambios de PPL de código van de −0,055% a +1,573% según la semilla, y solo 1 de 3 pares cumple todos los criterios.
- Los resultados de 135M dependen de la referencia: 4/5 pares pasan comparando con la línea base de la misma semilla, pero 3/5 si se compara con la media de todas las semillas de línea base.
- El enrutamiento sesgado a caché (δ = 0,5) modifica el enrutamiento en inferencia y tiene un coste en PPL documentado en el informe original, sección 7.
- Son checkpoints de preentrenamiento sin ajuste de instrucciones: no se han validado capacidades de diálogo, tool calling ni agentes.
- No hay cuantizaciones publicadas ni formatos GGUF/safetensors; el despliegue requiere el código del proyecto y pesos FP32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es material de investigación sin validación comunitaria.
- Licencia MIT: permite uso comercial con atribución, pero no hay garantías de idoneidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/js99999/fs-cil-checkpoints
- Archivos de checkpoints: https://huggingface.co/js99999/fs-cil-checkpoints/tree/main
- Repositorio GitHub: https://github.com/jaeseo-park/fs-cil
- Sumas de verificación SHA-256: https://github.com/jaeseo-park/fs-cil/blob/main/checkpoints_final/README.md
- Benchmark en RTX 4060 Ti: https://github.com/jaeseo-park/fs-cil/blob/main/LOCAL_4060TI_BENCH.md
- Código del modelo: https://github.com/jaeseo-park/fs-cil/blob/main/rerun/model.py
- Evaluador congelado: https://github.com/jaeseo-park/fs-cil/blob/main/rerun/eval_frozen.py
- Registros de evaluación originales: https://github.com/jaeseo-park/fs-cil/tree/main/record/runs
- Informe original: https://github.com/jaeseo-park/fs-cil/blob/main/record/REPORT.md
