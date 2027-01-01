# HexaAiCompany/Hexa1-0.8B-Arabic-Instruct

## Resumen

Hexa1-0.8B-Arabic-Instruct es un modelo experimental de generacion de texto en arabe desarrollado por HexaAiCompany. Se trata de un fine-tune mediante LoRA de Qwen/Qwen3.5-0.8B, con el adaptador fusionado en los pesos finales, orientado a seguir instrucciones conversacionales en arabe estandar. El modelo acepta unicamente texto y su proposito es ofrecer un asistente pequeno y ligero para tareas basicas de instruccion en arabe, como responder preguntas factuales sencillas, redactar mensajes cortos o realizar analisis gramatical elemental.

Con aproximadamente 0,8 mil millones de parametros, el modelo esta pensado para ejecutarse en hardware de consumo y en entornos con recursos limitados, lo que lo hace relevante para prototipos, pruebas de concepto y despliegues en el borde. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones. Su disponibilidad es muy reciente: fue creado el 30 de diciembre de 2026 y actualizado el 1 de enero de 2027, con 61 descargas y 1 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.5 text, segun el tag qwen3_5_text) |
| Parametros totales | aproximadamente 0,8B (segun la denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repositorio contiene pesos safetensors en precision completa |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, una arquitectura transformer de la familia Qwen3.5 identificada en los tags como qwen3_5_text. Sobre ese modelo base se aplico un fine-tune mediante LoRA con rango r=16 sobre todas las capas lineales, seguido de la fusion del adaptador en los pesos finales. El entrenamiento se realizo durante 3 epocas con tamano de lote 16 y tasa de aprendizaje de 2e-4.

Los datos de entrenamiento proceden del conjunto arbml/CIDAR, complementado con ejemplos breves disenados para ensenar al modelo su propio nombre y su modelo base. La model card no documenta el numero total de tokens empleados, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se describe ningun mecanismo de decodificacion especulativa ni de atencion lineal.

## Capacidades

- Generacion de texto conversacional en arabe estandar.
- Respuesta a preguntas factuales sencillas (por ejemplo, capitales de paises), con resultados mixtos segun la comparacion manual publicada por el autor.
- Redaccion de mensajes cortos, aunque con calidad debil segun admite la propia model card.
- Analisis gramatical elemental (irab) en arabe, con resultados correctos en el ejemplo documentado.
- Aritmetica basica (por ejemplo, multiplicar precio por cantidad), con pasos intermedios.
- Instrucciones basicas de identidad: el modelo menciona su nombre y su modelo original.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No soporta vision, audio ni modo de razonamiento explicito (solo texto).
- Capacidad multilingue limitada al arabe; no hay evidencia de soporte para otros idiomas.

## Casos de uso

- Asistente educativo de arabe: el modelo puede ayudar con preguntas gramaticales sencillas como el irab de una frase, un caso documentado por el autor, lo que lo hace util para herramientas de apoyo escolar en arabe.
- Atencion al cliente de baja complejidad: puede gestionar intercambios conversacionales cortos en arabe estandar para preguntas frecuentes, siempre que se validen las respuestas antes de mostrarlas al usuario final.
- Prototipado rapido de chatbots en arabe: al ser un modelo de 0,8B con licencia Apache 2.0, permite montar demos y pruebas de concepto en portatiles o incluso en dispositivos con GPU modesta sin costes de licencia.
- Generacion de borradores de mensajes cortos: puede redactar correos o mensajes breves en arabe como punto de partida que un humano revisa y edita, dado que la model card reconoce debilidad en esta tarea.
- Investigacion sobre fine-tuning eficiente: el modelo sirve como referencia reproducible de un LoRA (r=16, 3 epocas, lr 2e-4) sobre un modelo Qwen3.5 pequeno, util para experimentos academicos sobre adaptacion a un idioma.
- Procesamiento de texto en entornos con recursos limitados: para tareas de generacion de texto en arabe en dispositivos de borde o servidores sin GPU dedicada, el tamano de 0,8B permite despliegue local con cuantizacion.
- Ejercicios de aritmetica basica en arabe: el caso documentado de "3 lapices a 500 dinares cada uno" muestra que puede resolver problemas aritmeticos simples explicando pasos, util en tutoria basica siempre que no se dependa de fiabilidad absoluta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparacion manual con el modelo base sobre seis preguntas en arabe (identidad, capital de Irak, explicacion de inteligencia artificial, irab, mensaje de disculpa y aritmetica), evaluada manualmente con una muestra pequena que el propio autor advierte que no demuestra superioridad general.

| Pregunta (comparacion manual) | Qwen3.5-0.8B | Hexa-1-0.8B |
|---|---|---|
| Quien eres | Respuesta generica sin nombre | Menciona su nombre y el modelo original |
| Capital de Irak | Incorrecto | Correcto (Bagdad) |
| Explica la IA en dos frases | Repitio y no completo | Dos frases con redaccion algo torpe |
| Irab de "leyo el estudiante el libro" | No realizo la tarea | Irab correcto |
| Mensaje de disculpa corto | Incoherente | Comprensible pero poco natural |
| 3 boligrafos a 500 dinares cada uno | Correcto (1500) con pasos | Correcto (1500) repitiendo la pregunta |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con aproximadamente 0,8B de parametros y pesos safetensors de 1,5 GB en el repositorio, se espera que quepa en GPUs de consumo con holgura en precision completa, y aun mas con cuantizacion, aunque no hay cifras oficiales.
- GPU recomendadas: una GPU de consumo moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente para inferencia en local; no hay datos de GPU de datacenter recomendadas por el autor.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB de VRAM o mas; no confirmado oficialmente.
- Opciones de despliegue: transformers (biblioteca indicada en la model card y ejemplo de pipeline). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo transformer estandar en safetensors podria convertirse a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa1-0.8B-Arabic-Instruct | aprox. 0,8B | no disponible | Sin benchmarks; comparacion manual favorable en 6 preguntas de arabe | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | aprox. 0,8B | no disponible | Mejor en aritmetica con pasos segun la comparacion manual; peor en seguimiento de instrucciones en arabe | Apache 2.0 | Hugging Face |
| Otros modelos arabes de ~0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables con datos verificados de rendimiento en la informacion proporcionada, por lo que la unica comparacion solida es con su modelo base.

## Limitaciones y advertencias

- Puede afirmar hechos incorrectos y repetirse en ocasion, segun advierte la model card; las respuestas importantes deben verificarse.
- La redaccion de mensajes es debil y poco natural.
- No ha sido evaluado en benchmarks estandar, en dialectos arabes ni en seguridad, por lo que no hay garantias de calidad fuera del arabe estandar.
- No debe usarse para decisiones medicas, legales ni financieras.
- El contexto maximo no esta documentado, lo que complica planificar despliegues con conversaciones largas.
- La comparacion con el modelo base se basa en una muestra de 6 preguntas evaluadas manualmente; no prueba superioridad general.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: presente y reconocido por el autor.
- Limitaciones de idioma: solo arabe, sin soporte documentado de ingles u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/HexaAiCompany/Hexa1-0.8B-Arabic-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/arbml/CIDAR
