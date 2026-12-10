# Broadnet/gemma-4-26B-A4B-uno-adapter

## Resumen

El adaptador Uno para Gemma 4 26B A4B es un drafter de decodificación especulativa publicado por Broadnet sobre el modelo `google/gemma-4-26B-A4B-it` (licencia Apache-2.0). No es un modelo autónomo, sino un adaptador PEFT LoRA de rango 16 que se acopla al checkpoint cuantizado AWQ de 4 bits de Gemma 4 26B A4B para acelerar su inferencia en vLLM. Su función es proponer bloques de tokens candidatos que el modelo grande verifica en paralelo, manteniendo la misma distribución de salida que la decodificación normal.

El adaptador se entrenó sobre 38.560 prompts abiertos en una única RTX 3090 de 24 GB, en siete etapas sucesivas, y se publica en el paso 2.000 de la séptima. La etapa final entrena bloques de cinco tokens borrador y enruta los pases de draft por 4 de los 8 expertos, replicando la configuración de servicio recomendada. El resultado declarado es de 721 tokens por segundo con ocho peticiones en vuelo y 226 tokens por segundo por petición en contexto de 32k, frente a 520 y 134 de la decodificación simple.

Su relevancia práctica es que mejora el rendimiento de un MoE de 26B en hardware de consumo sin tocar los pesos del modelo base ni alterar su comportamiento. El adaptador está pensado para el contenedor `ghcr.io/brntech/vllm-uno:0.4.4` y las etiquetas de su model card lo orientan a inglés y árabe en producción, aunque el campo de idiomas declarado en Hugging Face solo lista inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 16, alpha 256, dropout 0, sin bias) sobre transformer MoE Gemma 4 26B A4B |
| Parametros totales | No disponible para el adaptador; el fichero `adapter_model.safetensors` pesa 75.627.016 bytes |
| Parametros activos | No disponible para el adaptador; el modelo base es MoE con 26B totales y 4B activos segun su denominacion |
| Longitud de contexto | Probado hasta 32k tokens en las mediciones del autor; el modelo base se etiqueta como long-context |
| Tipos de cuantizacion | Entrenado y servido sobre AWQ de 4 bits del modelo base; el adaptador en si se distribuye en safetensors |
| Idiomas soportados | Ingles declarado en Hugging Face; la model card menciona produccion en ingles y arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |
| Modulos objetivo | Atencion `q,k,v,o` y MLP compartido `gate,up,down` en las 30 capas del decodificador; expertos MoE congelados |

## Arquitectura y entrenamiento

El adaptador se inserta como LoRA en los módulos de atención y en el MLP compartido de las 30 capas del decodificador de Gemma 4 26B A4B, dejando congelados los expertos empaquetados del MoE. Se entrena en siete etapas encadenadas sobre un total de 38.560 filas: primero un adaptador de 10.000 prompts con 2 pasadas (20.000 actualizaciones) y después etapas de 5.000, 5.000, 8.560, 5.000 y 5.000 filas nuevas, cada una con 2 pasadas y continuando desde el adaptador anterior, con tasa de aprendizaje 1e-5. La séptima etapa añade 2.000 actualizaciones sobre filas de la sexta, con bloques borrador de cinco tokens en lugar de cuatro y con los pases de draft enrutados por 4 de los 8 expertos y el vocabulario de draft de 64k, es decir, la configuración exacta con la que se sirve.

Todo el entrenamiento se realizó en una RTX 3090 de 24 GB a través del mismo checkpoint AWQ de 4 bits que se usa en producción, lo que reduce la discrepancia entre entrenamiento y servicio. Los datos provienen de ocho conjuntos abiertos: SmolTalk2, OASST2, CodeFeedback-Filtered-Instruction, Nemotron-Post-Training-Dataset-v1, ToolACE, hermes-function-calling-v1, OpenThoughts3-1.2M y OpenMathReasoning. La innovación técnica es el uso de decodificación especulativa con un drafter LoRA de bajo coste, complementado con prompt lookup desde v0.4.3 (dos tokens adicionales copiados del propio contexto) y atención split-KV para pasos con varias peticiones.

## Capacidades

- Generación de texto y decodificación especulativa: propone bloques de cinco tokens que el modelo base verifica, con la misma distribución de salida que la decodificación simple.
- Aceleración de razonamiento y generación de código en producción: los datos de entrenamiento incluyen CodeFeedback, OpenThoughts3 y OpenMathReasoning.
- Soporte de tool calling: entrenado con ToolACE y hermes-function-calling-v1.
- Conversación multi-turno: datos de SmolTalk2 y OASST2.
- Contexto largo: medido con prompts de 14k y 28k tokens, y rendimiento declarado a 32k.
- Prompt lookup: copia candidatos del propio contexto tras los cinco tokens borrador.
- Multilingüe limitado: inglés declarado; árabe mencionado en la model card como tráfico de producción.
- No cubre visión ni audio: es un adaptador de texto sobre el modelo base.

## Casos de uso

