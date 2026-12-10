# gehaozhang/gam-libero-pro

## Resumen

GAM-LIBERO-PRO es un checkpoint de política robótica del proyecto Grounded Action Model (GAM), desarrollado por Gehao Zhang y publicado en Hugging Face bajo el identificador `gehaozhang/gam-libero-pro`. El modelo resuelve el problema de manipulación robótica guiada por instrucciones en lenguaje natural, combinando un detector 3D de vocabulario abierto (WildDet3D) con un transformer de flow-matching que predice secuencias de acciones (action chunks). Su innovación central es el "3D grounding": los objetos nombrados en la instrucción se localizan en el espacio tridimensional mediante cajas 3D y nubes de puntos, y esa geometría se convierte en tokens visuales que condicionan la política.

El checkpoint está ajustado específicamente para los benchmarks LIBERO y LIBERO-PRO, cubriendo las cuatro suites (spatial, object, goal y libero_10) y las 16 celdas de perturbación de LIBERO-PRO (language, object, task y swap). El repositorio incluye el detector ajustado, la política única para las cuatro suites, la cabeza de span (span head) para mapear instrucciones a frases de objeto, y una caché de entrenamiento precomputada de 4 suites × 10 tareas × 50 demostraciones.

Es relevante ahora porque propone una arquitectura de percepción explícita y desacoplada (detección 3D + seguimiento con CoTracker) en lugar de depender exclusivamente de representaciones visuales implícitas, lo que facilita el entrenamiento sobre caché precomputada y la evaluación reproducible. El tamaño del repositorio es de 122,5 GB, aunque los pesos individuales son mucho menores: 4,7 GB para el detector y 1,2 GB para la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 3D de vocabulario abierto (WildDet3D) + transformer de flow-matching para predicción de acciones; seguimiento con CoTracker |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés propias del benchmark LIBERO) |
| Licencia | sam-license (other), enlazada a https://github.com/facebookresearch/sam3/blob/main/LICENSE |
| Formato de pesos | checkpoints `.pt` (PyTorch); caché de entrenamiento en `.npz` |

## Arquitectura y entrenamiento

GAM combina dos etapas. Primero, un detector de vocabulario abierto WildDet3D, ajustado sobre escenas de LIBERO y LIBERO-PRO, recibe el mapa de profundidad del simulador en su backend RGB-D y produce para cada objeto referenciado en la instrucción una caja 3D, una nube de puntos y un conjunto reducido de tokens de imagen. Los objetos se anclan desde la instrucción en el primer frame (usando prompts de texto de la span head o de una tabla de búsqueda publicada) y se siguen con CoTracker a lo largo de la trayectoria. Segundo, una política basada en transformer de flow-matching consume esa información geométrica y predice action chunks.

El checkpoint de la política corresponde a la instantánea del paso 6600 con pesos EMA. El entrenamiento puede realizarse sobre la caché precomputada (4 suites × 10 tareas × 50 demostraciones) sin ejecutar el stack de percepción, o de extremo a extremo con el detector congelado y la percepción dentro del bucle de entrenamiento (solo las pistas de objeto se precomputan). El repositorio no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las demostraciones de LIBERO. La evaluación admite dos modos de chunking: `tempens` (ensamblado temporal, la configuración publicada) y `rtc` (chunking en tiempo real).

## Capacidades

