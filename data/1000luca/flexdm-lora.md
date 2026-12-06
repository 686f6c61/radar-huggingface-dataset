# 1000luca/FlexDM-LoRA

## Resumen

FlexDM-LoRA es un conjunto de adaptadores LoRA (PEFT) que convierten el modelo base google/gemma-4-31B-it en un clasificador de decisiones calibrado. En lugar de generar texto, el modelo recibe un estado o contexto junto con una pregunta de opción múltiple o de sí/no y devuelve, en un único prefill, una probabilidad para cada opción. Lo desarrolla el usuario 1000luca y se publica bajo licencia CC BY-SA 4.0, mientras que el modelo base es de Google con licencia Apache 2.0.

El modelo resuelve el problema de obtener decisiones probabilísticas calibradas sin coste de decodificación autoregresiva: al no generar tokens, la latencia se reduce a una pasada forward. Es relevante porque ocupa el cuarto puesto (empatado en el segundo) de 275 entradas en el Decision Index con una puntuación Full de 71,61 en la versión 2.1, y su puntuación en dominio nuevo (79,92) es la más alta de cualquier modelo individual del tablero.

La arquitectura subyacente es la del transformer Gemma-4-31B-it, sobre el que se aplican adaptadores LoRA. El repositorio ocupa 15,8 GB y el pipeline declarado es text-classification, con soporte únicamente para inglés según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4-31B-it) con adaptadores LoRA/PEFT |
| Parametros totales | 31B en el modelo base; tamano de los adaptadores no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 (adaptadores); Apache 2.0 (modelo base) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-4-31B-it, un transformer denso de 31.000 millones de parametros. La innovacion principal no esta en la arquitectura del transformer, sino en el uso del modelo como cabecera de decision: se aprovecha el ultimo estado oculto del prefill para puntuar cada opcion de una pregunta de opcion multiple o de si/no, sin generar texto. Esto elimina la decodificacion autoregresiva y permite obtener probabilidades calibradas en una sola pasada.

El entrenamiento se realizo sobre conjuntos de preguntas de decision de creciente tamano: 90.007 preguntas en la version 1.0, 115.249 en la 2.0 y 180.101 en la 2.1. No se especifica en la informacion disponible la composicion exacta del dataset, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO. La version sin entrenamiento (FlexDM lector) alcanza 63,63 en el indice publico 0.3, lo que indica que el ajuste LoRA aporta una mejora sustancial sobre el modelo base sin adaptar.

## Capacidades

- Clasificacion de decisiones: devuelve una probabilidad por opcion en preguntas de opcion multiple y de si/no.
- Puntuacion calibrada desde un unico prefill, sin generacion de texto.
- Razonamiento sobre estados o contextos para elegir entre alternativas.
- Soporte de preguntas de dominio nuevo (new-domain), con la puntuacion mas alta del tablero en esa categoria (79,92).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de decisiones en pipelines: dado un estado del sistema y varias acciones posibles, el modelo devuelve la probabilidad de cada una para que un orquestador elija la ruta con mayor confianza.
- Clasificacion binaria de contenido: preguntas de si/no sobre textos o estados, aprovechando la calibracion para fijar umbrales de decision.
- Evaluacion de riesgo en flujos automatizados: puntuar alternativas con probabilidades en lugar de cadenas de texto, lo que simplifica la integracion con sistemas de reglas.
- Moderacion y triaje: decidir entre categorias predefinidas con una sola pasada, reduciendo latencia frente a modelos generativos.
- Investigacion en calibracion: servir como referencia para estudiar la calidad de probabilidades en modelos de decision de 31B.
- Benchmarking interno: comparar decisiones de un modelo grande contra heuristicas o modelos mas pequenos usando el Decision Index como marco.

## Benchmarks y rendimiento

| Version | Indice publico 0.3 | Board Full | Preguntas de entrenamiento |
|---|---:|---:|---:|
| ver 2.1 | 68,99 | 71,61 (4.o de 275) | 180.101 |
| ver 2.0 | 66,49 | reemplazada por 2.1 | 115.249 |
| ver 1.0 | 65,47 | reemplazada por 2.1 | 90.007 |
| FlexDM (sin entrenamiento) | 63,63 | 67,56 | ninguna |

La version 2.1 obtiene 79,92 en dominio nuevo, segunda de 275 y la mas alta de cualquier modelo individual. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 31B requiere aproximadamente 62 GB en FP16; los adaptadores anaden una cantidad no especificada. Con cuantizacion de 8 bits se situaria en torno a 31 GB, y en 4 bits alrededor de 16-18 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o dos RTX 4090 para configuraciones cuantizadas.
- Consumer GPU: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva y dependiendo del soporte de Gemma-4 en el runtime.
- Despliegue: al ser adaptadores PEFT, se cargan sobre el modelo base con la libreria peft; el lector FlexDM esta disponible en GitHub. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al no generar texto, la latencia equivale a un unico prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexDM-LoRA 2.1 | 31B (base) | no disponible | LoRA para decision calibrada | CC BY-SA 4.0 | Hugging Face |
| FlexDM (sin entrenamiento) | 31B (base) | no disponible | Lector de decisiones sin ajuste | MIT (codigo) | GitHub |
| Modelos generativos de 30B | ~30B | variable | Generacion autoregresiva | variable | Hugging Face |

No se dispone de comparaciones con otros adaptadores de decision en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- El pipeline declarado es text-classification, no generacion de texto: no debe esperarse salida conversacional.
- Riesgo de calibracion deficiente en dominios alejados de los datos de entrenamiento, aunque la puntuacion en dominio nuevo es alta.
- Licencia CC BY-SA 4.0 en los adaptadores: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El modelo base Gemma-4-31B-it tiene licencia Apache 2.0 de Google; deben respetarse sus terminos adicionales.
- El repositorio incluye varias versiones en el historial; para trabajo nuevo debe usarse el repositorio por version (v2.1).
- No se documentan sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/1000luca/FlexDM-LoRA
- Version 2.1: https://huggingface.co/1000luca/FlexDM-LoRA-v2.1
- Version 2.0: https://huggingface.co/1000luca/FlexDM-LoRA-v2.0
- Version 1.0: https://huggingface.co/1000luca/FlexDM-LoRA-v1.0
- Leaderboard Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Repositorio FlexDM: https://github.com/1000luca/FlexDM
- Blog: https://1000luca.github.io/blog/flexdm/
- Resultados v2.1: https://huggingface.co/datasets/1000luca/FlexDM-LoRA-v2.1-decision-index
- Resultados v2.0: https://huggingface.co/datasets/1000luca/FlexDM-LoRA-v2.0-decision-index
- Resultados v1.0: https://huggingface.co/datasets/1000luca/FlexDM-LoRA-v1.0-decision-index
- Resultados FlexDM: https://huggingface.co/datasets/1000luca/FlexDM-decision-index
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
