# elajeff/greek-pii-redactor-ner-onnx

## Resumen

`elajeff/greek-pii-redactor-ner-onnx` es la version cuantizada y exportada a ONNX del etiquetador de nombres propios del proyecto greek-pii-redactor. Su tarea es la clasificacion de tokens (token classification) orientada a deteccion de PII, concretamente nombres de persona en textos en griego moderno. Lo desarrolla el usuario de Hugging Face elajeff y se distribuye bajo licencia MIT.

El modelo deriva de un checkpoint basado en XLM-RoBERTa (segun los tags del repositorio), exportado a un unico fichero ONNX de 574 MB con cuantizacion dinamica de 7 bits efectivos mediante `reduce_range=True`, escalas por canal (`per_channel=True`) y una capa que conserva pesos en 32 bits para no degradar la deteccion de nombres. El objetivo es ejecutar la inferencia en CPU sin dependencia de PyTorch, lo que reduce el peso de 2,1 GB (checkpoint original) a 574 MB y acelera la inferencia entre 5 y 6 veces en un CPU de 12 hilos.

Es relevante ahora porque permite desplegar redaccion automatica de PII en entornos con CPU exclusivamente, algo habitual en administraciones publicas y pipelines de documentos donde no hay GPU disponible, manteniendo una precision exact-span muy cercana a la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) exportado a ONNX; etiquetado de tokens (token classification) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion dinamica de ONNX Runtime: `reduce_range=True` (pesos de 7 bits efectivos), `per_channel=True`, una capa mantenida en 32 bits |
| Idiomas soportados | Griego moderno (`el`) |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico fichero de 574 MB); repo de 1,7 GB |
| Libreria | onnx |
| Pipeline | token-classification |
| Modelo base | elajeff/greek-pii-redactor-ner (relacion: quantized) |
| Herramienta requerida | greek-pii-redactor >= 0.4.0 (con extra `[onnx]`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia XLM-RoBERTa especializado en etiquetado de tokens para reconocimiento de entidades nombradas (NER) aplicado a PII, en concreto nombres de persona en griego. Sobre los pesos del checkpoint original `elajeff/greek-pii-redactor-ner` (2,1 GB) se aplica una exportacion a ONNX y una cuantizacion dinamica con ONNX Runtime, documentada en `eval/onnx_tagger.py` del repositorio greek-pii-redactor.

La receta de cuantizacion tiene tres decisiones tecnicas relevantes: `reduce_range=True` para limitar los pesos a 7 bits efectivos y evitar saturacion en CPU x86 sin VNNI; `per_channel=True` para asignar una escala propia a cada columna de las matrices de pesos; y la preservacion de una capa en 32 bits porque algunos de sus valores de entrada son mucho mayores que el resto y redondearlos con una unica escala de 8 bits hacia perder nombres. La revision `94341b5` es una version anterior sin las dos ultimas medidas. Los datos de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada y se remiten a la pagina del modelo PyTorch.

## Capacidades

- Etiquetado de tokens para deteccion de nombres de persona (NER) en griego moderno.
- Redaccion de PII: oculta los caracteres de los nombres detectados en documentos de texto.
- Evaluacion a nivel de palabra completa mediante greek-pii-redactor 0.5.0.
- Clasificacion por intervalos exactos (exact-span) de entidades de tipo persona.
- Ejecucion en CPU sin PyTorch, unicamente con ONNX Runtime.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente un etiquetador.

## Casos de uso

- Redaccion de documentos administrativos griegos: el modelo permite anonimizar nombres de persona en resoluciones y actos publicados (por ejemplo, decisiones de Diavgeia) antes de su difusion o reutilizacion, ejecutandose en servidores sin GPU.
- Cumplimiento de RGPD en pipelines documentales: integrado con greek-pii-redactor mediante `greek-pii-redactor redact fichero.txt --model-dir tagger-onnx`, se puede añadir como paso previo a la indexacion o al archivado de texto en griego.
- Procesamiento por lotes en entornos con CPU exclusivamente: al reducir el peso a 574 MB y prescindir de PyTorch, encaja en contenedores ligeros o entornos aislados con cuota de memoria limitada.
- Sistemas de gestion documental (DMS/ECM): permite marcar o enmascarar nombres en expedientes escaneados con OCR en griego antes de exponerlos a busquedas o a terceros.
- Preprocesado para anonimizacion previa a analisis de datos: se puede aplicar antes de enviar corpus griegos a herramientas de analitica o a modelos de lenguaje, reduciendo la exposicion de datos personales.
- Servicios de publicacion de datos abiertos: permite comprobar y redactar nombres antes de liberar conjuntos de datos en griego bajo licencias de reutilizacion.
- Integracion en flujos de revision humana: al devolver intervalos exact-span por palabra completa, facilita la revision manual de falsos positivos y negativos en un panel de validacion.

## Benchmarks y rendimiento

Resultados de precision y recall exact-span para nombres de persona, medidos en CPU, comparando este modelo ONNX con el modelo PyTorch original (2,1 GB):

| Conjunto de prueba | Este modelo (ONNX) | Modelo PyTorch (2,1 GB) |
|---|---|---|
| Universal NER Greek, 2521 frases, 509 nombres | 0,909 / 0,925 | 0,909 / 0,925 |
| Las mismas frases en minusculas | 0,896 / 0,898 | 0,896 / 0,902 |
| WikiANN `el` test, 2000 frases, 894 nombres | 0,919 / 0,935 | 0,921 / 0,941 |
| elNER4 test, 2000 frases, 1012 nombres | 0,957 / 0,959 | 0,954 / 0,962 |

Evaluacion sobre 50 decisiones gubernamentales griegas de Diavgeia etiquetadas a mano (342 nombres), con greek-pii-redactor 0.5.0:

| Metrica | Este modelo | Modelo PyTorch |
|---|---|---|
| Nombres con todos sus caracteres ocultados | 340 de 342 | 338 de 342 |
| Palabras que no son nombres ocultadas (falsos positivos) | 17 | 16 |

Con la version 0.4.0 de greek-pii-redactor, este fichero oculta 340 nombres y 40 palabras que no son nombres.

Rendimiento de inferencia: de 5 a 6 veces mas rapido que PyTorch en un CPU de 12 hilos (medido sobre la revision anterior exportada de la misma forma).

## Requisitos de hardware

- Inferencia en CPU: disenado para ejecutarse sin GPU y sin PyTorch, con un unico fichero ONNX de 574 MB.
- VRAM: no aplica; el modelo esta pensado para CPU. No se documenta el consumo de memoria RAM durante la inferencia.
- GPU recomendadas: no disponibles; el autor solo documenta ejecucion y evaluacion en CPU.
- Cabe en cualquier equipo con CPU moderna y suficiente RAM para cargar el fichero de 574 MB; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime a traves del paquete `greek-pii-redactor[onnx]` (version 0.4.0 o superior). No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: de 5 a 6 veces mas rapido que el modelo PyTorch en un CPU de 12 hilos; no se publican cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Contexto | Rendimiento (Universal NER Greek, precision/recall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elajeff/greek-pii-redactor-ner-onnx | ONNX, 574 MB | no disponible | 0,909 / 0,925 | MIT | Hugging Face (171 descargas) |
| elajeff/greek-pii-redactor-ner | PyTorch, 2,1 GB | no disponible | 0,909 / 0,925 | MIT | Hugging Face |
| Otros modelos NER para griego | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con el checkpoint PyTorch del que deriva: misma precision/recall en Universal NER Greek, ligeras diferencias en WikiANN `el` y elNER4, y de 5 a 6 veces mas velocidad en CPU a cambio de un tamano 3,6 veces menor.

## Limitaciones y advertencias

- El modelo solo detecta nombres de persona en griego moderno; no cubre otros tipos de PII (direcciones, telefonos, DNI, IBAN) ni otros idiomas.
- La cuantizacion se evaluo unicamente en una CPU con VNNI; no hay resultados en CPUs x86 sin VNNI ni en ARM.
- Riesgo de falsos positivos: en la evaluacion sobre Diavgeia se ocultaron 17 palabras que no eran nombres (40 con greek-pii-redactor 0.4.0).
- Riesgo de falsos negativos: 2 de los 342 nombres de Diavgeia no se ocultaron por completo.
- La evaluacion en minusculas muestra una ligera caida de recall (0,898 frente a 0,925 en texto con mayusculas), por lo que el formato del texto influye en la deteccion.
- Requiere greek-pii-redactor 0.4.0 o superior; versiones anteriores o evaluaciones a nivel de token, en lugar de palabra completa, cambian los resultados (40 falsos positivos con 0.4.0 frente a 17 con 0.5.0).
- Licencia MIT permite uso comercial, pero los datos de entrenamiento y sus posibles restricciones no estan detallados en la informacion disponible; conviene consultar la pagina del modelo PyTorch.
- No se documentan sesgos especificos del modelo; al estar entrenado sobre datos griegos, la variacion dialectal y los nombres extranjeros transliterados pueden degradar la deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Modelo base (PyTorch): https://huggingface.co/elajeff/greek-pii-redactor-ner
- Repositorio del proyecto: https://github.com/elajeff/greek-pii-redactor
