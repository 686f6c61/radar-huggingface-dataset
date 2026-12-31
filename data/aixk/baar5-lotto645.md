# aixk/BAAR5-lotto645

## Resumen

BAAR5-lotto645 es un modelo de clasificación tabular en formato ONNX desarrollado por el usuario aixk, entrenado sobre el histórico completo del sorteo de lotería surcoreano 6/45 (1.256 sorteos, del 1 al 1256). El modelo produce probabilidades por número (salida de dimensión 88) mediante un ensamblado de árboles de decisión (819 árboles) cuantizado y exportado a ONNX, con un tamaño de fichero de 0,828 MB.

No es un modelo de lenguaje: la librería declarada es `onnx`, el pipeline es `tabular-classification` y los parámetros totales registrados en el Hub son 40.342, lo que lo sitúa en la categoría de modelos predictivos ligeros. Su relevancia es metodológica y de experimentación estadística: sirve como ejemplo reproducible de pipeline tabular con exportación ONNX y como caso de estudio sobre los límites del aprendizaje automático aplicado a procesos aleatorios independientes.

El propio autor advierte en la model card de que los sorteos de lotería 6/45 son independientes y uniformemente aleatorios, por lo que las predicciones no garantizan acertar y constituyen únicamente un experimento estadístico y de machine learning. El modelo está etiquetado para el idioma coreano (`ko`) y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de arboles de decision (819 arboles) exportado a ONNX con salida de dimension 88 |
| Parametros totales | 40.342 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (pesos ONNX; el autor reporta un error de paridad de 7,80e-08) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/lotto_ensemble.onnx`, 0,828 MB) y safetensors (tag declarado) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de árboles de decisión con 819 árboles, entrada de tamaño variable `N x 88` y salida de dimensión 88 (probabilidades por número). La exportación a ONNX mantiene una fidelidad numérica alta respecto al modelo original, con un error de paridad de 7,80e-08. Los pesos totales declarados en los metadatos del Hub suman 40.342 parámetros.

El entrenamiento se realizó sobre el histórico completo de 1.256 sorteos del Korea Lotto 6/45, procedente del dataset `aixk/kr-lotto645-dataset` también publicado por el autor. La evaluación se hizo sobre 181 sorteos de test. No se indica en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo tabular de este tipo. Tampoco se detallan la composición del dataset, el esquema exacto de las 88 características de entrada ni el procedimiento de validación.

## Capacidades

- Clasificación tabular: genera probabilidades por número a partir de un vector de características de dimensión `N x 88`.
- Predicción de combinaciones: el autor publica un Top-6 por probabilidad pura (`[4, 10, 18, 21, 23, 40]`) y cinco combinaciones equilibradas con restricciones de suma, paridad/imparidad y alto/bajo.
- Inferencia ligera en ONNX: el fichero de 0,828 MB permite ejecución en CPU sin GPU y despliegue en entornos embebidos.
- Reproducibilidad numérica: paridad con el modelo original verificada (7,80e-08).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es un modelo estrictamente tabular.
- Multilingüismo: no aplica; el etiquetado lingüístico es `ko` por el dominio de los datos, no por procesamiento de lenguaje.

## Casos de uso

- Experimentación estadística sobre aleatoriedad: usar el modelo como banco de pruebas para medir si un ensamblado de árboles encuentra señal en un proceso independiente y uniforme; los resultados del test (AUC 0,4739) permiten comparar con el rendimiento teórico aleatorio.
- Docencia de pipelines tabulares: el flujo dataset → ensamblado → exportación ONNX → verificación de paridad sirve como ejemplo completo y reproducible en cursos de machine learning aplicado.
- Despliegue de inferencia ONNX en CPU: integrar `lotto_ensemble.onnx` en aplicaciones ligeras (móvil, edge, servidores sin GPU) mediante el runtime de ONNX, con un peso de menos de 1 MB.
- Análisis de calibración de probabilidades: comparar la LogLoss obtenida (0,39304) frente a la teórica (0,39267) para estudiar el comportamiento de un ensamblado en problemas de clasificación multiclase con clases casi uniformes.
- Generación de combinaciones con restricciones: aplicar las cinco combinaciones equilibradas (suma, ratio par/impar, ratio alto/bajo) como ejemplo de post-procesado con restricciones sobre la salida del modelo.
- Auditoría de buenas prácticas en model cards: el modelo incluye una advertencia explícita sobre la naturaleza aleatoria del sorteo, útil como referencia de documentación responsable para modelos predictivos de bajo valor predictivo.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el conjunto de test de 181 sorteos:

| Metrica | Modelo | Referencia teorica |
|---|---|---|
| AUC | 0,4739 | 0,5000 (aleatorio) |
| LogLoss | 0,39304 | 0,39267 |
| Acierto medio @6 | 0,729 | 0,800 |
| Tasa de 3+ aciertos | 1,66 % | 2,24 % |

El AUC inferior a 0,5 y la LogLoss prácticamente idéntica a la teórica indican que el modelo no supera al azar, en línea con la naturaleza independiente y uniforme de los sorteos. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible como dato del autor; por el tamaño del fichero (0,828 MB) y los 40.342 parámetros, la inferencia cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- GPU de consumo: irrelevante para este modelo; no hay ventaja medible frente a CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en aplicaciones Python/JS/C# mediante los bindings oficiales de ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ensamblados tabulares para predicción de lotería 6/45).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAAR5-lotto645 | 40.342 | No aplica | AUC 0,4739 (test, 181 sorteos) | MIT | Hugging Face (`aixk/BAAR5-lotto645`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte de que los sorteos de lotería 6/45 son independientes y uniformemente aleatorios; las predicciones no garantizan aciertos y son solo un experimento estadístico.
- El rendimiento en test (AUC 0,4739) está por debajo del azar, por lo que el modelo no debe usarse para decisiones con expectativa económica.
- Riesgo de sobreajuste al histórico: el entrenamiento cubre 1.256 sorteos y la evaluación 181, sin detalle del esquema de validación ni de la separación temporal.
- Sesgos conocidos: no disponibles en la información proporcionada; el dominio está limitado a una única lotería y un único país.
- Limitaciones de idioma: el etiquetado `ko` refleja el origen de los datos; no hay procesamiento de lenguaje natural implicado.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; aun así, el uso comercial para apuestas conllevaría además las restricciones legales de cada jurisdicción.
- Advertencia para producción: no integrar como componente de sistemas de recomendación de apuestas sin revisión legal y sin comunicación explícita de que el resultado es aleatorio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aixk/BAAR5-lotto645
- Dataset asociado: https://huggingface.co/datasets/aixk/kr-lotto645-dataset
- Fichero ONNX: `onnx/lotto_ensemble.onnx` (dentro del repositorio del modelo)
