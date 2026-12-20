# 1bit-MONSTER/ZAYA1-reasoning-base-GGUF

## Resumen

ZAYA1-reasoning-base-GGUF es la conversion a formato GGUF del modelo base Zyphra/ZAYA1-reasoning-base, publicada por el usuario 1bit-MONSTER. Se trata de un modelo de arquitectura MoE (mezcla de expertos) orientado a razonamiento, del que el repositorio declara 8.840.233.464 parametros de pesos completos y una ventana de contexto de 32.768 tokens segun la propia model card. La conversion conserva el layout original de checkpoint estilo Megatron de Zyphra, que transformers no puede cargar, y lo remapea al layout estandar de ZAYA mediante un conversor propio integrado en un fork de llama.cpp.

Su relevancia practica radica en que el llama.cpp upstream no incluye soporte para el bloque ZAYA, por lo que estos GGUF solo funcionan con el fork de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`) o con su motor 1bit. El repositorio publica cuatro ficheros (BF16, Q8_0, Q6_K y Q4_K_M) con validacion de calidad medida mediante divergencia KL frente a los logits de referencia en BF16, lo que permite elegir el compromiso tamano/fidelidad con datos concretos en lugar de estimaciones.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio acumula 4.023 descargas con actualizacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con bloque ZAYA; 40 capas y 16 expertos segun la model card |
| Parametros totales | 8.840.233.464 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base ZAYA1-reasoning-base emplea una arquitectura MoE con 40 capas y 16 expertos, con rope theta de 1e6 y una ventana de contexto de 32.768 tokens, segun los datos de la model card del repositorio GGUF. El checkpoint original de Zyphra usa un layout estilo Megatron que transformers no puede cargar; el conversor de 1bit-MONSTER lo remapea al layout estandar de ZAYA y escribe los pesos de la convolucion agrupada en orden tap-major, que es el que espera el grafo de ejecucion. La model card indica que convertir `Zyphra/ZAYA1-8B-legacy` por esta via produce tensores byte-identicos a los de `Zyphra/ZAYA1-8B`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo etapas de RLHF o DPO. La model card si menciona que el modelo responde a prompts de chat con su propia plantilla y que razona primero (etiquetas think). Tampoco se detalla ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal; el unico elemento diferencial documentado es el soporte del bloque ZAYA en el fork de llama.cpp.

## Capacidades

- Generacion de texto y razonamiento: el modelo es un base model de razonamiento que responde a prompts de chat con su plantilla propia y produce razonamiento previo a la respuesta (etiquetas think).
- Conversacion: el repositorio esta etiquetado como `conversational` y la model card confirma que responde correctamente a preguntas conocidas en CPU.
- Codigo y matematicas: no hay datos especificos publicados en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales: no se documentan vision ni audio. El modelo es de texto.

## Casos de uso

- Inferencia local en hardware AMD con el motor 1bit: el repositorio esta disenado para ejecutarse en GPU HRX mediante `1bit serve -m ZAYA1-reasoning-base-Q4_K_M.gguf --device hrx`, con 113 tok/s de decodificacion medidos en una Radeon 8060S (Ryzen AI Max+ 395).
- Evaluacion de calidad de cuantizaciones: los datos de divergencia KL frente a BF16 permiten elegir Q8_0 (0,0073 KLD) cuando prima la fidelidad o Q4_K_M (0,1450 KLD) cuando prima el tamano, con cifras medidas en wikitext-2.
- Razonamiento con contexto medio (hasta 32.768 tokens): adecuado para tareas de analisis de documentos o conversaciones largas que quepan en esa ventana, siempre que se use el fork de llama.cpp.
- Investigacion sobre arquitecturas MoE: el modelo permite estudiar el comportamiento de un MoE de 8,8B parametros con 16 expertos en tareas de razonamiento, comparando el base model con la version post-entrenada ZAYA1-8B.
- Prototipado de pipelines de chat: la plantilla de chat propia y el modo de razonamiento previo permiten integrarlo en prototipos conversacionales sobre el motor 1bit.
- Referencia para requantizacion: el fichero BF16 (17,74 GB) sirve como referencia para generar nuevas cuantizaciones con `llama-quantize` del fork.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son de perplejidad y calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2, Q4_K_M, Vulkan (Radeon 8060S) | 10,15 ± 0,22 |
| Perplejidad wikitext-2, BF16 (referencia) | 9,8658 ± 0,6083 |
| Perplejidad wikitext-2, ZAYA1-8B post-entrenado | 32,13 |
| Prefill pp512, Q4_K_M, Strix Halo HRX | 2.425 ± 273 tok/s |
| Decode tg128, Q4_K_M, Strix Halo HRX | 113 ± 11,3 tok/s |
| Decode chat, Q4_K_M, Vulkan (Radeon 8060S) | 89-91 tok/s |

Calidad de cuantizacion medida frente a los logits BF16 de referencia (llama-perplexity --kl-divergence, CPU, 8 chunks de 512 tokens en wikitext-2):

| Fichero | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| BF16 (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| Q8_0 | 9,49 GB | 0,0073 | 95,64 % |
| Q6_K | 7,35 GB | 0,0348 | 90,10 % |
| Q4_K_M | 5,57 GB | 0,1450 | 80,69 % |

El umbral de recomendacion del autor es KLD medio <= 0,03 y same top-1 >= 95 %; solo Q8_0 lo cumple.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,74 GB para BF16, 9,49 GB para Q8_0, 7,35 GB para Q6_K y 5,57 GB para Q4_K_M, mas el overhead de contexto KV.
- GPU recomendadas: el repositorio se valida en GPU HRX (Strix Halo, Radeon 8060S) y en Vulkan sobre la misma Radeon 8060S. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: Q4_K_M (5,57 GB) y Q6_K (7,35 GB) caben en GPUs consumer de 8 GB o mas; Q8_0 requiere al menos 10-12 GB; BF16 requiere 20 GB o mas.
- Opciones de despliegue: motor 1bit (`1bit serve`) o el fork de llama.cpp de 1bit-MONSTER (rama `1bit/hrx-vulkan-patched`). El llama.cpp upstream no soporta el bloque ZAYA, por lo que no es desplegable con Ollama, vLLM ni TGI en su forma actual.
- Latencia y throughput: 2.425 tok/s de prefill y 113 tok/s de decode en Strix Halo HRX con Q4_K_M; 89-91 tok/s de decode en Vulkan con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1-reasoning-base-GGUF (este) | 8,84B (MoE, 16 expertos) | 32.768 | Apache 2.0 | GGUF | Requiere fork de llama.cpp o motor 1bit |
| Zyphra/ZAYA1-reasoning-base | 8,84B (MoE) | 32.768 | Apache 2.0 | Megatron/safetensors | Modelo base original; transformers no lo carga |
| Zyphra/ZAYA1-8B | no disponible | no disponible | no disponible | no disponible | Version post-entrenada; PPL 32,13 en wikitext-2 |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Es un base model, no un modelo instruido: la model card indica que responde a prompts de chat con su propia plantilla y que razona primero, pero no hay garantia de seguimiento de instrucciones al nivel de un modelo post-entrenado.
- Dependencia de un fork: los GGUF solo cargan en el fork de llama.cpp de 1bit-MONSTER o en el motor 1bit; el llama.cpp upstream no tiene soporte para ZAYA. Los ficheros deben venir del conversor de 1bit-MONSTER, que escribe los pesos de la convolucion agrupada en orden tap-major.
- Calidad de cuantizacion: Q6_K y Q4_K_M quedan por debajo del umbral de calidad del autor (90,10 % y 80,69 % de same top-1 respectivamente); solo Q8_0 cumple el criterio de recomendacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Idiomas: no se declara ningun idioma soportado en el repositorio.
- Sesgos: no hay informacion sobre sesgos conocidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la atribucion a Zyphra deben mantenerse.
- Soporte de agentes y tool calling: no documentado, por lo que no debe asumirse en produccion.
- La model card no documenta la ruta Loom para el bloque ZAYA en el pin actual del fork, lo que se indica como deuda tecnica abierta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/ZAYA1-reasoning-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-reasoning-base
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
