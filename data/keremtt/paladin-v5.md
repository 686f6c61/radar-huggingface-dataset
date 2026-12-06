# KeremTT/paladin-v5

## Resumen
Paladin v5 es un ajuste fino supervisado (SFT) seguido de optimizacion por preferencias (DPO) sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT. Se presenta como un asistente educativo y conversacional orientado principalmente al turco (con soporte de ingles), disenado para funcionar en equipos de consumo con 8 GB de VRAM. El modelo no introduce una arquitectura nueva: hereda la estructura transformer densa de Qwen3-4B y anade dos adaptadores LoRA entrenados en secuencia, cuyos pesos se fusionan en los GGUF publicados.

La propuesta de valor no esta en el modelo aislado, sino en su integracion con el llamado "servidor Paladin", un componente externo que aporta una biblioteca RAG de aproximadamente 9,4 millones de fragmentos (contenidos educativos, Wikipedia, legislacion, jurisprudencia y resumenes academicos) combinando busqueda lexica BM25 con busqueda semantica FAISS. Ademas, el modelo esta entrenado para invocar 13 herramientas de calculo (aritmetica, resolucion de ecuaciones, derivadas, integrales, limites, geometria, probabilidad, teoria de numeros, tabla periodica, masa molar, conversion de unidades, entre otras).

Es relevante ahora porque ejemplifica un patron creciente: modelos pequenos (4B) especializados mediante SFT+DPO con datos propios y acoplados a un pipeline de recuperacion y herramientas, en lugar de competir por escala bruta. El enfasis del autor en reducir alucinaciones y llamadas erroneas a herramientas mediante DPO lo convierte en un caso practico interesante para quienes construyen asistentes verticales sobre hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) con adaptadores LoRA fusionados |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto usado en el entrenamiento SFT); el maximo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (~2,9 GB) y Q4_K_M (~2,5 GB); pesos safetensors sin cuantizar en el repo |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptadores LoRA (lora_sft, lora_dpo) y Modelfile para Ollama |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base congelada se aplico un primer adaptador LoRA de rango 32 con rsLoRA (QLoRA) para la fase SFT: 12.943 ejemplos, 1 epoch, 792 pasos, tasa de aprendizaje 1e-4 y contexto de 8192 tokens, con una perdida de validacion que bajo de 0,773 a 0,659. Esta fase ensena la "personalidad" del asistente, el estilo de respuesta en turco y el uso de herramientas y citas de fuentes.

La segunda fase aplico DPO con un adaptador LoRA de rango 16 sobre el modelo ya fusionado con el SFT (no sobre la base original). Se construyeron 548 pares de preferencia (521 de entrenamiento, 27 de test) generando respuestas del propio modelo SFT y emparejando las erroneas con correcciones. Los hiperparametros fueron beta 0,1, tasa de aprendizaje 5e-6 y 2 epochs (62 pasos). El objetivo explicito era penalizar la invencion de datos, las llamadas erroneas a herramientas, la atribucion falsa a fuentes y los rechazos innecesarios. La tasa de seleccion de la respuesta buena paso del 39% al 96% en los pares de entrenamiento y alcanzo el 67% en los 27 pares reservados. Los GGUF publicados tienen ambos adaptadores ya fusionados.

