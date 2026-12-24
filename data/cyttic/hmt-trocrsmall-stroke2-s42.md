# cyttic/hmt-trocrsmall-stroke2-s42

## Resumen
`cyttic/hmt-trocrsmall-stroke2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, handwritten text recognition) en hebreo, desarrollado por el autor `cyttic` como parte de un estudio de aumento de datos (`htr-metrics-transfer`). Concretamente corresponde a la variante de arquitectura `trocrsmall` entrenada con la estrategia de augmentación `stroke2` y semilla 42, lo que permite estudiar cómo afecta la aumentación de trazos al rendimiento de transcripción en hebreo.

El modelo resuelve un problema clásico y difícil dentro de la visión por computador aplicada a documentos: convertir imágenes de escritura manual hebrea en transcripción secuencial, usando un esquema de entrenamiento con CTC (Connectionist Temporal Classification) y decodificación greedy. Su relevancia es doble: por un lado, aporta un artefacto reproducible y trazable (semilla, augmentación y split de datos documentados) para la comunidad de HTR; por otro, pone a disposición una arquitectura compacta (22,4 M de parámetros y menos de 0,2 GB de pesos) que cabe en hardware modesto.

Con una métrica reportada de CER 0,1756 y WER 0,6377 en el conjunto de test HHD Option-B, el modelo se sitúa como una pieza experimental de referencia para investigar transferencia de métricas y aumento de datos en idiomas de alfabeto no latino. El repo es extremadamente ligero (0,1 GB), lo que facilita su descarga y evaluación local aunque las descargas publicadas sean, de momento, 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `trocrsmall` (familia de modelos de HTR tipo CNN + Transformer/CTC; detalle interno no disponible) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de clasificación secuencial tipo CTC sobre imagen; no es un LLM) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo; no se publican cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tags / tarea | htr, ctc |
| Pipeline Hugging Face | no disponible |
| Tamaño del repo | 0.1 GB |
| Fecha de creación | 2026-11-02 |
| Ultima actualización | 2026-12-17 |

## Arquitectura y entrenamiento
La arquitectura corresponde a la clase `trocrsmall` dentro del estudio de transferencia de métricas `htr-metrics-transfer`: un modelo de reconocimiento de línea/imagen que produce una secuencia de símbolos mediante CTC, decodificada en inferencia con greedy decoding y sin modelo de lenguaje externo. Con 22,4 M de parámetros, se trata de un modelo delgado orientado a entrenamiento reproductible y evaluación rápida, no a explotar memorización en datos masivos.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split`, tomando el split de entrenamiento y excluyendo los escritores presentes en el split de desarrollo (`dev writers`), lo que evita fugas por autor. La variante `stroke2` indica una estrategia de augmentación orientada a los trazos de la escritura; la semilla es 42. La evaluación se hace sobre el test HHD Option-B, y los detalles completos se remiten a `results.json` del repo. No se publican detalles sobre composición del dataset, número total de líneas/tokens de entrenamiento ni sobre uso de RLHF/DPO (no aplicable al ser un modelo CTC supervisado con etiquetas de transcripción).

## Capacidades
- Reconocimiento de texto manuscrito en hebreo sobre imágenes (líneas de texto).
- Transcripción secuencial con CTC y decodificación greedy (sin LM).
- Salida de texto crudo y métricas de evaluación CER/WER (CER 0,1756; WER 0,6377 en test).
- Base experimental para estudiar transferencia de métricas y aumento de datos (`htr-metrics-transfer`).
- No es un modelo conversacional: no dispone de soporte de tool calling, agentes, modo thinking ni capacidades multilingües más allá del hebreo.
- No incorpora visión general ni audio; su única tarea es HTR en hebreo.

## Casos de uso
- Investigación reproducible en HTR: reentrenar y comparar contra otras semillas y augmentaciones del mismo framework (`stroke2`, `trocrsmall`, `s42`) para cuantificar si la augmentación mejora CER/WER en hebreo.
- Baseline académica para alfabetos no latinos: servir como referencia de 22,4 M de parámetros frente a modelos más grandes en benchmarks de reconocimiento de manuscritos hebreos.
- Evaluación de pipelines de HTR con CTC: integrar el checkpoint en un pipeline de decodificación greedy para medir el efecto de técnicas posteriores (beam search, LM externo) sobre el CER base.
- Digitalización experimental de documentos hebreos: procesar líneas manuscritas de archivos o colecciones y obtener una transcripción útil como primer paso (requiere revisión humana por el WER de 0,6377).
- Estudio de fugas de datos en entrenamiento HTR: reproducir el protocolo que excluye a los escritores del dev para comparar cómo cambian las métricas con y sin esa exclusión.
- Formación y docencia: ejemplo práctico de cómo documentar (seed, aug, split, resultados) un experimento de aprendizaje profundo reproducible en un repo pequeño (0,1 GB).