- Manipulación robótica guiada por instrucciones en lenguaje natural sobre las suites LIBERO y LIBERO-PRO.
- Grounding 3D de vocabulario abierto: localización de objetos mediante cajas 3D y nubes de puntos a partir de frases de objeto.
- Predicción de secuencias de acciones (action chunks) con flow-matching.
- Seguimiento de objetos a lo largo del tiempo con CoTracker.
- Extracción de frases de objeto desde instrucciones mediante span head T5 o tabla de búsqueda.
- Evaluación en 16 celdas de perturbación (language, object, task, swap) sobre las cuatro suites.
- Entrenamiento sobre caché precomputada o de extremo a extremo con detector congelado.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Evaluación reproducible de políticas robóticas: ejecutar `benchmarks/libero_pro/eval.py` sobre una celda (suite, variante) para comparar checkpoints propios contra el publicado, con vídeos de rollout generados junto a los resultados.
- Investigación en grounding 3D: usar el detector WildDet3D ajustado (`wilddet3d_libero_pro.pt`) para estudiar cómo la geometría explícita de objetos afecta a la robustez ante perturbaciones de lenguaje, objeto o meta.
- Entrenamiento rápido de políticas propias: entrenar sobre la caché publicada (`cache/libero_<suite>__<task>/demo_<i>.npz`) con unos 9 GB de VRAM a batch 64, sin necesidad de ejecutar el simulador ni el stack de percepción.
- Ablaciones de percepción: comparar el modo `table` frente a `span_head` en `perception.text_slots` para medir el impacto de la extracción de frases de objeto en el éxito de la tarea.
- Estudio de chunking de acciones: comparar `tempens` frente a `rtc` en `eval.chunking` para analizar el compromiso entre suavidad temporal y latencia de respuesta en control robótico.
- Desarrollo de pipelines de manipulación con instrucciones: integrar la política y el detector en un bucle de control que reciba RGB-D del entorno y emita acciones de 7 dimensiones, como base para experimentos de imitación a mayor escala.
- Reproducción de resultados de artículo: ejecutar `run_all.py` sobre varias GPU para generar la tabla de puntuaciones de las 160 unidades (suite, variante, tarea) y contrastarla con las cifras del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye vídeos de rollouts de evaluación en celdas de LIBERO-PRO, pero no tablas numéricas de tasas de éxito ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM para entrenamiento: aproximadamente 9 GB con batch 64 sobre la caché precomputada.
- VRAM para evaluación: menos de 8 GB.
- GPU recomendadas: no se especifican modelos concretos; los requisitos de memoria permiten GPU de consumo con 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y, con holgura, GPU de datacenter (A100, H100) para ejecuciones paralelas.
- Despliegue: el repositorio usa scripts propios (`benchmarks/libero_pro/eval.py`, `run_all.py`, `score.py`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Almacenamiento: el repositorio completo ocupa 122,5 GB, dominado por la caché de entrenamiento; los checkpoints individuales son de 4,7 GB (detector) y 1,2 GB (política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, GAM-LIBERO-PRO se posiciona frente a políticas de imitación para LIBERO que no emplean grounding 3D explícito, pero no se aportan cifras que permitan una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAM-LIBERO-PRO | no disponible | no disponible | no disponible | sam-license | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está ajustado específicamente a LIBERO y LIBERO-PRO; no se documenta generalización a otros entornos, robots o dominios fuera del benchmark.
- Depende de la pila de percepción (detector WildDet3D, CoTracker) y del mapa de profundidad del simulador; errores de detección o seguimiento degradan la política.
- La licencia `sam-license` (other) remite a la licencia de SAM 3; es necesario revisar sus términos antes de cualquier uso comercial, que no está garantizado.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de distribución; la evaluación publicada se limita a los rollouts mostrados en vídeo.
- Los idiomas soportados no están declarados; las instrucciones del benchmark están en inglés, por lo que el soporte multilingüe no está verificado.
- El repositorio es muy grande (122,5 GB) por la caché incluida, lo que puede dificultar la descarga y el almacenamiento en entornos limitados.
- El número de descargas (9) y de likes (0) es muy bajo, lo que sugiere poca validación externa independiente hasta la fecha.
- No se especifican requisitos de versión de CUDA, PyTorch ni detalles de reproducibilidad más allá del script `install.sh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gehaozhang/gam-libero-pro
- Dataset de ficheros de tarea: https://huggingface.co/datasets/gehaozhang/gam-libero-pro-assets
- Paper (arXiv): https://arxiv.org/abs/2609.23863
- Código: https://github.com/GehaoZhang6/Grounded-Action-Model
- Modelo GAM-RoboTwin: https://huggingface.co/gehaozhang/gam-robotwin
- Modelo GAM-WildDet3D: https://huggingface.co/gehaozhang/gam-wilddet3d
- Licencia SAM 3: https://github.com/facebookresearch/sam3/blob/main/LICENSE
