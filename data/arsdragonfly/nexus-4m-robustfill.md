# arsdragonfly/nexus-4m-robustfill

## Resumen

Nexus 4M es un modelo de síntesis de programas (program synthesis) especializado en transformaciones de cadenas de texto, desarrollado por el usuario arsdragonfly. A partir de unos pocos ejemplos de entrada y salida, el modelo propone expresiones en el DSL de cadenas de RobustFill, que son ejecutadas por una máquina virtual Joy para verificar si su salida coincide con los objetivos y guiar la búsqueda. No es un chatbot ni un modelo de propósito general: es una política de PyTorch especializada para una tarea muy concreta de inferencia de reglas a partir de demostraciones.

El checkpoint principal recomendado, `ramp/1600k.safetensors`, contiene 4.061.315 parámetros entrenables (4.662.404 totales, incluyendo componentes congelados). La arquitectura combina un codificador de bytes entrenado desde cero con un Transformer recurrente compartido que realiza dos pasadas de hipótesis y dos actualizaciones de espacio de trabajo por pasada, memoria de detalle y atención completa sobre candidatos legales según la gramática.

Su relevancia radica en que demuestra un enfoque neurosimbiótico ligero (4M parámetros) que puede ejecutarse en CPU y que separa la generación de programas de su verificación mediante ejecución guiada por búsqueda (execution-guided beam search), publicado bajo licencia MIT con receta de entrenamiento reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente compartido con codificador de bytes, doble pasada de hipótesis y memoria de detalle (neurosimbólica con ejecución guiada) |
| Parámetros totales | 4.662.404 (incluye componentes congelados) |
| Parámetros activos | 4.061.315 entrenables |
| Longitud de contexto | No disponible (DSL de cadenas ASCII; sin ventana de contexto tipo LLM) |
| Tipos de cuantización | No disponible (checkpoints publicados en FP32) |
| Idiomas soportados | No disponible (operaciones sobre cadenas ASCII) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Nexus 4M es una política de PyTorch que combina elementos neuronales y simbólicos. Un codificador de bytes entrenado desde cero alimenta un Transformer recurrente compartido con dos pasadas de hipótesis y dos actualizaciones de espacio de trabajo por pasada, memoria de detalle y atención completa sobre candidatos legales según la gramática del DSL. Tras generar una expresión, la máquina virtual Joy la ejecuta sobre las demostraciones: si la salida coincide con el prefijo del objetivo, la búsqueda continúa con las entradas originales y los sufijos restantes. La decodificación usa búsqueda por haz de anchura 10 con guiado por ejecución.

El entrenamiento recalca el uso de currículo sintético de 1,6 millones de tareas sobre el DSL de RobustFill, con un presupuesto de currículo que cubre expresiones primitivas, pares, objetivos residuales y composiciones largas. Se usó AdamW (learning rate pico de 0,0006, betas 0,9/0,995), calentamiento lineal sobre 48.000 tareas y tasa constante posterior, sin destilación de búsqueda. El checkpoint final se entrenó desde cero en 4.329 segundos (solo entrenamiento) en una RTX PRO 4000 Blackwell con lotes 64, 128, 256 y 256. Existe un control con lote 32 en una RX 6800. Los ficheros FP32 omiten estado del optimizador y del sampler.

## Capacidades

- Síntesis de programas en el DSL de cadenas RobustFill a partir de pocos ejemplos de entrada/salida.
- Ejecución guiada por búsqueda: la máquina virtual Joy verifica cada expresión candidata sobre las demostraciones.
- Manejo de transformaciones de cadenas ASCII (extracción, reformateo, prefijos/sufijos, composiciones).
- Descomposición mediante objetivos residuales: continúa la búsqueda con sufijos restantes cuando un candidato coincide parcialmente.
- Doble pasada de hipótesis y memoria de detalle para resolver expresiones compuestas.
- Inferencia en CPU sin necesidad de datos de entrenamiento ni checkout de ExeDec.

## Casos de uso

