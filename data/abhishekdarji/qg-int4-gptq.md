# AbhishekDarji/qg-int4-gptq

## Resumen

qg-int4-gptq es la version cuantizada a 4 bits en formato GPTQ de qg-bf16, un ajuste fino de Qwen3-1.7B especializado en una unica tarea: tool calling y function calling en un solo turno. Lo publica AbhishekDarji como parte del proyecto QuantGuard, orientado a medir el impacto de la cuantizacion sobre la precision funcional de modelos pequenos. El modelo base Qwen3-1.7B aporta la arquitectura transformer y el conocimiento general; el ajuste fino con el dataset Salesforce/xlam-function-calling-60k ensena al modelo a emitir listas JSON de llamadas a herramientas.

La relevancia practica esta en el compromiso entre tamano y precision: los pesos pasan de 3,44 GB en BF16 a 1,35 GB (un 61% menos), y en una GPU L4 el rendimiento sube de 62 a 138 tokens/s con una sola peticion (2,23x) y de 656 a 1.018 tokens/s con 16 peticiones en paralelo (1,55x). La contrapartida es una perdida de precision en xLAM de 86,35% a 85,30% de llamadas exactas, estadisticamente significativa segun el autor. Es un modelo de investigacion y evaluacion, no probado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de Qwen3-1.7B) |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento uso prompts de hasta 896 tokens en ingles, descripciones de herramientas incluidas |
| Tipos de cuantizacion | GPTQ simetrico de 4 bits, grupos de 128, activaciones de 16 bits, `lm_head` en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen3-1.7B) |
| Formato de pesos | safetensors (compressed-tensors, requiere vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer pequeno de la familia Qwen3, y se ajusta para una tarea de function calling de un solo turno. El ajuste fino se realizo con el dataset Salesforce/xlam-function-calling-60k (CC BY 4.0, publicado por Salesforce con la indicacion de que la version es solo para investigacion). El autor indica que se eliminaron las preguntas de entrenamiento y calibracion parecidas a las de test y que 354 funciones quedaron completamente fuera del entrenamiento, para evitar fuga de datos en la evaluacion.

La cuantizacion se hizo con llm-compressor 0.16.0 aplicando GPTQ con pesos simetricos de 4 bits en grupos de 128 y activaciones de 16 bits, dejando `lm_head` en BF16. La calibracion uso 256 prompts de xLAM que no estaban ni en entrenamiento ni en test, junto con las propias respuestas de qg-bf16. El modelo se entreno con un prompt de sistema concreto (listado en la model card) que pide al modelo devolver solo una lista JSON de llamadas, o `[]` si ninguna herramienta encaja; el autor advierte de que el parametro `tools=` de la API usa otro formato de prompt que no se probo, y que el modo thinking debe desactivarse.

## Capacidades

- Generacion de llamadas a herramientas en formato JSON: devuelve listas de objetos `{"name": ..., "arguments": {...}}` a partir de descripciones de herramientas en JSON.
- Function calling de un solo turno con multiples llamadas por peticion (varios objetos en la misma lista).
- Respuesta `[]` cuando ninguna herramienta encaja con la consulta.
- Soporte de parametros opcionales en las descripciones de herramientas (tipo `str`, `int`, `bool` con sufijo `, optional`).
- Compatibilidad con el servidor OpenAI-compatible de vLLM (endpoints compatibles con text-generation-inference).
- No soporta (o no se ha medido): conversaciones multi-turno, chat general, razonamiento general, codigo, matematicas, vision ni audio.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible del efecto de GPTQ INT4 sobre la precision de function calling, con datos comparativos frente a BF16 y FP8 en el repositorio QuantGuard.
- Asistentes de herramientas en entornos con GPU de gama media: en una L4 con 1 a 16 peticiones concurrentes el modelo rinde entre 1,55x y 2,23x mas rapido que BF16, lo que lo hace adecuado para prototipos de agentes de bajo coste.
- Enrutamiento de consultas a APIs: dado un catalogo de funciones descritas en JSON, el modelo decide que funcion invocar y con que argumentos, util en pipelines de automatizacion de tareas internas.
- Extraccion estructurada de parametros: a partir de una pregunta en lenguaje natural, genera los argumentos tipados (ciudad, unidad, etc.) que espera una API posterior.
- Investigacion academica sobre fiabilidad de tool calling: el autor publica codigo, metodo y resultados, y el modelo permite reproducir la comparacion de llamadas exactas en xLAM y BFCL.
- Prototipado de agentes con vLLM: el despliegue es un unico comando (`vllm serve AbhishekDarji/qg-int4-gptq`) y el modelo cabe en 1,35 GB de disco, lo que simplifica entornos de desarrollo y CI.
- Validacion previa a ejecucion: como el propio autor advierte, las llamadas deben comprobarse antes de ejecutarse; el modelo encaja en un paso de generacion de borradores de llamadas que un validador humano o programatico revisa despues.

## Benchmarks y rendimiento

| Metrica | qg-int4-gptq | qg-bf16 |
|---|---|---|
| Llamadas exactas, xLAM (2.000 preguntas) | 85,30% | 86,35% |
| Llamadas exactas, BFCL (1.000 preguntas) | 89,10% | 89,30% |
| Pesos en disco | 1,35 GB | 3,44 GB |
| L4, 1 peticion | 138 tokens/s (2,23x) | 62 tokens/s |
| L4, 16 peticiones en paralelo | 1.018 tokens/s (1,55x) | 656 tokens/s |
| L4, 64 peticiones en paralelo | 1.416 tokens/s (1,26x) | 1.121 tokens/s |
| H200, 1 peticion | 168 tokens/s (0,96x) | 175 tokens/s |
| H200, 128 prompts (8 peticiones x 16) | 9.571 tokens/s (0,94x) | 10.215 tokens/s |

Notas del autor: una llamada exacta exige que todos los nombres de funcion y todos los argumentos sean correctos. La precision se midio en vLLM 0.35.0 sobre una L4. La velocidad es de tokens de salida por segundo con 64 tokens por peticion; el H200 estaba alojado en Parasail e incluye la red. La perdida de 1,05 puntos en xLAM es significativa (p ajustada = 0,006); la diferencia en BFCL no lo es (p ajustada = 1,000). La puntuacion BFCL usa la implementacion propia del autor de sus reglas y su prompt, no es una puntuacion oficial de leaderboard.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 1,35 GB en disco en INT4, por lo que la inferencia cabe holgadamente en GPUs de 16 GB o menos, aunque el autor no publica una cifra de VRAM.
- GPU recomendadas por el autor: L4 para 1 a 16 peticiones concurrentes (mejor rendimiento que BF16). Para 64 peticiones concurrentes o para H200 recomienda qg-fp8, porque en H200 esta version fue mas lenta que BF16.
- Cabe en GPU de consumo: no hay datos especificos publicados; por tamano de pesos es plausible en GPUs de consumo con al menos 8-16 GB, pero no esta medido en la informacion disponible.
- Despliegue: vLLM 0.35.0 (`vllm serve AbhishekDarji/qg-int4-gptq`), con endpoints compatibles con OpenAI. El formato compressed-tensors y GPTQ esta pensado para vLLM; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 138 tokens/s en L4 con 1 peticion, 1.018 tokens/s con 16 y 1.416 con 64; en H200, 168 tokens/s con 1 peticion y 9.571 tokens/s con 128 prompts. Dos ejecuciones del mismo modelo en H200 difirieron un 9%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qg-int4-gptq | 1,7B (base Qwen3-1.7B) | No disponible (entrenado hasta 896 tokens) | Apache 2.0 | Hugging Face, vLLM | 85,30% llamadas exactas en xLAM, 89,10% en BFCL; 1,35 GB |
| qg-bf16 | 1,7B (base Qwen3-1.7B) | No disponible (entrenado hasta 896 tokens) | Apache 2.0 | Hugging Face | 86,35% en xLAM, 89,30% en BFCL; 3,44 GB |
| qg-fp8 | 1,7B (base Qwen3-1.7B) | No disponible | Apache 2.0 | Hugging Face | Recomendado por el autor para 64 peticiones concurrentes y H200; sin cifras de precision en la informacion disponible |
| Qwen3-1.7B | 1,7B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste de tool calling; sin datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Una sola habilidad: function calling de un solo turno. No se ha medido la precision en conversaciones multi-turno ni en chat general.
- Entrenado con prompts en ingles de hasta 896 tokens, descripciones de herramientas incluidas; no hay datos de otros idiomas ni de contextos mas largos.
- Las llamadas se compararon con las esperadas, nunca se ejecutaron; hay que comprobar cada llamada antes de ejecutarla.
- Puede elegir una funcion o un argumento incorrectos: aproximadamente 1 de cada 7 preguntas de xLAM no fue exactamente correcta.
- Un unico ajuste fino con una unica semilla aleatoria; cada velocidad se midio una vez y corresponde a esa GPU. Dos ejecuciones del mismo modelo en H200 difirieron un 9%.
- La puntuacion BFCL usa la implementacion propia del autor de sus reglas y su prompt; no es una puntuacion oficial de leaderboard.
- Requiere mantener la redaccion exacta del prompt de sistema de la model card y desactivar el modo thinking; el parametro `tools=` de la API usa otro formato de prompt que no se probo.
- Licencia de pesos Apache 2.0, pero los datos de entrenamiento (xLAM 60k, CC BY 4.0) los publica Salesforce solo para investigacion; hay que revisar ambas condiciones antes de cualquier otro uso.
- El autor lo describe como modelo de investigacion y evaluacion, no probado para produccion.
- En H200 y con 64 peticiones concurrentes en L4, esta version es mas lenta que BF16 o que qg-fp8.

## Enlaces

- Hugging Face: https://huggingface.co/AbhishekDarji/qg-int4-gptq
- Modelo base BF16: https://huggingface.co/AbhishekDarji/qg-bf16
- Version FP8: https://huggingface.co/AbhishekDarji/qg-fp8
- Modelo Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo y resultados QuantGuard: https://github.com/Darji23/QuantGuard
- Dataset xLAM function-calling 60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper APIGen (arXiv:2406.18518): https://arxiv.org/abs/2406.18518
