# EphAsad/SatellaHeartRhythm

## Resumen

SatellaHeartRhythm (publicado también como SatellaRhythm-Edge) es un modelo experimental de clasificación de ritmo cardíaco a partir de electrocardiogramas (ECG) de una sola derivación. Lo desarrolla Zain Asad (EphraimAsad) y se distribuye en Hugging Face bajo el identificador EphAsad/SatellaHeartRhythm. No es un modelo de lenguaje: es una red convolucional residual 1D de doble cabeza, con 2.867.109 parámetros, diseñada para procesar ventanas de 10 segundos de señal ECG muestreada a 300 Hz (3.000 muestras float32) y emitir dos salidas independientes: una clasificación de ritmo (NORMAL, ATRIAL_FIBRILLATION, OTHER_RHYTHM) y una clasificación de calidad de señal (INTERPRETABLE, UNINTERPRETABLE).

El modelo se enmarca en la categoría de time-series classification aplicada a señal biomédica, con especial interés en la detección de fibrilación auricular en dispositivos portátiles de una derivación. Su relevancia radica en que ejemplifica el patrón de publicación de modelos de investigación clínica con advertencias explícitas de no uso diagnóstico, algo cada vez más común en el ecosistema open source sanitario. El autor declara explícitamente que la puerta de aceptación predefinida de investigación no se superó y que no existe validación clínica prospectiva ni independiente de paciente.

