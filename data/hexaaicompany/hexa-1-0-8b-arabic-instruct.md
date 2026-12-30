# HexaAiCompany/Hexa-1-0.8B-Arabic-Instruct

## Resumen

Hexa-1-0.8B-Arabic-Instruct es un modelo de generacion de texto en arabe desarrollado por HexaAiCompany, consistente en un ajuste fino mediante LoRA de Qwen/Qwen3.5-0.8B con el adaptador fusionado en los pesos finales. El modelo parte de una base de aproximadamente 0,8B de parametros y esta disenado para seguir instrucciones conversacionales en arabe estandar, un nicho donde los modelos pequenos suelen rendir de forma deficiente.

Se trata de un modelo experimental, orientado a tareas basicas de instruccion: identificacion propia, preguntas factuales sencillas, aritmetica elemental, analisis gramatical arabe (i'rab) y redaccion breve de mensajes. Su relevancia actual radica en que demuestra que un ajuste LoRA economico sobre un modelo base pequeno puede mejorar de forma perceptible el seguimiento de instrucciones en arabe, aunque la evaluacion publicada se limita a una muestra manual de seis preguntas.

El modelo es solo de texto, acepta exclusivamente arabe como idioma declarado y se distribuye bajo licencia Apache 2.0 con pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tipo qwen3_5_text), ajuste fino LoRA fusionado |
| Parametros totales | Aproximadamente 0,8B (heredados del modelo base Qwen/Qwen3.5-0.8B; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de texto Qwen3.5-0.8B y sobre el se aplico un ajuste fino con LoRA de rango 16 en todas las capas lineales, tras el cual el adaptador se fusiono en los pesos, de modo que la inferencia se realiza con un unico conjunto de pesos sin adaptadores separados.

Los datos de entrenamiento provienen del conjunto arbml/CIDAR, complementado con ejemplos cortos disenados para ensenar al modelo su propio nombre. El entrenamiento se realizo durante 3 epocas con tamano de lote 16 y tasa de aprendizaje 2e-4. No se documenta el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y seguimiento basico de instrucciones en arabe.
- Respuestas a preguntas factuales sencillas (por ejemplo, capitales), con aciertos superiores al modelo base en la comparativa manual publicada.
- Aritmetica elemental con pasos intermedios (caso de 3 lapices a 500 dinares).
- Analisis gramatical arabe basico (i'rab de una oracion simple).
- Redaccion breve de mensajes, aunque el propio autor la califica como debil.
- Identificacion de si mismo y del modelo base del que deriva.
- No soporta vision, audio, tool calling ni capacidades de agente segun la informacion disponible.

## Casos de uso

- Asistente conversacional ligero en arabe para entornos con recursos limitados: el modelo puede mantener intercambios cortos de pregunta-respuesta en arabe estandar y cabe en hardware modesto, lo que lo hace adecuado para prototipos o demostraciones.
- Pruebas de concepto de ajuste LoRA para equipos que quieran replicar la receta (CIDAR + LoRA r=16 fusionado) sobre otros modelos base de 0,8B.
- Ejercicios educativos de gramatica arabe: el modelo es capaz de realizar i'rab basico de oraciones simples, util como apoyo en herramientas didacticas con supervision humana.
- Generacion de respuestas cortas en chatbots de bajo coste: para dominios acotados donde las respuestas son breves y verificables, puede servir como primera capa de generacion.
- Investigacion sobre modelos pequenos multilingues: sirve como punto de comparacion frente al modelo base para medir el efecto de un ajuste LoRA en un idioma especifico.
- Prototipado de interfaces en arabe: la integracion mediante la libreria transformers con la API de pipeline permite incorporarlo rapidamente en demos y notebooks.
- Tareas de calculo elemental explicado: puede resolver operaciones aritmeticas sencillas mostrando pasos, util en tutores basicos siempre que las respuestas se validen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es una comparativa manual de seis preguntas frente al modelo base Qwen3.5-0.8B, en la que Hexa-1-0.8B responde correctamente la capital de Irak (Bagdad), completa una explicacion en dos frases del concepto de inteligencia artificial, realiza un i'rab correcto y resuelve el problema aritmetico, mientras que la redaccion de mensajes resulta poco natural segun el propio autor. El autor advierte explicitamente que la muestra es pequena y no demuestra una superioridad general.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 0,8B de parametros con repo de 1,5 GB en safetensors, la inferencia en precision completa o media deberia caber en GPUs consumer de gama media; el calculo exacto de VRAM no esta disponible en la documentacion publicada.
- GPU recomendadas: no disponible en la documentacion; por el tamano, cualquier GPU consumer moderna (por ejemplo, gama RTX 30/40) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo, aunque el autor no publica cifras.
- Opciones de despliegue: la model card documenta el uso mediante transformers con la funcion pipeline y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el repo no incluye cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Naturaleza |
|---|---|---|---|---|---|
| Hexa-1-0.8B-Arabic-Instruct | ~0,8B | no disponible | ar | Apache 2.0 | LoRA fusionado sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | no disponible en la informacion | Modelo base original |
| Otros modelos de 0,8B en arabe | no disponible | no disponible | no disponible | no disponible | No disponibles en la informacion |

La comparativa mas directa es con su modelo base Qwen/Qwen3.5-0.8B, del que hereda arquitectura y tamano y sobre el que introduce el ajuste en arabe. No hay suficientes datos en la informacion proporcionada para establecer comparaciones con otros modelos arabes de tamano similar (como variantes de 1B o menos ajustadas al arabe).

## Limitaciones y advertencias

- El autor advierte que el modelo puede afirmar hechos incorrectos y repetirse en ocasiones; las respuestas importantes deben verificarse.
- La redaccion de mensajes es debil y puede resultar poco natural o poco conectada.
- No ha sido evaluado en benchmarks estandar, en dialectos arabes ni en seguridad.
- La comparativa con el modelo base se basa en una muestra manual de seis preguntas, insuficiente para afirmar superioridad general.
- Debe evitarse su uso en decisiones medicas, legales o financieras segun el propio autor.
- Solo se declara soporte de arabe; el rendimiento en otros idiomas no esta documentado.
- Al ser un proyecto experimental con 0 descargas y 0 likes en el momento del registro, la ecorresponsabilidad y el mantenimiento futuro son inciertos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no cuenta con evaluaciones de seguridad ni de robustez para entornos de produccion criticos.

## Enlaces

- Hugging Face: https://huggingface.co/HexaAiCompany/Hexa-1-0.8B-Arabic-Instruct
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset arbml/CIDAR: https://huggingface.co/datasets/arbml/CIDAR
