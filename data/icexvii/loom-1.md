# IceXVII/Loom-1

## Resumen

Loom-1 es el primer prototipo público del proyecto de investigación Vortex, desarrollado por el autor independiente IceXVII. No es un transformer convencional: implementa una arquitectura recurrente con estado activo ("focus"), matrices de memoria rápida escribibles por conversación y parámetros compartidos entrenados desde cero. El modelo tiene 158,5 millones de parámetros (154,3 millones según la model card) y está entrenado exclusivamente en chino.

El problema que aborda es el del aprendizaje continuo: si un modelo puede retener un hecho recién observado después de reiniciar el estado activo que usó para procesarlo. Vortex separa el estado activo (reseteable mediante el comando de foco) de las matrices de memoria rápida (persistentes), lo que permite estudiar experimentalmente la contribución de cada componente a una respuesta posterior.

Es relevante ahora como pieza de investigación, no como modelo de producción: se trata de un prototipo que genera respuestas cortas en chino pero comete errores factuales y aritméticos básicos, se repite y a veces guarda silencio. Su interés radica en la arquitectura (memoria rápida tipo fast-weights, núcleo recurrente con ticks internos, consolidación de memoria lenta) y en la licencia estrictamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vortex: encoder de 4 capas, núcleo recurrente de 8 bloques reutilizados en ticks, memoria rápida por stream, decoder de 4 capas |
| Parametros totales | 158.527.021 (safetensors); 154.332.722 según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (estado activo de 16 slots × 1.024 dimensiones; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | chino (zh) |
| Licencia | research-use-only (other) |
| Formato de pesos | SafeTensors (FP32), PyTorch |

## Arquitectura y entrenamiento

Vortex se organiza en cuatro etapas. Un encoder de 4 capas y anchura 512 convierte una observación en elementos contextuales; un error de predicción impulsa actualizaciones de las fast weights por stream y un mecanismo de competición enruta información al foco activo. El foco (16 slots × 1.024 dimensiones) evoluciona a través de 8 bloques recurrentes con 16 cabezas de atención y anchura feed-forward de 4.096, reutilizados en ticks internos; cada tick recupera información con claves aprendidas y compuertas de novedad y estabilidad escriben del foco a la memoria. Una cabeza de parada aprendida dispara una respuesta corta y 8 queries aprendidas leen el foco mediante una única operación de cross-attention que alimenta al decoder; los tokens de entrada originales no tienen camino directo al decoder. La respuesta emitida regresa como observación auto-marcada y una rutina opcional de consolidación por sesión propone actualizaciones a la matriz de memoria lenta, probándolas contra ejemplos protegidos.

La memoria rápida consiste en 4 matrices de 1.024 × 1.024 por stream con estadísticas de Gram inversa separadas. El vocabulario es de 16.384 entradas con embeddings atados y fallback de bytes UTF-8. El entrenamiento partió de inicialización aleatoria, sin pesos preentrenados: primero pretraining de lenguaje y después entrenamiento conjunto en predicción de siguiente bloque, recall, ejemplos contrastivos, correcciones y temporización de respuestas, con pools de estado persistentes, segmentos cortos diferenciables, proyección de gradientes y validación con rollback. Se usaron 3 × NVIDIA GeForce RTX 5090 ejecutando experimentos independientes; el release contiene un único checkpoint seleccionado.

## Capacidades

- Generación de texto corto en chino.
- Retención de hechos observados mediante el comando `:observe`, que almacena una observación sin pedir respuesta.
- Reset de foco con `:focus`, que preserva las fast weights y el historial de direccionamiento.
- Lectura del estado interno por cross-attention para producir respuestas.
- Consolidación opcional de memoria lenta por sesión con validación contra ejemplos protegidos.
- No dispone de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad monolingüe: solo chino.

## Casos de uso

- Investigación en aprendizaje continuo: reproducir el experimento de observar un hecho, reiniciar el foco y comprobar si la respuesta se mantiene, aislando la contribución de las fast weights frente al estado activo.
- Estudio de arquitecturas alternativas al transformer: comparar el comportamiento de bloques recurrentes reutilizados en ticks frente a atención completa en tareas de recall sintético.
- Análisis de mecanismos de memoria escribible: usar las matrices de memoria rápida y las compuertas de novedad/estabilidad como banco de pruebas para políticas de escritura y consolidación.
- Docencia e investigación académica sobre fast-weights: el runtime PyTorch incluido y el CLI permiten inspeccionar el flujo encoder → foco → decoder sin infraestructura externa.
- Reproducción de experimentos en hardware de consumo: el checkpoint FP32 de 0,6 GB cabe en CPU y en GPU de consumo, lo que facilita réplicas de bajo coste.
- Evaluación de limitaciones de modelos pequeños en chino: sirve como línea base negativa para medir errores factuales, repetición y silencios en generación corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cualitativamente errores factuales y aritméticos básicos, repetición de texto y respuestas vacías, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP32 ocupa aproximadamente 0,6 GB; la inferencia completa con estado y memoria rápida requiere un margen adicional no cuantificado en la información disponible.
- GPU: entrenado en 3 × RTX 5090; para inferencia el autor indica `--device cuda` en una GPU compatible, sin modelo mínimo especificado.
- Cabe en GPU de consumo: sí, por tamaño de pesos (0,6 GB), aunque no se detalla el consumo real de memoria en ejecución.
- Despliegue: solo mediante el runtime PyTorch incluido en el repositorio (`src/chat.py`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada exige el loader incluido.
- Latencia y throughput: no disponibles. La model card advierte que las salidas pueden variar según hardware y precisión numérica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-1 | 158,5 M | no disponible | Vortex (recurrente + fast-weights) | research-use-only | Hugging Face, runtime propio |
| MiniMind (referencia de datos) | no disponible | no disponible | transformer | no disponible | no disponible |
| TinyStories-Zh (referencia de datos) | no disponible | no disponible | transformer | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones suficientes de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor lo describe como research preview con errores factuales y aritméticos básicos.
- Repetición de texto y respuestas vacías observadas en las demostraciones de la model card.
- El ejemplo de retención de un hecho "no establece retención general a largo plazo", según el autor.
- Monolingüe en chino; no hay soporte de otros idiomas.
- Licencia research-use-only: restringe el uso comercial; consultar LICENSE.md.
- Arquitectura personalizada: no es compatible con ecosistemas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Sin datos publicados de sesgos, benchmarks ni evaluaciones de seguridad.
- Salidas sensibles a hardware y precisión numérica.
- Entrenado parcialmente con textos sintéticos o traducidos, lo que puede afectar a la calidad y naturalidad del chino generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IceXVII/Loom-1
- Edición en chino del README: https://huggingface.co/IceXVII/Loom-1/blob/main/README_zh.md
- Código de inferencia: https://huggingface.co/IceXVII/Loom-1/blob/main/src/chat.py
- Licencia: https://huggingface.co/IceXVII/Loom-1/blob/main/LICENSE.md
- Dataset MiniMind: https://huggingface.co/datasets/jingyaogong/minimind_dataset
- Dataset BELLE: https://huggingface.co/datasets/BelleGroup/train_0.5M_CN
- Dataset TinyStories-Zh: https://huggingface.co/datasets/RobinChen2001/TinyStories-Zh-2M