## Benchmarks y rendimiento
| Metrica | Conjunto | Decodificacion | LM | Valor |
|---|---|---|---|---|
| CER | HHD Option-B test | greedy | sin LM | 0,1756 |
| WER | HHD Option-B test | greedy | sin LM | 0,6377 |

No se han publicado más resultados comparativos en la información disponible. Los datos completos remiten a `results.json` del repositorio. No se deben extrapolar comparaciones con otros modelos sin acceso a ese archivo.

## Requisitos de hardware
- VRAM estimada para inferencia: cabe en cualquier GPU consumer reciente (menos de 1 GB de VRAM en fp32 para 22,4 M de parámetros, aproximadamente 90 MB de pesos; el repositorio pesa 0,1 GB). No es necesario hardware de datacenter para inferencia.
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; las GPUs de datacenter (A100, H100) solo serían relevantes para entrenamiento.
- Cabe en consumer GPU: sí, en GPUs como RTX 3050, RTX 4060, RTX 4090 o incluso iGPUs recientes con ejecución en CPU sin problema.
- Opciones de despliegue: carga directa con `transformers`/PyTorch desde safetensors; no se publican exports GGUF ni integración específica con vLLM, TGI o Ollama (no disponible). Para CPU, es viable exportar a ONNX o similar, si bien no se proporciona ese formato.
- Latencia y throughput estimados: no disponible en la información publicada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / tarea | CER / WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-stroke2-s42 | 22,4 M | HTR hebreo (CTC) | 0,1756 / 0,6377 (HHD Option-B test) | CC-BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | HTR hebreo (CTC) | no disponible en esta ficha | presumiblemente CC-BY-NC-SA 4.0 | etc., no disponible |
| Modelos HTR hebreos comparables de la comunidad | no disponible | HTR hebreo | no disponible | no disponible | no disponible |

No se dispone de comparaciones oficiales con modelos externos de HTR en hebreo en la información proporcionada. La comparativa más fiable es dentro del propio estudio `htr-metrics-transfer` (otras semillas y augmentaciones), accesible a través del repo.

## Limitaciones y advertencias
- El modelo está entrenado exclusivamente en hebreo (`he`); cualquier otro idioma o alfabeto no es un caso soportado.
- El WER reportado (0,6377) es elevado: la transcripción se obtiene con decodificación greedy y sin LM, por lo que no es apta para producción sin post-proceso o revisión humana.
- Riesgo de sesgo de escritor: los datos de entrenamiento excluyen a los escritores del split dev, lo que reduce fugas, pero puede penalizar la generalización a estilos de escritura no vistos.
- Sin arquitectura de tool calling, sin modo conversacional y sin capacidades de razonamiento general; no debe usarse para tareas distintas a la transcripción de manuscritos hebreos.
- Licencia CC-BY-NC-SA 4.0: uso comercial prohibido; obras derivadas deben compartirse bajo la misma licencia. No apta para productos comerciales sin licencia adicional.
- No se publican cuantizaciones oficiales ni pipelines de inferencia listos; hay que construir el pipeline (imagen → logits CTC → decodificación) y validar el preprocesado esperado de la arquitectura `trocrsmall`.
- El número de descargas y likes es 0: el modelo no ha sido validado por la comunidad; falta evidencia de robustez en dominios distintos al del conjunto HHD.
- El resultado reportado depende de un único conjunto de test (HHD Option-B) y una única semilla (42); no hay intervalos de confianza publicados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-stroke2-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referencia en model card; no se proporciona URL directa en la información recibida)
- Resultados completos: `results.json` dentro del repositorio del modelo
- Estudio de referencia: `htr-metrics-transfer` (nombre del estudio en model card; no se proporciona URL directa)
- Otros enlaces (papers, blogs, demos): no disponible
