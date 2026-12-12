# mohsenvand/cold-attention-organ

## Resumen

Cold attention organ es un componente auxiliar de 529 a 949 parametros que se acopla a un modelo de lenguaje Qwen2.5 congelado (sin modificar sus pesos) para resolver preguntas de razonamiento multi-salto sobre contextos largos. Lo desarrolla el autor mohsenvand y se publica bajo licencia Apache 2.0. El problema que aborda es la perdida de capacidad de razonamiento composicional de los LLM cuando el contexto crece: el bloque aprende a encadenar la informacion leida por el modelo y responde preguntas de si/no sobre relaciones de parentesco.

La innovacion central es que el organo se entrena con contextos de como maximo 16 afirmaciones, pero generaliza a contextos de hasta 1.000 afirmaciones sin reentrenamiento, manteniendo una precision del 100% en los tests publicados. El modelo base Qwen2.5-7B, por si solo, acierta el 74,0% con 16 afirmaciones y cae al 43,8% con 1.000, lo que evidencia el valor del bloque auxiliar.

Se trata de un trabajo de investigacion (paper arXiv:2611.11937) mas que de un modelo listo para produccion: la implementacion esta en JAX, el repositorio pesa 0,0 GB y no hay pipeline definido. Su relevancia radica en demostrar que un modulo de atencion muy pequeno y entrenado de forma aislada puede extender la longitud efectiva de razonamiento de un LLM congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de atencion iterativa ("cold attention") sobre un LLM Qwen2.5 congelado; lectura por pares de menciones con 3 bits por par |
| Parametros totales | 529 a 949 parametros (solo el organo; el LLM base no se modifica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con hasta 16 afirmaciones; evaluado hasta 1.000 afirmaciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria JAX) |

## Arquitectura y entrenamiento

El organo es un bloque de atencion iterativa que opera sobre las menciones de nombres extraidas del contexto. Cada par ordenado de menciones (u, v) porta 3 bits; en cada iteracion, el bit c de (u, v) se activa si existe una mencion k que supera el test c tanto en (u, k) como en (k, v). Los bits nunca se desactivan, y un test es una funcion aprendida de los planos de entrada del par mas una mezcla no negativa de sus bits. La respuesta en (X, Y) es una ponderacion no negativa de sus tres bits menos un offset no negativo: sin ningun bit activo, la respuesta es "no". El bloque se lee tras K + 4 iteraciones, con K = ceil(log2(numero de menciones)) + 3.

Los planos de entrada provienen del modelo congelado y no se entrenan: la identidad de persona se detecta comparando las claves (suma de embeddings de entrada sobre los tokens del nombre) con un umbral de coseno hallado sin etiquetas; el enlace de la afirmacion se clasifica segun el orden de mencion y la clase de la frase; y se anaden cuatro flags (si cada mencion aparece en la pregunta, si son la misma mencion y si ambas son reales). La clase de cada afirmacion se determina con el modelo congelado: en Qwen2.5-7B y 1.5B se lee cada frase dos veces con los sufijos "Therefore, the parent is" y "Therefore, the child is" y se compara el logit del primer token de cada persona; en Qwen2.5-0.5B la clase es directamente la redaccion de la frase. El entrenamiento del organo se realiza exclusivamente con respuestas si/no sobre contextos de hasta 16 afirmaciones; no hay RLHF ni DPO sobre el LLM base.

## Capacidades

- Razonamiento multi-salto sobre relaciones de parentesco (ancestro/descendiente) en contextos de hasta 1.000 afirmaciones.
- Generalizacion de longitud: entrena con 16 afirmaciones y responde correctamente con 1.000.
- Generalizacion a redacciones no vistas: dos de las ocho formulaciones de frase nunca aparecen en entrenamiento.
- Dos disposiciones de entrada evaluadas: `within` (mencion directa en la frase) y `partner` (persona vinculada indirectamente).
- Tarea secundaria de comparacion ("A es mayor que B") con 12 comparadores sobre los embeddings de entrada.
- No soporta tool calling, function calling, agentes ni modo thinking.
- No tiene capacidades multimodales, de vision ni de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento sobre grafos de parentesco a gran escala: el organo responde "¿es X ancestro de Y?" sobre genealogias de hasta 1.000 afirmaciones, adecuado para validacion de arboles genealogicos o datos historicos estructurados como texto.
- Extension de la ventana efectiva de razonamiento de un LLM congelado: permite anadir capacidad de encadenamiento logico a un modelo existente sin reentrenarlo, util cuando el coste de fine-tuning del LLM es prohibitivo.
- Investigacion en interpretabilidad: el diseno de bits y tests permite inspeccionar que pares de menciones activan cada bit, lo que facilita analizar como el LLM codifica relaciones.
- Prototipado de modulos de razonamiento composicional: sirve como base para experimentar con otros dominios relacionales (jerarquias, dependencias) sustituyendo la tarea de parentesco.
- Evaluacion de la degradacion de contexto en LLM: el par LLM congelado + organo permite medir cuanto del fallo a contexto largo es recuperable con un modulo externo minimo.
- Tareas de comparacion simple: el organo de comparacion (12 comparadores sobre embeddings) puede usarse para resolver relaciones de orden ("mayor que") sobre nombres del vocabulario del modelo.

