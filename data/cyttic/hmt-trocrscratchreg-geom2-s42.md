# cyttic/hmt-trocrscratchreg-geom2-s42

## Resumen

`cyttic/hmt-trocrscratchreg-geom2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` como parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`. El modelo se basa en la arquitectura TrOCR, entrenada desde cero (*scratchreg*) con decodificación CTC sobre escritura manuscrita en hebreo (`he`).

El modelo concreto corresponde a la variante de aumento `geom2` con semilla 42, y se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` de train excluyendo los escritores del conjunto de desarrollo, para evaluar la transferencia de métricas entre particiones. Con 22,4 millones de parámetros, es un modelo compacto orientado a la transcripción línea a línea de texto manuscrito en hebreo.

Su interés para desarrolladores e investigadores reside en que documenta una metodología reproducible de aumentación geométrica para HTR en un idioma de bajos recursos como el hebreo, con métricas publicadas (CER 0,2097, WER 0,7550) y código/resultados accesibles. La licencia CC BY-NC-SA 4.0 restringe su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer) con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un transformer encoder-decoder diseñado para reconocimiento óptico de caracteres, en este caso adaptado a texto manuscrito (HTR). Se ha entrenado desde cero (*scratch*) con decodificación CTC con corrección de regularización (*scratchreg*), y con una estrategia de aumento geométrico (`geom2`) sobre las imágenes de entrada.

El entrenamiento se realizó sobre la partición de train de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo. La evaluación publicada se hizo sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje. Los detalles metodológicos completos se encuentran, según el autor, en el fichero `results.json` del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea en hebreo.
- Decodificación end-to-end mediante CTC, sin modelo de lenguaje externo en la configuración de evaluación publicada.
- Funciona con imágenes de texto manuscrito como entrada y produce la transcripción alfanumérica como salida.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión general, audio ni generación de texto libre: es un modelo específico de transcripción.
- Capacidad multilingüe limitada al hebreo (`he`), según los metadatos del repositorio.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas manuscritas escaneadas y puede integrarse en un pipeline de OCR/HTR para digitalizar colecciones documentales con un modelo ligero de 22,4 M de parámetros.
- Investigación en HTR de bajos recursos: permite reproducir el estudio de aumento geométrico (`geom2`, semilla 42) y comparar métricas CER/WER con otras variantes del mismo autor.
- Extracción de texto en formularios manuscritos: transcripción línea a línea para procesos de indexación de formularios digitalizados en hebreo.
- Benchmark educativo de arquitecturas TrOCR con CTC: sirve como referencia compacta para evaluar el efecto de la aumentación geométrica en la transferencia de métricas.
- Buscado y recuperación de información en corpus manuscritos: una vez transcrito el texto, se puede alimentar un índice de búsqueda; el modelo realiza la fase de transcripción.
- Validación de la transferencia de métricas entre particiones (dev vs. test): útil para investigadores que diseñan protocolos de evaluación de HTR y desean replicar el protocolo con escritores separados.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | HHD Option-B test (greedy, sin LM) | 0,2097 |
| WER | HHD Option-B test (greedy, sin LM) | 0,7550 |

No se han publicado resultados comparativos de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de reconocimiento de texto manuscrito y no de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 M de parámetros, el modelo en FP32 ocupa aproximadamente 90 MB de pesos, y en FP16 alrededor de 45 MB. La VRAM total para inferencia de imagen a texto es del orden de 1 a 2 GB, dependiendo del tamaño de lote y de la resolución de la imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente (RTX 3050, RTX 3060, T4, etc.).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU integrada o dedicada reciente.
- Opciones de despliegue: al ser un modelo TrOCR estándar en safetensors, cabe esperar compatibilidad con `transformers` de Hugging Face (no confirmado en la información disponible); no se han publicado configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el tamaño del modelo permite inferencia en tiempo real en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-geom2-s42 | 22,4 M | No disponible | CER 0,2097 / WER 0,7550 (HHD Option-B test) | CC BY-NC-SA 4.0 | Hugging Face |
| cyttic/hmt-trocrscratchreg-* (otras variantes de aumento del mismo autor) | ~22,4 M | No disponible | No disponible en esta informacion | CC BY-NC-SA 4.0 | Hugging Face (según nomenclatura) |
| Modelos TrOCR generales de Microsoft | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a las variantes del mismo estudio; no se dispone de datos públicos comparables para modelos HTR de hebreo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para hebreo manuscrito; el rendimiento en otros idiomas no está garantizado.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- Las métricas publicadas (CER 0,2097; WER 0,7550) son sobre un único conjunto (HHD Option-B test) con decodificación greedy y sin modelo de lenguaje, por lo que el rendimiento puede degradarse en dominios o escritores distintos.
- El modelo se ha entrenado desde cero con una partición de escritores concreta; es posible que aparezca sesgo hacia los estilos de escritura del conjunto de entrenamiento.
- No se han publicado detalles sobre el número de tokens, la composición del dataset ni la longitud de contexto de entrenamiento.
- Riesgo de errores de transcripción y alucinación de caracteres en imágenes de baja calidad, ruido o caligrafías no vistas.
- No apto para tareas fuera del HTR, como generación de texto libre, razonamiento o diálogo.
- No se han publicado configuraciones de despliegue probadas ni datos de latencia; el usuario debe validar la integración en su pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-geom2-s42
- Conjunto de datos citado en la model card: `cyttic/hhd-optionb-split` (búsqueda en https://huggingface.co/cyttic)
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales para este modelo.
