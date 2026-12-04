# introvoyz04/PolyNC

## Resumen

PolyNC es un modelo de lenguaje especializado en la predicción de propiedades de polímeros, desarrollado por Haoke Qiu, Lunyang Liu, Xuepeng Qiu, Xuemin Dai, Xiangling Ji y Zhao-Yan Sun, y publicado en la revista *Chemical Science* (Royal Society of Chemistry, 2024). El modelo unifica el lenguaje natural y el lenguaje químico (representaciones SMILES) en una única tarea de generación texto-a-texto, de modo que el usuario formula una pregunta en lenguaje natural sobre una molécula y el modelo devuelve la propiedad solicitada. Está construido sobre la arquitectura T5 y se distribuye bajo licencia Apache 2.0.

El problema que resuelve es la fragmentación típica de la predicción de propiedades de polímeros: tradicionalmente cada propiedad (temperatura de transición vítrea, clase de resistencia térmica, etc.) requiere un modelo supervisado independiente y un pipeline de descriptores químicos. PolyNC aborda múltiples propiedades con un solo modelo generativo, lo que simplifica el despliegue y permite formular consultas en lenguaje natural. Es relevante para investigadores de ciencia de materiales que necesitan estimaciones rápidas de propiedades sin entrenar modelos ad hoc.

El repositorio ocupa 0,9 GB y las descargas registradas son 23, con 0 likes en el momento de la consulta. La model card no detalla el número de parámetros, la longitud de contexto ni los idiomas soportados, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder, texto-a-texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

PolyNC se basa en la familia T5, un transformer encoder-decoder diseñado para tareas de secuencia a secuencia. El modelo trata la predicción de propiedades como una tarea de generación condicionada: la entrada combina una instrucción en lenguaje natural ("Predict the Tg of the following SMILES: ...") con una representación química SMILES, y la salida es la propiedad solicitada en formato textual. Este enfoque unificado permite cubrir varias propiedades con un solo conjunto de pesos en lugar de un modelo por propiedad.

La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco detalla innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Toda esa información debe considerarse no disponible a partir de los datos proporcionados; el detalle metodológico completo se encuentra en el artículo publicado en *Chemical Science* (DOI 10.1039/D3SC05079C).

## Capacidades

- Predicción de propiedades de polímeros a partir de SMILES formulada en lenguaje natural, por ejemplo la temperatura de transición vítrea (Tg) o la clase de resistencia térmica.
- Generación de texto condicionada a instrucciones, gracias a la formulación texto-a-texto del T5.
- Manejo conjunto de lenguaje natural y lenguaje químico (SMILES) en la misma entrada.
- Interfaz de demostración mediante la API de Hugging Face (widget del modelo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Cribado rápido de polímeros en investigación de materiales: el investigador introduce el SMILES de un candidato y consulta su Tg estimada para priorizar síntesis antes de recurrir a caracterización experimental.
- Predicción de clase de resistencia térmica: útil para clasificar materiales según rangos de temperatura de servicio en etapas tempranas de diseño.
- Exploración de espacio químico: al aceptar SMILES directamente, permite iterar sobre variantes estructurales y obtener propiedades estimadas de forma masiva mediante llamadas programáticas.
- Asistencia a químicos no expertos en modelado: la interfaz en lenguaje natural reduce la barrera de entrada frente a pipelines de descriptores y modelos supervisados tradicionales.
- Integración en cuadernos y scripts de ciencia de datos: el modelo puede cargarse con la librería Transformers de Hugging Face y encadenarse en flujos de análisis de datasets de polímeros.
- Docencia y demostraciones: el widget de Hugging Face permite ilustrar la predicción de propiedades sin infraestructura adicional, adecuado para clases y talleres de informática química.
- Validación cruzada con métodos experimentales o simulaciones: las predicciones sirven como señal previa para decidir qué compuestos caracterizar con técnicas costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (MAE, RMSE, R² u otras) ni comparaciones numéricas con modelos alternativos; dichos datos deben consultarse en el artículo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión al no conocerse el número de parámetros; el repo de 0,9 GB en precisión completa sugiere un modelo de tamaño moderado, probablemente ejecutable en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponibles; por el tamaño del repo, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería plausible, pero es una estimación no verificada.
- Compatibilidad con GPU de consumo: probable por el tamaño del repo, sin confirmación oficial.
- Opciones de despliegue: la carga estándar es mediante la librería Transformers de Hugging Face (PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo T5, llama.cpp y Ollama no son opciones naturales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de PolyNC que permitan una comparación cuantitativa rigurosa con alternativas. Como referencia cualitativa de la categoría:

| Modelo | Enfoque | Licencia | Datos comparativos |
|---|---|---|---|
| PolyNC | T5 texto-a-texto para propiedades de polímeros | Apache 2.0 | no disponible |
| Modelos supervisados por propiedad (p. ej. regresores sobre descriptores) | Un modelo por propiedad | variable | no disponible |
| LLM generalistas con prompting químico | Lenguaje natural sin especialización | variable | no disponible |

La comparación numérica con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo está entrenado para propiedades de polímeros; no debe esperarse un comportamiento fiable fuera de ese ámbito.
- Riesgo de alucinación: al ser un modelo generativo, puede producir valores de propiedades plausibles pero incorrectos, especialmente ante SMILES atípicos o fuera de la distribución de entrenamiento.
- Validación experimental necesaria: las predicciones deben tratarse como estimaciones orientativas y no como sustituto de la caracterización experimental.
- Idiomas no documentados: se desconoce si el modelo responde correctamente a instrucciones en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede garantizar el manejo de SMILES muy largos o prompts extensos.
- Sesgos: no documentados en la model card; cabe esperar sesgos derivados de la composición del dataset de entrenamiento, que no se detalla.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Madurez limitada: 23 descargas y 0 likes indican una adopción muy baja; conviene evaluar el modelo de forma independiente antes de integrarlo en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/introvoyz04/PolyNC
- Artículo: Qiu, H. et al., "PolyNC: a natural and chemical language model for the prediction of unified polymer properties", *Chemical Science*, 2024, 15, 534-544. DOI: http://dx.doi.org/10.1039/D3SC05079C