## Benchmarks y rendimiento

Parentesco con Qwen2.5-7B congelado, lectura pooled, layout `within` (aciertos por semilla; 192 preguntas por tamano, 96 a 1.000 afirmaciones):

| Afirmaciones | seed 0 | seed 1 | seed 2 | Modelo congelado solo |
|---|---:|---:|---:|---:|
| 16 | 192/192 | 192/192 | 192/192 | 74,0% |
| 32 | 192/192 | 192/192 | 192/192 | 64,6% |
| 64 | 192/192 | 192/192 | 192/192 | 52,6% |
| 128 | 192/192 | 192/192 | 192/192 | 53,1% |
| 256 | 192/192 | 192/192 | 192/192 | 52,6% |
| 512 | 192/192 | 192/192 | 192/192 | 52,6% |
| 1.000 | 96/96 | 96/96 | 96/96 | 43,8% |

Layout `partner` reproduce los mismos resultados (192/192 en todos los tamanos hasta 512). Validacion: val6, val16 y val24 (16 y 24 afirmaciones) alcanzan 100% en las tres semillas. La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- El organo en si ocupa menos de 1 KB de parametros; el coste real lo determina el LLM base congelado.
- Con Qwen2.5-7B en bf16 se requieren aproximadamente 15-16 GB de VRAM; en cuantizacion de 4 bits, unos 5-6 GB.
- Con Qwen2.5-1.5B en bf16, unos 3-4 GB; con Qwen2.5-0.5B, menos de 2 GB.
- GPU recomendadas: A100 o H100 para el 7B en precision completa; RTX 4090 (24 GB) para el 7B en bf16; RTX 3090/4080 o inferiores para el 1.5B y el 0.5B.
- Cabe en GPU de consumo: si, el 7B en cuantizacion 4 bits y los modelos menores en bf16.
- Despliegue: la implementacion esta en JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Cold attention organ + Qwen2.5-7B | 529-949 (organo) + 7B (congelado) | Entrenado a 16, evaluado a 1.000 afirmaciones | Modulo de atencion externo sobre LLM congelado | Apache 2.0 |
| Qwen2.5-7B solo | 7B | Ventana nativa del modelo | LLM estandar sin modulo auxiliar | Apache 2.0 |
| Qwen2.5-1.5B + organo | 529-949 (organo) + 1.5B (congelado) | Igual que el 7B | Variante con lectura pooled | Apache 2.0 |
| Qwen2.5-0.5B + organo | 529-949 (organo) + 0.5B (congelado) | Igual que el 7B | Variante con clases por redaccion | Apache 2.0 |

No se dispone de comparaciones con otros modulos de razonamiento externo en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve preguntas de parentesco y comparacion; no es un modelo de proposito general.
- Entrenado en ingles; no se documenta soporte multilingue.
- El repositorio pesa 0,0 GB y no hay pipeline definido: el artefacto publicado es minimo y requiere el codigo del repositorio GitHub para usarse.
- Depende de la calidad de la lectura del LLM congelado: con Qwen2.5-0.5B la lectura es mas fragil (lee "X is a child of Y" al reves) y exige clases por redaccion.
- Los resultados publicados son sobre conjuntos de test sinteticos generados con 11.520 nombres; el rendimiento en texto real no esta evaluado.
- Riesgo de alucinacion del LLM base en la fase de lectura: si la clasificacion de la frase es erronea, el organo propaga el error.
- Sin datos de sesgo, robustez adversarial ni latencia en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del artefacto desaconseja su despliegue en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/cold-attention-organ
- Paper: https://arxiv.org/abs/2611.11937
- Codigo: https://github.com/NeoVand/cold-attention
- Codigo del organo: https://github.com/NeoVand/cold-attention/tree/main/organ
