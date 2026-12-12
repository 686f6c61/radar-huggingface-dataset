# freeideas/DecisionGator

## Resumen

DecisionGator es un modelo de clasificación zero-shot en formato ONNX derivado de `MoritzLaurer/deberta-v3-large-zeroshot-v2.0`, un DeBERTa-v3-large de 435 millones de parámetros. Lo desarrolla Carl Free (freeideas) como componente central de la librería DecisionGator, que expone llamadas listas para usar (`is_yes`, `is_yes_p`, `choose`) en Python, Java, JavaScript, C#, C, Rust y Go. El modelo resuelve una tarea muy concreta: dada una pregunta de sí/no en inglés sobre un texto, devolver la probabilidad de que la respuesta sea afirmativa, o elegir entre una lista de opciones.

Su relevancia radica en la orientación a despliegue local y sin red: los pesos están cuantizados a enteros de 8 y 4 bits (578 MB en disco, unos 1,5 GB en memoria), lo que permite inferencia en CPU con latencias de 115 ms para entradas cortas y unos 300 ms a la longitud máxima de 256 tokens en un Apple M1 Pro con 8 hilos. Es, por tanto, una alternativa ligera a invocar un LLM generativo para decisiones binarias o de elección múltiple en pipelines offline.

La ventana de contexto es de 256 tokens (unas 200 palabras) y el modelo solo soporta inglés. La licencia declarada es MIT, aunque el autor advierte de la ambigüedad legal heredada del modelo base en cuanto a datos de entrenamiento con licencias no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large con cabeza de entailment (clasificación zero-shot) |
| Parametros totales | 435 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (unas 200 palabras) |
| Tipos de cuantizacion | INT8 e INT4 (pesos almacenados en 8 y 4 bits) |
| Idiomas soportados | inglés |
| Licencia | MIT (con caveat sobre datos del modelo base) |
| Formato de pesos | ONNX |
| Tamano en disco | 578 MB |
| Memoria en ejecución | ~1,5 GB |
| Modelo base | MoritzLaurer/deberta-v3-large-zeroshot-v2.0 |
| Version | DecisionGator 0.4.1 |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-large, un transformer encoder con atención desacoplada y embedding de posiciones relativas, sobre el que se mantiene la cabeza de entailment del fine-tune zero-shot de MoritzLaurer. Sobre esa base, el autor ha realizado un fine-tune adicional con datos propios del proyecto, descritos como sintéticos y liberados bajo CC0. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de esa descripción.

La innovación principal no está en la arquitectura sino en el empaquetado: conversión a ONNX con cuantización mixta INT8/INT4. El autor documenta que la cuantización pura a 8 bits no funcionó y que la solución publicada combina ambos niveles. El modelo conserva la formulación de entailment (texto + pregunta como premisa e hipótesis) para producir una probabilidad de "yes" frente a "no", y admite también una lista de opciones para elección múltiple. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares texto-pregunta-respuesta.

## Capacidades

- Clasificación binaria sí/no: dada una pregunta en inglés sobre un texto, devuelve la respuesta y la probabilidad asociada.
- Elección múltiple: con una lista de opciones, selecciona la más probable (`choose`).
- Clasificación zero-shot: no requiere ejemplos por tarea, la pregunta define el criterio.
- Ejecución offline: sin llamadas de red, pensada para entornos aislados.
- Multiplataforma: biblioteca nativa (.so, .dll, .dylib) y WebAssembly, con bindings para Python, Java, JavaScript, C#, C, Rust y Go.
- Inferencia en CPU: no requiere GPU.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Filtrado de correo y mensajes: clasificar si un email contiene una solicitud de reunión, una queja o una petición de baja mediante preguntas binarias, con latencia de milisegundos y sin coste de API.
- Triaje en atención al cliente: etiquetar tickets entrantes con preguntas como "¿el cliente pide un reembolso?" o "¿menciona un problema de facturación?" antes de enrutarlos al equipo adecuado.
- Moderación de contenido ligera: decidir si un comentario contiene una amenaza o un insulto usando criterios definidos como preguntas, ejecutable en el propio servidor sin dependencias externas.
- Extracción de señales en pipelines de datos: anotar grandes volúmenes de texto con etiquetas booleanas personalizadas (por ejemplo, "¿menciona una ubicación geográfica?") en procesos batch offline.
- Asistentes de formularios y encuestas: interpretar respuestas en lenguaje natural y mapearlas a opciones predefinidas mediante `choose`, útil en interfaces conversacionales simples.
- Despliegue en el navegador: al compilarse a WebAssembly, permite clasificación zero-shot en cliente sin enviar datos a un servidor, relevante para aplicaciones con requisitos de privacidad.
- Automatización de reglas de negocio: sustituir expresiones regulares frágiles por preguntas semánticas en sistemas de validación documental.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado |
|---|---|
| Casos sí/no reservados (480) | 435 correctos (90,6 %) |
| Casos nuevos (80) | 74 correctos (92,5 %) |
| Elección múltiple (20) | 18 correctos |
| Aritmética y límites numéricos exactos | 70 % |

