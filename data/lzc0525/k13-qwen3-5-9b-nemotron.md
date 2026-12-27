# lzc0525/K13-Qwen3.5-9B-Nemotron

## Resumen

K13-Qwen3.5-9B-Nemotron es un checkpoint de post-entrenamiento publicado por el usuario lzc0525 que acopla un modulo K13 sobre un backbone Qwen/Qwen3.5-9B congelado (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a). El modulo K13 anade un mecanismo de grafos de dos saltos con 8096 slots, anchura 2048, 16 relaciones y anchura de consulta 128, con inyeccion de informacion en las capas 8, 16 y 24 del transformer. El backbone no se reentrena: solo se optimizan los parametros del modulo K13, lo que reduce drastamente el coste de post-entrenamiento.

El modelo se distribuye con licencia Apache 2.0 y formato de pesos PyTorch, en un repositorio de 1,9 GB. Su relevancia practica radica en que explora una via de post-entrenamiento compatible con Nemotron que permite cargar el checkpoint K13 junto con el Qwen3.5-9B original sin reescribir el backbone. El repo se creo y actualizo el 27 de diciembre de 2026 y no tiene descargas ni likes, por lo que se trata de un experimento de investigacion reciente y poco validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B congelado + modulo K13 (grafos, dos saltos, inyeccion en capas 8, 16 y 24) |
| Parametros totales | No disponible (backbone Qwen3.5-9B de 9B nominales + modulo K13 de parametros no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch |
| Libreria | pytorch |
| Backbone | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Configuracion K13 | 8096 slots, width 2048, 16 relaciones, query width 128, 2 graph hops, inyeccion en capas 8/16/24 |
| Presupuesto de entrenamiento | 10 mil millones de tokens (secuencia completa) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B, un transformer denso de aproximadamente 9 mil millones de parametros. Sobre el se monta un modulo K13 que implementa un grafo de dos saltos: cada token consulta 8096 slots mediante 16 relaciones y una anchura de consulta de 128 dimensiones, con anchura de representacion de 2048. Las representaciones resultantes se inyectan en las capas 8, 16 y 24 del transformer, de modo que las capas intermedias y finales reciben informacion contextual grafica antes de generar la respuesta.

El entrenamiento es solo de post-entrenamiento: el backbone Qwen3.5-9B queda congelado y unicamente se actualizan los pesos del modulo K13. El presupuesto declarado es de 10 mil millones de tokens a secuencia completa. La validacion se ejecuta cada 200 pasos sobre 512 documentos fijos reservados, y los benchmarks se corren cada 1000 pasos a partir del paso 2000. Los checkpoints se publican cada 1000 pasos de optimizador bajo `runs/full_val512/`, e incluyen pesos del modulo K13, el paso de optimizador, el numero de objetivos procesados y los ajustes de ejecucion. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento a partir del backbone Qwen3.5-9B.
- Razonamiento multi-paso potenciado por el grafo de dos saltos del modulo K13.
- Evaluacion de codigo en HumanEval y MBPP (conjuntos EvalPlus completos).
- Evaluacion de matematicas en GSM8K, MATH-500 y AIME 2024/2025/2026.
- Seguimiento de instrucciones recogido en la evaluacion IFEval.
- Conocimiento factual evaluado en MMLU-Pro (1400 preguntas), GPQA Diamond, TruthfulQA MC2 y ARC-Challenge.
- Modelado de lenguaje evaluado en WikiText-2.
- No hay informacion disponible sobre vision, audio, tool calling, function calling ni modo thinking.

## Casos de uso

- Investigacion en post-entrenamiento parametrizado: el checkpoint permite reproducir el protocolo Nemotron con un backbone congelado y analizar como evoluciona el modulo K13 respecto al numero de pasos de optimizador.
- Evaluacion de incorporacion de grafos en transformers: util para estudiar el efecto de conectar 8096 slots con 16 relaciones e inyectar en tres capas concretas sobre tareas de razonamiento.
- Linea base para experimentos de K13 a distinto presupuesto: al publicarse checkpoints cada 1000 pasos, se pueden comparar curvas de escalado del modulo sin reentrenar el backbone.
- Prototipado de agentes con contexto estructurado: el modulo K13 puede usarse como capa de memoria grafica sobre Qwen3.5-9B en pipelines de recuperacion y razonamiento multi-salto, aunque sin datos de tool calling publicados.
- Generacion de codigo y resolucion de problemas matematicos: los benchmarks HumanEval, MBPP, GSM8K y MATH-500 del suite indican la intencion de uso en tareas de programacion y calculo, siempre que se valide el checkpoint seleccionado.
- Seguimiento de instrucciones en entornos de investigacion: IFEval forma parte del suite, lo que permite evaluar degradaciones o mejoras introducidas por la inyeccion del modulo K13 en las capas 8, 16 y 24.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el suite de evaluacion incluye MMLU-Pro (1400 preguntas, 100 por asignatura), GPQA Diamond, TruthfulQA MC2, ARC-Challenge, GSM8K, MATH-500, AIME 2024, AIME 2025, AIME 2026, IFEval, WikiText-2, HumanEval (164 problemas, base y plus) y MBPP (378 problemas, base y plus), con evaluaciones cada 1000 pasos desde el paso 2000, pero no se incluyen las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modulo K13; para un backbone Qwen3.5-9B en BF16 se estima del orden de 18-20 GB sumando pesos y overhead, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; con cuantizacion a 4 bits el backbone de 9B podria situarse en el rango de 6-8 GB, pero el modulo K13 (8096 slots, anchura 2048) anade memoria no cuantificada en la informacion disponible.
- Opciones de despliegue: no disponible. Al usar `library_name: pytorch` y pesos del modulo K13 separados del backbone, no hay indicacion de compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| K13-Qwen3.5-9B-Nemotron | ~9B backbone + modulo K13 | No disponible | Apache 2.0 | HF (0 descargas) | Post-entrenamiento con modulo K13, backbone congelado |
| Qwen/Qwen3.5-9B | ~9B | No disponible | No disponible en la informacion | HF | Backbone original; punto de comparacion directo |
| Otros modelos de ~9B | No disponible | No disponible | No disponible | No disponible | No se han aportado referencias adicionales |

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes; no hay validacion externa publicada ni resultados de benchmarks en la informacion disponible.
- El backbone Qwen3.5-9B debe cargarse por separado en la revision exacta c202236235762e1c871ad0ccb60c8ee5ba337b9a; usar otra revision puede invalidar el modulo K13.
- Los checkpoints se publican cada 1000 pasos y las evaluaciones de benchmark empiezan en el paso 2000; conviene comprobar que el checkpoint elegido tiene evaluacion asociada.
- La licencia del repo es Apache 2.0, pero no se hace referencia a la licencia del backbone Qwen3.5-9B; verificar la compatibilidad para uso comercial.
- No hay datos sobre idiomas, sesgos, riesgo de alucinacion ni comportamiento fuera del dominio de entrenamiento.
- Al ser un experimento de post-entrenamiento con backbone congelado, el modulo K13 puede no generalizar fuera de la distribucion de los 10 mil millones de tokens usados.
- El repositorio ocupa 1,9 GB, lo que sugiere un formato de almacenamiento especifico; no se documenta compatibilidad con formatos de cuantizacion GGUF ni con motores de inferencia habituales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
