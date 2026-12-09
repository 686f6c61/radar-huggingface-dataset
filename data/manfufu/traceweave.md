# Manfufu/TraceWeave

## Resumen

TraceWeave es un modelo de difusión en PyTorch de 16,8 millones de parámetros que genera trayectorias de ratón en 2D entre un punto de inicio y un punto final dados. No es un modelo de lenguaje: es un generador de coordenadas `N × 2` orientado a la síntesis de movimiento de puntero, desarrollado por el usuario Manfufu como reproducción independiente del método DMTG (Liu, Cui, Ge y Zhan, 2024), descrito en el paper arXiv:2410.18233. Los pesos son entrenados de novo por el autor del repositorio y no proceden del checkpoint original de los autores del paper.

El modelo resuelve un problema concreto: producir trayectorias de ratón con apariencia humana, controlando el número de puntos (32–256), la semilla aleatoria y la complejidad geométrica de la ruta mediante un ratio entre longitud de polilínea y distancia recta entre extremos. Esto resulta relevante para investigación en interacción persona-ordenador, generación de datos sintéticos de comportamiento y evaluación de sistemas anti-bot que dependen de la dinámica del puntero.

La arquitectura es un U-Net residual 1D con atención lineal en cada nivel y self-attention en el cuello de botella, condicionado por el paso de difusión y por un embedding de complejidad geométrica de 128 bins. El repositorio es pequeño (0,1 GB), se ejecuta en CPU y CUDA, y no es compatible con `transformers.AutoModel` ni con los pipelines genéricos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual 1D con atención lineal por nivel y self-attention en el cuello de botella; difusión con schedule coseno y predicción de epsilon |
| Parametros totales | 16.799.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada condicionada por inicio, fin, número de puntos (32–256), ratio de complejidad (1–64) y semilla |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos del modelo); la salida son coordenadas, no texto |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El backbone es un U-Net residual 1D con niveles de 64, 128, 256 y 512 canales y dos bloques residuales por nivel. La atención es lineal en cada nivel y self-attention en el cuello de botella. El condicionamiento combina el paso de difusión con un embedding de complejidad geométrica de 128 bins. El proceso de difusión usa schedule coseno, predicción de epsilon y 1.000 pasos de entrenamiento; el sampler por defecto es DDIM determinista de 50 pasos con proyección de extremos.

Las coordenadas se centran en el punto medio entre inicio y fin y se dividen por un sexto de la distancia entre extremos, sin rotación. Las máscaras de longitud distinguen puntos válidos de padding. El entrenamiento se realizó el 7 de diciembre de 2026 en una NVIDIA A100 de 40 GB en Modal, con AdamW, learning rate inicial 0,0002, batch de 256, BF16 y EMA. Duró 9.082,86 segundos y 119.954 actualizaciones, seleccionando los mejores pesos EMA por validación y deteniéndose por criterio de meseta. El sampler conserva la primera ruta del proceso inverso dentro de una tolerancia absoluta de ratio de 0,02; en caso contrario devuelve la más cercana encontrada, por lo que el ratio solicitado no está garantizado.

## Capacidades

- Generación de trayectorias de ratón 2D entre un inicio y un fin dados, con salida en array `N × 2` de coma flotante.
- Control del número de puntos generados en el rango 32–256.
- Control de complejidad geométrica mediante un ratio de 1 a 64 (longitud de polilínea dividida por distancia recta entre extremos).
- Reproducibilidad acotada al entorno software/dispositivo mediante semilla; una misma semilla no garantiza coordenadas idénticas entre CPU y CUDA.
- Proyección exacta de los extremos de inicio y fin en la trayectoria generada.
- Ejecución en CPU y en CUDA automáticamente si está disponible.
- Salida acompañada de metadatos JSON con ratio solicitado, ratio real, error y detalles de muestreo.
- No predice timestamps, estados de clic, tecleo, scroll, pausas ni jitter de reposo.
- No incluye encoder de capturas o vídeo ni funciona como política de streaming.

