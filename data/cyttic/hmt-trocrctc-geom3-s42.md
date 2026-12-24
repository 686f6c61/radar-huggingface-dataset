# cyttic/hmt-trocrctc-geom3-s42

## Resumen

`cyttic/hmt-trocrctc-geom3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en TrOCR con cabecera CTC, publicado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer` (oleada 1). El modelo se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del split de desarrollo, y esta instancia concreta corresponde a la variante de aumento `geom3` con semilla 42.

El modelo resuelve la transcripcion de lineas de texto manuscrito en hebreo (`he`), generando la secuencia de caracteres directamente mediante decodificacion greedy con CTC, sin modelo de lenguaje auxiliar. Sobre el conjunto de test HHD Option-B obtiene un CER de 0,0727 y un WER de 0,3242, cifras que lo convierten en una referencia util para comparar el efecto de distintas estrategias de aumento geometrico en tareas de HTR.

Su relevancia es acotada pero concreta: se trata de un checkpoint experimental de investigacion, con unos 87,3 millones de parametros y un repositorio de 0,3 GB en formato safetensors, pensado para reproducir y auditar el estudio de transferencia de metricas entre configuraciones de aumento. No es un modelo generalista ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabecera CTC (vision encoder + decoder CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (Transformer-based Optical Character Recognition) combinada con decodificacion CTC. En esta variante `trocrctc`, la salida no se genera con un decoder autoregresivo de lenguaje, sino con una cabecera CTC que alinea directamente las representaciones visuales con la secuencia de caracteres objetivo. Esto implica que la inferencia se realiza con decodificacion greedy, sin reescorado por modelo de lenguaje, tal como indica la model card.

El entrenamiento se ha llevado a cabo sobre el split de entrenamiento de `cyttic/hhd-optionb-split` con exclusion de los escritores presentes en el split de desarrollo, un diseno de evaluacion que mide generalizacion a escritores no vistos. La instancia publicada corresponde a la configuracion de aumento `geom3` con semilla 42, dentro de la oleada 1 del estudio `htr-metrics-transfer`. No se detalla en la informacion disponible el numero de tokens o lineas de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de ajuste fino adicionales o tecnicas de regularizacion especificas.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sobre imagenes de lineas de texto.
- Transcripcion a nivel de caracter con decodificacion CTC greedy.
- Evaluacion reproducible mediante CER y WER frente al conjunto HHD Option-B.
- Funcionamiento sin modelo de lenguaje externo, lo que reduce dependencias en despliegue.
- Entrenado y evaluado sobre escritores disjuntos, lo que permite medir generalizacion a escritores no vistos.
- No dispone de soporte de tool calling, razonamiento multi-paso ni capacidades de agente.
- No soporta otros idiomas distintos del hebreo segun los metadatos.
- No dispone de modo de vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo puede transcribir lineas escaneadas de documentos historicos o administrativos, proporcionando una linea base con CER de 0,0727 en el benchmark HHD Option-B.
- Investigacion en aumento de datos para HTR: al estar etiquetado como `geom3` y semilla 42 dentro de una oleada concreta, sirve para comparar el impacto de transformaciones geometricas frente a otras configuraciones del mismo estudio.
- Evaluacion de generalizacion a escritores no vistos: el diseno de entrenamiento excluyendo los escritores de desarrollo permite usarlo como referencia en experimentos de robustez.
- Pipeline de OCR sin modelo de lenguaje: en entornos con restricciones de recursos, la decodificacion CTC greedy evita cargar un LM adicional y simplifica el despliegue.
- Anotacion asistida en proyectos de transcripcion: puede predecir transcripciones iniciales que luego revisan anotadores humanos, reduciendo el tiempo de etiquetado.
- Reproduccion de resultados academicos: el checkpoint permite verificar las metricas publicadas en el `results.json` del autor y auditar el protocolo experimental.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,0727 | 0,3242 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de proposito general. Tampoco se ofrecen comparativas con otros checkpoints del estudio en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en precision completa (FP32) para 87,3 millones de parametros, y alrededor de 0,18 GB en FP16/BF16, sin contar activaciones ni el encoder de vision.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas por lotes pequenas.
- Opciones de despliegue: al estar en safetensors y no ser un modelo de chat, el despliegue tipico seria con PyTorch o Transformers en un script de inferencia; no hay evidencia en la informacion disponible de soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom3-s42 | 87,3 M | no disponible | CER 0,0727 / WER 0,3242 (HHD Option-B) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros checkpoints de la oleada `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR base (referencia general) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Modelo restringido a hebreo; no debe esperarse buen rendimiento en otros idiomas.
- Al no emplear modelo de lenguaje en la decodificacion, los errores de caracter no se corrigen contextualmente, lo que se refleja en un WER de 0,3242.
- Es un checkpoint experimental de investigacion (una semilla y una configuracion de aumento concretas), no un modelo validado para produccion.
- Riesgo de alucinacion en transcripcion: con decodificacion CTC greedy puede producir caracteres espurios en imagenes de baja calidad o con ruido.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion demografica o de escritores.
- Sin datos publicados sobre cuantizacion, contexto de entrada maximo ni latencia, lo que limita la planificacion de despliegues en produccion.
- El modelo cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom3-s42
- Dataset citado en la model card: `cyttic/hhd-optionb-split` (referencia textual; no se proporciona URL en la informacion disponible)
- Archivo de resultados citado: `results.json` dentro del repositorio del modelo (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
