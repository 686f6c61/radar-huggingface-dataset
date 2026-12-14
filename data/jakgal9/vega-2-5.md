# Jakgal9/Vega-2.5

## Resumen

Vega 2.5 es una política de imitación basada en ACT (Action Chunking with Transformers) desarrollada por Jakgal9 para el brazo izquierdo del robot ALOHA 2 en simulación MuJoCo. Resuelve una tarea concreta de manipulación: un clasificador de formas en el que el robot debe recoger un bloque aleatorio (círculo, cuadrado o rectángulo) y encajarlo en la ranura correspondiente, con una holgura de 3,5 mm entre pieza y orificio. Es un proyecto de fin de asignatura de IA en robótica (UAM, 2026) y se publica en Hugging Face dentro de la librería LeRobot.

El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. No es un modelo de lenguaje: su entrada son dos imágenes de 128×128 (cámara frontal y de muñeca) más un vector de estado de 7 valores, y su salida es una secuencia de acciones de 7 valores (6 articulaciones más pinza). Es relevante como ejemplo reproducible de extremo a extremo de entrenamiento de políticas ACT con LeRobot sobre hardware de consumo (RTX 5060 Laptop de 8 GB) y de evaluación sistemática con múltiples semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE; ResNet18 como backbone visual |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de acciones de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue la implementación por defecto de ACT en LeRobot 0.6.1: backbone ResNet18 preentrenado en ImageNet, dimensión de modelo 512, 8 cabezas de atención, FFN de 3200, encoder de 4 capas y decoder de 1 capa, con un chunk de 100 acciones y una CVAE con latente de 32 dimensiones y peso KL de 10. La entrada combina el estado de 7 valores con las dos imágenes de 128×128 (frontal y de muñeca); la acción predicha son posiciones objetivo de las articulaciones.

El entrenamiento usó 250 episodios (80.000 fotogramas a 30 fps) del mismo conjunto que Vega 2.0, con 150.000 pasos de optimización (batch 16, aproximadamente 30 épocas) sobre una RTX 5060 Laptop de 8 GB. Optimizador AdamW con learning rate 1e-5 (también en el backbone), weight decay 1e-4 y grad clip 10. Vega 2.5 es el mejor checkpoint de ese entrenamiento extendido. La variante Lens aplica temporal ensembling con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1` sobre los mismos pesos.

## Capacidades

- Control robótico de manipulación: agarre y encaje de bloques en ranuras con tolerancia de 3,5 mm.
- Política de imitación entrenada por aprendizaje por imitación (behavior cloning) sobre demostraciones, no por refuerzo.
- Predicción de chunks de 100 acciones a partir de observaciones visuales y propioceptivas.
- Entrada multimodal: dos cámaras RGB de 128×128 más estado de 7 dimensiones.
- Salida de posiciones objetivo para 6 articulaciones y pinza.
- Modo de inferencia con temporal ensembling (variante Lens) para suavizar la ejecución.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso

- Clasificación de formas en simulación MuJoCo: el modelo ejecuta la tarea completa de recoger un bloque aleatorio y encajarlo en su ranura, con una tasa de éxito del 73 % medida sobre 60 episodios.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT, aumentos de datos o estrategias de ensamblado temporal sobre una tarea con tolerancia milimétrica.
- Evaluación de técnicas de ensamblado temporal: la pareja Vega 2.5 / Vega 2.5 Lens permite medir el efecto del temporal ensembling (73 % frente a 70 %) con los mismos pesos.
- Benchmark de manipulación de precisión: la holgura de 3,5 mm convierte la tarea en un test exigente para políticas de control fino entrenadas con datos limitados.
- Prototipado de pipelines LeRobot: el modelo se carga con `ACTPolicy.from_pretrained("Jakgal9/Vega-2.5")` e incluye estadísticas de normalización en los ficheros de preprocesador y postprocesador, lo que facilita integrarlo en flujos de entrenamiento y despliegue existentes.
- Docencia y proyectos académicos: el repositorio documenta datos, hiperparámetros, hardware y resultados por semilla, lo que lo hace útil como ejemplo completo de un proyecto de robótica con IA.
- Análisis de fallos por forma: los resultados desglosados (círculo 21/23, cuadrado 12/21, rectángulo 11/16) permiten estudiar qué geometrías son más difíciles para la política.

## Benchmarks y rendimiento

Tasa de éxito en la tarea de clasificación de formas (bloque encajado en la ranura correcta), 30 episodios por semilla:

| Variante | Semilla 1000 | Semilla 2000 | Total |
|---|---|---|---|
| Vega 2.5 | 25/30 | 19/30 | 44/60 (73 %) |
| Vega 2.5 con temporal ensembling (Lens) | 22/30 | 20/30 | 42/60 (70 %) |

Desglose por forma en Vega 2.5: círculo 21/23, cuadrado 12/21, rectángulo 11/16. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en safetensors y el modelo tiene 51,7 M de parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una RTX 5060 Laptop de 8 GB, lo que indica que el entrenamiento completo cabe en 8 GB de VRAM.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento declarado (8 GB).
- Opciones de despliegue: LeRobot 0.6.1 con `ACTPolicy.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Resultado | Licencia |
|---|---|---|---|---|
| Vega 2.5 | 51,7 M | Clasificador de formas ALOHA 2 (MuJoCo) | 44/60 (73 %) | no disponible |
| Vega 2.5 Lens | 51,7 M (mismos pesos) | Igual, con temporal ensembling | 42/60 (70 %) | no disponible |
| Vega 2.0 | no disponible | Igual, entrenamiento más corto | no disponible | no disponible |
| Luna 1.0 | no disponible | Primer modelo de la familia | no disponible | no disponible |
| Ikar 2.6 | no disponible | Ejemplo de sobreajuste | no disponible | no disponible |
| Polaris 3.0 | no disponible | Modelo final de la familia | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre permisos de uso comercial o redistribución.
- Entrenado únicamente para el brazo izquierdo de ALOHA 2 en simulación MuJoCo; no hay evidencia de transferencia a robot real.
- Evaluación limitada a 60 episodios en dos semillas; la diferencia entre 73 % y 70 % con temporal ensembling está dentro de lo que puede explicar el ruido de muestreo.
- Rendimiento desigual por geometría: el cuadrado (12/21) y el rectángulo (11/16) son claramente más difíciles que el círculo (21/23).
- Entrenado con 250 episodios y 80.000 fotogramas; la generalización a posiciones, iluminación o cámaras distintas no está documentada.
- Sin cuantizaciones publicadas ni datos de latencia, lo que dificulta estimar requisitos de despliegue en tiempo real.
- La model card está redactada en polaco; no hay documentación en castellano ni en inglés.
- Riesgo de sobreajuste documentado en la propia familia de modelos (Ikar 2.6 se presenta como ejemplo de ello).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakgal9/Vega-2.5
- Vega 2.5 Lens: https://huggingface.co/Jakgal9/Vega-2.5-Lens
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.0 Lens: https://huggingface.co/Jakgal9/Vega-2.0-Lens
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Luna 1.0 Lens: https://huggingface.co/Jakgal9/Luna-1.0-Lens
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
