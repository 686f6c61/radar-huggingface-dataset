# mycelia-ai/network-resilience-screen

## Resumen

Mycelia AI: Network resilience screening es un clasificador tabular ligero publicado por mycelia-ai que asigna una etiqueta de criticidad (por ejemplo, `high`) a redes peer simuladas a partir de estadisticas resumidas de su topologia. No es un modelo de lenguaje ni un transformer: es un arbol de decision supervisado entrenado sobre 640 ejemplos sinteticos generados con semilla fija 1729, cuyos parametros se serializan como JSON portable. La inferencia solo requiere Python 3, sin dependencias de terceros ni acceso a red.

El modelo esta pensado como prototipo de cribado (screening) para revision de redundancia en redes: recibe cinco descriptores (numero de nodos, grado medio, fraccion del componente mayor, fraccion de puentes y fraccion de nodos offline) y devuelve una categoria de resiliencia. Su relevancia es acotada: sirve como ejemplo reproducible de pipeline de datos sinteticos y como componente de clasificacion extremadamente barato de desplegar, no como sustituto de analisis de red real.

La ficha se elabora a partir exclusivamente de la model card y los metadatos de Hugging Face; cualquier dato no publicado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (parametros serializados en JSON, no es un transformer) |
| Parametros totales | no disponible (arbol de decision; no se publica numero de nodos/hojas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 5 caracteristicas) |
| Tipos de cuantizacion | no disponible (no procede; pesos JSON) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un arbol de decision supervisado ajustado sobre 640 ejemplos generados con semilla fija 1729. Los ejemplos provienen de muestreo aleatorio determinista sobre rangos de entrada y reglas de dominio simplificadas, es decir, datos sinteticos, no mediciones reales. El dataset de entrenamiento se publica como `mycelia-ai/network-resilience-screen-data`.

No se documenta el criterio de division de entrenamiento/prueba mas alla de que la evaluacion usa ejemplos retenidos del mismo dominio ilustrativo, excluidos del entrenamiento. No hay informacion sobre profundidad del arbol, criterio de impureza, poda ni calibracion. No se emplearon RLHF ni DPO; el paradigma es aprendizaje supervisado clasico sobre datos tabulares.

Las cinco caracteristicas de entrada documentadas son: `nodes`, `mean_degree`, `largest_component_fraction`, `bridge_fraction` y `offline_fraction`. La salida es una etiqueta categorica de resiliencia (el ejemplo publicado devuelve `high`).

## Capacidades

- Clasificacion tabular binaria/multiclase de redes peer simuladas en funcion de cinco estadisticas de topologia.
- Prediccion determinista: misma entrada produce misma salida, sin muestreo.
- Inferencia en Python 3 puro, sin dependencias de terceros ni conexion de red.
- Ejecucion en cualquier entorno con interprete de Python, incluidos dispositivos de bajos recursos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues mas alla de etiquetas en ingles.
- No dispone de modo thinking, vision ni audio.
- No es compatible con pipelines automaticos de Transformers.

## Casos de uso

- Cribado previo de topologias en simulaciones: clasificar rapidamente redes generadas por un simulador para priorizar cuales requieren revision de redundancia manual, aprovechando el bajo coste de inferencia.
- Prototipado de pipelines de datos sinteticos: servir como ejemplo reproducible (semilla 1729, dataset publico) para validar un flujo completo de generacion de datos, entrenamiento y evaluacion.
- Componente de clasificacion en entornos embebidos o CI: al requerir solo Python 3, puede integrarse en scripts de validacion que etiqueten configuraciones de red sin dependencias externas.
- Educacion y demostraciones: ilustrar el uso de arboles de decision sobre caracteristicas de red con un caso concreto y metricas publicadas.
- Etiquetado auxiliar en herramientas internas de analisis de grafos: como primera pasada heuristica antes de un analisis de resiliencia mas costoso.
- Pruebas de integracion de servicios de inferencia ligeros: validar el contrato de una API de clasificacion con un modelo determinista y sin dependencias.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 0,98125 |
| Ejemplos de test | 160 |
| Prediccion de ejemplo | high |

No se han publicado resultados comparativos con otros modelos ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La accuracy de 0,98125 corresponde a ejemplos sinteticos del mismo dominio ilustrativo y no constituye evidencia de generalizacion al mundo real.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU (parametros JSON y Python 3 puro).
- GPU recomendadas: ninguna; la inferencia es CPU-only por diseno.
- Cabe en cualquier consumer GPU y en cualquier CPU con Python 3.
- Opciones de despliegue: script Python propio (`from inference import Model`), envoltorio HTTP propio; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados; por la naturaleza del modelo (arbol de decision sobre 5 caracteristicas) se espera latencia de microsegundos a milisegundos en CPU, sin datos medidos oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mycelia-ai/network-resilience-screen | Arbol de decision tabular | no disponible | no aplica | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria y dominio. Cualquier comparacion con clasificadores tabulares genericos (por ejemplo, scikit-learn) requeriria datos de rendimiento no publicados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por muestreo determinista y reglas simplificadas; no refleja mediciones reales de red.
- La accuracy publicada (0,98125 sobre 160 ejemplos) no es evidencia de generalizacion real; el propio autor lo advierte.
- Entradas fuera de los rangos o tematicas documentadas pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuenciales sin validacion independiente.
- Idiomas: solo etiquetas y documentacion en ingles; no procesa texto libre.
- No compatible con pipelines automaticos de Transformers, lo que limita su integracion en stacks estandar de inferencia.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia del autor sobre validacion independiente debe respetarse en produccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la extrapolacion erronea fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados; al derivarse de reglas de dominio simplificadas, hereda los sesgos de esas reglas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mycelia-ai/network-resilience-screen
- Dataset de entrenamiento: https://huggingface.co/datasets/mycelia-ai/network-resilience-screen-data
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