- Limpieza y normalización de campos de texto en pipelines ETL: dado un conjunto de ejemplos (por ejemplo, `"Ada 42" -> "42"`), el modelo infiere una expresión en el DSL que puede aplicarse a registros nuevos de forma determinista.
- Extracción de códigos o identificadores de cadenas: a partir de tres o cuatro pares de ejemplo, generar un programa que recorte prefijos, sufijos o patrones y lo aplique a lotes grandes sin coste de LLM.
- Preprocesado de respuestas de formularios: normalizar formatos de nombres, fechas o identificadores con reglas que el modelo sintetiza y que luego se auditan en texto legible.
- Herramientas de anotación asistida: el programa sintetizado se puede mostrar al anotador como regla candidata para su validación antes de aplicarla a un corpus.
- Integración en cuadernos docentes o de investigación sobre síntesis de programas: sirve como referencia didáctica reproducible en CPU con 4M parámetros.
- Baselines en experimentos de síntesis neurosimbiólica: comparar el enfoque de ejecución guiada con búsqueda de haz frente a generadores de secuencias sin verificación.
- Verificación de reglas en migraciones de datos: cuando se dispone de ejemplos de la transformación deseada, el modelo propone una expresión que se ejecuta y compara antes de aplicarla en producción.

## Benchmarks y rendimiento

Evaluación sobre las 1.000 tareas del split IID de ExeDec RobustFill, con búsqueda por haz de anchura 10 guiada por ejecución (checkpoint final del ramp, entrenado desde cero en 1,6M de tareas sintéticas):

| Protocolo | Resueltas |
|---|---|
| Tres ejemplos visibles; primer programa consistente comprobado sobre un cuarto oculto | 535/1.000 |
| Búsqueda separada con los cuatro ejemplos visibles | 648/1.000 |

Solo la primera fila mide generalización a un ejemplo no visto; la segunda mide consistencia, no generalización.

## Requisitos de hardware

- VRAM: no disponible en detalle; por el tamaño (4M de parámetros en FP32) el modelo cabe sobradamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: ninguna en particular. Entrenamiento probado con RTX PRO 4000 Blackwell (ramp) y RX 6800 (control batch32).
- Inferencia en GPU de consumo: sí, holgadamente; también en CPU, ya que la model card incluye un ejemplo de ejecución en CPU.
- Opciones de despliegue: PyTorch nativo (política `LegalSlatePolicy`), con `safetensors` y `huggingface_hub` para carga de pesos. No es un `AutoModel` de Transformers, por lo que no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. En el espacio de la síntesis de programas con RobustFill existirían enfoques como el propio ExeDec de DeepMind (referenciado en la evaluación), pero la ficha no dispone de sus cifras directas para una comparación rigurosa.

## Limitaciones y advertencias

- Está restringido al DSL de RobustFill para transformaciones de cadenas ASCII; no realiza generación de texto libre ni razonamiento general.
- Coincidir con algunas demostraciones no garantiza que el programa implemente la regla pretendida.
- Las composiciones largas son más difíciles; el rendimiento decae en esos casos.
- Resultados de un único seed; la evaluación IID no demuestra rendimiento fuera de distribución (OOD) ni capacidad general de programación.
- No es un `AutoModel` de Transformers: requiere la política `LegalSlatePolicy` del repositorio `neural-concatenative-stack-language` en el commit `f0b63382ba2dc12f34772080bfe1709c066fbbe1`.
- Los checkpoints FP32 no permiten reanudar exactamente un entrenamiento interrumpido (sin estado del optimizador ni del sampler).
- Licencia MIT en los pesos, sin restricciones para uso comercial; no se distribuyen ejemplos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/arsdragonfly/nexus-4m-robustfill
- Repositorio de código y receta: https://github.com/arsdragonfly/neural-concatenative-stack-language/tree/f0b63382ba2dc12f34772080bfe1709c066fbbe1
- Split de evaluación RobustFill IID (ExeDec): https://github.com/google-deepmind/exedec/blob/ef046ce2cc3fcd024e32f5dfe00e69700dac82ed/data/test_data/robustfill/NONE.jsonl
