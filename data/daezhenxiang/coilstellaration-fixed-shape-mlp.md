# daezhenxiang/coilstellaration-fixed-shape-mlp

## Resumen

CoilStellaration fixed-shape MLP es un modelo neuronal de tipo perceptrón multicapa (MLP) desarrollado por el usuario de Hugging Face daezhenxiang, orientado al diseño de bobinas de confinamiento magnético para reactores de fusión por confinamiento estelar (stellarators). El modelo actúa como un baseline de regresión: dado un conjunto de coeficientes de Fourier que describen una superficie de plasma (boundary) junto con métricas de requisitos y parámetros geométricos del dispositivo, predice directamente la geometría de las cinco bobinas únicas necesarias y sus corrientes eléctricas. No es un modelo de lenguaje ni un transformer: es una red densa de 954.598 parámetros entrenada exclusivamente sobre el split público de entrenamiento del benchmark CoilStellaration.

La relevancia del modelo es metodológica más que de producto: sirve como referencia reproducible para la pista `fixed_shape` (NFP = 3, 5 bobinas por medio período) del benchmark CoilStellaration, un espacio de evaluación gestionado por Proxima Fusion. Al publicarse como ONNX (3,66 MiB) y con licencia MIT, permite a la comunidad de fusión computacional y a investigadores de ML científico comparar aproximaciones de diseño inverso de bobinas sin necesidad de reentrenar desde cero. El modelo se produjo como parte de un informe de curso titulado *从磁面到线圈：可控核聚变商业化背景下的仿星器智能设计与评分*.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP denso (94 → 512 → 512 → 512 → 512 → 230) |
| Parámetros totales | 954.598 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de regresión) |
| Tipos de cuantización | no disponible (exportado en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (3,66 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa de cinco capas densas con dimensiones 94 → 512 → 512 → 512 → 512 → 230 y un total de 954.598 parámetros. La entrada de 94 dimensiones combina los coeficientes de Fourier de la frontera del plasma (5 × 9), cuatro métricas de requisitos, el número de períodos de campo y el número de bobinas. La salida de 230 dimensiones codifica las cinco bobinas únicas en representación de Fourier de séptimo orden junto con sus corrientes. La pista corresponde a `fixed_shape` con NFP = 3 y 5 bobinas por medio período.

El entrenamiento se realizó únicamente con el split público de entrenamiento de CoilStellaration (revisión `f505cc890`, filas de ML-baseline) y fronteras de ConStellaration (revisión `3346beff`), sin usar datos de evaluación oficiales para entrenamiento, ajuste ni selección de checkpoint. Se emplearon 44.043 filas de entrenamiento con una división de validación del 5 % disjunta por frontera, 4.000 pasos de optimizador y el mejor checkpoint de validación en el paso 2.000. No se documentan técnicas de RLHF, DPO ni innovaciones como decodificación especulativa, dado que el modelo no genera texto.

## Capacidades

- Regresión directa de geometría de bobinas: predice cinco bobinas únicas en representación de Fourier de séptimo orden a partir de la frontera del plasma.
- Predicción de corrientes de bobina asociadas a cada geometría generada.
- Condicionamiento por métricas de requisitos y parámetros discretos del dispositivo (número de períodos de campo, número de bobinas).
- Diseño inverso en la pista `fixed_shape` (NFP = 3, 5 bobinas por medio período).
- Inferencia exportada a ONNX para despliegue ligero.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (no es un modelo de lenguaje).

## Casos de uso

- Baseline de referencia en el benchmark CoilStellaration: se usa para comparar nuevos métodos de diseño inverso de bobinas contra un punto de partida reproducible y de bajo coste computacional.
- Exploración rápida de espacio de diseño: al ser un MLP de menos de un millón de parámetros en ONNX, permite evaluar miles de configuraciones de frontera en segundos en CPU para filtrar candidatos antes de simulaciones magnetohidrodinámicas costosas.
- Inicialización de optimizadores de bobinas: las predicciones del modelo pueden servir como punto de partida para optimización numérica posterior (por ejemplo, descenso de gradiente sobre un objetivo de campo magnético).
- Prototipado educativo en fusión computacional: el modelo y su código de entrenamiento permiten reproducir un pipeline completo de ML científico aplicado a stellarators en un curso o laboratorio.
- Integración en pipelines de evaluación automatizada: el formato ONNX facilita su inclusión en servicios de scoring que consuman fronteras de plasma y devuelvan geometrías de bobina candidatas.
- Estudio de sensibilidad de requisitos: al condicionar por cuatro métricas de requisitos, permite analizar cómo varía la geometría de bobina predicha al modificar dichas métricas dentro del rango de entrenamiento.
- Comparación de arquitecturas: sirve como línea base MLP frente a enfoques más complejos (GNN, transformers, optimización directa) en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación oficial se ejecuta externamente en el espacio CoilStellaration benchmark de Proxima Fusion, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en ONNX (3,66 MiB) más el overhead del runtime; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier tarjeta con soporte ONNX Runtime (GTX 1050, RTX 3060, RTX 4090, A100, H100) funciona sin limitaciones de memoria.
- Cabe en GPU consumer: sí, en todas, y también en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (954.598 parámetros) se espera latencia de milisegundos o inferior por inferencia en CPU, pero no se ha publicado una medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilStellaration fixed-shape MLP (este) | 954.598 | no aplica | no disponible | MIT | ONNX en Hugging Face |
| Otros baselines de CoilStellaration | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos de diseño de bobinas basados en optimización directa | no aplica | no aplica | no disponible | variable | no disponible |

No se dispone de información sobre modelos comparables concretos en la documentación proporcionada; la comparativa queda limitada a la categoría general de baselines del benchmark CoilStellaration.

## Limitaciones y advertencias

- Modelo de regresión específico para la pista `fixed_shape` (NFP = 3, 5 bobinas por medio período); no generaliza a otras configuraciones sin reentrenamiento.
- Entrenado solo con 44.043 filas del split público; el rendimiento fuera de la distribución de fronteras de ConStellaration no está caracterizado.
- No se han publicado métricas de evaluación oficiales en la información disponible, por lo que no es posible afirmar su calidad frente a otros baselines.
- Sesgos conocidos: no documentados; al ser un modelo de regresión sobre datos de simulación, hereda los sesgos de la distribución del dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones físicamente inválidas (geometrías de bobina no realizables o corrientes fuera de rango) fuera del dominio de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat para producción: el modelo se produjo como parte de un informe de curso y no ha pasado por un proceso de validación industrial; para uso en diseño real de stellarators debe combinarse con verificación física y optimización posterior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/daezhenxiang/coilstellaration-fixed-shape-mlp
- CoilStellaration benchmark Space: https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Repositorio CoilStellaration (referencia de revisión `f505cc890`): no disponible como URL directa en la información proporcionada
- Repositorio ConStellaration (referencia de revisión `3346beff`): no disponible como URL directa en la información proporcionada
