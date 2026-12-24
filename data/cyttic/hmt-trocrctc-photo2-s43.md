# cyttic/hmt-trocrctc-photo2-s43

## Resumen

`cyttic/hmt-trocrctc-photo2-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR con cabeza CTC, publicado por el usuario cyttic como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. La variante concreta combina la arquitectura `trocrctc` con la estrategia de aumento `photo2` y la semilla 43, y esta orientada al reconocimiento de texto manuscrito en hebreo.

El modelo se entrena sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento, excluyendo los escritores de validacion) y se evalua sobre el split de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje. Los resultados reportados por el autor son CER 0,1247 y WER 0,5044. Se distribuye en formato safetensors con un total de 87.279.756 parametros y un tamano de repositorio de 0,3 GB.

Su relevancia es acotada: no es un modelo listo para produccion ni un lanzamiento comercial, sino un artefacto de investigacion reproducible para comparar el efecto de distintas politicas de aumento fotografico en HTR. La licencia CC BY-NC-SA 4.0 restringe explicitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (etiqueta `trocrctc`) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR (Transformer de vision-codificador y Transformer de texto-decodificador) con salida CTC, lo que permite entrenar y decodificar secuencias de caracteres sin un vocabulario explicito de subpalabras en el decodificador. El identificador `trocrctc` confirma la variante CTC frente a la TrOCR generativa estandar. El repositorio tiene 0,3 GB y 87,3 millones de parametros, un tamano coherente con un TrOCR base equipado con una cabeza CTC adicional.

El entrenamiento utiliza el split de entrenamiento de `cyttic/hhd-optionb-split` con los escritores de desarrollo excluidos, aplicando el aumento de imagen `photo2` y la semilla 43. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, el esquema de optimizacion ni si se aplicaron tecnicas de RLHF/DPO; al tratarse de un modelo de reconocimiento, no se emplea ajuste por preferencias.

## Capacidades

- Reconocimiento optico de texto manuscrito (HTR) en hebreo, con decodificacion CTC greedy.
- Acepta imagenes de texto manuscrito y produce secuencias de caracteres.
- Evaluado sin modelo de lenguaje externo, es decir, el modelo funciona de forma autonoma en inferencia.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades multimodales adicionales (audio, vision general o thinking mode) mas alla del reconocimiento de imagen.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo puede procesar imagenes de documentos historicos o administrativos y devolver la transcripcion caracter por caracter, util para proyectos de preservacion documental.
- Estudio comparativo de aumentos de datos: al estar etiquetado por estrategia (`photo2`) y semilla (43), sirve como punto de control experimental para medir el impacto de fotometrias sinteticas en CER/WER.
- Linea base reproducible con CTC: permite comparar enfoques CTC frente a decodificadores generativos en condiciones controladas de datos y entrenamiento.
- Preetiquetado asistido en un pipeline de anotacion: la salida CTC puede usarse como propuesta inicial que un anotador humano revisa, reduciendo el coste de etiquetado en fondos documentales en hebreo.
- Evaluacion de robustez ante fotografias: el aumento `photo2` se orienta a variaciones de iluminacion y captura; el modelo resulta adecuado para validar el comportamiento con imagenes tomadas con camara movil.
- Investigacion academica en HTR: artefacto citable y reproducible con pesos publicos para replicar el estudio y crear variantes con otras semillas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,1247 |
| WER | 0,5044 |
| Decodificacion | Greedy |
| Modelo de lenguaje | Ninguno |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a una tarea de reconocimiento de texto) ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 0,35 GB de pesos, aproximadamente 1 GB incluyendo activaciones en imagenes de resolucion moderada.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; no se requieren aceleradores de datacenter como A100 o H100.
- Compatible con GPU de consumo: si, incluida la serie RTX 20/30/40 y GPUs integradas con unidad tensor suficiente; el modelo tambien es viable en CPU para cargas por lotes.
- Opciones de despliegue: carga directa con PyTorch/Transformers o exportacion a ONNX; no se documentan recetas especificas para vLLM, TGI u Ollama, que no estan orientados a modelos HTR.
- Latencia y throughput: no disponible; el repositorio no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HTR hebreo | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-photo2-s43 | 87,3 M | no disponible | CC BY-NC-SA 4.0 | si (dato del autor) | Hugging Face |
| TrOCR base estandar | ~334 M | no disponible | MIT (referencia) | no especifico | Hugging Face |
| Otros modelos del estudio `htr-metrics-transfer` | 87,3 M | no disponible | CC BY-NC-SA 4.0 | si | Hugging Face |

No se dispone de comparativas publicadas con CER/WER de modelos competidores en la informacion disponible, por lo que no es posible establecer una comparacion numerica fiable.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la atribucion y la comparticion bajo la misma licencia.
- El WER de 0,5044 es elevado; no se recomienda su uso directo en produccion sin revision humana o un modelo de lenguaje de rescoring.
- El modelo esta entrenado exclusivamente para hebreo; no hay garantia de rendimiento en otros idiomas.
- No se documentan sesgos concretos, pero el entrenamiento sobre un conjunto limitado de escritores puede degradar el rendimiento con escrituras fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion a nivel de caracteres en imagenes de baja calidad; la decodificacion CTC es especialmente sensible a segmentacion deficiente.
- No hay informacion sobre cuantizaciones ni sobre despliegue en frameworks de servidor de alto rendimiento; el soporte de herramientas es inexistente.
- Repositorio con 0 descargas y 0 likes: no existe evidencia de validacion externa ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo2-s43
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa)
- Repositorio de resultados: `results.json` (referenciado en la model card; no se proporciona URL directa)
