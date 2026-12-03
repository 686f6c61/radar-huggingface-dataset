# Morphary/almora-2.1

## Resumen

almora-2.1 es un modelo de generacion de texto y resolucion de problemas desarrollado por el estudio Morphary, presentado como la version 2.1 de su linea de modelos. Segun la model card, esta orientado a razonamiento matematico mediante cadena de pensamiento (chain-of-thought) y esta posicionado como un modelo bilingue ruso-ingles, aunque los metadatos de Hugging Face solo declaran el idioma ingles. La informacion publica no especifica arquitectura, numero de parametros ni longitud de contexto.

El modelo no distribuye pesos: el acceso es exclusivamente mediante una API compatible con OpenAI. Esto condiciona por completo su evaluacion y despliegue, ya que no es posible ejecutarlo localmente ni auditarlo a nivel de pesos. La licencia declarada es Apache 2.0, lo que en principio permite uso comercial y de investigacion con atribucion, si bien la ausencia de pesos publicados limita el alcance practico de esa licencia.

Su relevancia actual reside en el resultado declarado en GSM8K (94,6 con flexible-extract y 82,0 con strict-match sobre el conjunto de test completo de 1319 problemas), una cifra alta para un modelo de autor no establecido. No obstante, estos resultados no estan verificados de forma independiente y proceden del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo servido solo por API) |
| Idiomas soportados | ingles (metadatos); la model card menciona ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos no publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo: la model card no indica si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida ni el numero de parametros. Tampoco se detallan los datos de entrenamiento, el volumen de tokens, la composicion del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

El unico detalle tecnico disponible sobre el proceso es el procedimiento de evaluacion: se ejecuto `lm-evaluation-harness` v0.4.13 contra un endpoint compatible con OpenAI en local (`base_url=http://127.0.0.1:8788`), con `temperature=0`, `max_tokens=512`, `num_fewshot=5` y CoT en el prompt, sobre la tarea `gsm8k` con registro de muestras. La model card menciona que el modelo destaca en problemas matematicos con razonamiento CoT, pero no describe como se entreno esa capacidad.

## Capacidades

- Generacion de texto conversacional en ingles (y, segun la model card, tambien en ruso).
- Razonamiento matematico con cadena de pensamiento, evaluado en GSM8K.
- Integracion mediante API compatible con OpenAI, lo que permite usar clientes y SDK estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso mas alla de CoT en el prompt: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito o etiquetas think: no disponible.

## Casos de uso

- Resolucion de problemas matematicos de nivel escolar y preuniversitario: el modelo esta optimizado para problemas tipo GSM8K con CoT, por lo que encaja en tutoria automatica de matematicas donde se requiere explicar el razonamiento paso a paso.
- Asistente de estudio para estudiantes rusoparlantes e angloparlantes: la model card lo posiciona como bilingue ruso-ingles, lo que permite atender consultas en ambos idiomas a traves de la API.
- Generacion de explicaciones paso a paso en plataformas educativas: el uso de CoT en el prompt produce cadenas de razonamiento que pueden mostrarse al alumno como solucion desarrollada.
- Prototipado rapido de aplicaciones conversacionales: al exponerse mediante un endpoint compatible con OpenAI, se puede integrar en prototipos sin gestionar infraestructura de inferencia propia.
- Evaluacion comparativa de modelos matematicos: sirve como referencia externa en pipelines de evaluacion con `lm-evaluation-harness` para contrastar resultados en GSM8K.
- Procesamiento de consultas en ingles en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso en productos comerciales con atribucion, siempre que se acepte la dependencia de la API del proveedor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K (1319 problemas, 5-shot CoT) | exact_match flexible-extract | 94,6 |
| GSM8K (1319 problemas, 5-shot CoT) | exact_match strict-match | 82,0 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos no se publican, por lo que no es posible ejecucion local.
- GPU recomendadas: no aplica para el usuario final; la inferencia se realiza en la infraestructura de Morphary.
- Compatibilidad con GPU de consumo: no disponible, al no existir pesos descargables.
- Opciones de despliegue: unicamente mediante API compatible con OpenAI; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa rigurosa porque se desconocen parametros, contexto y arquitectura del modelo. A modo orientativo, frente a modelos abiertos de razonamiento matematico de tamano medio:

| Modelo | Parametros | Contexto | GSM8K | Licencia | Pesos |
|---|---|---|---|---|---|
| almora-2.1 | no disponible | no disponible | 94,6 (flexible) / 82,0 (strict) | Apache 2.0 | No publicados (solo API) |
| Alternativas abiertas de la misma categoria | variable (1B-70B) | variable | variable | variable | Publicados |

No se dispone de datos suficientes para identificar alternativas concretas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de GSM8K son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- No se publican pesos, arquitectura ni datos de entrenamiento, lo que impide auditar el modelo, reproducir la evaluacion o evaluar riesgos de sesgo a nivel de datos.
- Dependencia total del proveedor: el uso en produccion queda supeditado a la disponibilidad, latencia y politicas de la API de Morphary.
- Discrepancia de idiomas: los metadatos solo declaran ingles, mientras la model card afirma soporte de ruso e ingles; conviene validar el comportamiento real en ruso.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones multi-turno largas o documentos extensos.
- Riesgo de alucinacion no cuantificado; en tareas matematicas, el CoT puede producir razonamientos plausibles pero incorrectos.
- La licencia Apache 2.0 aplica a lo declarado, pero sin pesos publicados su valor practico para reutilizacion o modificacion es limitado.
- Sin informacion sobre tool calling, agentes o modo thinking, no se recomienda asumir estas capacidades en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morphary/almora-2.1
- Registro de evaluacion citado en la model card: eval_logs/results.json (ruta interna, no accesible publicamente)
- Repositorio de `lm-evaluation-harness` v0.4.13: https://github.com/EleutherAI/lm-evaluation-harness
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del modelo.