- Servicio de chat en producción sobre una sola RTX 3090: con ocho peticiones en vuelo el adaptador alcanza 721 tokens por segundo, un 38 % más que la decodificación simple, lo que permite atender más usuarios concurrentes con el mismo hardware.
- Asistentes con documentos largos: a 14k tokens la ventaja es de 1,37x y a 28k de 1,31x sobre decodificación simple, adecuado para resumen y preguntas sobre contratos o informes extensos.
- Agentes con tool calling: el entrenamiento con ToolACE y hermes-function-calling-v1 y la ventana de 32k permiten cadenas de llamadas a funciones con contexto acumulado.
- Generación de código asistida: los datos de CodeFeedback y OpenThoughts3 respaldan autocompletado y explicación de código en pipelines de CI/CD con latencia reducida.
- Razonamiento matemático por lotes: OpenMathReasoning en el entrenamiento y el modo de varias peticiones en vuelo lo hacen apto para evaluar problemas en paralelo.
- Despliegue en vLLM con CUDA graphs: el contenedor v0.4.4 admite hasta 8 peticiones con grafos CUDA y atención split-KV, lo que simplifica el escalado vertical en una sola GPU.
- Sustitución de DFlash K8: en las mediciones del autor reduce el tiempo por token entre un 5,8 % y un 8,3 % frente al drafter estándar, por lo que sirve como reemplazo directo en instalaciones existentes.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3090 con el contenedor v0.4.4 y los ajustes recomendados, sobre 72 peticiones reales de producción:

| Varias peticiones en vuelo (tokens/s, mediana de tres rondas) | Este adaptador | DFlash K8, vLLM 0.30.0 | Decodificación simple |
|---|---:|---:|---:|
| Ocho peticiones | 721 (721-723; 1,38x) | 679 (673-679; 1,31x) | 520 (517-524) |
| Cuatro peticiones | 523 (521-528; 1,48x) | 497 (487-504; 1,41x) | 354 (353-356) |

| Una petición a la vez | Este adaptador | DFlash K8, vLLM 0.30.0 | Decodificación simple |
|---|---:|---:|---:|
| ms por token de salida (tres rondas) | 4,463 / 4,411 / 4,420 | 4,650 / 4,786 / 4,820 | 7,506 / 7,471 / 7,469 |
| Tokens/s por petición (ronda mediana) | 226 | 209 | 134 |
| Aceleración sobre simple | 1,69x | 1,56x | 1,00x |
| Tokens por ciclo (tau) | 4,09 / 4,11 / 4,11 | 3,32 / 3,22 / 3,24 | 1 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el adaptador añade unos 75 MB a los pesos del modelo base; el conjunto completo AWQ de 4 bits de Gemma 4 26B A4B cabe en 24 GB, como demuestran las mediciones en una RTX 3090.
- GPU validadas: RTX 3090 de 24 GB; no se han publicado mediciones en A100, H100 ni otras GPU.
- GPU de consumo: sí, en tarjetas de 24 GB o más; no hay datos para tarjetas de 16 GB o menos.
- Despliegue: vLLM con el contenedor `ghcr.io/brntech/vllm-uno:0.4.4`; no se menciona soporte para llama.cpp, Ollama ni TGI.
- Ajustes recomendados: `UNO_RECOMMENDED=1`, K=5, prompt lookup con `UNO_PLOOKUP_L=2` y `UNO_PLOOKUP_MAX_CTX=4096`, `UNO_DRAFT_MOE_TOPK=4`, `UNO_GEMMA_SPLITKV_MULTI=1` y CUDA graphs hasta 8 peticiones.
- Rendimiento: 226 tokens/s por petición a 32k de contexto y 721 tokens/s agregados con ocho peticiones en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Este adaptador (Uno) | Drafter LoRA sobre Gemma 4 26B A4B | 26B totales, 4B activos (base) | Probado a 32k | 226 tokens/s por petición; 721 tokens/s con 8 en vuelo | Apache-2.0 |
| DFlash K8 (z-lab) | Drafter de decodificación especulativa | No disponible | No disponible | 209 tokens/s por petición; 679 tokens/s con 8 en vuelo | No disponible |
| Gemma 4 26B A4B sin drafter | MoE de decodificación simple | 26B totales, 4B activos | No disponible | 134 tokens/s por petición; 520 tokens/s con 8 en vuelo | Apache-2.0 |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint base `cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit` en la revisión `0ef577a5710035bd2d3a3f27e4f5cb2e86a9a9ba` y el runtime vLLM modificado.
- Las cifras de rendimiento proceden del propio autor y de una sola GPU (RTX 3090); no hay validación independiente.
- El adaptador está entrenado sobre la versión AWQ de 4 bits, por lo que su uso con otros formatos o cuantizaciones no está validado.
- Idiomas: solo inglés declarado oficialmente; el árabe se menciona como tráfico de producción sin datos de evaluación.
- Riesgo de alucinación heredado del modelo base; el drafter no altera la distribución de salida, pero tampoco la corrige.
- La ventaja se reduce en contextos muy largos (1,31x a 28k frente a 1,69x en el caso general).
- El repositorio tiene 20 descargas y 2 likes, con lo que la comunidad de validación es mínima.
- Aunque la licencia del adaptador es Apache-2.0, conviene revisar los términos del modelo base Gemma y de los conjuntos de datos de entrenamiento antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Broadnet/gemma-4-26B-A4B-uno-adapter
- Release de Uno para vLLM v0.4.4: https://github.com/brntech/vllm-uno/releases/tag/v0.4.4
- Contenedor: `ghcr.io/brntech/vllm-uno:0.4.4`
- Paper del método Uno: https://arxiv.org/abs/2609.04010
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint AWQ: https://huggingface.co/cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit
