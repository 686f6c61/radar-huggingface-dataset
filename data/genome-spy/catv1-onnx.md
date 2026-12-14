# genome-spy/CATv1-ONNX

## Resumen

CATv1-ONNX es la conversión al formato ONNX del modelo CATv1, desarrollado por el Programmable Genomics Laboratory (Jacob Schreiber) y empaquetado por genome-spy para su ejecución con ONNX Runtime y ONNX Runtime Web. El modelo predice accesibilidad de la cromatina a partir de secuencia de ADN, es decir, estima perfiles de señal ATAC-seq y DNase-seq base a base, una tarea central en genómica reguladora. El repositorio contiene 7.590 modelos ONNX: cinco pliegues (folds) por cada una de las 1.518 experiencias de ENCODE.

La relevancia de esta versión radica en el formato: al estar en ONNX, los modelos pueden ejecutarse tanto en Python con `onnxruntime` como directamente en el navegador mediante `onnxruntime-web` con backend WebGPU o WASM, lo que facilita su integración en herramientas de visualización genómica interactivas como GenomeSpy. El repositorio pesa 19,2 GB y está publicado bajo licencia CC BY 4.0.

La arquitectura subyacente es la del modelo original CATv1 (no documentada en la información proporcionada), orientada a entrada de secuencia de ADN codificada en cuatro canales float32 en orden A, C, G, T. La salida son logits de perfil por posición y un logaritmo del recuento total predicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo original CATv1 de programmable-genomics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; entrada fija de 2.114 bases de ADN |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el tag indica versión cuantizada del modelo base) |
| Idiomas soportados | en (la model card declara inglés; la tarea es genómica, no lingüística) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (un archivo `.onnx` por experimento y pliegue) |

Especificaciones de entrada y salida:

| Tensor | Forma | Significado |
|---|---|---|
| `sequence` | `[N, 4, 2114]` | ADN de entrada en canales A, C, G, T |
| `profile_logits` | `[N, 1, 1000]` | Puntuaciones por posición de salida |
| `log_counts` | `[N, 1]` | log(1 + recuento total predicho) |

Las 1.000 bases predichas comienzan 557 bases dentro de la secuencia de entrada (genoma humano hg38).

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original CATv1; solo se indica que procede de `programmable-genomics/CATv1` y que fue entrenado con datos de ENCODE. El repositorio empaqueta 1.518 experimentos, cada uno con cinco pliegues, lo que sugiere un esquema de validación cruzada por experimento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (poco probable en un modelo genómico).

La innovación técnica destacable de esta versión es la conversión a ONNX con soporte para `onnxruntime-web` (WebGPU y WASM), lo que permite inferencia en navegador sin servidor. La codificación de entrada es one-hot de cuatro canales en orden A, C, G, T, con bases desconocidas representadas por cuatro ceros. La salida se transforma en recuentos esperados por base mediante softmax sobre los logits de perfil y multiplicación por `expm1(log_counts)`.

## Capacidades

- Predicción de accesibilidad de la cromatina desde secuencia de ADN (ATAC-seq y DNase-seq).
- Generación de perfiles de señal base a base sobre ventanas de 1.000 posiciones.
- Predicción del recuento total de señal por secuencia (`log_counts`).
- Cobertura de 1.518 experimentos de ENCODE con cinco pliegues cada uno.
- Ejecución en Python mediante ONNX Runtime (CPU u otros proveedores).
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU o WASM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo especializado de genómica.

## Casos de uso

- Visualización genómica interactiva en navegador: integrar los modelos ONNX en herramientas como GenomeSpy para mostrar predicciones de accesibilidad superpuestas a pistas de datos reales, aprovechando el backend WebGPU sin necesidad de servidor.
- Priorización de variantes reguladoras: predecir el efecto de variantes en la accesibilidad de la cromatina comparando la salida del modelo entre secuencias de referencia y alternativas en experimentos relevantes de ENCODE.
- Anotación de regiones reguladoras: usar los perfiles predichos para identificar elementos cis-reguladores candidatos en regiones sin datos experimentales.
- Filtrado de experimentos: seleccionar entre los 1.518 experimentos y cinco pliegues el modelo adecuado al tipo celular o tejido de interés mediante `manifest.json`.
- Docencia y prototipado: ejecutar inferencia en el navegador con WASM para demostraciones sin infraestructura de GPU.
- Integración en pipelines de análisis: usar ONNX Runtime en Python dentro de flujos de bioinformática para generar señales predichas a escala sobre ventanas de 2.114 bases.
- Validación de modelos: comparar los cinco pliegues por experimento para estimar la variabilidad de las predicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo pesa 19,2 GB, pero cada archivo `.onnx` individual corresponde a un experimento y pliegue, por lo que la carga por sesión es mucho menor (tamaño exacto por archivo no disponible).
- GPU recomendadas: no disponible; el modelo puede ejecutarse en CPU con `CPUExecutionProvider` según el ejemplo de la model card.
- Cabe en GPU de consumo: no disponible con precisión; al ejecutarse por archivo individual es plausible, pero no se confirma.
- Opciones de despliegue: ONNX Runtime (Python), ONNX Runtime Web (WebGPU o WASM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de inglés en los metadatos; la tarea es genómica y la entrada es secuencia de ADN, no texto.
- Las predicciones se limitan a genoma humano hg38 y a ventanas de 2.114 bases de entrada con 1.000 posiciones de salida.
- No se documentan sesgos del modelo original ni métricas de calibración en la información disponible.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero las predicciones biológicas pueden ser inexactas en regiones o tipos celulares poco representados en ENCODE.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar a los autores originales y conservar el aviso de licencia.
- El repositorio incluye 7.590 archivos; la gestión de descargas y versiones debe hacerse mediante `manifest.json` y el SHA de revisión para garantizar reproducibilidad.
- No se especifican requisitos de cuantización ni compatibilidad con otros runtimes distintos de ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/genome-spy/CATv1-ONNX
- Modelo base original: https://huggingface.co/programmable-genomics/CATv1
- Laboratorio Programmable Genomics: https://huggingface.co/programmable-genomics
- Datos ENCODE: no disponible en la información proporcionada
- Paper o blog del modelo original: no disponible en la información proporcionada