| Métrica de latencia (M1 Pro, 8 hilos) | Valor |
|---|---|
| Entrada corta (mediana en caliente) | 115 ms |
| Entrada a 256 tokens | ~300 ms |

El autor advierte de que todos los datos de prueba son sintéticos y generados por máquina, sin benchmark independiente revisado por humanos. Además, la aritmética cuantizada redondea de forma distinta en Apple Silicon, Intel y WebAssembly, por lo que casos límite pueden arrojar respuestas diferentes según la plataforma.

## Requisitos de hardware

- Memoria en ejecución: aproximadamente 1,5 GB de RAM.
- Disco: 578 MB para los pesos ONNX.
- CPU: cualquier procesador moderno x86-64 o ARM; el autor reporta 115-300 ms con 8 hilos en un Apple M1 Pro.
- GPU: no necesaria; el modelo está pensado para CPU. No se documenta soporte GPU.
- Cabe holgadamente en cualquier equipo de consumo, incluidos portátiles modestos y entornos WebAssembly en navegador.
- Despliegue: ONNX Runtime directamente, o la librería DecisionGator con bindings para Python, Java, JavaScript, C#, C, Rust y Go.
- No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DecisionGator 0.4.1 | 435 M | 256 tokens | ONNX INT8/INT4 | MIT (con caveat) | Especializado en sí/no y elección múltiple, offline, CPU |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 | 435 M | 512 tokens (típico DeBERTa-v3) | safetensors | MIT (con caveat) | Modelo base sin cuantizar; requiere framework de inferencia estándar |
| Modelos NLI zero-shot tipo BART-large-MNLI | ~400 M | 1024 tokens | safetensors | MIT | Genéricos para NLI; no optimizados para despliegue embebido |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas.
- Contexto muy corto: 256 tokens, insuficiente para documentos largos.
- Datos de evaluación sintéticos: no existe benchmark independiente ni revisión humana; las cifras de precisión deben tomarse con cautela.
- Punto débil en aritmética y límites numéricos exactos (70 % de acierto).
- Respuestas inconsistentes entre plataformas en casos límite por el redondeo de la cuantización.
- Riesgo de alucinación estructural: al ser un clasificador, puede asignar alta probabilidad a preguntas mal formuladas o ambiguas; la calidad depende de cómo se redacte la pregunta.
- Sesgos heredados del modelo base y de sus datos de entrenamiento, no documentados en detalle.
- Licencia: aunque se declara MIT, el autor advierte de que el modelo base incluye datos con licencias no comerciales y que las opiniones legales sobre su impacto en los pesos derivados divergen; conviene revisar antes de uso comercial.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: ecosistema y mantenimiento sin validación comunitaria.
- No apto para generación de texto, razonamiento complejo ni tareas que requieran contexto amplio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freeideas/DecisionGator
- Demo en navegador: https://DecisionGator.com/try.html?s=hf
- Repositorio del proyecto: https://github.com/CarlFreeAiEngineer/DecisionGator
- Informe de precisión: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/accuracy-v4.1.md
- Guía para corregir respuestas erróneas: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md
- Notas sobre la cuantización: https://DecisionGator.com/smaller.html
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
- Perfil del autor: https://github.com/CarlFreeAiEngineer
