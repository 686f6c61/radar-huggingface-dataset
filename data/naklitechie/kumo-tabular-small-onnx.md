# naklitechie/Kumo-Tabular-Small-ONNX

## Resumen

Kumo-Tabular-Small-ONNX es una conversión a formato ONNX del checkpoint Small de NVIDIA Kumo-Tabular, un modelo orientado a aprendizaje en contexto (in-context learning) sobre datos tabulares. El autor, naklitechie, ha exportado los núcleos numéricos del modelo original almacenando los tensores de coma flotante grandes en 16 bits y realizando el cálculo en 32 bits, con el objetivo de facilitar su despliegue en entornos ligeros, incluidos navegadores.

El modelo resuelve tareas de clasificación y regresión tabular sin reentrenamiento: se le proporcionan 32 filas etiquetadas y una fila de consulta, y devuelve logits de clasificación o cuantiles de regresión. Su relevancia radica en que permite ejecutar inferencia tabular en contextos donde no es viable cargar el modelo PyTorch original, aunque con formas de entrada fijas y sin el preprocesamiento ni los ensembles del modelo base.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia openmdw-1.1, heredada del modelo base nvidia/Kumo-Tabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red tabular de aprendizaje en contexto (nucleos numericos del modelo base nvidia/Kumo-Tabular); arquitectura interna exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la entrada fija es de 32 filas etiquetadas mas 1 fila de consulta, con 4 caracteristicas numericas por fila (tensor x de forma [1,33,4]) |
| Tipos de cuantizacion | Almacenamiento en 16 bits para tensores de coma flotante grandes y computo en 32 bits; exportacion ONNX |
| Idiomas soportados | No disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base nvidia/Kumo-Tabular ni sus datos de entrenamiento. Lo que si se documenta es la interfaz de inferencia del grafo ONNX exportado: la entrada x es un tensor float32 de forma [1,33,4] que contiene 32 filas numericas etiquetadas seguidas de una fila de consulta; la entrada y es un tensor de forma [1,32] con etiquetas int64 indexadas desde cero para clasificacion o valores float32 para regresion.

La salida de clasificacion proporciona diez logits, de los que se usan los primeros K segun el numero de clases. La salida de regresion devuelve 999 cuantiles, con la mediana en el indice 499. Las formas son fijas y excluyen el preprocesamiento y los ensembles del modelo original.

La conversion se valido comparando cada grafo con el nucleo PyTorch original sobre 100 entradas sinteticas con semilla, midiendo el error absoluto maximo entre la salida ONNX, los pesos PyTorch redondeados y la precision completa. Esa comparacion mide error de conversion en CPU, no precision predictiva ni rendimiento en navegador.

## Capacidades

- Clasificacion tabular en contexto con hasta diez clases (se usan los primeros K logits).
- Regresion tabular mediante prediccion de 999 cuantiles, con mediana en el indice 499.
- Aprendizaje en contexto: no requiere reentrenamiento, basta con aportar 32 filas etiquetadas.
- Ejecucion en formato ONNX con almacenamiento de 16 bits y computo de 32 bits.
- Inferencia en CPU y potencialmente en navegador (el autor menciona rendimiento en navegador como aspecto no medido).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al tratarse de un modelo estrictamente tabular.

## Casos de uso

- Scoring de riesgo crediticio en el borde: con 32 solicitudes historicas etiquetadas y una nueva solicitud de 4 variables numericas, el modelo devuelve una probabilidad de impago sin necesidad de reentrenar.
- Prediccion de demanda en dispositivos ligeros: usando 32 observaciones historicas con 4 indicadores numericos, se obtienen cuantiles de demanda que permiten estimar intervalos de confianza (mediana en el indice 499).
- Clasificacion de sensores industriales en el navegador: el grafo ONNX puede ejecutarse en cliente para clasificar lecturas de 4 sensores en hasta 10 categorias, evitando enviar datos a un servidor.
- Regresion de precios en aplicaciones web: integrado en una pagina con ONNX Runtime Web, el modelo estima el precio de un inmueble a partir de 4 caracteristicas numericas y 32 comparables etiquetados.
- Deteccion de anomalias en flujos de telemetria: comparando la fila de consulta contra 32 filas de referencia, los cuantiles de salida permiten marcar valores fuera de rango.
- Prototipado rapido de modelos tabulares: al no requerir entrenamiento, sirve para validar pipelines de datos y preprocesamiento antes de entrenar un modelo especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks predictivos en la informacion disponible. El autor solo reporta errores de conversion (error absoluto maximo entre ONNX, PyTorch redondeado y precision completa sobre 100 entradas sinteticas con semilla, en fp16-results.json), que miden fidelidad de la exportacion, no precision del modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier modelo consumer (por ejemplo RTX 3060 o superior) ejecutaria el grafo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, y tambien en CPU y en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no ha medido el rendimiento en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumo-Tabular-Small-ONNX | No disponible | 32 filas etiquetadas + 1 consulta, 4 caracteristicas | ONNX | openmdw-1.1 | Hugging Face |
| nvidia/Kumo-Tabular (base) | No disponible | Incluye preprocesamiento y ensembles; formas no fijas | PyTorch | openmdw-1.1 | Hugging Face |
| Otros modelos tabulares en contexto | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de informacion sobre alternativas equivalentes en la busqueda realizada.

## Limitaciones y advertencias

- Formas de entrada fijas: exactamente 32 filas etiquetadas mas una de consulta, con 4 caracteristicas numericas por fila; no admite variaciones sin reexportar el grafo.
- Excluye el preprocesamiento y los ensembles del modelo base, por lo que su precision predictiva puede ser inferior a la del original.
- Solo procesa caracteristicas numericas; no hay soporte documentado para variables categoricas o texto.
- La validacion reportada mide error de conversion, no calidad predictiva; no hay benchmarks de exactitud publicados.
- Licencia openmdw-1.1: es necesario revisar sus terminos antes de uso comercial, aunque permite uso abierto segun la model card.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de predicciones poco calibradas fuera de la distribucion de las 32 filas de referencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naklitechie/Kumo-Tabular-Small-ONNX
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Revision concreta del modelo base citada en la model card: https://huggingface.co/nvidia/Kumo-Tabular/tree/42d43f72723557a6efef7c52318a3833a8c99452
