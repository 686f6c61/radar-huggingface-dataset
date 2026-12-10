# jbrashear/jebadiah-9b-v1

## Resumen

Jebadiah 9B v1 es un adaptador LoRA de tipo System One para toma de decisiones, desarrollado por Frontier Infra (publicado originalmente bajo el namespace `jbrashear`) sobre el modelo base Qwen/Qwen3.5-9B-Base. A diferencia de un modelo generativo convencional, Jebadiah no produce texto libre: responde preguntas tipadas devolviendo una distribución de probabilidad calibrada sobre las etiquetas de opción. Resuelve el problema de convertir un LLM en un clasificador y evaluador con probabilidades calibradas por tipo de pregunta, algo relevante para sistemas de enrutado, moderación o scoring automatizado donde se necesita una decisión con confianza medible en lugar de una respuesta en lenguaje natural.

El modelo maneja tres tipos de pregunta: `choice` (elegir una entre N opciones), `noul` (afirmación sí/no, devuelta como P(yes)) y `score` (situar un estado en una rúbrica ordenada). Se entrenó con el trainer de AINode sobre datos exclusivamente públicos: 14.900 preguntas de entrenamiento, una época, sobre una H100 PCIe en 116 minutos. El adaptador pesa 0,2 GB y se distribuye en formato safetensors compatible con PEFT.

