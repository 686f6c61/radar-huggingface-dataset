# cyttic/optionb-crnn-hhdonly-s44

## Resumen

`optionb-crnn-hhdonly-s44` es un modelo de reconocimiento optico de caracteres (OCR) de linea completa basado en una CRNN (red neuronal convolucional recurrente) con salida CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una familia experimental de modelos de lectura de lineas manuscritas entrenados desde cero sobre el split de datos `cyttic/hhd-optionb-split`, y corresponde a la ejecucion con semilla 44 en la variante "HHD only".

El modelo tiene aproximadamente 5,33 millones de parametros y combina 5 bloques convolucionales con una BiLSTM de 3 capas, en un esquema habitualmente conocido como PyLaia. Resuelve el problema de transcribir lineas de texto manuscrito a secuencia de caracteres, y es relevante como referencia reproducible de bajo coste computacional: con solo 5,3 M de parametros alcanza un CER de 0,0755 y un WER de 0,3233 en un conjunto de test de 955 lineas.

Se distribuye en formato safetensors bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso comercial. Sus metadatos no declaran idiomas, pipeline ni resultados de benchmarks adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + BiLSTM de 3 capas, con decodificacion CTC (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; procesa imagenes de linea, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors) |
| Tamano del repositorio | 0,0 GB |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

La arquitectura es una CRNN: cinco bloques convolucionales que extraen caracteristicas visuales de la imagen de la linea, seguidos de una BiLSTM de tres capas que modela la dependencia secuencial en ambas direcciones, y una cabeza de salida con perdida CTC para alinear la secuencia de caracteres sin segmentacion previa. El modelo se ha entrenado desde cero, sin inicializacion a partir de pesos preentrenados, sobre el split `cyttic/hhd-optionb-split`.

El entrenamiento se estructuro en dos fases. En la fase 1 se utilizo el 80 % de los escritores del conjunto de entrenamiento, validando sobre el 20 % restante, y el mejor checkpoint se obtuvo en la epoca 26. En la fase 2 se entrenaron 26 epocas adicionales sobre todas las lineas de entrenamiento, 4821 en total. Los resultados reportados en test (955 lineas) se obtuvieron con decodificacion greedy y entrada con estirado de contraste (contrast-stretched input), y son un CER de 0,0755 y un WER de 0,3233. El repositorio incluye ademas `results.json`, `test_predictions.tsv` y los logs de entrenamiento.

## Capacidades

- Reconocimiento optico de caracteres a nivel de linea completa sobre imagen de texto manuscrito.
- Transcripcion end-to-end mediante CTC sin segmentacion previa de caracteres o palabras.
- Decodificacion greedy integrada en el flujo de inferencia reportado.
- Robustez mejorada frente a variaciones de contraste gracias al preprocesado de entrada con estirado de contraste.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- No hay soporte declarado de tool calling, function calling ni agentes.
- No hay capacidades multilingues declaradas en la model card ni en los metadatos.
- No hay modo de pensamiento (etiquetas think), vision generalista, audio ni deteccion de objetos.

## Casos de uso

- Transcripcion de manuscritos historicos digitalizados: el modelo convierte imagenes de lineas escaneadas en texto plano, con un CER de 0,0755 en el conjunto de test, lo que permite una primera pasada automatica sobre fondos documentales antes de la revision humana.
- Digitalizacion de formularios y libros de actas: al trabajar linea a linea con CTC, se integra en pipelines de preprocesado que recortan lineas y aplican estirado de contraste antes de la inferencia, reduciendo el trabajo manual de indizacion.
- Entrenamiento y ajuste en el ambito de investigacion en HTR (handwritten text recognition): con 5,3 M de parametros y codigo/resultados publicados (results.json, logs), sirve como linea base reproducible para comparar arquitecturas o estrategias de aumentacion.
- Correccion asistida de OCR: el fichero `test_predictions.tsv` permite medir tasas de error por linea y priorizar la revision humana en las lineas con mayor WER, un flujo util en proyectos de archivo con presupuesto limitado.
- Prototipado en entornos de bajos recursos: su reducido tamano permite ejecutar inferencia en CPU o en GPU consumer para pruebas de concepto de lectura de lineas sin depender de servicios externos.
- Investigacion sobre entrenamiento desde cero y currículos de dos fases: la receta documentada (fase 1 con 80 % de escritores y fase 2 con todas las lineas) es directamente reutilizable para estudiar el efecto de la seleccion de escritores en la generalizacion.

## Benchmarks y rendimiento

Datos reportados por el autor en el conjunto de test (955 lineas, decodificacion greedy, entrada con estirado de contraste):

| Metrica | Valor |
|---|---|
| CER | 0,0755 |
| WER | 0,3233 |
| Lineas de test | 955 |
| Lineas de entrenamiento (fase 2) | 4821 |
| Mejor epoca (fase 1) | 26 |
| Epocas fase 2 | 26 |

No se han publicado resultados de benchmarks en la informacion disponible frente a otros modelos ni sobre conjuntos estandar (IAM, RIMES, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros en safetensors el peso en memoria es del orden de decenas de MB, por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, serie RTX 30/40) es suficiente, y tambien es viable la inferencia en CPU.
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: no se documentan; al usar safetensors y arquitectura estilo PyLaia, el despliegue requiere cargar los pesos en el codigo de inferencia correspondiente. No hay conversiones a GGUF, ONNX ni integracion declarada con vLLM, llama.cpp, Ollama o TGI (son modelos de texto, no aplicables directamente a una CRNN de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de modelos comparables (CRNN/PyLaia sobre el mismo split u otros conjuntos HTR) para establecer una comparativa con datos.

| Modelo | Parametros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-s44 | 5.329.926 | No aplica (vision) | 0,0755 | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de integrarlo en productos.
- Modelo especializado exclusivamente en lectura de lineas de texto manuscrito: no es un modelo de lenguaje y no puede usarse para generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No se declaran idiomas soportados; el rendimiento fuera del domino HHD/optionb no esta documentado.
- Riesgo de alucinacion en OCR: con un WER de 0,3233, aproximadamente una de cada tres palabras puede contener errores, lo que exige revision humana en aplicaciones sensibles.
- Los resultados se han medido con un preprocesado concreto (estirado de contraste) y decodificacion greedy; cambiar el preprocesado o la decodificacion puede degradar el CER/WER.
- No se ha publicado informacion sobre sesgos, distribucion de los escritores ni dominio de aplicacion fuera del split de entrenamiento.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- El tamano del repositorio se reporta como 0,0 GB en los metadatos, lo que puede indicar falta de sincronizacion o de contabilizacion de los ficheros; conviene verificar la descarga antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-s44
- Split de datos referenciado: cyttic/hhd-optionb-split (no se proporciona URL en la informacion disponible)
