# diyarcelik/Muse-Glimmer-1.5-30B-GPTQ-Int4

## Resumen

Muse-Glimmer-1.5-30B-GPTQ-Int4 es una cuantizacion comunitaria en 4 bits del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario diyarcelik. El modelo base es un modelo de 30.000 millones de parametros con pipeline image-text-to-text, es decir, admite entrada de texto e imagen y genera texto. Esta version reduce el peso en disco de 60 GB en BF16 a 22 GB mediante GPTQ con esquema W4A16 y tamano de grupo 128, manteniendo el codificador de vision, los embeddings y el lm_head en 16 bits.

La relevancia practica de esta ficha es que permite ejecutar un modelo de 30B en GPUs de 80 GB con un factor de compresion de aproximadamente 2,7x y con una perdida de calidad casi nula en la unica prueba publicada (GSM8K: 97,4 % frente a 97,0 % del original). Ademas, el autor documenta resultados de velocidad con y sin decodificacion especulativa DFlash sobre una A100 80 GB, lo que facilita estimar el coste de despliegue.

Se trata de una publicacion no oficial, no avalada por Meta, con licencia Apache 2.0 heredada del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; capas lineales del LM cuantizadas a 4 bits) |
| Parametros totales | no disponible (el nombre del modelo indica 30B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con --max-model-len) |
| Tipos de cuantizacion | GPTQ W4A16, 4 bits, group size 128, formato compressed-tensors |
| Idiomas soportados | no disponible (calibracion y pruebas mayoritariamente en ingles) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors (compatible con vLLM y compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo unico confirmado es que el pipeline es image-text-to-text, con un codificador de vision y un modelo de lenguaje, y que el modelo base pertenece a la familia Muse-Glimmer 1.5 de Meta.

El proceso de cuantizacion si esta documentado: se uso LLM Compressor 0.16.0 con GPTQ en esquema W4A16 y group size 128, calibrando con 512 muestras del dataset open-perfectblend (mlabonne) de hasta 2.048 tokens cada una. Solo se cuantizaron las capas lineales del modelo de lenguaje; el codificador de vision, los embeddings y el lm_head permanecen en 16 bits. La model card menciona ademas el uso de un drafter especulativo de Meta llamado DFlash (modelo meta-models/Muse-Glimmer-1.5-30B-assistant) con 15 tokens especulativos, y un parser de razonamiento denominado muse_glimmer, lo que sugiere que el modelo base soporta modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Entrada de imagen y texto (pipeline declarado), aunque el autor advierte que la entrada de imagen y video no fue probada en esta cuantizacion.
- Razonamiento de bajo esfuerzo, evidenciado por la evaluacion en GSM8K con "low reasoning effort" y por el parser de razonamiento muse_glimmer.
- Razonamiento matematico: 97,4 % en GSM8K (1.319 preguntas).
- Decodificacion especulativa mediante el drafter DFlash de Meta, con hasta 15 tokens especulativos.
- Compatibilidad con vLLM mediante compressed-tensors y el flag --language-model-only.
- Capacidades multilingues: no disponibles; la calibracion y las pruebas se hicieron mayoritariamente en ingles.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat conversacional autoalojado: el modelo puede atender conversaciones multi-turno con hasta 32.768 tokens de contexto usando vLLM, con un peso de solo 22 GB que deja espacio en una A100 80 GB para el cache KV y para el drafter especulativo.
- Inferencia de un solo usuario con baja latencia: activando DFlash se alcanzan 151,5 tokens por segundo en una A100 80 GB, aproximadamente el doble que el modelo original en BF16 (76,8), lo que lo hace adecuado para asistentes interactivos de uso individual.
- Servicio por lotes de alto rendimiento: con 32 peticiones concurrentes y DFlash desactivado se obtienen 1.168 tokens por segundo, casi el doble que el original (625), por lo que es la configuracion recomendada para APIs con muchos usuarios simultaneos.
- Evaluacion de razonamiento matematico en entornos con VRAM limitada: el modelo mantiene el 97,4 % en GSM8K con un peso de 22 GB, lo que permite reproducir evaluaciones de un modelo de 30B en GPUs de 24-48 GB con cuantizacion adicional o en A100 80 GB sin problemas.
- Prototipado de pipelines multimodales: al conservar el codificador de vision en 16 bits, sirve para experimentar con entrada de imagen en vLLM, aunque el autor no ha validado ese camino y habria que hacer pruebas propias antes de llevarlo a produccion.
- Integracion en infraestructura vLLM existente: al usar compressed-tensors y un parser de razonamiento especifico, se puede desplegar con el comando documentado y aprovechar el soporte nativo de vLLM para cuantizacion GPTQ y decodificacion especulativa.
- Comparacion de calidad de cuantizaciones: con una divergencia KL media de 0,057 y un 92,6 % de coincidencia en el token top frente a BF16, es un punto de referencia util para equipos que evaluen el impacto de W4A16 en modelos de 30B.

## Benchmarks y rendimiento

Resultados medidos por el autor en una A100 80 GB con vLLM 0.35.0:

| Metrica | BF16 (original) | Este modelo (GPTQ Int4) |
|---|---|---|
| Velocidad, 1 peticion, DFlash activado (tok/s) | 76,8 | 151,5 |
| Velocidad, 1 peticion, DFlash desactivado (tok/s) | 28,1 | 67,5 |
| Velocidad, 32 peticiones, DFlash activado (tok/s) | 586 | 517 |
| Velocidad, 32 peticiones, DFlash desactivado (tok/s) | 625 | 1.168 |
| Tamano en disco | 60 GB | 22 GB |
| GSM8K (1.319 preguntas, low reasoning effort) | 97,0 % | 97,4 % |

| Metrica de fidelidad frente a BF16 | Valor |
|---|---|
| Coincidencia en el token top (32.516 tokens de UltraChat) | 92,6 % |
| Divergencia KL media (menor es mejor) | 0,057 |

El autor indica que la diferencia en GSM8K esta dentro del ruido y que no se han ejecutado benchmarks mas dificiles.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso ocupa 22 GB en disco; en vLLM hay que sumar el cache KV para 32.768 tokens de contexto, cuyo tamano exacto no esta disponible. Como referencia, en una A100 80 GB el modelo funciona con el drafter especulativo cargado.
- GPU recomendadas: A100 80 GB (unica GPU con mediciones publicadas). Por tamano de pesos, el modelo deberia caber en GPUs de 40-48 GB o en configuraciones multi-GPU, aunque no hay datos de rendimiento para esas configuraciones.
- GPU de consumo: no cabe en GPUs de 24 GB sin cuantizacion adicional o descarga parcial; no hay resultados publicados en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (soportado y documentado, con --language-model-only, --reasoning-parser muse_glimmer y --max-model-len 32768). No se mencionan llama.cpp, Ollama ni TGI, y el formato compressed-tensors de vLLM limita las alternativas.
- Latencia y throughput: 151,5 tok/s con un usuario y DFlash activado; 67,5 tok/s sin DFlash; 1.168 tok/s agregados con 32 peticiones y DFlash desactivado; 517 tok/s con 32 peticiones y DFlash activado. El autor recomienda activar DFlash solo con un usuario y desactivarlo en servicios concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diyarcelik/Muse-Glimmer-1.5-30B-GPTQ-Int4 | 30B (segun nombre, no verificado) | 32.768 tokens | GSM8K 97,4 %; 151,5 tok/s (1 req, DFlash) en A100 80 GB | Apache 2.0 | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B (segun nombre, no verificado) | no disponible | GSM8K 97,0 %; 76,8 tok/s (1 req, DFlash) en A100 80 GB | Apache 2.0 | Hugging Face, modelo base |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter DFlash) | no disponible | no disponible | No aplica como modelo independiente; se usa para decodificacion especulativa | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion no oficial: es una cuantizacion comunitaria no avalada por Meta; conviene verificar la integridad de los pesos antes de usarla en produccion.
- Vision no validada: los pesos del codificador de vision estan incluidos, pero la entrada de imagen y video no se probo; el pipeline declarado es image-text-to-text, pero solo se testeo texto.
- Idioma: la calibracion y las pruebas se hicieron mayoritariamente en ingles; el rendimiento en castellano u otros idiomas no esta medido.
- Benchmarks limitados: solo se publica GSM8K con bajo esfuerzo de razonamiento; no hay datos de MMLU, HumanEval ni de tareas multimodales, y el autor reconoce que los benchmarks mas dificiles no se han ejecutado.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual ni de tasas de alucinacion; la cuantizacion introduce una divergencia KL media de 0,057 frente a BF16, que puede afectar a tareas sensibles.
- Rendimiento en concurrencia: con DFlash activado y 32 peticiones el throughput baja a 517 tok/s, por debajo del modelo original (586); es necesario desactivar el drafter en servicios multiusuario.
- Restricciones de licencia: Apache 2.0, pero el modelo base incluye un USAGE_POLICY.md de Meta que debe revisarse antes de un uso comercial.
- Formato de despliegue: el uso de compressed-tensors y GPTQ W4A16 esta orientado a vLLM; otras herramientas de inferencia pueden no soportar el checkpoint.
- Madurez: el repositorio tiene 0 descargas y 0 likes, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diyarcelik/Muse-Glimmer-1.5-30B-GPTQ-Int4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter especulativo DFlash: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
