# mangaba-ai/Mangaba-mini-Ferramentas-4B

## Resumen
Mangaba-mini-Ferramentas-4B es un adaptador LoRA de la serie de agentes y llamada de herramientas de Mangaba AI, publicado por mangaba-ai sobre el modelo base Qwen/Qwen3.5-4B. Resuelve el problema de la llamada de funciones fiable en produccion: seleccionar la funcion correcta y rellenar los argumentos con precision, un cuello de botella habitual en pipelines de agentes. Su relevancia ahora es practica: es un ajuste pequeno, ligero y barato de compartir, orientado a despliegues on-premise en brasil y en portugues brasileiro.

El adaptador se entrena mediante SFT con LoRA sobre 6.224 ejemplos de la coleccion publica Hermes function-calling (Apache-2.0), con 300 ejemplos de prueba, sin datos de clientes. La model card reporta una mejora medible de exactitud en la llamada: de 92% a 98% en seleccion de funcion y de 74% a 79% en llamada exacta sobre 100 casos. El repositorio es una adaptacion de bajo peso (0,1 GB) que debe cargarse junto al modelo base, no es un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; el rango y los detalles se heredan del base |
| Parametros totales | No disponible (adaptador LoRA independiente; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador en si no se cuantiza; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | pt (portugues), en (ingles); la ficha menciona pt-br |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT + safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer con contexto no especificado en la model card. El adaptador se ajusta con SFT usando LoRA en configuracion r=16, alpha=32, learning rate 1e-4, 1 epoca y 388 pasos. El entrenamiento se realizo en 2 GPU L40S y la iniciativa se localiza en Brasil.

Los datos de entrenamiento provienen de la coleccion publica Hermes function-calling bajo licencia Apache-2.0, con 6.224 ejemplos de entrenamiento y 300 de prueba. No se usaron datos de clientes ni datos propietarios. No se reporta RLHF, DPO ni etapas de preferencia; el proceso es exclusivamente SFT. No se detallan innovaciones tecnicas adicionales mas alla del ajuste especifico para llamada de funciones.

## Capacidades
- Generacion de texto en pt y en.
- Llamada de herramientas (tool calling) y function calling, el foco del ajuste.
- Seleccion de la funcion correcta y generacion de argumentos estructurados.
- Soporte para pipelines de agentes; la etiqueta "agentes" aparece en los tags del modelo.
- Conversacion multi-turno; el pipeline es text-generation/conversational.
- No se reportan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Atencion al cliente automatizada en portugues: el adaptador mejora la seleccion de la funcion correcta en un 98% sobre la linea base, lo que reduce las derivaciones erroneas al usuario.
- Integracion en pipelines de agentes para automatizar la ejecucion de acciones a partir de peticiones en lenguaje natural, con una tasa de llamada exacta del 79%.
- Automatizacion de flujos internos de empresa (consultas a ya, tickets, CRM) donde el argumento mal rellenado provoca errores de backend; el ajuste reduce estos fallos.
- Sistemas de asistencia en portugues brasileno con herramientas de negocio: al estar ajustado en pt-br, mejora la coherencia de argumentos en ese idioma.
- Evaluacion y benchmarking de function calling en entornos de investigacion, dado que el adaptador se publica abiertamente y con un conjunto de prueba definido.
- Despliegue on-premise en infraestructura local brasilena (proposito declarado de Mangaba AI), donde el coste de un adaptador de 0,1 GB sobre un 4B es bajo.
- Prototipado de agentes con llamada de herramientas sin necesidad de cuantizacion pesada, reutilizando el modelo base cuantizado segun el hardware disponible.

## Benchmarks y rendimiento
La model card reporta resultados propios sobre 100 casos del conjunto Hermes de prueba:

| Metrica | Original | Ajustado |
|---|---|---|
| Nombre de funcion correcto | 92% | 98% |
| Llamada exacta | 74% | 79% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen/Qwen3.5-4B y de la cuantizacion elegida.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en 2 GPU L40S.
- Cabe en GPU consumer: probablemente con cuantizacion del modelo base, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: la libreria PEFT sugiere carga del adaptador con transformers/peft; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas con modelos similares en la informacion disponible. La unica referencia directa es el modelo base Qwen/Qwen3.5-4B sin ajuste, con 92% de seleccion de funcion y 74% de llamada exacta frente al 98% y 79% del adaptador. No se dispone de datos de otros adaptadores de function calling comparables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan sesgos del adaptador ni analisis del dataset.
- Riesgo de alucinacion: persiste un 21% de llamadas no exactas incluso tras el ajuste, por lo que en produccion conviene validar argumentos antes de ejecutar acciones irreversibles.
- Limitaciones de idioma: soporte declarado solo de pt y en; el ajuste se concentra en portugues brasileno.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base pertenece a sus autores y sigue su licencia; el adaptador y el card son propiedad intelectual de Mangaba AI, con titularidad provisional en nombre del fundador mientras la empresa se constituye.
- Caveat de produccion: es un adaptador LoRA, no un modelo autonomo; debe cargarse sobre Qwen/Qwen3.5-4B y no funciona de forma independiente.
- No se documenta el contexto efectivo, la compatibilidad con herramientas de inferencia concretas ni el rendimiento en otros idiomas.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-mini-Ferramentas-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo tecnico: https://mangaba.ia.br/artigos/ajuste-chamada-de-ferramentas.html
- Coleccion de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Sitio del autor: https://www.mangaba.ia.br
- Todos los modelos del autor: https://huggingface.co/mangaba-ai