## Casos de uso

- Generación de datos sintéticos de interacción: producir trayectorias de puntero con apariencia humana para entrenar o aumentar datasets de modelos que clasifican comportamiento de usuario, controlando la complejidad de la ruta para cubrir distintos perfiles de movimiento.
- Evaluación de sistemas anti-bot: generar movimientos de ratón realistas para probar la robustez de detectores basados en dinámica del puntero, ajustando el ratio de complejidad para simular distintos niveles de naturalidad.
- Investigación en interacción persona-ordenador: estudiar cómo varía la percepción de humanidad de una trayectoria en función de su longitud relativa, usando el ratio como variable experimental controlada.
- Pruebas de interfaz y automatización: rellenar movimientos de puntero en pruebas end-to-end de aplicaciones de escritorio o web donde se requiere una ruta entre dos elementos con un número de muestras fijo.
- Docencia y reproducción científica: servir como implementación de referencia del método DMTG para cursos o trabajos que necesiten ejecutar el pipeline completo en una sola GPU o en CPU.
- Prototipado de animaciones de cursor: generar rutas con complejidad variable para previsualizar animaciones de puntero en demos o vídeos, teniendo en cuenta que el timing debe asignarse externamente.
- Análisis de sensibilidad del sampler: comparar trayectorias con distintas semillas y ratios para estudiar la variabilidad del DDIM de 50 pasos con proyección de extremos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada `TraceWeave` con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (16,8 M de parámetros, repo de 0,1 GB); no se especifica una cifra exacta en la información disponible.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento se realizó en una A100 de 40 GB, pero la inferencia no requiere esa clase de hardware.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con CUDA; también funciona en CPU.
- Opciones de despliegue: script `generate.py` incluido y clase `TrajectoryGenerator` del módulo `inference`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `transformers.AutoModel`.
- Latencia y throughput estimados: no disponibles; el sampler por defecto ejecuta 50 pasos DDIM y el autor indica que se puede ajustar `torch.set_num_threads` para rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TraceWeave | 16,8 M | Inicio, fin, 32–256 puntos, ratio 1–64, semilla | Trayectorias de ratón 2D | no disponible | Hugging Face (Manfufu/TraceWeave) |
| DMTG (checkpoint original de los autores) | no disponible | Método original descrito en arXiv:2410.18233 | Trayectorias de ratón 2D | no disponible | No disponible en los materiales usados para esta reproducción |
| Alternativas de generación de trayectorias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Son pesos de reproducción independiente, no el checkpoint de los autores del paper; la receta exacta de entrenamiento original no estaba disponible.
- No predice timestamps, estados de clic, tecleo, scroll, pausas ni jitter de reposo; cualquier timing debe asignarse externamente.
- No admite extremos idénticos, porque la normalización depende de la distancia entre extremos.
- Las coordenadas no se recortan a un rectángulo de pantalla.
- El ratio de complejidad solicitado es aproximado y no está garantizado; los metadatos informan del ratio real y del error.
- La reproducibilidad de la semilla está acotada al entorno software/dispositivo; CPU y CUDA pueden producir coordenadas distintas con la misma semilla.
- No es un modelo de lenguaje ni admite texto, visión o audio; los pipelines genéricos de Hugging Face no lo cargan.
- La licencia no está declarada, por lo que el uso comercial queda sin autorización explícita.
- Riesgo de sesgos: no hay información sobre la composición del dataset de entrenamiento ni sobre posibles sesgos en los patrones de movimiento aprendidos.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede generar trayectorias poco plausibles fuera de los rangos de ratio y número de puntos vistos en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Manfufu/TraceWeave
- Paper (abstract y PDF): https://arxiv.org/abs/2410.18233
- Versión HTML usada para la reproducción: https://arxiv.org/html/2410.18233v1
- DOI: https://doi.org/10.48550/arXiv.2410.18233
- Perfil del autor: https://huggingface.co/Manfufu
