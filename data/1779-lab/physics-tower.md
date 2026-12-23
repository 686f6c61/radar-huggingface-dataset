# 1779-lab/physics-tower

## Resumen

Physics Tower es un transformer para pronóstico de series temporales industriales desarrollado por 1779-lab. Su propósito es predecir los valores futuros de los sensores de una máquina a partir de su histórico reciente y de los comandos planificados para ella, lo que permite tanto hacer pronósticos como responder preguntas contrafactuales del tipo "qué pasaría si" sobre un comando. El modelo tiene 30 millones de parámetros en su tamaño por defecto, con una ventana de entrada de 256 pasos y un horizonte de predicción de 96 pasos.

La relevancia de este modelo radica en su enfoque específico para entornos industriales: cada máquina puede aportar su propia lista de sensores y comandos, y el modelo produce nueve cuantiles (del 10 % al 90 %) por sensor y paso futuro, lo que proporciona una estimación de incertidumbre calibrada. Además, el error de pronóstico puede emplearse como señal de fallo. No obstante, el repositorio de Hugging Face no contiene pesos entrenados ni datos de entrenamiento: es una copia de un repositorio de GitHub con código de investigación, scripts de entrenamiento y pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques alternos (atención a lo largo de los parches de una señal y atención entre señales de un parche) |
| Parametros totales | 30 millones (tamaño por defecto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 pasos de entrada; horizonte de predicción de 96 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | no disponible (sin licencia elegida; todos los derechos reservados) |
| Formato de pesos | PyTorch (`weights.pt` generado al entrenar; el repositorio no incluye pesos entrenados) |

## Arquitectura y entrenamiento

Physics Tower es un transformer diseñado específicamente para señales industriales. Cada señal se normaliza con su propia media y desviación, y la ventana de 256 pasos se divide en parches de 16 pasos; cada parche de una señal constituye un token. Cada token incorpora además el nivel, el nombre, el rol (objetivo, observado o control) y la duración del paso de su señal. Los bloques de atención alternan entre atención a lo largo de los parches de una misma señal y atención entre las señales de un mismo parche, lo que captura tanto la dinámica temporal como las correlaciones entre sensores. Una cabeza lineal produce nueve cuantiles que no pueden cruzarse.

El preentrenamiento oculta todos los valores futuros de los sensores y el 15 % de los parches pasados; opcionalmente, con `--channel-mask-share`, oculta un sensor completo en algunas ventanas. La función de pérdida es la pinball loss sobre los valores ocultos. Existe una segunda pérdida opcional (inspirada en LeJEPA) que predice los estados ocultos del propio modelo. El diseño se apoya en Chronos-2 para la atención entre señales y en LeJEPA para la pérdida opcional. El repositorio incluye el script de entrenamiento, pero no pesos entrenados ni datos de entrenamiento.

## Capacidades

- Pronóstico de series temporales multivariante con horizonte de 96 pasos y ventana de entrada de 256 pasos.
- Predicción probabilística mediante nueve cuantiles (del 10 % al 90 %) por sensor y paso futuro.
- Soporte de señales con roles diferenciados: objetivo (target), observado (observed) y control (control).
- Preguntas contrafactuales ("what-if") sobre comandos: basta modificar los valores futuros de un comando y volver a pronosticar.
- Detección de fallos a partir del error de pronóstico (el código de puntuación no está incluido).
- Adaptación a máquinas concretas: cada máquina puede aportar su propia lista de sensores y comandos.
- Manejo de huecos en los datos mediante valores NaN.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Mantenimiento predictivo industrial: entrenando solo con operación sana, el error de pronóstico de los sensores puede usarse como señal de anomalía o fallo, lo que permite detectar desviaciones antes de que se produzca una avería.
- Optimización de consignas de control: gracias a las preguntas contrafactuales, se pueden simular distintos valores futuros de un comando (por ejemplo, encender o apagar un compresor) y comparar los pronósticos de los sensores objetivo para elegir la consigna más adecuada.
- Monitorización de procesos en tiempo real: con ventanas de 256 pasos y predicciones a 96 pasos, el modelo puede integrarse en un pipeline de supervisión que anticipe la evolución de presión, corriente o temperatura.
- Planificación de producción con incertidumbre: los nueve cuantiles permiten construir intervalos de confianza sobre las variables críticas y alimentar sistemas de decisión que necesiten estimaciones probabilísticas.
- Gemelos digitales de maquinaria: al aceptar listas de sensores y comandos específicas por máquina, el modelo puede instanciarse para distintos equipos y servir como componente de predicción en un gemelo digital.
- Análisis de escenarios de carga: modificando los comandos planificados se pueden evaluar escenarios de demanda o de carga antes de ejecutarlos, reduciendo el riesgo operativo.
- Investigación en pronóstico de series temporales: el repositorio incluye código de entrenamiento y pruebas, lo que facilita reproducir experimentos y adaptar la arquitectura a nuevos dominios industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 30 millones de parámetros en precisión completa (FP32) el modelo ocupa aproximadamente 120 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el repositorio indica que las pruebas y una ejecución pequeña funcionan sin GPU (CPU).
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (30 M de parámetros).
- Opciones de despliegue: el repositorio proporciona carga y pronóstico mediante `LpmForecaster` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Physics Tower | 30 M (por defecto) | 256 pasos de entrada, 96 de salida | Transformer para sensores y comandos industriales, 9 cuantiles | Sin licencia (todos los derechos reservados) | Código en GitHub; sin pesos entrenados en HF |
| Chronos-2 | no disponible | no disponible | Pronóstico de series temporales con atención entre señales (base del diseño) | no disponible | no disponible |
| LeJEPA | no disponible | no disponible | Aprendizaje auto-supervisado (base de la pérdida opcional) | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos entrenados ni datos de entrenamiento; es código de investigación y requiere entrenamiento propio.
- La licencia no está elegida: hasta que se añada un archivo de licencia, todos los derechos están reservados, lo que impide el uso comercial sin autorización expresa.
- El entrenador lee solo las primeras 16 señales (sensores antes que comandos) y descarta el resto sin aviso; para máquinas más grandes hay que ajustar `--max-series`.
- Las épocas necesitan al menos 352 pasos en los tamaños por defecto.
- El código de puntuación para detección de fallos a partir del error de pronóstico no está incluido.
- El estado del proyecto es "research code", sin garantías de estabilidad para producción.
- No se han publicado resultados de benchmarks que permitan evaluar su rendimiento frente a alternativas.
- No hay información sobre sesgos, idiomas ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/1779-lab/physics-tower
- Repositorio GitHub: https://github.com/celesnity/physics-tower
- Chronos-2 (paper): https://arxiv.org/abs/2510.15821
- LeJEPA (paper): https://arxiv.org/abs/2511.08544
- Archivo de modelo: https://huggingface.co/1779-lab/physics-tower/blob/main/model.py (referenciado en la model card como `physics_tower/model.py`)
