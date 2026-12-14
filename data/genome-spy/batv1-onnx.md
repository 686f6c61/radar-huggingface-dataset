# genome-spy/BATv1-ONNX

## Resumen

BATv1-ONNX es una conversión a formato ONNX del modelo BATv1 (Binding Activity Transformer), desarrollado originalmente por Jacob Schreiber y el Programmable Genomics Laboratory. Se trata de un conjunto de 17.145 modelos ONNX que predicen la unión de proteínas al ADN mediante datos de ChIP-seq de ENCODE. Para cada uno de los 3.429 experimentos disponibles existen cinco modelos (folds), lo que permite promediar predicciones o evaluar la variabilidad entre particiones de entrenamiento.

El modelo resuelve una tarea de genómica computacional: dada una secuencia de ADN de 2.114 bases, predice un perfil de señal de 1.000 posiciones en ambas hebras (más y menos) junto con el recuento total esperado de lecturas. La conversión a ONNX permite ejecutar la inferencia tanto en Python con ONNX Runtime como directamente en el navegador mediante ONNX Runtime Web con WebGPU o WASM, lo que facilita su integración en herramientas de visualización genómica como GenomeSpy.

La relevancia de esta versión radica en su portabilidad: el repositorio ocupa 4,5 GB y distribuye los pesos cuantizados en ONNX, eliminando la dependencia de frameworks de deep learning pesados y habilitando despliegues ligeros en cliente. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (BAT, Binding Activity Transformer); detalles exactos de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada fija de 2.114 bases de ADN; salida de 1.000 posiciones |
| Tipos de cuantizacion | Pesos ONNX cuantizados (el tag indica `base_model:quantized`); esquema exacto de cuantizacion no disponible |
| Idiomas soportados | en (la tarea es genómica, no lingüística) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`models/<experiment>/cherimoya.fold_<n>.onnx`) |

## Arquitectura y entrenamiento

El modelo original BATv1 es un transformer diseñado para predecir señal de ChIP-seq a partir de secuencia de ADN. La entrada se codifica como cuatro canales float32 en orden A, C, G, T (uno activo por base coincidente, ceros para bases desconocidas) con forma `[N, 4, 2114]`, más una entrada de controles `[N, 2, 2114]` que representa recuentos plus/minus. La salida consta de `profile_logits` con forma `[N, 2, 1000]` (puntuaciones por posición en ambas hebras) y `log_counts` con forma `[N, 1]` (logaritmo de 1 más el recuento total predicho). Las 1.000 bases predichas comienzan 557 bases dentro de la secuencia de entrada, en coordenadas de genoma humano hg38.

El entrenamiento se realizó sobre datos de ENCODE para 3.429 experimentos, generando cinco folds por experimento. Los detalles sobre número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF/DPO o innovaciones técnicas específicas (atención lineal, decodificación especulativa) no están disponibles en la información proporcionada. La versión ONNX conserva las descripciones y resultados originales en el directorio `source/` del repositorio.

## Capacidades

- Predicción de unión proteína-ADN (ChIP-seq) para 3.429 experimentos de ENCODE.
- Generación de perfiles de señal por posición en ambas hebras (plus/minus) con 1.000 posiciones de salida.
- Predicción del recuento total de lecturas (log-counts) asociado a cada secuencia.
- Inferencia condicionada por controles experimentales medidos o en modo solo-secuencia (controles a cero).
- Ejecución en Python vía ONNX Runtime y en navegador vía ONNX Runtime Web (WebGPU o WASM).
- Soporte de múltiples folds por experimento para promediado o análisis de incertidumbre.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo especializado de genómica.

## Casos de uso

- Análisis de variantes genómicas: introducir secuencias con variantes respecto a la referencia hg38 y comparar el perfil predicho con el de la secuencia de referencia para priorizar variantes con efecto sobre la unión de factores de transcripción.
- Visualización interactiva en navegador: integrar los modelos ONNX en herramientas como GenomeSpy para mostrar predicciones de ChIP-seq junto a pistas experimentales, usando WebGPU o WASM sin backend de servidor.
- Priorización de experimentos ENCODE: dado un factor de transcripción de interés, seleccionar el experimento correspondiente del manifiesto y generar predicciones para regiones candidatas antes de realizar validación experimental.
- Enriquecimiento de pipelines de anotación: ejecutar inferencia por lotes en Python con ONNX Runtime sobre miles de secuencias para añadir señales predichas de unión a catálogos de elementos reguladores.
- Análisis de incertidumbre entre folds: usar los cinco modelos por experimento para estimar la varianza de la predicción y filtrar regiones con alta concordancia entre folds.
- Docencia y prototipado: desplegar el modelo en el navegador de estudiantes o colaboradores sin instalación de frameworks de deep learning, gracias al formato ONNX y a la licencia permisiva.
- Evaluación de efectos de edición del genoma: comparar perfiles predichos antes y después de una edición CRISPR en la secuencia de entrada para estimar la alteración de la ocupación por factores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 4,5 GB, pero cada fold individual es una fracción de ese tamaño y debe caber en memoria durante la inferencia.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en CPU (ONNX Runtime) y en navegador (WebGPU/WASM), por lo que GPUs dedicadas no son un requisito documentado.
- Cabe en GPU consumer: previsiblemente sí para folds individuales, dado el tamaño del repositorio; no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (Python, `CPUExecutionProvider` u otros), ONNX Runtime Web con WebGPU o WASM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BATv1-ONNX (este) | no disponible | 2.114 bases | ChIP-seq, 3.429 experimentos | CC BY 4.0 | Hugging Face, ONNX |
| BATv1 (original) | no disponible | 2.114 bases | ChIP-seq, 3.429 experimentos | no disponible en la información | Hugging Face (`programmable-genomics/BATv1`) |
| Otros modelos genómicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un modelo especializado en genómica; no es un modelo de lenguaje y no debe usarse para tareas de texto, código o razonamiento general.
- La entrada está restringida a secuencias de 2.114 bases y coordenadas de genoma humano hg38; no se documenta soporte para otros genomas.
- Las predicciones dependen de la calidad y cobertura de los datos ENCODE subyacentes; experimentos con pocos datos pueden tener menor fiabilidad.
- Riesgo de sobreajuste a las condiciones experimentales de ENCODE; la generalización a otros protocolos o tejidos no está garantizada.
- La cuantización a ONNX puede introducir diferencias numéricas respecto al modelo original; no se documenta el error de cuantización.
- Uso comercial permitido bajo CC BY 4.0 con atribución; es necesario conservar avisos de licencia y citar a los autores originales.
- Los detalles de arquitectura, parámetros y entrenamiento no están disponibles en la model card, lo que dificulta auditorías técnicas.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento real no puede verificarse a partir de esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genome-spy/BATv1-ONNX
- Modelo base original: https://huggingface.co/programmable-genomics/BATv1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- GenomeSpy: https://genomespy.app/
