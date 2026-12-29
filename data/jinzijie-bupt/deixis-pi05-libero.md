# jinzijie-bupt/deixis-pi05-libero

## Resumen
Deixis-pi05-libero es un modelo de vision-language-action (VLA) publicado por el usuario jinzijie-bupt en Hugging Face. Se trata de una política π0.5 condicionada por puntos (point-conditioned) para el entorno de simulación robótica LIBERO, derivada del checkpoint oficial OpenPI LIBERO. El modelo resuelve el problema de seguir instrucciones contrafactuales en robótica: en lugar de leer la instrucción textual para identificar el objeto, utiliza una representación de "deixis" (dos puntos marcados en la imagen) para señalar el objeto a recoger y el destino.

El modelo se apoya en un puntero externo (pointer) que lee la instrucción y genera los puntos sobre la imagen de cámara; la política π0.5 consume imágenes RGB frontales y de muñeca junto con el estado del robot para generar comandos de efector final y acciones de gripper. Es relevante ahora por su enfoque innovador de desacoplar la comprensión del lenguaje de la ejecución motora mediante señales visuales puntuales, lo que permite evaluar instrucciones contrafactuales y de negación en entornos robóticos simulados.

El modelo cuenta con 3.616.757.520 parámetros totales según los metadatos del Hub (3.35B actualizados durante el fine-tuning completo), un tamaño de repositorio de 7.2 GB y está etiquetado para la tarea `robotics` con licencia Gemma y únicamente idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) PyTorch, derivada de π0.5 (PaliGemma) |
| Parametros totales | 3.616.757.520 (metadatos Hub); 3.35B actualizados en fine-tuning |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16 según entrenamiento) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (repo PyTorch, 7.2 GB) |

## Arquitectura y entrenamiento
La arquitectura es una política de visión-lenguaje-acción del tipo π0.5, derivada de los pesos de PaliGemma y adaptada para robótica. El input combina dos vistas RGB (frontal y de muñeca) más el estado del robot. La vista frontal a 256 píxeles incorpora discos superpuestos alrededor de los puntos de recogida (magenta, radio 28 px), destino (cian, radio 32 px) y gripper (radio 40 px); la vista de muñeca se oscurece hasta que el disco del gripper solapa el objetivo actual. Un tercer input muestra un recorte cercano de 64 píxeles ampliado a 224 píxeles. El prompt es fijo: `pick up the marked object and place it on the marked target`. La salida es una secuencia de 10 acciones de efector final y gripper, de las que se ejecutan las 5 primeras antes de solicitar un nuevo chunk.

El entrenamiento parte del checkpoint oficial OpenPI LIBERO (`gs://openpi-assets/checkpoints/pi05_libero/`), convertido a PyTorch. Se entrena con LIBERO-Spatial, LIBERO-Object, un subconjunto de LIBERO-90 y escenas relacionales de cuencos de LIBERO-90, con pesos de muestreo 0.32, 0.24, 0.15 y 0.12 respectivamente, más 300 demostraciones scriptadas exitosas en layouts aleatorizados con peso 0.20. El entrenamiento usa predicciones cacheadas del puntero. El fine-tuning completo actualiza 3.35B parámetros durante 3.000 pasos, con AdamW (β = 0.9, 0.95), clipping de gradiente 1.0, tamaño de batch efectivo 32, microbatch 4, precisión bf16, y un schedule cosine que decae del 5e-5 al 10% de ese valor tras 300 pasos de warm-up.

## Capacidades
- Generación de comandos motores de efector final y gripper para tareas de manipulación robótica en el simulador LIBERO.
- Condicionamiento por puntos (point-conditioning): sigue los puntos marcados en la vista de cámara (recogida en magenta, destino en cian, gripper con radio 40 px).
- Consumo conjunto de dos vistas RGB (frontal 256 px y muñeca) y estado del robot.
- Prompt fijo de manipulación; no lee instrucciones variables de forma independiente (depende del puntero externo).
- Generación de chunks de acción (10 acciones, ejecutando las 5 primeras).
- Soporte de un tercer input de recorte cercano (64 px ampliado a 224 px).
- Capacidad de funcionar con un puntero base (LIBERO-CF) o un puntero de negación (test de negación).
- No se documentan capacidades multilingües, tool calling, agentes textuales ni visión general.

