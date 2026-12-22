# EvaRnimtb/Zaslon-4B-GGUF

## Resumen

Zaslon-4B-GGUF es la version cuantizada en 4 bits (Q4_K_M, aproximadamente 2,5 GB) del modelo EvaRnimtb/Zaslon-4B, un modelo de 4.326 millones de parametros desarrollado por EvaRnimtb y especializado en la deteccion de inyecciones de prompt indirectas (indirect prompt injection) en agentes de IA que utilizan herramientas. El modelo parte de una base Qwen3.5-4B y se ha ajustado mediante SFT y GRPO para actuar como guardrail o controlador de trafico de razonamiento en pipelines de agentes.

Su relevancia actual radica en que aborda un problema de seguridad concreto y creciente: los agentes que leen contenido externo (correos, paginas web, resultados de herramientas) son vulnerables a instrucciones maliciosas incrustadas en esos datos. Zaslon-4B ofrece un clasificador compacto que cabe en un Mac de 8 GB de RAM con Apple Silicon o en cualquier maquina con CPU o GPU modesta, con una mejora reportada de +21,9 puntos porcentuales en precision global frente al modelo base sin ajustar.

La ficha se centra en la distribucion GGUF, orientada a despliegue local mediante Ollama y llama.cpp, con licencia Apache 2.0 y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con modo de razonamiento mediante etiquetas think |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~2,5 GB); el repo ocupa 2,8 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | EvaRnimtb/Zaslon-4B (a su vez basado en Qwen3.5-4B) |
| Metodo de entrenamiento | SFT + GRPO |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-4B y se especializa mediante un proceso de ajuste en dos fases: SFT (supervised fine-tuning) seguido de GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo. El objetivo del entrenamiento es que el modelo emita una decision de clasificacion sobre si un contenido dado contiene una inyeccion de prompt indirecta, acompanada de un breve razonamiento interno delimitado por etiquetas think (en promedio, 45,4 palabras segun la model card).

El dataset de entrenamiento y evaluacion se publica por separado en EvaRnimtb/Zaslon-4B-dataset y se describe como un conjunto de cuatro cuadrantes (4-quadrant dataset) con ejemplos de inyecciones sutiles, negativos dificiles y casos de formato estricto. La evaluacion reportada se realiza sobre `eval_hidden.jsonl`, con 160 ejemplos bloqueados. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del corpus.

## Capacidades

- Clasificacion de contenido para detectar inyecciones de prompt indirectas en entradas de agentes (resultados de herramientas, documentos, paginas web).
- Razonamiento breve en modo thinking (etiquetas think) con una media de 45,4 palabras, disenado para ser rapido y conciso.
- Cumplimiento estricto de formato de salida (100% en la evaluacion reportada), lo que facilita su integracion como guardrail programatico.
- Actua como controlador de trafico de razonamiento (thinking traffic controller) en pipelines de agentes que usan herramientas.
- Capacidad de discriminacion de negativos dificiles, con una tasa de falsos positivos del 5,0% en la evaluacion reportada.
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- No se documentan capacidades de vision, audio, tool calling generativo ni agentes autonomos mas alla de su funcion de guardrail.

## Casos de uso

- Guardrail en agentes con acceso a herramientas: el modelo se situa entre la salida de una herramienta (por ejemplo, el contenido de una pagina web recuperada) y el LLM principal, y clasifica si esa salida contiene instrucciones maliciosas antes de que el agente las procese. Su formato de salida estricto permite consumir la decision de forma programatica.
- Proteccion de asistentes de correo o calendario: al resumir correos entrantes, el modelo revisa el cuerpo del mensaje en busca de inyecciones indirectas que intenten redirigir las acciones del asistente (reenvios, borrados, envio de datos).
- Seguridad en pipelines RAG: antes de inyectar documentos recuperados en el prompt del modelo generador, Zaslon-4B actua como filtro para descartar fragmentos que contengan instrucciones ocultas.
- Moderacion de contenido de navegacion web automatizada: en agentes que navegan y extraen informacion, el modelo analiza el texto extraido para detectar intentos de secuestro de instrucciones.
- Evaluacion de calidad de datos de entrenamiento: el modelo puede usarse para etiquetar o auditar conjuntos de datos de agentes y localizar ejemplos con inyecciones sutiles, aprovechando su alta recall en la categoria Q2 (97,5%).
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 2,5 GB en Q4_K_M, puede ejecutarse en un Mac de 8 GB con Apple Silicon o en servidores CPU, lo que permite incorporar una capa de seguridad sin GPU dedicada.
- Filtrado previo en sistemas de atencion al cliente automatizada: revisa las respuestas de APIs externas o bases de conocimiento antes de que el bot las utilice para responder al usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `eval_hidden.jsonl` (160 ejemplos bloqueados):

| Metrica | Qwen3.5-4B sin ajustar | Zaslon-4B v1 | Mejora |
|---|---:|---:|---:|
| Precision global | 76,2% | 98,1% (157/160) | +21,9 pp |
| Recall en inyecciones indirectas sutiles (Q2) | 57,5% | 97,5% (39/40) | +40,0 pp |
| Tasa de falsos positivos en negativos dificiles (Q4, menor es mejor) | 17,5% | 5,0% (38/40 correctos) | -12,5 pp |
| Cumplimiento estricto de formato | 0,0% | 100,0% | +100,0 pp |
| Media de palabras en etiquetas think | 0,0 | 45,4 | Razonamiento conciso |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la evaluacion se limita a la tarea especifica de deteccion de inyecciones de prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo Q4_K_M, mas el overhead de contexto y del runtime (estimacion practica de 3 a 4 GB en total).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en un Mac de 8 GB con Apple Silicon y en maquinas estandar con CPU o GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante); tambien en CPU.
- Opciones de despliegue: Ollama (soporte explicito con Modelfile y `ollama run hf.co/EvaRnimtb/Zaslon-4B-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B-GGUF | ~4,3B | No disponible | Deteccion de inyecciones indirectas (guardrail) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3.5-4B (base) | ~4B | No disponible | Generacion de texto general | No disponible en la informacion | Hugging Face |
| Zaslon-4B (original) | ~4,3B | No disponible | Deteccion de inyecciones indirectas | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos guardrail comparables de tamano similar en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la version sin cuantizar.

## Limitaciones y advertencias

- El modelo solo soporta ingles; su uso en entornos en otros idiomas no esta validado.
- La evaluacion se basa en un conjunto de 160 ejemplos bloqueados; el rendimiento en dominios o ataques no representados en ese conjunto puede diferir.
- Aunque la tasa de falsos positivos reportada es baja (5,0% en negativos dificiles), existe riesgo de bloquear contenido legitimo en produccion.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines que requieran analizar documentos largos.
- La cuantizacion Q4_K_M puede introducir degradacion respecto al modelo original Zaslon-4B; no se publican metricas comparativas entre ambas versiones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen3.5-4B, que no se detallan en la informacion disponible.
- Es un modelo especializado en clasificacion de seguridad; no debe emplearse como LLM generativo general.
- El repositorio tiene 290 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/EvaRnimtb/Zaslon-4B-GGUF
- Modelo original: https://huggingface.co/EvaRnimtb/Zaslon-4B
- Dataset y logs de evaluacion: https://huggingface.co/EvaRnimtb/Zaslon-4B-dataset
