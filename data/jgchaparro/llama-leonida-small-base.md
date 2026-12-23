# jgchaparro/Llama-Leonida-Small-Base

## Resumen

Leonida Small Base es un modelo de traduccion automatica griego-tzakonio desarrollado por jgchaparro, derivado del modelo base jgchaparro/Llama-Leonida. El tzakonio es una lengua griega en peligro de extincion hablada en la costa de Laconia (Peloponeso), y este modelo aborda la traduccion bidireccional entre griego moderno y tzakonio escrito en la ortografia de Kostakis. El modelo parte de una arquitectura Llama y aplica una poda de vocabulario que reduce el vocabulario de 149.248 a 32.276 tokens, lo que elimina aproximadamente un 12 % de los parametros respecto al modelo original.

Con 7.243.993.088 parametros (unos 7,24 mil millones), el modelo esta disenado para un caso de uso muy especializado: la preservacion y documentacion de una lengua de bajos recursos. Su relevancia radica en que demuestra que la poda de vocabulario sobre un modelo Llama puede mantener una calidad de traduccion muy cercana a la del modelo completo (chrF++ de 84,31 frente a 84,73 en el modelo original) con un coste computacional menor.

La model card advierte explicitamente de que esta version es ligeramente menos precisa que Leonida y que no sustituye la revision de un hablante nativo para textos destinados a publicacion, ensenanza o senaletica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 7.243.993.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego (el), tzakonio (escrito en ortografia de Kostakis) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo de 14,5 GB, pipeline de traduccion, vocabulario de 32.276 tokens (frente a 149.248 del modelo original), modelo base jgchaparro/Llama-Leonida.

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama (transformer decoder-only) y se obtiene a partir de jgchaparro/Llama-Leonida mediante una poda de vocabulario: el vocabulario se reduce de 149.248 a 32.276 tokens, lo que elimina aproximadamente un 12 % de los parametros. Las palabras en alfabeto latino se representan con letras individuales, salvo los fragmentos necesarios para la instruccion en ingles. Tras la poda, el modelo se entreno brevemente para copiar palabras latinas de esa forma.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. La model card indica que las puntuaciones se obtuvieron con el modelo en 16 bits sobre GPU y que no se probaron textos en alfabetos distintos del griego y el latino. La ortografia objetivo del tzakonio es la de Kostakis (con caracteres como τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).

## Capacidades

- Traduccion bidireccional griego a tzakonio y tzakonio a griego.
- Generacion de texto condicionada por plantilla de chat con instruccion de sistema y de usuario.
- Preservacion de palabras en alfabeto latino dentro de frases griegas: en 107 frases griegas con palabras latinas, mantuvo exactamente esas palabras en 105 casos; en 2 salidas se mezclaron letras griegas y latinas dentro de una palabra.
- Decodificacion greedy recomendada por el autor (do_sample=False).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue limitada a griego y tzakonio (y fragmentos en ingles para la instruccion); otros alfabetos no fueron probados.

## Casos de uso

- Documentacion y preservacion de lengua en peligro: traduccion de corpus de tzakonio a griego moderno para archivo linguistico, aprovechando la ortografia de Kostakis y el entrenamiento especifico en esa variante.
- Traduccion asistida para investigadores: conversion rapida de entrevistas o textos recogidos en tzakonio a griego moderno como primer borrador antes de la revision de un hablante nativo.
- Material didactico preliminar: generacion de borradores de ejercicios o glosarios griego-tzakonio que despues revisa un docente o hablante.
- Normalizacion de textos con prestamos latinos: el modelo mantiene palabras en alfabeto latino dentro de frases griegas (105 de 107 casos), util para corpus mixtos.
- Integracion en pipelines de NLP para lenguas de bajos recursos: uso como componente de traduccion en herramientas de anotacion o analisis morfologico.
- Evaluacion comparativa de tecnicas de poda de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario en tareas de traduccion de bajos recursos.
- Prototipado de interfaces de consulta bilingue: dado su tamano de 7,24 mil millones de parametros, puede desplegarse en infraestructura modesta para demos de traduccion griego-tzakonio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 600 traducciones:

| Benchmark | Leonida | Leonida Small Base |
|---|---|---|
| chrF++, ambas direcciones | 84,73 | 84,31 |
| chrF++, griego a tzakonio | 83,65 | 83,37 |
| chrF++, tzakonio a griego | 85,89 | 85,32 |
| BLEU, ambas direcciones | 73,03 | 72,53 |
| TER, ambas direcciones (menor es mejor) | 15,55 | 15,92 |

La diferencia global es pequena pero real: bootstrap pareado con intervalo de confianza del 95 % de −0,80 a −0,03 chrF++. Las puntuaciones corresponden al modelo en 16 bits sobre GPU. No se probaron textos en alfabetos distintos del griego y el latino.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 7,24 mil millones de parametros, en bfloat16 el peso ronda los 14,5 GB, por lo que se necesitarian aproximadamente 16 GB de VRAM solo para los pesos; no se confirma este calculo en la model card.
- GPU recomendadas: no disponible. El autor indica que las puntuaciones se obtuvieron con el modelo en 16 bits sobre GPU, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos en 16 bits queda fuera de GPUs de 8-12 GB sin cuantizacion.
- Opciones de despliegue: la model card muestra uso con transformers (AutoModelForCausalLM, torch_dtype=torch.bfloat16, device_map="auto") y plantilla de chat. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++, ambas direcciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida Small Base | 7.243.993.088 | no disponible | 84,31 | Llama 3.1 Community License | Hugging Face (jgchaparro/Llama-Leonida-Small-Base) |
| Leonida | no disponible | no disponible | 84,73 | Llama 3.1 Community License | Hugging Face (jgchaparro/Llama-Leonida) |
| Otros modelos de traduccion griego-tzakonio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros para la tarea especifica de traduccion griego-tzakonio.

## Limitaciones y advertencias

- Menor precision que Leonida: la model card indica explicitamente que es ligeramente menos preciso y recomienda usar Leonida para las mejores traducciones.
- No sustituye a un hablante nativo: cualquier texto destinado a publicacion, ensenanza o senaletica requiere revision por un hablante.
- Solo probado con alfabetos griego y latino; el comportamiento con otros alfabetos o scripts es desconocido.
- Ortografia restringida: el tzakonio se asume escrito en la ortografia de Kostakis; otras convenciones no estan cubiertas.
- Idiomas: solo griego y tzakonio, con fragmentos en ingles para la instruccion; no hay soporte multilingue general.
- Riesgo de alucinacion: no documentado en la model card; al ser un modelo de traduccion con decodificacion greedy, no se reportan tasas de error especificas fuera de los benchmarks.
- Sesgos: no documentados.
- Restricciones de licencia: sujeta a la Llama 3.1 Community License y su Acceptable Use Policy; el uso comercial debe cumplir dicha licencia.
- En 2 de 107 casos con palabras latinas se produjeron mezclas de letras griegas y latinas dentro de una palabra.
- Longitud de contexto no documentada, lo que limita la planificacion de entradas largas en produccion.
- Modelo experimental: la model card lo describe como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-Small-Base
- Modelo base (Leonida): https://huggingface.co/jgchaparro/Llama-Leonida
- Logo del modelo: https://huggingface.co/jgchaparro/Llama-Leonida/resolve/main/logo.png
- Licencia Llama 3.1 Community License: https://www.llama.com/llama3_1/license/