## Capacidades
- Generacion de texto conversacional en turco e ingles, con tono de asistente educativo paciente.
- Razonamiento matematico asistido por herramientas: el modelo delega el calculo en 13 utilidades externas en lugar de estimar cifras.
- Uso de herramientas (tool calling) entrenado explicitamente en la fase SFT, incluyendo seleccion y transcripcion correcta de resultados.
- Integracion con recuperacion aumentada (RAG) mediante el servidor Paladin: busqueda hibrida BM25 + FAISS sobre ~9,4 millones de fragmentos.
- Citacion y anclaje a fuentes recuperadas, con DPO orientado a evitar referencias a textos no visibles para el usuario.
- Razonamiento multi-paso encadenando recuperacion, calculo y respuesta.
- Capacidad conversacional multi-turno dentro de la ventana de 8192 tokens.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso
- Tutoria educativa en turco: el modelo puede guiar a un estudiante paso a paso en la resolucion de problemas, apoyandose en la biblioteca RAG para citar material didactico y en las herramientas de calculo para no inventar resultados numericos.
- Asistencia matematica verificable: para derivadas, integrales, limites o geometria, el modelo invoca la herramienta correspondiente y presenta el resultado calculado, lo que reduce errores aritmeticos frente a un LLM puro.
- Consulta de normativa y jurisprudencia: con la biblioteca que incluye legislacion y decisiones judiciales, puede responder preguntas legales en turco citando los fragmentos recuperados, adecuado para prototipos de asistencia documental.
- Despliegue local en hardware modesto: al caber en 8 GB de VRAM con Q5_K_M via Ollama, sirve para entornos de escritorio o aulas con GPU de consumo, sin dependencia de la nube.
- Chatbot de soporte en turco con contexto largo: sus 8192 tokens permiten conversaciones multi-turno con historial extenso o documentos adjuntos de tamano medio.
- Prototipado de agentes con herramientas: util como banco de pruebas para pipelines de function calling en turco, dado que el entrenamiento DPO se centro en la correccion de llamadas erroneas.
- Base para ajuste adicional: los adaptadores LoRA separados (SFT r=32 y DPO r=16) permiten a investigadores reproducir o extender el pipeline sobre el modelo fusionado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas internas del entrenamiento DPO:

| Metrica | Antes (SFT) | Despues (DPO) |
|---|---|---|
| Seleccion de respuesta preferida en pares de entrenamiento | 39% | 96% |
| Seleccion de respuesta preferida en 27 pares reservados | no disponible | 67% |
| Perdida de validacion SFT | 0,773 | 0,659 |

## Requisitos de hardware
- VRAM estimada: ~2,5 GB para Q4_K_M y ~2,9 GB para Q5_K_M en inferencia, segun el autor.
- Cabe en GPUs de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070); con 6 GB podria funcionar en Q4_K_M segun margen disponible, aunque no se confirma en la informacion.
- GPUs de datacenter (A100, H100) no son necesarias para este tamano; sobredimensionadas para el modelo.
- Despliegue recomendado: Ollama con el `Modelfile.v5` incluido; tambien compatible con llama.cpp al distribuirse en GGUF. vLLM o TGI requeririan los pesos safetensors y no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Paladin v5 | ~4,02 B | 8192 (entrenamiento) | tr, en | Apache 2.0 | SFT+DPO, RAG y 13 herramientas acopladas |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en la informacion | multilingue | Apache 2.0 | Modelo generalista sin especializacion en turco ni tool set |
| Otros asistentes turcos de ~4B | no disponible | no disponible | tr | variable | No se dispone de comparativas publicadas en la informacion |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible; el autor no publica benchmarks frente a otros modelos.

## Limitaciones y advertencias
- El rendimiento pleno depende del servidor Paladin y de la biblioteca externa; el modelo aislado pierde la mayoria de sus ventajas de anclaje y calculo.
- Entrenado principalmente en turco; el soporte de ingles es secundario y no se documenta su calidad.
- Riesgo de alucinacion persistente fuera de los dominios cubiertos por la biblioteca y las herramientas; el DPO reduce pero no elimina este comportamiento.
- El conjunto de evaluacion DPO es muy pequeno (27 pares), por lo que las cifras de mejora deben tomarse con cautela.
- La ventana de contexto documentada es la usada en entrenamiento (8192); no se garantiza un comportamiento correcto mas alla.
- El nombre del modelo debe ser exactamente `paladin-v5` para que el servidor seleccione el conjunto de herramientas y el formato de fuentes; renombrarlo rompe la integracion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en dominios sensibles (legal, sanitario, financiero).
- El repositorio tiene muy poca traccion (1 like, ~2.200 descargas) y no hay validacion independiente de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KeremTT/paladin-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Biblioteca de datos: https://huggingface.co/datasets/KeremTT/paladin-kutuphane
