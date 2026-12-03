# KeremTT/paladin-v5

## Resumen

Paladin v5 es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT, orientado a funcionar como asistente educativo en turco con capacidad de uso de herramientas. El modelo parte de una base de 4.022 millones de parametros y ha sido adaptado mediante una cadena de dos etapas: un ajuste supervisado (SFT) con LoRA de rango 32 y una posterior optimizacion por preferencias (DPO) con LoRA de rango 16. El resultado se distribuye tanto en formato safetensors como en cuantizaciones GGUF listas para Ollama.

La propuesta de valor del modelo es su integracion con un servidor externo ("Paladin sunucusu") que le proporciona acceso a una biblioteca de aproximadamente 9,4 millones de fragmentos en turco (contenidos educativos, Wikipedia, legislacion, sentencias judiciales, resumenes academicos) mediante busqueda hibrida BM25 + FAISS, y a un conjunto de 13 herramientas de calculo (calculadora, resolucion de ecuaciones, derivadas, integrales, limites, geometria, probabilidad, teoria de numeros, tabla periodica, masa molar, conversion de unidades). El modelo no calcula por si mismo: invoca la herramienta adecuada.

Es relevante ahora porque demuestra un patron de despliegue pragmatico: un modelo de 4B que cabe en 8 GB de VRAM (la cuantizacion Q5_K_M ocupa unos 2,9 GB) combinado con recuperacion aumentada y tool calling para un dominio vertical concreto, con licencia Apache 2.0 y pesos abiertos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (usado en entrenamiento SFT) |
| Tipos de cuantizacion | GGUF Q5_K_M (~2,9 GB) y Q4_K_M (~2,5 GB); safetensors en BF16/FP16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptadores LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4.022 millones de parametros heredado de Qwen3-4B-Instruct-2507, sobre el que se aplicaron dos etapas de ajuste con LoRA. La primera etapa, SFT, uso QLoRA con rango 32 y rsLoRA, tasa de aprendizaje 1e-4, 1 epoch (792 pasos) sobre 12.943 ejemplos y contexto de 8.192 tokens; la perdida de validacion paso de 0,773 a 0,659. En esta fase se ensenaron la personalidad del asistente, el estilo de redaccion en turco, la invocacion de herramientas y el anclaje a fuentes.

La segunda etapa, DPO, se aplico sobre el modelo ya fusionado con el LoRA de SFT (no sobre la base original). Se usaron 548 pares de preferencia (521 de entrenamiento, 27 de test reservado), rango 16, beta 0,1, tasa de aprendizaje 5e-6 y 2 epochs (62 pasos). Los pares negativos se generaron a partir de las propias respuestas erroneas del modelo SFT (1.904 preguntas con dos respuestas cada una), dirigidos a corregir alucinaciones, cifras o fechas incorrectas, invocacion erronea de herramientas, atribuciones falsas a fuentes, rechazos innecesarios y referencias a fuentes no visibles por el usuario. La tasa de seleccion de la respuesta buena paso del 39 % al 96 % en entrenamiento y al 67 % en el conjunto reservado. Los LoRA tienen rangos y tamanos distintos (264 MB el SFT, 132 MB el DPO) y deben aplicarse en orden: primero SFT, luego DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con tono de asistente educativo paciente.
- Razonamiento matematico asistido por herramientas: el modelo delega el calculo en 13 utilidades externas en lugar de estimar cifras.
- Tool calling / function calling: invocacion de herramientas de calculo y consulta a la biblioteca.
- Recuperacion aumentada (RAG) sobre una biblioteca turca de ~9,4 millones de fragmentos con busqueda hibrida BM25 + FAISS.
- Anclaje a fuentes: cita y se apoya en documentos recuperados, con instruccion explicita de no atribuir a la fuente lo que no figura en ella.
- Razonamiento multi-paso para resolver problemas que combinan recuperacion de informacion y calculo.
- Multilingue limitado a turco e ingles; el turco es el idioma principal de entrenamiento.
- Capacidad de ejecucion local en GPU de consumo gracias a las cuantizaciones GGUF.

## Casos de uso

