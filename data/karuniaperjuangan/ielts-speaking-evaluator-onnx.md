# karuniaperjuangan/ielts-speaking-evaluator-onnx

## Resumen

`ielts-speaking-evaluator-onnx` es un regresor multimodal en formato ONNX desarrollado por el usuario `karuniaperjuangan` que evalúa respuestas de la prueba oral de IELTS y predice las cuatro bandas oficiales (fluency and coherence, lexical resource, grammatical range and accuracy y pronunciation) junto con la banda global (`overall`), en una escala de 1.0 a 9.0. Se construye sobre el backbone `Alibaba-NLP/gte-modernbert-base` (149 millones de parámetros, contexto de 512 tokens) y fusiona sus representaciones textuales con 18 características multimodales: 10 de tipo léxico, cohesión y fillers del transcript y 8 de tipo acústico/prosódico extraídas con WavLM.

Su relevancia práctica radica en que está empaquetado para ejecutarse en navegador mediante ONNX Runtime Web y WASM, con cuantización de pesos a 8 bits que reduce el artefacto de 598,73 MB en FP32 a 164,34 MB. Además, el entrenamiento aplica un 35 % de *dropout* de modalidad acústica, lo que permite usarlo en modo solo texto cuando no hay audio disponible. El modelo se publica bajo licencia Apache 2.0 y está orientado exclusivamente a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (RoPE + GeGLU) con fusión multimodal de 18 características léxicas y acústicas/prosódicas; cabeza de regresión multi-salida (5 bandas) |
| Parametros totales | 149 millones (backbone `Alibaba-NLP/gte-modernbert-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | ONNX weight-only 8-bit `MatMulNBits` (`block_size=32`) y `QUInt8` Gather; artefacto de 164,34 MB frente a 598,73 MB en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (entradas `input_ids: int64[1, L]`, `attention_mask: int64[1, L]`, `features: float32[1, 18]`; salida `scores: float32[1, 5]`) |

## Arquitectura y entrenamiento

El modelo parte del backbone `Alibaba-NLP/gte-modernbert-base`, un transformer encoder de 149 millones de parámetros con RoPE y activación GeGLU y una ventana máxima de 512 tokens. Sobre las representaciones del encoder se concatena un vector de 18 características multimodales: 10 derivadas del transcript (métricas léxicas, de cohesión y de muletillas) y 8 de resumen acústico/prosódico obtenidas con WavLM. La cabeza de salida es un regresor multi-cabeza que devuelve cinco valores simultáneos: `overall`, `fluency`, `lexical`, `grammar` y `pronunciation`. La banda de pronunciación fusiona explícitamente la señal acústica cuando se suministra audio, y el modelo admite modo solo texto gracias a un 35 % de *dropout* de modalidad acústica durante el entrenamiento.

La supervisión es 100 % humana y sin destilación de LLM, según indica la model card. Los datos proceden de `Amanafif554/IELTS-Dataset-WAV-and-Trasnscription`, SpeechOcean762, `felixnatanaelbutarbutar/coherence-speaking-part2-ielts`, transferencia de las dimensiones LR/GRA desde `qwertyuiopasdfg/IELTs-Speaking-answer`, `Binhminh1210/ieltsspeaking-testbank` y ejemplos propios de bandas 5 a 9. La conversión a ONNX aplica cuantización de pesos a 8 bits con `MatMulNBits` (`block_size=32`) y `QUInt8` Gather, manteniendo una diferencia media absoluta de 0,0499 bandas respecto al modelo FP32 (máximo 0,3441) sobre 64 ejemplos, con MAE de 0,6017 en FP32 frente a 0,6068 en ONNX de 8 bits.

## Capacidades

- Predicción de las cuatro bandas oficiales de IELTS Speaking (fluency and coherence, lexical resource, grammatical range and accuracy, pronunciation) y de la banda global `overall` en escala 1.0 a 9.0.
- Evaluación multimodal texto + audio: incorpora características acústicas y prosódicas de WavLM para la puntuación de pronunciación y fluidez.
- Modo alternativo solo texto (`has_audio = 0`) para evaluar transcripts sin audio.
- Ejecución en navegador mediante ONNX Runtime Web y WebAssembly, sin necesidad de servidor backend.
- Inferencia sobre secuencias de hasta 512 tokens.
- Salida numérica continua por dimensión, apta para calibrar con un fichero `calibration.json` externo.
- Combinación con el modelo complementario `karuniaperjuangan/ielts-speaking-acoustic-onnx` para mezclar la puntuación acústica de pronunciación y fluidez.
- No dispone de generación de texto, tool calling ni razonamiento multi-paso: es un regresor de clasificación/regresión de una sola pasada.

## Casos de uso

- Plataformas de preparación de IELTS en navegador: el modelo se carga con ONNX Runtime Web y WASM y devuelve las cinco bandas directamente en el cliente, sin enviar el audio o el transcript a un servidor, lo que encaja con escenarios de privacidad y coste cero de backend.
- Corrección automática de simulacros de speaking en academias: con un clip y su transcript se obtiene una banda provisional por cada criterio oficial, útil para dar retroalimentación inmediata y priorizar qué dimensión trabajar.
- Evaluación formativa en aplicaciones móviles o web de autoestudio: al admitir modo solo texto, el estudiante puede pegar un transcript y recibir una estimación de banda sin necesidad de grabar audio.
- Investigación sobre evaluación automática del habla: el modelo sirve como línea base reproducible con pesos ONNX, métricas publicadas y datasets de origen documentados para comparar sistemas de *spoken language assessment*.
- Monitorización de progreso a lo largo del tiempo: al producir valores continuos por dimensión, permite trazar la evolución de un estudiante sesión a sesión y detectar estancamientos en gramática o léxico.
- Filtrado previo en procesos de selección o nivelación lingüística: con un umbral de banda y el intervalo de confianza aproximado derivado de las métricas de validación, se puede clasificar candidatos y derivar solo los casos dudosos a revisión humana.
- Integración en pipelines de datos educativos: los transcripts con etiquetas de banda generadas por el modelo pueden emplearse para enriquecer corpus de investigación, siempre con revisión humana por el MAE documentado.

## Benchmarks y rendimiento

Validación retenida en modo multimodal completo (texto + características acústicas/WavLM, 1850 clips):

| Indicador | MAE (bandas) | RMSE | Pearson r | QWK (0,5 banda) | Dentro de ±0,5 | Dentro de ±1,0 |
|---|---:|---:|---:|---:|---:|---:|
| `overall` | 0,907 | 1,190 | 0,666 | 0,638 | 53,1 % | 73,5 % |
| `fluency` | 0,871 | 1,198 | 0,616 | 0,555 | 58,3 % | 73,6 % |
| `lexical` | 0,947 | 1,311 | 0,709 | 0,693 | 52,6 % | 71,5 % |
| `grammar` | 1,094 | 1,582 | 0,665 | 0,650 | 53,6 % | 67,0 % |
| `pronunciation` | 0,502 | 0,690 | 0,802 | 0,781 | 82,2 % | 93,7 % |
| Media | 0,864 | — | 0,691 | 0,663 | — | — |

Validación retenida en modo solo texto (`has_audio = 0`):

| Indicador | MAE (bandas) | RMSE | Pearson r | QWK (0,5 banda) | Dentro de ±0,5 | Dentro de ±1,0 |
|---|---:|---:|---:|---:|---:|---:|
| `overall` | 0,553 | 0,806 | 0,855 | 0,829 | 78,0 % | 90,1 % |
| `fluency` | 0,515 | 0,730 | 0,863 | 0,823 | 77,3 % | 90,9 % |
| `lexical` | 0,570 | 0,813 | 0,849 | 0,836 | 74,2 % | 89,4 % |
| `grammar` | 0,575 | 0,844 | 0,837 | 0,825 | 72,7 % | 87,9 % |
| `pronunciation` | 0,480 | 0,673 | 0,874 | 0,834 | 78,8 % | 93,9 % |
| Media | 0,539 | — | 0,856 | 0,829 | — | — |

Paridad FP32 frente a ONNX de 8 bits (64 ejemplos): diferencia media absoluta de 0,0499 bandas, diferencia máxima de 0,3441, MAE de 0,6017 en FP32 y 0,6068 en ONNX de 8 bits. No hay benchmarks comparativos contra otros sistemas en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB; artefacto ONNX de 8 bits de 164,34 MB, frente a 598,73 MB en FP32. Con cuantización de 8 bits, la inferencia sobre el backbone de 149 millones de parámetros requiere del orden de 200 a 400 MB de memoria, cifra estimada y no publicada por el autor.
- Ejecución en CPU y navegador mediante ONNX Runtime Web compilado a WASM, sin necesidad de GPU.
- En GPU, cualquier acelerador con soporte de ONNX Runtime (RTX 4090, A100, H100, GPU integradas) es sobradamente suficiente dado el tamaño reducido del modelo; los requisitos concretos de VRAM no están documentados.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en servidor, o conversión a otros runtimes ONNX compilados. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un regresor encoder-only.
- Latencia y throughput: no disponibles en la información proporcionada. Con 512 tokens de contexto máximo y 149 millones de parámetros cuantizados a 8 bits, se espera una latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros sistemas de evaluación automática de IELTS Speaking en la información proporcionada. Como referencia estructural:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karuniaperjuangan/ielts-speaking-evaluator-onnx` | Regresor multimodal texto+acústica ONNX | 149 M | 512 tokens | Apache 2.0 | Hugging Face, ejecutable en navegador |
| `Alibaba-NLP/gte-modernbert-base` | Encoder ModernBERT de embeddings generales | 149 M | 512 tokens | No disponible en esta ficha | Hugging Face |
| `karuniaperjuangan/ielts-speaking-acoustic-onnx` | Modelo acústico complementario | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

No se identifican alternativas públicas equivalentes de evaluación multimodal de IELTS Speaking con aritmética ONNX para navegador. Los resultados de otros evaluadores comerciales o académicos no son comparables directamente por diferencias de protocolo, dataset y granularidad de etiquetas.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se ha validado su comportamiento en otros idiomas ni con acentos no representados en los datasets de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones poco fiables fuera de la distribución de entrenamiento (bandas atípicas, transcripciones ruidosas, respuestas muy cortas o fuera de la Parte 2 de IELTS).
- El MAE en modo multimodal completo es de 0,86 bandas de media, con un 26,5 % de predicciones fuera del margen de ±1,0 banda para `overall`. En modo solo texto el MAE baja a 0,54, pero el corregidor independiente debe validar el modo de uso antes de producción.
- Las puntuaciones acústicas requieren mezcla con `karuniaperjuangan/ielts-speaking-acoustic-onnx` y calibración mediante `calibration.json`; sin ese paso, las bandas no están calibradas y pueden presentar sesgos sistemáticos.
- Dependencia de métricas externas para el audio: el modelo no procesa audio crudo por sí mismo, sino un vector de 8 características acústicas precalculadas con WavLM y 10 características del transcript, lo que obliga a mantener el pipeline de extracción sincronizado con el entrenamiento.
- El repositorio no documenta sesgos conocidos por género, acento o nivel socioeconómico, y los datasets de origen son heterogéneos; conviene auditar sesgos antes de usarlo en decisiones de nivelación con efectos reales sobre personas.
- Licencia Apache 2.0: permite uso comercial con atribución y con la inclusión del aviso de licencia, pero el autor no ofrece garantías sobre la idoneidad de la puntuación como certificación oficial de IELTS.
- No debe utilizarse como sustituto de un examinador acreditado: las bandas son estimaciones automáticas y el propio modelo las compara con etiquetas humanas en los benchmarks.
- Contexto máximo de 512 tokens: respuestas extensas deben truncarse o segmentarse, lo que puede degradar la estimación de fluidez y gramática.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karuniaperjuangan/ielts-speaking-evaluator-onnx
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Modelo acústico complementario: https://huggingface.co/karuniaperjuangan/ielts-speaking-acoustic-onnx
- Dataset `felixnatanaelbutarbutar/coherence-speaking-part2-ielts`: https://huggingface.co/datasets/felixnatanaelbutarbutar/coherence-speaking-part2-ielts
- Dataset `Amanafif554/IELTS-Dataset-WAV-and-Trasnscription`: https://huggingface.co/datasets/Amanafif554/IELTS-Dataset-WAV-and-Trasnscription
- Dataset `qwertyuiopasdfg/IELTs-Speaking-answer`: https://huggingface.co/datasets/qwertyuiopasdfg/IELTs-Speaking-answer
- Dataset `Binhminh1210/ieltsspeaking-testbank`: https://huggingface.co/datasets/Binhminh1210/ieltsspeaking-testbank
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
