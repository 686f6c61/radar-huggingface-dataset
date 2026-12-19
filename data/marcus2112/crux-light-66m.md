# Marcus2112/crux-light-66m

## Resumen

CRUX (light) es un modelo de lenguaje de difusion discreta con arquitectura recursiva anidada, desarrollado por Marcus2112 y publicado en Hugging Face bajo el identificador `Marcus2112/crux-light-66m`. Con 66,3 millones de parametros, se posiciona como una alternativa experimental a los modelos autorregresivos tradicionales: en lugar de predecir el siguiente token de forma secuencial, genera texto mediante un proceso de difusion sobre tokens enmascarados a lo largo de 32 pasos.

El modelo emplea el tokenizador de Qwen3-8B, tiene una longitud de contexto de 512 tokens y esta entrenado exclusivamente en ingles sobre el dataset `codelion/sutra-1B`. Su relevancia radica en explorar una familia arquitectonica poco comun (difusion discreta recursiva) a una escala reducida, lo que permite experimentar con tecnicas de generacion no autorregresiva en hardware de consumo.

El proyecto se distribuye como pesos PyTorch (`.pt`) a traves de un repositorio GitHub asociado, sin model card extendida ni datos publicados de benchmarks o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion discreta recursiva anidada (nested recursive discrete-diffusion) |
| Parametros totales | 66,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`crux_light.pt`) |
| Tokenizador | Qwen3-8B |
| Pasos de difusion | 32 |
| Token de mascara | Si (mask token habilitado) |
| Paso de entrenamiento | 98.016 |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

CRUX (light) es un modelo de difusion discreta con una arquitectura descrita por el autor como "nested recursive", es decir, un esquema recursivo anidado que opera sobre secuencias de tokens enmascarados. A diferencia de los transformers autorregresivos clasicos, la generacion se realiza en 32 pasos de difusion, partiendo de tokens enmascarados y refinando progresivamente la secuencia. El modelo utiliza un token de mascara explicito y el tokenizador de Qwen3-8B.

El entrenamiento se realizo sobre el dataset `codelion/sutra-1B`, en ingles, y el checkpoint publicado corresponde al paso 98.016. No se dispone de informacion detallada sobre el numero total de tokens vistos, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles mediante difusion discreta en 32 pasos.
- Razonamiento y generacion condicionada por prefijo (el script de ejemplo acepta un prompt inicial como `"My name is"` y un numero de tokens a generar).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documenta modo de razonamiento explicito (thinking mode), vision ni audio.
- Contexto maximo de 512 tokens, adecuado para tareas de generacion corta.

## Casos de uso

- Experimentacion academica con modelos de difusion discreta: CRUX (light) sirve como banco de pruebas a escala 66M para comparar la calidad y el coste de la generacion por difusion frente a modelos autorregresivos del mismo tamano.
- Generacion de texto corto en ingles: con contexto de 512 tokens, es adecuado para completar frases, parrafos breves o respuestas concisas en tareas de prototipado.
- Investigacion sobre tokenizacion: al emplear el tokenizador de Qwen3-8B, permite estudiar el efecto de un vocabulario grande en un modelo de difusion de escala reducida.
- Pruebas de inferencia en hardware de consumo: sus 66,3M de parametros permiten ejecutar el modelo en GPUs consumer o incluso en CPU para validar pipelines de generacion no autorregresiva.
- Educacion y divulgacion: util para explicar el funcionamiento de la difusion discreta en modelos de lenguaje con un ejemplo ejecutable y ligero.
- Base para fine-tuning experimental: al ser un modelo pequeno y con pesos abiertos en PyTorch, puede servir como punto de partida para adaptaciones a dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 66,3M de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 265 MB; en fp16/bf16 rondarian los 133 MB. El repositorio completo ocupa 0,8 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en RTX 3060, RTX 4060, GTX 1660 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: el autor proporciona un script `generate.py` en el repositorio GitHub `MK2112/crux` que carga el checkpoint `.pt` y genera texto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos es PyTorch nativo y la arquitectura de difusion no es compatible con los motores de inferencia autorregresivos habituales.
- Latencia y throughput estimados: no disponible. La generacion requiere 32 pasos de difusion, lo que implica un coste computacional mayor que una decodificacion autorregresiva equivalente en numero de tokens, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRUX (light) | 66,3 M | 512 | Difusion discreta recursiva | no disponible | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1024 | Transformer autorregresivo | MIT (segun publicacion original) | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Transformer autorregresivo | MIT | Hugging Face |
| Qwen3-0.6B | 0,6 B | no disponible en esta ficha | Transformer autorregresivo | no disponible en esta ficha | Hugging Face |

CRUX (light) se diferencia de los modelos comparables principalmente por su paradigma de generacion (difusion discreta frente a autorregresiva) y por un contexto mas corto (512 tokens). En parametros se situa en la misma liga que DistilGPT-2 y por debajo de GPT-2 small. No se dispone de datos de rendimiento que permitan comparar calidad de generacion.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda en un limbo legal y requiere contactar con el autor antes de cualquier despliegue productivo.
- Solo ingles: el modelo no soporta castellano ni otros idiomas, lo que limita su aplicabilidad fuera de entornos angloparlantes.
- Contexto muy corto (512 tokens): inadecuado para tareas que requieran ventanas largas, como resumen de documentos extensos o conversaciones multi-turno prolongadas.
- Riesgo de alucinacion: al ser un modelo de 66M entrenado en un dataset limitado, la coherencia factual y la fidelidad de la generacion seran bajas; no es apto para tareas que requieran precision factual.
- Arquitectura experimental: la difusion discreta recursiva es una familia poco extendida; el ecosistema de herramientas (cuantizacion, motores de inferencia, fine-tuning) es limitado en comparacion con transformers autorregresivos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que dificulta evaluar si el modelo es competitivo frente a alternativas autorregresivas del mismo tamano.
- Repositorio con muy baja traccion (2 descargas, 0 likes en el momento de la consulta): no hay comunidad ni soporte documentado.
- El modelo se distribuye como checkpoint `.pt` sin versiones GGUF ni cuantizadas, lo que obliga a usar PyTorch para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Marcus2112/crux-light-66m
- GitHub del proyecto: https://github.com/MK2112/crux
- Dataset de entrenamiento: https://huggingface.co/datasets/codelion/sutra-1B
