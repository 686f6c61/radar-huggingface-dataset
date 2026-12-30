# eng7mi/ai-sports-coach-model

## Resumen

ai-sports-coach-model es un clasificador de secuencias temporales basado en una GRU desarrollado por eng7mi (Abdulaziz Mohammed Alqudimi) dentro del proyecto Alqudimi AI Vision Suite. No procesa vídeo ni imágenes directamente: toma ventanas de 32 fotogramas con 7 características cinemáticas por fotograma, extraídas previamente con MediaPipe Pose (33 puntos), y clasifica cada ventana en una de seis clases de ejercicio (squat, pushup, jumping_jack, lunge, bicep_curl, other). Sobre esa clasificación se construye un contador de repeticiones con máquina de estados y umbrales de histéresis, junto con retroalimentación de desempeño en árabe.

El modelo es extremadamente pequeño (14.406 parámetros, muy por debajo de la presupuesto de 1,5 M declarada por el autor) y está pensado para inferencia en tiempo real en el dispositivo: la exportación ONNX (opset 17, batch dinámico) reporta una latencia media de 0,049 ms por ventana en CPU. Se distribuye con pesos PyTorch y ONNX, licencia MIT, y soporte declarado de árabe e inglés en las etiquetas de idioma del repositorio.

Su relevancia radica en ser un ejemplo de pipeline completo y reproducible (generación sintética de datos, entrenamiento determinista con semilla 42, exportación ONNX y evaluación) para coaching deportivo doméstico de bajo coste. Ahora bien, las métricas perfectas (100 % de accuracy y macro-F1) se han medido exclusivamente sobre datos generados sintéticamente, por lo que deben interpretarse como una validación del pipeline y no como evidencia de rendimiento sobre personas reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRU(64) seguida de capa lineal (clasificador de secuencias temporales) |
| Parámetros totales | 14.406 (presupuesto declarado ≤ 1,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 32 fotogramas × 7 características por fotograma (entrada `(32, 7)`) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Ar, en (etiquetas del repositorio; las clases y la retroalimentación descrita son en árabe) |
| Licencia | MIT (código y pesos); datos sintéticos asociados bajo CC BY 4.0 |
| Formato de pesos | `model.pt` (PyTorch) y `model.onnx` (ONNX opset 17, batch dinámico) |

Otros artefactos del repositorio: `labels.json` (clases en el orden de los logits) y `config.json` (nombres de características, umbrales de conteo de repeticiones, umbrales de reglas de desempeño, medias de compensación y ajustes de entrenamiento). El repositorio ocupa 0,0 GB y no declara pipeline de Hugging Face.

## Arquitectura y entrenamiento

La arquitectura es una GRU de 64 unidades ocultas seguida de una capa lineal que produce logits para 6 clases: squat, pushup, jumping_jack, lunge, bicep_curl y other. La entrada por fotograma son 7 características cinemáticas: ángulos de cadera, rodilla, tobillo, hombro y codo, una bandera "muñeca por encima de la cabeza" y la relación nariz-cadera. La normalización (center/scale) está integrada en el propio grafo del modelo y registrada en `config.json`, de modo que el consumidor no debe reescalar manualmente. El modelo no realiza detección de pose: el pipeline completo es MediaPipe Pose (33 puntos) → extracción de características → clasificación de ventana → conteo de repeticiones mediante máquina de estados con histéresis sobre el ángulo inicial del ejercicio → sugerencias de desempeño en árabe, calibrables por usuario mediante un fichero JSON.

Los datos de entrenamiento son completamente generativos: un generador cinemático con motor bidimensional de cinemática directa produce 60 personas sintéticas × 840 secuencias por clase, hasta 5.040 secuencias de entre 32 y 96 fotogramas, con ruido gaussiano en los ángulos y oclusión proyectada por persona. El particionado es por clústeres de personas (36/12/12), de forma que el conjunto de test (1.008 secuencias) corresponde a personas nunca vistas en entrenamiento. El entrenamiento es determinista (semilla 42), duró 20,0 segundos, 28 épocas, con parada temprana basada en macro-F1 de validación. No se menciona RLHF, DPO ni ajuste por preferencias. La equivalencia numérica entre la exportación PyTorch y ONNX se midió con una diferencia máxima de 9,54e-07 (objetivo ≤ 1e-3).

## Capacidades

- Clasificación de secuencias temporales de movimiento en 6 clases de ejercicio (squat, pushup, jumping_jack, lunge, bicep_curl, other).
- Conteo de repeticiones mediante máquina de estados con umbrales de histéresis sobre el ángulo inicial del ejercicio.
- Retroalimentación de desempeño en árabe (profundidad de la sentadilla, alineación del cuerpo, ritmo, etc.), calibrable por usuario con un fichero JSON.
- Entrada basada en características cinemáticas extraídas con MediaPipe Pose; el modelo no procesa imagen ni vídeo de forma directa.
- Inferencia muy ligera: 0,049 ms por ventana en ONNX sobre CPU y batch dinámico, apta para ejecución en tiempo real en el dispositivo.
- Exportación dual PyTorch/ONNX con paridad numérica verificada (9,54e-07).
- Capacidades declaradas por las etiquetas del repositorio: reconocimiento de ejercicios, estimación de pose (a nivel de pipeline), conteo de repeticiones y series temporales.
- No soporta tool calling, function calling, razonamiento multi-paso, visión nativa, audio ni modo de pensamiento.

## Casos de uso

- Entrenamiento doméstico en tiempo real: cámara web → MediaPipe Pose → ventana de 32 fotogramas → clasificador → contador de repeticiones con histéresis. La latencia de 0,049 ms por ventana deja todo el presupuesto de cómputo al extractor de pose y permite procesar 30 fps sin esfuerzo en CPU.
- Aplicaciones móviles o de escritorio sin GPU: el modelo tiene 14.406 parámetros y un fichero ONNX de tamaño mínimo, por lo que se ejecuta con `onnxruntime` en CPUExecutionProvider, tanto en equipos de sobremesa como en dispositivos con recursos limitados.
- Recordatorios de forma en árabe: las reglas de desempeño (profundidad de sentadilla 85° ± 10, inclinación de espalda 45°, etc.) se configuran en `config.json` y se aplican tras la clasificación, lo que permite generar avisos localizados para usuarios arabófos sin reentrenar el modelo.
- Plataformas de gimnasia y rehabilitación ligera: la separación de clases entre ejercicios sirve para segmentar sesiones automáticamente y registrar el número de repeticiones por ejercicio en un historial, siempre que el escenario sea de una sola persona en el encuadre.
- Investigación reproducible sobre series temporales sintéticas: el repositorio incluye método de generación, particionado por clústeres de personas, semilla fija y métricas brutas, lo que permite replicar el experimento y utilizar el dataset `eng7mi/ai-sports-coach-dataset` (CC BY 4.0) como base de comparación.
- Construcción de demostraciones educativas de IA aplicada al deporte: el pipeline completo (pose → características → GRU → ONNX) es un ejemplo compacto para enseñar integración de modelos ligeros en aplicaciones interactivas.
- Evaluación de la generalización de datos sintéticos: al haber medido accuracy por separación de personas (no por separación de secuencias) en 12/60 personas retenidas, sirve para estudiar la brecha entre datos sintéticos y datos reales al sustituir el generador por grabaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (campo `verified: false` en el model-index):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Exercise recognition (6 clases, separación por personas) | eng7mi/ai-sports-coach-dataset | Accuracy en test (12/60 personas retenidas) | 1,0 (1008/1008) |
| Exercise recognition (6 clases, separación por personas) | eng7mi/ai-sports-coach-dataset | Macro-F1 | 1,0 |
| Exercise recognition | eng7mi/ai-sports-coach-dataset | Recuperación por clase | 1,0 × 6 |
| Paridad de exportación | — | Diferencia máxima torch/ONNX | 9,54e-07 (objetivo ≤ 1e-3) |
| Inferencia | — | Latencia media ONNX por ventana | 0,049 ms |
| Entrenamiento | — | Duración / épocas | 20,0 s / 28 épocas con parada temprana |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto: el modelo es un clasificador de series temporales, no un modelo de lenguaje. Tampoco se reportan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable. Con 14.406 parámetros y una ventana de entrada de 32×7 floats, el modelo ocupa menos de 0,1 MB en float32 y funciona en CPU sin GPU.
- GPU recomendadas: no son necesarias. Cualquier GPU (RTX 4090, A100, H100, integradas) funciona, pero el cuello de botella real será el extractor de pose (MediaPipe), no la GRU.
- GPU de consumo: cabe en cualquier GPU de consumo, incluso sin ella; la ejecución de referencia declarada usa CPUExecutionProvider.
- Opciones de despliegue: ONNX Runtime (opción recomendada, `model.onnx`, batch dinámico), PyTorch (`model.pt`). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y rendimiento estimados: 0,049 ms por ventana en ONNX sobre CPU (dato del autor); no se reporta throughput ni latencia de extremo a extremo, que dependerá de la tasa de fotogramas de cámara y del precio de MediaPipe Pose.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables en la misma categoría (clasificadores de ejercicios sobre características de pose) ni resultados frente a alternativas.

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-sports-coach-model | 14.406 | 32 fotogramas × 7 características | Accuracy 1,0 y macro-F1 1,0 sobre datos sintéticos (no verificado) | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio generativo: el 100 % de accuracy y macro-F1 se midió sobre datos sintéticos producidos por el propio generador cinemático. El rendimiento con personas reales caerá con variaciones de iluminación, ángulo de cámara, ropa, complexión y ruido de MediaPipe.
- No es una herramienta médica; no debe usarse para diagnóstico, rehabilitación clínica ni valoración de lesiones.
- Umbrales de desempeño genéricos (por ejemplo, profundidad de sentadilla 85° ± 10, inclinación de espalda 45°): requieren calibración por usuario mediante `config.json` y la aplicación.
- Escena lateral preferida para reglas geométricas como "rodilla por delante del pie"; otras perspectivas pueden degradar la calidad de la retroalimentación.
- Un solo sujeto en el encuadre: no hay seguimiento ni identidad de múltiples personas.
- Dependencia externa del extractor de pose (MediaPipe Pose, 33 puntos): errores de detección se propagan a las características de entrada y al clasificador.
- Los resultados del model-index están marcados como `verified: false`; conviene reproducirlos con `metrics/` y `docs/EVALUATION.md` antes de usarlos en producción.
- Cobertura lingüística declarada solo ar/en, pero la retroalimentación descrita es en árabe; no se documenta interfaz en inglés.
- Licencia MIT para código y pesos, CC BY 4.0 para los datos sintéticos: uso comercial permitido con atribución en el caso de los datos; revisar `LICENSES.md` del proyecto.
- No se han publicado benchmarks sobre conjuntos reales ni comparativas con modelos de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/eng7mi/ai-sports-coach-model
- Dataset: https://huggingface.co/eng7mi/ai-sports-coach-dataset
- Código fuente completo: https://github.com/Alqudimi/ai-vision-suite
