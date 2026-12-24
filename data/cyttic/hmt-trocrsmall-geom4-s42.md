# cyttic/hmt-trocrsmall-geom4-s42

## Resumen

cyttic/hmt-trocrsmall-geom4-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con cabecera CTC y publicado en Hugging Face por el autor cyttic. Forma parte de un estudio de aumento de datos denominado htr-metrics-transfer, en el que se cruza la arquitectura `trocrsmall` con la estrategia de aumentación `geom4` y la semilla 42 para medir la transferencia de métricas entre configuraciones.

El modelo tiene 22.421.004 parámetros en sus pesos y ocupa aproximadamente 0,1 GB en el repositorio, en formato safetensors. Está especializado en hebreo (`he`), el único idioma declarado en sus metadatos, y su salida esperada es una secuencia de caracteres transcrita a partir de una imagen de texto manuscrito.

Su relevancia es acotada pero útil: sirve como punto de referencia reproducible para investigaciones de HTR en hebreo y para evaluar el efecto de aumentaciones geométricas concretas, dado que la model card publica métricas de test (CER 0,1290 y WER 0,5138) obtenidas con decodificación greedy y sin modelo de lenguaje. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el metadato solo indica cabecera CTC; arquitectura base `trocrsmall` no detallada) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de visión/secuencia para HTR, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran cuantizaciones) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tarea / pipeline | HTR (reconocimiento de texto manuscrito) con CTC |
| Tamano del repositorio | ~0,1 GB |
| Fecha de creacion | 2026-11-01 |
| Ultima actualizacion | 2026-12-17 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card únicamente declara que el modelo emplea una cabecera CTC (`ctc`) sobre la arquitectura identificada como `trocrsmall`, y que se trata de un experimento de aumento de datos `geom4` con semilla 42 dentro del estudio htr-metrics-transfer. No se detalla en la información disponible si la columna vertebral es una CNN, un transformer de visión o una arquitectura híbrida, ni el número de capas, dimensión oculta o tamaño de las imágenes de entrada.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split`, usando el split de entrenamiento menos los escritores (writers) de desarrollo. La evaluación se hizo sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,1290 y WER 0,5138. No se informa del número de tokens, del volumen de imágenes, de la composición del dataset ni de si hubo etapas de ajuste fino adicionales o regularización específica.

## Capacidades

- Transcripción de texto manuscrito en hebreo a partir de imágenes, mediante decodificación CTC.
- Reconocimiento a nivel de carácter (la métrica principal reportada es CER) y a nivel de palabra (WER).
- Decodificación greedy sin modelo de lenguaje, lo que permite evaluar el rendimiento puro del modelo visual.
- Capacidad de servir como punto de comparación dentro de un estudio controlado de aumentación geométrica (`geom4`) frente a otras configuraciones del mismo benchmark.
- No se declaran capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de documentos históricos en hebreo: el modelo puede transcribir páginas manuscritas escaneadas, y su entrenamiento sobre un dataset con separación por escritores (*writer-independent*) lo hace adecuado para documentos no vistos durante el entrenamiento.
- Evaluación reproducible de aumentación de datos: dado que el nombre codifica la configuración (`geom4`, semilla 42) y la model card publica CER/WER sobre HHD Option-B, sirve como línea base en experimentos que comparen estrategias de aumento.
- Investigación en HTR de bajos recursos: con 22,4 M de parámetros y ~0,1 GB de pesos, es ligero para iterar rápidamente en prototipos académicos de reconocimiento de hebreo manuscrito.
- Análisis de errores a nivel de carácter y palabra: al proporcionar CER 0,1290 y WER 0,5138, permite estudiar la brecha entre precisión de carácter y de palabra, típica en modelos sin LM.
- Integración en pipelines de indexación de archivos: puede usarse como componente de transcripción previa a un motor de búsqueda sobre corpus hebreos, siempre que el uso no sea comercial.
- Benchmark interno para modelos HTR en hebreo: al ser un punto de referencia público con licencia y métricas declaradas, facilita comparaciones en trabajos de investigación que necesiten reproducir resultados.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.1290 | Test HHD Option-B, greedy decoding, sin LM |
| WER | 0.5138 | Test HHD Option-B, greedy decoding, sin LM |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de HTR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros en safetensors (~0,1 GB), la inferencia puede ejecutarse holgadamente en GPU consumer, aunque el modelo no ofrece cuantizaciones GGUF declaradas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM debería ser suficiente para inferencia en fp32/fp16, pero no se especifica.
- Cabe en GPU consumer: sí, por el tamaño de los pesos, aunque no hay confirmación oficial del autor.
- Opciones de despliegue: no disponible (no se menciona vLLM, llama.cpp, Ollama, TGI ni scripts de inferencia).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de HTR en hebreo con métricas y licencia verificables para construir una comparativa fiable. Se indica "no disponible" para evitar extrapolaciones no respaldadas.

## Limitaciones y advertencias

- Restricción de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial; cualquier aplicación empresarial requiere autorización del autor.
- Idioma limitado: solo se declara hebreo (`he`); no hay evidencia de soporte multilingüe.
- Métricas moderadas en palabras: WER 0,5138 frente a CER 0,1290 sugiere que, aunque la transcripción a nivel de carácter es razonable, la precisión a nivel de palabra es baja, especialmente sin modelo de lenguaje.
- Sesgos desconocidos: no se documenta la distribución de escritores, estilos ni calidad de escaneo del dataset `hhd-optionb-split`, por lo que puede degradarse fuera de ese dominio.
- Riesgo de alucinación en transcripción: los modelos CTC pueden producir sustituciones e inserciones no presentes en la imagen, especialmente con decodificación greedy y sin LM.
- No hay información sobre cuantización ni formatos optimizados para despliegue en producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-geom4-s42
- Dataset de entrenamiento referido en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Archivo de resultados referido en la model card: `results.json` (ubicado previsiblemente en el repositorio del modelo; no se proporciona URL directa)
- Paper, blog, repositorio de código o demo: no disponible
