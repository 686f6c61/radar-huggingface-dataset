# genome-spy/CATv1-WebGPU

## Resumen

CATv1-WebGPU es una redistribución en formato WebGPU (WGSL, float32) del modelo CATv1, desarrollado originalmente por Jacob Schreiber y el Programmable Genomics Laboratory (repositorio `programmable-genomics/CATv1`). El modelo resuelve un problema de genómica funcional: predecir la accesibilidad de la cromatina a partir de secuencias de ADN, es decir, estimar señales de ATAC-seq y DNase-seq para 1.518 experimentos distintos de ENCODE.

El repositorio empaqueta 7.590 ficheros de pesos binarios (`.bin`): cinco pliegues (folds) por cada uno de los 1.518 experimentos, con un tamaño total de 18,7 GB. La particularidad de esta variante es que los pesos están preparados para ejecutarse con el runner `cherimoya-wgsl@1` de GenomeSpy sobre WebGPU, lo que permite inferencia en navegador o en entornos con aceleración gráfica, sin depender de PyTorch.

La relevancia actual reside en su enfoque de despliegue: llevar modelos genómicos de gran escala a WebGPU mediante shaders WGSL y precisión float32, facilitando la visualización interactiva de predicciones de secuencia-a-función en herramientas de genómica como GenomeSpy. El modelo base CATv1 es un transformer de secuencia-a-función entrenado sobre datos de ENCODE; esta ficha se centra en la variante WebGPU redistribuida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de secuencia-a-función (modelo base CATv1); pesos en formato binario para runner WebGPU WGSL |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada de 2.114 bases de ADN; salida de 1.000 posiciones de perfil |
| Tipos de cuantización | float32 (único formato incluido) |
| Idiomas soportados | no aplica (modelo de genómica, no de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.bin` (7.590 ficheros), con `manifest.json` de índice; runner `cherimoya-wgsl@1` (WebGPU/WGSL) |

## Arquitectura y entrenamiento

CATv1 es un modelo de secuencia-a-función basado en transformer que toma una ventana de ADN de 2.114 bases codificada en cuatro canales float32 (A, C, G, T, con 1 para la base coincidente y 0 en el resto; las bases desconocidas se representan con cuatro ceros) y produce dos salidas: `profile_logits` de forma `[1, 1, 1000]`, que puntúa cada posición de salida, y `log_counts` de forma `[1, 1]`, que estima log(1 + recuento total predicho). Las 1.000 bases predichas comienzan 557 bases dentro de la secuencia de entrada, en coordenadas de humano hg38.

El entrenamiento original se realizó sobre datos de ENCODE para predecir accesibilidad de cromatina (ATAC-seq y DNase-seq), con cinco pliegues por experimento para 1.518 experimentos, lo que da lugar a los 7.590 ficheros de pesos. Esta variante WebGPU no reentrena el modelo: redistribuye los pesos del modelo base en un formato consumible por el runner `cherimoya-wgsl@1` de GenomeSpy, que ejecuta los shaders WGSL en WebGPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, ya que no son aplicables a un modelo genómico y no aparecen en la documentación proporcionada.

## Capacidades

- Predicción de accesibilidad de cromatina a partir de secuencias de ADN (señales ATAC-seq y DNase-seq).
- Salida de perfil posicional (`profile_logits`) sobre 1.000 posiciones y recuento total transformado logarítmicamente (`log_counts`).
- Cobertura de 1.518 experimentos de ENCODE, cada uno con cinco pliegues (folds) para promediar o comparar predicciones.
- Codificación de entrada en cuatro canales float32 en orden A, C, G, T, con soporte para bases desconocidas (cuatro ceros).
- Inferencia sobre WebGPU mediante el runner `cherimoya-wgsl@1` (shaders WGSL), procesando una secuencia cada vez.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo especializado de genómica, no un modelo de lenguaje.
- No dispone de modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Visualización interactiva de accesibilidad de cromatina en GenomeSpy: el modelo puede integrarse en el navegador mediante WebGPU para generar predicciones de ATAC-seq/DNase-seq sobre regiones del genoma seleccionadas por el usuario, aprovechando que los pesos están en formato WGSL float32 y no requieren backend Python.
- Análisis de variantes en regiones reguladoras: dado un intervalo de 2.114 bases de hg38, el modelo predice el perfil de accesibilidad y el recuento total, útil para comparar secuencias de referencia frente a variantes y detectar posibles alteraciones en elementos reguladores.
- Priorización de experimentos de ENCODE: con 1.518 experimentos y cinco pliegues cada uno, se pueden seleccionar los tejidos o líneas celulares más relevantes para un locus concreto y comparar sus predicciones de accesibilidad.
- Evaluación de secuencias sintéticas o diseñadas: el modelo permite estimar si una secuencia candidata genera un perfil de accesibilidad compatible con un tipo celular objetivo, como paso previo a validación experimental.
- Docencia y divulgación en genómica computacional: al ejecutarse en WebGPU y en el navegador, facilita demostraciones interactivas de modelos de secuencia-a-función sin infraestructura de GPU dedicada en servidor.
- Integración en pipelines de anotación funcional: el manifiesto `manifest.json` permite descargar selectivamente los pesos de un experimento y pliegue concretos mediante `huggingface_hub`, integrándolos en flujos de anotación de regiones no codificantes.
- Comparación de pliegues para estimación de incertidumbre: al disponer de cinco folds por experimento, se puede medir la variabilidad entre pliegues como proxy de confianza en la predicción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el directorio `source/` contiene las descripciones originales del modelo y resultados del modelo base CATv1, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 18,7 GB, pero cada experimento y pliegue se descarga por separado mediante `manifest.json`, por lo que la huella en memoria depende del subconjunto cargado.
- GPU recomendadas: cualquier GPU con soporte WebGPU (el runner es `cherimoya-wgsl@1` sobre WGSL). No se especifican modelos concretos como A100, H100 o RTX 4090 en la documentación.
- Compatibilidad con GPU de consumo: sí, en principio, siempre que el navegador o entorno exponga WebGPU; no se detallan requisitos mínimos de VRAM por modelo.
- Opciones de despliegue: runner `cherimoya-wgsl@1` de GenomeSpy (WebGPU/WGSL); para ONNX Runtime existe la variante `CATv1-ONNX` del mismo autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que el runner procesa una secuencia cada vez.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genome-spy/CATv1-WebGPU | CATv1 en WebGPU (WGSL) | 2.114 bases / 1.000 posiciones + log_counts | `.bin` + `manifest.json` | CC BY 4.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| programmable-genomics/CATv1 | Modelo base original | 2.114 bases / 1.000 posiciones + log_counts | no disponible en la información | no disponible en la información | Hugging Face (modelo base referenciado) |
| genome-spy/CATv1-ONNX | CATv1 en ONNX Runtime | 2.114 bases / 1.000 posiciones + log_counts | ONNX | no disponible en la información | Hugging Face (enlazado desde la model card) |

No se dispone de datos de benchmarks ni de parámetros totales para establecer una comparación cuantitativa de rendimiento entre estas variantes. La diferencia principal entre ellas es el runtime de ejecución (WebGPU/WGSL frente a ONNX Runtime) y el formato de pesos.

## Limitaciones y advertencias

- El runner `cherimoya-wgsl@1` no se incluye en el repositorio; sin él, los ficheros `.bin` no son directamente utilizables. Para ONNX Runtime debe usarse la variante `CATv1-ONNX`.
- Los pesos están en float32 exclusivamente; no se ofrecen versiones cuantizadas (int8, fp16, etc.), lo que incrementa el uso de memoria y ancho de banda.
- El modelo procesa una única secuencia por ejecución y está limitado a ventanas de 2.114 bases de ADN; no admite secuencias más largas sin fragmentación.
- Las predicciones están restringidas a las 1.518 condiciones experimentales de ENCODE incluidas; no generaliza a tipos celulares o ensayos no representados en el entrenamiento.
- Las coordenadas de salida están referidas a humano hg38 (las 1.000 bases predichas empiezan 557 bases dentro de la entrada); su uso en otros genomas requiere remapeo y validación.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: como todo modelo de secuencia-a-función, puede producir perfiles verosímiles en regiones sin señal real; se recomienda validación experimental.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar adecuadamente el modelo original y sus autores; los detalles de citación están en `source/`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en noviembre de 2026, por lo que su madurez y soporte comunitario son limitados.
- No se proporcionan datos de sesgo, evaluación de robustez ni métricas de calibración en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genome-spy/CATv1-WebGPU
- Modelo base original: https://huggingface.co/programmable-genomics/CATv1
- Variante ONNX: https://huggingface.co/genome-spy/CATv1-ONNX
- Laboratorio original (referenciado en la model card): Jacob Schreiber y Programmable Genomics Laboratory, datos de ENCODE (sin URL directa en la información proporcionada)