Esta es una versión temprana y el propio autor recomienda usar v2 o v2.1 para trabajo nuevo. La relevancia de esta ficha es documental: entender la primera iteración de una familia de modelos de decisión que, en su versión 27B, alcanzó el puesto 5 de 67 modelos abiertos en el Decision Index 0.2.1. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B-Base (revision fijada `68c46c4b`) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA es de 0,2 GB (parametros entrenables no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio; existen builds GGUF y MLX de la familia v2/v2.1 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-9B-Base, un transformer decoder-only de 9.000 millones de parametros. La innovacion no esta en la arquitectura del backbone sino en la cabeza de decision: en lugar de generar texto, el modelo produce una distribucion de probabilidad sobre etiquetas tipadas. Para preguntas `score`, v1 entrena hacia un objetivo ordinal alrededor de la etiqueta humana, con la temperatura ajustada sobre ese objetivo; esta es una de las dos diferencias respecto a v0.

El entrenamiento se realizo con el trainer de AINode sobre 14.900 preguntas publicas en una sola epoca, empleando una H100 PCIe durante 116 minutos. El pool de datos incorpora dos fuentes con rubricas humanas licenciadas (HelpSteer2 train y SummEval) ademas de LocalLLaMA/typed-decisions. No se menciona RLHF ni DPO. La calibracion se aplica mediante temperaturas por tipo de pregunta en `temperatures.json`, aplicadas en las rutas `/v1/decide` y `/v1/systemone` de AINode a partir de la version 0.5.32; el parametro `"calibration": "raw"` devuelve la distribucion sin temperar.

## Capacidades

- Clasificacion de eleccion multiple (`choice`): selecciona una opcion entre N etiquetas y devuelve la probabilidad de cada una.
- Verificacion binaria (`noul`): evalua una afirmacion y devuelve P(yes) calibrada.
- Scoring ordinal (`score`): situa un estado en una rubrica ordenada con objetivo ordinal y temperatura ajustada.
- Probabilidades calibradas por tipo de pregunta cuando se aplican las temperaturas incluidas.
- Integracion con AINode mediante las rutas `/v1/decide` y `/v1/systemone` en cualquier GPU NVIDIA.
- No genera texto libre: la salida es una decision tipada, no una respuesta conversacional.
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enrutado de tickets de soporte: usar el tipo `choice` para clasificar cada ticket en una de las categorias del equipo, con la probabilidad por etiqueta como senal de confianza para derivar a revision humana los casos de baja certeza.
- Moderacion binaria de contenido: el tipo `noul` devuelve P(yes) sobre afirmaciones del tipo "este texto infringe la politica X", permitiendo fijar umbrales operativos ajustables.
- Evaluacion de calidad de respuestas generadas: el tipo `score` permite puntuar respuestas de otro LLM sobre una rubrica ordenada, util como juez automatico en pipelines de evaluacion.
- Clasificacion de intenciones en asistentes: el tipo `choice` con 77 o mas etiquetas (como en Banking77) sirve para desambiguar intenciones en un bot de atencion al cliente antes de invocar la logica de negocio.
- Triage de preguntas biomedicas: el tipo `noul` sobre PubMedQA (89,7 de accuracy declarada) puede filtrar si una pregunta es respondible a partir de un abstract antes de derivarla a un sistema de respuesta.
- Motor de decisiones de negocio en produccion: el modelo se integro en el banco de pruebas JDE de Titanium Computing, donde obtuvo 277 aciertos frente a 282 de Jev sobre 290 decisiones reales, con cero cambios en 5.800 llamadas repetidas.
- Scoring de resumenes: con SummEval en el pool de entrenamiento, el tipo `score` puede emplearse para evaluar la calidad de resumenes generados en un pipeline editorial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card; ninguno esta verificado de forma independiente.

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| Jevals suite 0.1.0, PubMedQA (noul) | decision tipada (choice, noul, score) | accuracy | 89,7 |
| Jevals suite 0.1.0, PubMedQA (noul) | decision tipada (choice, noul, score) | decision_score_jevals | 66,8 |
| Jevals suite 0.1.0, Banking77 (choice, 77-way) | decision tipada (choice, noul, score) | accuracy | 70,0 |
| Jevals suite 0.1.0, Banking77 (choice, 77-way) | decision tipada (choice, noul, score) | decision_score_jevals | 56,9 |
| Jevals suite 0.1.0, HelpSteer2 helpfulness (score) | decision tipada (choice, noul, score) | decision_score_jevals | 11,9 |
| Nimble public human-labelled subsets (13, macro accuracy) | decision tipada (choice, noul, score) | accuracy | 77,0 |

Datos adicionales de la familia citados en la model card: en JevBench v1.4.2 (231 items publicos), Jebadiah 9B v2 obtiene 0,818 y el 27B 0,866; en el Decision Index 0.2.1, el 27B alcanza 54,67 (puesto 5 de 67 modelos abiertos, a fecha de 2026-09-26). Para esta version v1, el autor cita Decision Index Full de 44,91 frente a 55,94 del 27B, con datos de tablon del 2026-10-15.

## Requisitos de hardware

- VRAM estimada: no disponible para este adaptador; el modelo base de 9B en FP16 requiere aproximadamente 18 GB, y en cuantizaciones de 4 bits alrededor de 5-6 GB (estimacion generica para un transformer de 9B, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una H100 PCIe; la inferencia via AINode funciona en cualquier GPU NVIDIA.
- Cabe en GPU de consumo: probablemente si en configuraciones cuantizadas de 4 bits, aunque el repositorio no publica builds GGUF propios; existen builds GGUF de la familia v2.
- Opciones de despliegue: transformers con PEFT para el adaptador; llama.cpp, Ollama o LM Studio mediante los builds GGUF de v2/v2.1; MLX en Apple silicon; rutas `/v1/decide` y `/v1/systemone` de AINode.
- Latencia y throughput: no disponibles. El entrenamiento de una epoca sobre 14.900 preguntas tardo 116 minutos en una H100 PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jebadiah 9B v1 | 9B (LoRA) | no disponible | Decision tipada, System One | Apache 2.0 | Hugging Face (este repo) |
| Jebadiah 9B v2 | 9B (LoRA) | no disponible | Decision tipada, version corregida | Apache 2.0 | Hugging Face, GGUF y MLX |
| Jebadiah 27B | 27B (LoRA) | no disponible | Decision tipada, mayor puntuacion | Apache 2.0 | Hugging Face, GGUF y MLX |

El autor no publica comparativas directas con modelos generativos de clasificacion; la referencia interna es la propia familia Jebadiah y el sistema Jev, propietario. No se dispone de datos de benchmarks cruzados con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: el propio autor indica que v1 es una version anterior y recomienda v2.1 para trabajo nuevo; los repositorios nuevos nunca reemplazan a este.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde a los tres tipos de pregunta definidos.
- Solo ingles declarado; el rendimiento en otros idiomas no esta documentado.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y proceden del propio autor.
- La calibracion depende de aplicar las temperaturas de `temperatures.json`; sin ellas la distribucion es cruda y las probabilidades no estan calibradas.
- El schema de peticion de las rutas AINode es propio de AINode, no el formato exacto de Jev, lo que limita la portabilidad directa.
- El rendimiento en `score` sobre HelpSteer2 (decision_score_jevals de 11,9) es notablemente bajo en comparacion con las tareas `choice` y `noul`, lo que sugiere cautela en ese tipo de uso.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un clasificador, el riesgo se traslada a decisiones mal calibradas mas que a texto inventado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B-Base debe cumplir su propia licencia.
- El repositorio tiene solo 18 descargas y 0 likes, con lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jbrashear/jebadiah-9b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Version recomendada v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2
- Build GGUF v2.1: https://huggingface.co/frontier-infra/jebadiah-9b-v2-1-GGUF
- Build GGUF v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2-GGUF
- Version anterior v0: https://huggingface.co/frontier-infra/jebadiah-9b-v0
- Sitio del proyecto: https://jebadiah.ai
- Repositorio GitHub con detalles de JevBench: https://github.com/getainode/jebadiah
- Prueba ciega JDE: https://github.com/Titanium-Devops/jde
- Decision Index 0.2.1: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Registro de ejecuciones del Decision Index: https://huggingface.co/datasets/frontier-infra/jebadiah-decision-index-results/tree/main/runs/jebadiah-27b-1c0d794f
- Playground en navegador: https://huggingface.co/spaces/frontier-infra/jebadiah-playground
- Coleccion de la familia: https://huggingface.co/collections/frontier-infra/jebadiah-open-system-one-decision-models-6ab80765ddd3fa0b3eba5213
- Mirror en ModelScope: https://www.modelscope.ai/profile/JasonBrashear