- Asistencia educativa en turco: el modelo gestiona conversaciones multi-turno con estudiantes, recuperando material de la biblioteca (contenidos de cursos, Wikipedia, resumenes academicos) y explicando conceptos paso a paso con un tono paciente.
- Resolucion de problemas matematicos con verificacion: ante una ecuacion, derivada, integral o problema de geometria, el modelo invoca la herramienta correspondiente y presenta el resultado calculado, evitando errores aritmeticos del propio modelo.
- Consulta de legislacion y jurisprudencia: con acceso a la biblioteca de mevzuat y sentencias judiciales, el modelo puede localizar y resumir normativa turca citando los fragmentos recuperados, adecuado para orientacion preliminar (no asesoramiento legal).
- Tutor de ciencias con tabla periodica y quimica: uso de las herramientas de tabla periodica y masa molar para resolver ejercicios de quimica, combinando la explicacion teorica con el calculo exacto.
- Conversion de unidades y problemas de fisica: la herramienta de conversion de unidades permite resolver ejercicios de fisica e ingenieria con resultados verificables.
- Despliegue local en entornos con recursos limitados: con la cuantizacion Q5_K_M (~2,9 GB) el modelo cabe en una GPU de 8 GB, lo que permite ofrecer asistencia educativa en aulas, laboratorios o equipos personales sin dependencia de la nube.
- Integracion en pipelines de agentes: el soporte de tool calling y el formato de plantilla de chat compatible con Ollama permiten integrarlo como nodo de razonamiento en flujos automatizados de preguntas y respuestas sobre documentacion turca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion proporcionados por el autor son internos del proceso de DPO:

| Metrica | Antes (SFT) | Despues (DPO) |
|---|---|---|
| Tasa de seleccion de respuesta preferida (pares de entrenamiento) | 39 % | 96 % |
| Tasa de seleccion de respuesta preferida (27 pares reservados) | no disponible | 67 % |
| Perdida de validacion SFT | 0,773 | 0,659 |

## Requisitos de hardware

- VRAM estimada: ~2,9 GB con Q5_K_M y ~2,5 GB con Q4_K_M; en safetensors BF16/FP16 se requiere aproximadamente 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para las cuantizaciones GGUF; A100 o H100 para inferencia en precision completa o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) con las cuantizaciones GGUF indicadas.
- Opciones de despliegue: Ollama (via `Modelfile.v5`, metodo recomendado por el autor), llama.cpp para GGUF, y vLLM o TGI para los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Paladin v5 | 4,02 B | 8.192 | tr, en | Apache 2.0 | safetensors, GGUF, LoRA | Fine-tune educativo con tool calling y RAG turco |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en la informacion | multilingue | Apache 2.0 | safetensors, GGUF | Modelo generalista sin especializacion en turco ni herramientas educativas |
| Alternativas de ~4B especializadas en turco | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible; el unico contraste documentado es con el modelo base, del que Paladin v5 se diferencia por el ajuste SFT+DPO y la integracion con biblioteca y herramientas.

## Limitaciones y advertencias

- El modelo esta especializado en turco; su rendimiento en castellano u otros idiomas distintos del turco y el ingles no esta documentado y probablemente sea deficiente.
- Depende de un servidor externo ("Paladin sunucusu") y de la biblioteca `KeremTT/paladin-kutuphane` para desplegar su funcionalidad completa; sin ellos, el modelo opera como un asistente de 4B generico con capacidades reducidas.
- Riesgo de alucinacion persistente: aunque el DPO se diseno especificamente para reducir invenciones de datos, cifras y fechas, la tasa de seleccion en el conjunto reservado fue del 67 %, lo que indica margen de error en casos no vistos.
- Riesgo de invocacion erronea de herramientas o de transmision incorrecta de resultados, mitigado pero no eliminado por el DPO.
- El modelo puede rechazar preguntas que si sabe responder o, a la inversa, responder sin apoyo suficiente en la fuente; ambas conductas fueron objetivo del DPO pero no estan garantizadas.
- Los LoRA publicados deben aplicarse en orden (SFT y luego DPO); el LoRA DPO sobre la base original no funciona correctamente.
- No se han publicado evaluaciones estandar ni auditorias de sesgo; se desconoce el comportamiento en dominios sensibles (legal, medico) y no debe usarse como sustituto de asesoramiento profesional.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 y de la biblioteca de datos asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeremTT/paladin-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Biblioteca de datos: https://huggingface.co/datasets/KeremTT/paladin-kutuphane
