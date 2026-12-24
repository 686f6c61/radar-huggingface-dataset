# cyttic/hmt-trocrsmall-none-s42

## Resumen

`cyttic/hmt-trocrsmall-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con un cabezal CTC y publicado por el usuario `cyttic`. Forma parte de un estudio de aumento de datos denominado «htr-metrics-transfer», en el que se compara el modelo base `trocrsmall` sin aumento (`augmentation: none`) con semilla 42. El conjunto de entrenamiento es `cyttic/hhd-optionb-split` (parte de train sin los escritores de dev) y la evaluacion se hace sobre el conjunto de test HHD Option-B.

El modelo pesa 22.421.004 parametros y se distribuye en formato safetensors con un tamano de repositorio de 0,1 GB. Su unica lengua declarada es el hebreo (`he`), y la licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. En la model card se reporta un CER de 0,2326 y un WER de 0,7603 con decodificacion greedy y sin modelo de lenguaje, cifras que deben interpretarse en el contexto de una tarea de transcripcion de manuscrito hebreo y no como rendimiento general de un LLM.

No hay apenas informacion publica sobre la arquitectura interna, los datos exactos de entrenamiento ni los benchmarks fuera de esas dos metricas; los datos que faltan se marcan como «no disponible» a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cabezal CTC sobre un backbone de reconocimiento; el nombre `trocrsmall` sugiere una variante tipo TrOCR, sin confirmar) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en HTR se habla de longitud de secuencia de entrada, no de contexto) |
| Tipos de cuantizacion | No disponible (solo safetensors; no se publican GGUF ni ONNX) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tarea / pipeline | HTR (reconocimiento de texto manuscrito), cabezal CTC |
| Dataset de entrenamiento | `cyttic/hhd-optionb-split` (train sin escritores de dev) |
| Dataset de evaluacion | HHD Option-B test |
| Decodificacion | Greedy, sin modelo de lenguaje |
| Semilla | 42 |
| Aumento de datos | Ninguno (`none`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura mas alla de las etiquetas `htr` y `ctc`. El identificador `trocrsmall` apunta a un modelo de reconocimiento de texto manuscrito de tamano reducido, probablemente basado en un encoder visual seguido de un decodificador CTC o de un cabezal de clasificacion por paso temporal; sin embargo, no se especifica el backbone (ViT, CNN, etc.), la resolucion de entrada, el vocabulario ni la longitud maxima de secuencia. Tampoco se indica el numero de tokens, imagenes o lineas usadas en el entrenamiento.

El entrenamiento forma parte de un estudio controlado de transferencia de metricas HTR: se fija el modelo (`trocrsmall`), se varia el esquema de aumento y se repite con semilla 42 para medir variabilidad. La evaluacion se realiza con decodificacion greedy y sin modelo de lenguaje, lo que explica un WER alto (0,7603) frente a un CER moderado (0,2326): a nivel de caracter el modelo acierta una parte considerable, pero los errores se acumulan al nivel de palabra. Los detalles completos se remiten a un `results.json` que no se incluye en la model card.

## Capacidades

- Transcripcion de texto manuscrito en hebreo a partir de imagenes de linea o segmento.
- Salida a nivel de caracter mediante cabezal CTC, apta para calcular CER y WER.
- Funciona sin modelo de lenguaje, por lo que no requiere dependencias externas de decodificacion.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento ni etiquetas think.
- Multilingue: solo hebreo.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe lineas escaneadas y produce texto plano utilizable para indexacion o busqueda, con CER de 0,2326 en el conjunto HHD Option-B.
- Investigacion en HTR: sirve como referencia base (`augmentation: none`, seed 42) para comparar el efecto de tecnicas de aumento de datos sobre CER y WER en hebreo.
- Construccion de corpus historicos anotados: la salida CTC permite alinear caracteres con la imagen y revisar manualmente los errores, reduciendo el coste de transcripcion asistida.
- Evaluacion reproducible de pipelines HTR: al estar fijados el dataset (`cyttic/hhd-optionb-split`), la decodificacion greedy y la ausencia de LM, es util como punto de control en experimentos comparativos.
- Prototipado de lectores de formularios manuscritos en hebreo: el modelo puede integrarse en un pipeline OCR para extraer campos de documentos escaneados, aunque el WER de 0,7603 exige validacion humana.
- Base para ajuste fino con dominio especifico: sus 22,4 M de parametros y su formato safetensors facilitan reentrenar sobre un conjunto propio de escritores o estilos no cubiertos por el dataset original.
- Analisis de sesgo por escritor: al estar entrenado excluyendo los escritores de dev, permite estudiar la generalizacion a escritores no vistos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2326 | HHD Option-B test, greedy, sin LM |
| WER | 0,7603 | HHD Option-B test, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que ademas no aplican a una tarea HTR) en la informacion disponible. Tampoco hay comparacion con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero con 22,4 M de parametros en fp32 el modelo ocupa unos 90 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer (incluso en CPU para inferencia por lotes pequenos).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU desde una GTX 1060 o RTX 3060 en adelante es suficiente. Para procesar grandes volumenes de imagenes conviene una RTX 4090, A100 o H100 por throughput, aunque no es un requisito de memoria.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: no se documentan; al publicarse solo en safetensors, el despliegue habitual seria via PyTorch/Transformers o un framework de HTR compatible con CTC. No hay GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrsmall-none-s42` | 22.421.004 | HTR hebreo, CTC | CER 0,2326 / WER 0,7603 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` (`trocrsmall` con aumento) | No disponible | HTR hebreo, CTC | No disponible en esta ficha | No disponible | No disponible |
| TrOCR (versiones publicas de Microsoft) | No disponible en esta ficha | HTR en ingles principalmente | No comparable directamente (otro idioma y dataset) | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa rigurosa con alternativas de la misma categoria; los modelos citados se incluyen solo como referencia cualitativa y sus cifras no deben leerse como equivalentes.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Solo hebreo: no hay soporte de otros idiomas ni de mezcla de idiomas.
- WER alto (0,7603) en la evaluacion publicada: la salida requiere revision humana para usos donde la precision por palabra sea critica.
- Riesgo de alucinacion o sustitucion de caracteres: como todo modelo CTC, puede generar secuencias plausibles pero incorrectas en imagenes de baja calidad, escritores no vistos o estilos poco representados.
- Evaluacion limitada a un unico conjunto (HHD Option-B test) y a decodificacion greedy sin LM; no hay datos de robustez fuera de dominio.
- Modelo pequeno de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni mantenimiento activo.
- No se documentan sesgos por escritor, genero o epoca mas alla de la exclusion de escritores de dev en el entrenamiento.
- Ausencia de informacion sobre la arquitectura exacta y sobre el preprocesado de imagen: reproducir la inferencia exige consultar el repositorio o el `results.json` referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-none-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- `results.json` del estudio: referenciado en la model card, sin URL directa disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
