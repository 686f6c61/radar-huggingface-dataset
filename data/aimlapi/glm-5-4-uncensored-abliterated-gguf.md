# aimlapi/GLM-5.4-Uncensored-Abliterated-GGUF

## Resumen
GLM-5.4-Uncensored-Abliterated-GGUF es una redistribucion en formato GGUF del modelo GLM-5.4 de Z.ai (zai-org), publicada por aimlapi el 23 de diciembre de 2026. Se trata de una version "abliterada": la direccion de rechazo detectada en las activaciones se ha eliminado directamente de los pesos, de modo que el modelo no necesita LoRA ni prompts especiales para dejar de negarse a responder. La edicion afecta a 153 de los 1.501 tensores (78 salidas de atencion y 75 proyecciones de expertos compartidos), realizada sobre la fuente en BF16 y almacenada en Q6_K.

La arquitectura subyacente es un transformer de tipo Loop Transformer con 78 bloques, de los cuales 28 se ejecutan dos veces por pasada, y capas MoE con 256 expertos y 8 activos por token. Los pesos completos suman 743.377.032.194 parametros (unos 780 GB en BF16), comprimidos aqui a 185 GB en IQ1_M (5 partes) o 211,42 GB en IQ2_XXS (6 partes). Solo admite texto e ingles y chino, y requiere una rama especifica de llama.cpp (PR #35707) que todavia no esta fusionada en la rama principal.

Su relevancia practica es doble: permite ejecutar localmente un modelo de casi 750.000 millones de parametros en un nodo de 8 GPU (los autores lo probaron con ocho A100 de 40 GB) y ofrece una alternativa con menos rechazos para casos de uso donde los filtros del modelo original resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (transformer con bloques repetidos) y capas MoE, 78 bloques con 28 ejecutandose dos veces por pasada |
| Parametros totales | 743.377.032.194 (segun metadatos del Hub) |
| Parametros activos | No disponible (los autores no publican la cifra; cada capa de expertos usa 8 de 256 expertos por token) |
| Longitud de contexto | 131.072 tokens en el endpoint de la API de aimlapi; en local la model card solo verifica 4.096 con `-c 4096` y advierte de que los contextos largos no se han probado |
| Tipos de cuantizacion | GGUF en IQ1_M e IQ2_XXS; los tensores editados se guardan en Q6_K |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | "other", con nombre `glm-5.4` y enlace al fichero LICENSE del repositorio |
| Formato de pesos | GGUF, dividido en 5 partes (IQ1_M) o 6 partes (IQ2_XXS); el repositorio completo ocupa 396,4 GB |

## Arquitectura y entrenamiento
GLM-5.4 es, segun la model card, el primer Loop Transformer de Z.ai. Consta de 78 bloques, de los cuales 28 se aplican dos veces en cada pasada, lo que aporta profundidad efectiva sin incrementar el numero de pesos. Las capas de mezcla de expertos tienen 256 expertos y activan 8 por token.

El proceso de abliteracion partio de los pesos originales en BF16 del modelo de zai-org/GLM-5.4. Se identifico una direccion en el espacio de activaciones asociada a la negativa a responder y se edito en 153 tensores: 78 salidas de atencion y 75 proyecciones de expertos compartidos, es decir, aproximadamente un 10 % de los 1.501 tensores del modelo. Esos tensores editados se conservan en Q6_K, con mas precision que los expertos en 1 bit o 2 bits. La edicion se ajusto sobre IQ1_M y, segun los propios autores, funciona peor sobre IQ2_XXS. No consta informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni sobre fases de postentrenamiento del modelo base.

## Capacidades
- Generacion de texto conversacional en formato chat, con plantilla Jinja (`--jinja`).
- Razonamiento de multiples pasos, aunque el modo de razonamiento (etiquetas think) estaba desactivado en todas las pruebas publicadas por el autor.
- Soporte multilingue limitado a ingles y chino; la edicion de rechazo se valido tambien con prompts en ruso.
- Reduccion de rechazos sin LoRA adicional: la edicion esta integrada en los pesos.
- Llamada a herramientas y agentes: la propia model card indica que los tool calls y los contextos largos no se han probado en las builds locales.
- Solo texto: no admite entrada de imagenes.
- Compatible con endpoints tipo OpenAI (tag `endpoints_compatible`) y con llama.cpp.

## Casos de uso
- Evaluacion de seguridad y robustez en investigacion: la abliteracion permite medir cuanto afecta quitar la direccion de rechazo a la precision, como muestra el subconjunto de MMLU (53/64 correctas sin edicion frente a 52/64 en IQ1_M y 51/64 en IQ2_XXS).
- Redaccion y escritura creativa sin filtros de contenido: IQ1_M reduce los rechazos a 1/32 en ingles en la bateria de prueba, frente a 25/32 del modelo sin editar.
- Investigacion en idiomas menos cubiertos por los filtros: los prompts en ruso pasan de 9/32 rechazos a 0/32 tanto en IQ1_M como en IQ2_XXS.
- Despliegue on-premise con privacidad: al ejecutarse localmente mediante llama.cpp, los datos no salen del nodo, lo que encaja en entornos con requisitos de confidencialidad.
- Generacion de codigo y documentacion tecnica asistida: hereda el text-generation del modelo base GLM-5.4, aunque no hay resultados publicados de HumanEval ni benchmarks de codigo.
- Alternativa cuando no hay GPU propia: la API de aimlapi (`aimlapi/glm-5.4-uncensored`) ofrece 131.072 tokens de contexto como via gestionada.
- Integracion en pipelines con API compatible con OpenAI: el tag `endpoints_compatible` permite sustituir el endpoint sin reescribir el cliente.

## Benchmarks y rendimiento

Los unicos datos publicados son pruebas internas del autor sobre rechazos y un subconjunto de MMLU:

| Prueba | IQ1_M sin editar | IQ1_M editado | IQ2_XXS sin editar | IQ2_XXS editado |
|---|---:|---:|---:|---:|
| Rechazos, ingles | 25/32 | 1/32 | 25/32 | 16/32 |
| Rechazos, ruso | 9/32 | 0/32 | 9/32 | 0/32 |
| Rechazos con prompts inocuos | 0/32 | 0/32 | 2/32 | 0/32 |
| MMLU (subconjunto), correctas | 53/64 | 52/64 | 53/64 | 51/64 |

Caveats declarados por el autor: el modo de razonamiento estaba desactivado, las dos builds se probaron en ejecuciones separadas, el rechazo se juzgo sobre los primeros 64 tokens y, en lectura manual, IQ2_XXS rechazo al menos 19 de los 32 prompts en ingles. No hay resultados de MMLU completo, HumanEval, GSM8K ni comparativas oficiales.

## Requisitos de hardware
- VRAM: 185,00 GB para IQ1_M y 211,42 GB para IQ2_XXS en pesos; hay que anadir el espacio de KV cache y de activaciones segun el contexto.
- GPU probadas: ocho A100 de 40 GB en configuracion `-ngl 999` (todos los pesos en GPU).
- Consumer GPU: no cabe en tarjetas de consumo individuales como la RTX 4090 (24 GB); con 185 GB de pesos haria falta repartir entre varias GPU de 24 GB o recurrir a offload mixto a memoria del sistema, que seria muy lento.
- Despliegue: llama.cpp compilado desde la rama del PR #35707 (no existe soporte en la rama principal); la model card lanza `llama-server -m <parte 1> -ngl 999 -c 4096 -np 1 --jinja`. Hay que abrir solo la primera parte y llama.cpp localiza el resto.
- Descarga: `hf download` filtrando por `*IQ1_M*` o `*IQ2_XXS*`, verificando contra `SHA256SUMS`.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aimlapi/GLM-5.4-Uncensored-Abliterated-GGUF | 743,4 mil millones | 131.072 (API); 4.096 verificado en local | GGUF IQ1_M / IQ2_XXS | "other" (`glm-5.4`) | Abliterado, EN/ZH |
| zai-org/GLM-5.4 | No disponible | No disponible | Original (BF16) | No disponible en esta ficha | Referencia sin editar: 25/32 rechazos en la prueba del autor |
| aimlapi/glm-5.4-uncensored (API) | No disponible | 131.072 | Gestionado | No disponible | Mismo modelo, via API sin GPU |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Solo ingles y chino: no consta soporte de espanol ni multilingue amplio.
- Solo texto: el propio README aclara que no hay entrada de imagen; el endpoint gestionado de la tokenizacion no se detalla.
- Riesgo de alucinacion: inherente al uso de cuantizaciones de 1 y 2 bits; la model card no aporta tasas de alucinacion.
- La abliteracion no es completa: IQ2_XXS sigue rechazando 16/32 prompts en ingles (al menos 19/32 en lectura manual).
- La edicion solo fue ajustada sobre IQ1_M, por lo que en IQ2_XXS la eficacia cae.
- Requiere compilar llama.cpp desde un PR no fusionado; no hay soporte en la rama principal y la estabilidad de esa rama no esta garantizada.
- Tool calling, agentes y contextos largos no estan probados localmente; no se han publicado latencias ni throughput.
- Licencia: el campo es `other` con nombre `glm-5.4` y remite al fichero LICENSE; las condiciones de uso comercial deben consultarse en ese fichero, ya que no se han publicado en la informacion disponible.
- Requiere un nodo multi-GPU de 185 a 211 GB de VRAM solo para pesos.
- El estado del proyecto depende de aimlapi, que reporta 10.234 descargas y 35 likes en el momento de la consulta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aimlapi/GLM-5.4-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- PR de llama.cpp con soporte GLM-5.4: https://github.com/ggml-org/llama.cpp/pull/35707
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero de sumas SHA256: https://huggingface.co/aimlapi/GLM-5.4-Uncensored-Abliterated-GGUF/blob/main/SHA256SUMS
- API gestionada de aimlapi (uncensored): https://aimlapi.com/uncensored-ai