## Casos de uso
- Evaluación de políticas VLA en LIBERO: el modelo se ejecuta con `scripts/serve_pi05.py` para servir la política y `scripts/eval_libero_cf.py` para evaluar tareas clásicas y contrafactuales sobre el simulador LIBERO.
- Investigación en seguimiento de instrucciones contrafactuales: combinado con el puntero base, permite medir cuánto depende la ejecución del marcado visual frente al texto original (CF-Spatial, CF-Object).
- Test de negación de instrucciones: emparejado con el puntero de negación, sirve para evaluar la capacidad de rechazar o desambiguar instrucciones inválidas en un tercer conjunto de pruebas.
- Desarrollo de tuberías de manipulación pick-and-place: el chunk de 10 acciones con ejecución de 5 permite implementar control por re-planificación a ciclo cerrado en entornos simulados.
- Investigación sobre descomposición de tareas de lenguaje y acción: al separar el puntero (comprensión) de la política (ejecución), el modelo sirve como base para estudiar errores atribuibles a cada módulo.
- Prototipado de sistemas de robótica con conditioning visual puntual: el uso de discos marcados sobre vistas de cámara a resoluciones definidas permite replicar el pipeline de percepción en nuevos ensamblajes experimentales.
- Benchmarking reproducible: disponer de resultados publicados (Original spatial, CF-Spatial, CF-Object, Negation) permite usar el modelo como línea base en comparaciones de nuevas políticas o punteros.

## Benchmarks y rendimiento

| Test | Policy seed 0 | Pooled |
|---|---:|---:|
| Original spatial | 144/150 (96.0%) | 422/450 (93.8%) |
| CF-Spatial | 98/150 (65.3%) | 829/1,350 (61.4%) |
| CF-Object | 65/150 (43.3%) | 485/1,350 (35.9%) |
| Negation, third set | 92/108 (85.2%) | 780/972 (80.2%) |

Counts expresados como episodios exitosos sobre el total de cada test. La columna seed empareja policy seed 0 con pointer seed 0; la columna pooled promedia tres policy seeds (y también tres pointer seeds en CF-Spatial, CF-Object y negación). Las instrucciones originales usan el primer puntero.

## Requisitos de hardware
- No se proporcionan requisitos de hardware en la información disponible.
- Tamaño de pesos: 7.2 GB en safetensors bf16; la inferencia requiere cargar 3.35B parámetros actualizados, por lo que se estima VRAM en el rango de una GPU de 16-24 GB para bf16 (estimación no confirmada por el autor).
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se indica compatibilidad con GPU de consumo en la información disponible; el despliegue documentado es mediante scripts Python con dependencias de π0.5 y LIBERO.
- Opciones de despliegue documentadas: servidor local `scripts/serve_pi05.py` con el checkpoint descargado vía HF CLI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se han incluido en la información proporcionada datos de modelos comparables (mismo tamaño o misma tarea). El propio modelo se compara consigo mismo en sus resultados agregados (seed 0 frente a pooled), pero no frente a otras arquitecturas VLA.

## Limitaciones y advertencias
- El simulador varía el objeto objetivo mientras el destino permanece fijo dentro de cada conjunto de test; esto limita la generalización de los resultados.
- Si el puntero marca el objeto equivocado, la política no tiene acceso independiente a la instrucción y fallará en consecuencia: la ejecución depende completamente del puntero externo.
- Requiere una cámara frontal calibrada.
- El prompt es fijo y en inglés; no se documenta comportamiento multilingüe ni con instrucciones variables.
- Riesgo de alucinación no evaluado en la información disponible; se trata de un modelo de acción motora, no generativo de texto.
- Licencia Gemma Terms of Use: restricciones de uso comercial sujetas a los términos de Google para Gemma, y el modelo deriva de pesos PaliGemma.
- Los assets del simulador y las demostraciones originales de robot se distribuyen por separado, lo que condiciona la reproducibilidad completa de los resultados.
- El modelo está etiquetado solo para inglés y sin datos sobre cuantización, tamaño de contexto ni parámetros activos; su uso en producción fuera del entorno LIBERO no está validado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pi05-libero
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Puntero base (para LIBERO-CF): https://huggingface.co/jinzijie-bupt/deixis-pointer-base
- Puntero de negación: https://huggingface.co/jinzijie-bupt/deixis-pointer-negation
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Checkpoint oficial OpenPI LIBERO: https://github.com/Physical-Intelligence/openpi/blob/main/examples/libero/README.md
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Artículo (citación BibTeX): Jin, Zhao, Huang, Tao, Xu, Shi, Zhang y Qiu (2026), "Deixis: Following Counterfactual Robot Instructions through Two Points", arXiv preprint