La arquitectura es una ResNet temporal de dos cabezas con pooling medio y máximo, exportada a ONNX para inferencia en CPU. El repositorio incluye pesos en safetensors y ONNX, un script de inferencia (`infer_onnx.py`) y un fichero de configuración (`config_research.json`). El tamaño del repo es de 0,0 GB según los metadatos de Hugging Face, coherente con un modelo de menos de 3 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual 1D temporal de doble cabeza (rhythm + quality) con pooling medio y máximo |
| Parametros totales | 2.867.109 (2.873.573 según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia de 10 segundos (3.000 muestras a 300 Hz) |
| Tipos de cuantizacion | no disponible (exportación ONNX para CPU; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors y ONNX (`satellarhythm_edge_v03.onnx`) |
| Entrada ONNX | `ecg`: `[batch, 1, 3000]` float32 |
| Salidas ONNX | `rhythm_logits`: `[batch, 3]`; `quality_logits`: `[batch, 2]` |
| Frecuencia nativa | 300 Hz |
| Preprocesado | resta de mediana; división por percentil 90 del valor absoluto; clip a [-6, 6] |
| Agregación | cinco ventanas por registro, promedio de probabilidades |
| Umbral de rechazo por calidad | 0,45 (quality risk = 0,7 × prob. media no interpretable + 0,3 × prob. máxima por ventana) |
| Umbral de confianza de ritmo | 0,00 (rechazo por confianza no activo en este checkpoint) |

## Arquitectura y entrenamiento

El modelo es una red convolucional residual 1D con dos cabezas de clasificación independientes sobre un tronco temporal compartido. La cabeza de ritmo produce tres logits (NORMAL, ATRIAL_FIBRILLATION, OTHER_RHYTHM) y la cabeza de calidad produce dos logits (INTERPRETABLE, UNINTERPRETABLE). El pooling combina media y máximo para agregar la información temporal antes de las capas densas finales. La entrada es una ventana de 10 segundos de una sola derivación a 300 Hz, normalizada mediante resta de mediana y división por el percentil 90 del valor absoluto, con recorte a [-6, 6].

El entrenamiento se realizó en dos etapas: primero un calentamiento solo con la tarea de ritmo y después un refinamiento conjunto de ritmo y calidad con pesos menores para la pérdida auxiliar de calidad. Los datos provienen de dos fuentes de PhysioNet: el Challenge 2017 (registros portátiles AliveCor de una derivación con etiquetas N, A, O, ~) y el Challenge 2011 Set A (registros de 12 derivaciones de los que se extrajo la derivación I y se remuestreó para supervisión auxiliar de calidad). No se usaron grabaciones sintéticas ruidosas y la extensión de entrenamiento con AFDB quedó desactivada. Se deduplicaron formas de onda exactas antes de una partición estratificada disjunta por registro; el autor advierte que la separación disjunta por paciente no está verificada y que el mismo corpus se usó en experimentos previos de SatellaRhythm, por lo que la evaluación no es completamente independiente.

## Capacidades

- Clasificación de ritmo cardíaco en tres clases: NORMAL, ATRIAL_FIBRILLATION y OTHER_RHYTHM.
- Clasificación de calidad de señal en dos clases: INTERPRETABLE y UNINTERPRETABLE.
- Procesamiento de ECG de una sola derivación (no acepta PPG, imágenes de ECG, cifras de frecuencia cardíaca ni picos R).
- Inferencia sobre ventanas de 10 segundos a 300 Hz con remuestreo interno desde otras frecuencias soportadas por el wrapper.
- Agregación de cinco ventanas por registro con promedio de probabilidades para estabilizar la predicción.
- Política de posprocesado de investigación que puede emitir REVIEW_UNINTERPRETABLE cuando el riesgo de calidad supera 0,45.
- Rechazo de entradas inválidas, planas, demasiado cortas o demasiado largas por parte del wrapper de inferencia.
- Exportación ONNX para ejecución en CPU sin GPU ni servicio API.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en detección de fibrilación auricular con dispositivos portátiles de una derivación: el modelo permite reproducir experimentos sobre los conjuntos PhysioNet/CinC 2017 y 2011 Set A, con la ventaja de ser ejecutable en CPU y de tener un tamaño de menos de 3 millones de parámetros.
- Prototipado de pipelines de preprocesado de ECG: el wrapper `RhythmEdge` implementa normalización por mediana y percentil 90, remuestreo a 300 Hz y agregación de ventanas, lo que sirve como referencia reproducible para construir etapas de acondicionamiento de señal.
- Evaluación de modelos de calidad de señal en wearables: la cabeza de calidad permite estudiar la relación entre la clase UNINTERPRETABLE y artefactos reales de registro, útil para diseñar estrategias de rechazo en investigación.
- Docencia y formación en procesado de señales biomédicas: el modelo es lo bastante pequeño para ejecutarse en portátiles y para inspeccionar su comportamiento con datos sintéticos o de dominio público sin infraestructura especial.
- Benchmarking de clasificadores ligeros de series temporales: sirve como línea base convolucional de referencia frente a arquitecturas transformer o SSM en tareas de clasificación de ECG de una derivación.
- Integración en entornos de investigación con restricciones de cómputo: al exportarse a ONNX y ejecutarse con `onnxruntime` en CPU, puede desplegarse en estaciones de trabajo sin GPU para experimentos de validación cruzada.
- Estudio de calibración y umbrales de rechazo: el checkpoint fija umbrales de confianza a 0,00 y depende del umbral de riesgo de calidad de 0,45, lo que lo convierte en un caso de estudio sobre cómo seleccionar políticas de rechazo en validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen métricas medidas de investigación (F1 entre ellas, según los tags del repositorio) y que la puerta de aceptación predefinida no se superó, pero el contenido disponible se interrumpe antes de presentar la tabla de resultados. No se deben inferir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo se ejecuta en CPU con `onnxruntime` y requiere menos de 15 MB de memoria para los pesos en float32 (2,87 M de parámetros).
- GPU recomendadas: no necesarias. Cualquier GPU moderna puede ejecutarlo, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; también funciona sin GPU.
- Opciones de despliegue: `onnxruntime` con `CPUExecutionProvider` es la vía documentada; el wrapper `infer_onnx.py` gestiona preprocesado, remuestreo y agregación de ventanas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible. Por el tamaño del modelo y la ventana de 3.000 muestras, la inferencia en CPU es previsiblemente de milisegundos por ventana, pero no hay cifras publicadas en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de clasificación de ECG de una derivación, ni referencias a arquitecturas alternativas con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No apto para uso clínico: el autor indica explícitamente que no debe usarse para diagnóstico, cribado, triaje, tratamiento, decisiones médicas ni para tranquilizar al usuario de que un registro es normal.
- La puerta de aceptación predefinida de investigación no se superó.
- No hay validación clínica prospectiva, independiente de paciente ni con dispositivos nuevos.
- Una predicción NORMAL no descarta un problema cardíaco.
- Las probabilidades predichas no están calibradas y no son probabilidades clínicas.
- La separación disjunta por paciente no está verificada y el corpus ya se usó en experimentos previos del mismo autor, por lo que la evaluación no es completamente independiente.
- No se probó con fabricantes de wearables externos, poblaciones pediátricas ni cohorts prospectivas.
- Los umbrales de confianza de ritmo y de normalidad están fijados a 0,00, de modo que el rechazo por confianza no está activo; la política depende solo del umbral de riesgo de calidad de 0,45, que el autor califica como mecanismo de seguridad clínica inadecuado.
- Las comprobaciones de validez del wrapper no detectan de forma fiable todos los artefactos del mundo real.
- La configuración de validación no es un monitor continuo en streaming; para entradas de 10 segundos las ventanas pueden solaparse.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Riesgo de sesgo por la composición del corpus (registros AliveCor y derivación I de 12 derivaciones), no representativa de todas las poblaciones ni dispositivos.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de falsos negativos y falsos positivos con consecuencias potenciales si se usa fuera de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EphAsad/SatellaHeartRhythm
- Modelo en Hugging Face (checkpoint Edge): https://huggingface.co/EphAsad/SatellaRhythm-Edge
- Repositorio GitHub: https://github.com/EphraimAsad/SatellaRhythm
- PhysioNet/CinC Challenge 2017: https://physionet.org/content/challenge-2017/1.0.0/
- PhysioNet/CinC Challenge 2011 Set A: https://physionet.org/content/challenge-2011/1.0.0/
