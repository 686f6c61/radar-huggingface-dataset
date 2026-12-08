# leexamp/Amoeba-2B

## Resumen

Amoeba-2B es un modelo de lenguaje de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) desarrollado por el usuario leexamp y publicado en Hugging Face bajo licencia Apache-2.0. Forma parte de la denominada "Amoeba release" y esta construido sobre una arquitectura de tipo Llama, segun los tags del repositorio y la libreria transformers declarada. Su rasgo diferencial no es tanto el modelo base como el mecanismo asociado de decodificacion especulativa (Amoeba-DA) que el autor presenta junto a los pesos.

El modelo se orienta a generacion de texto en entornos con recursos limitados, y su interes actual reside en la combinacion de un tamano pequeno (repo de 5,1 GB, pesos en safetensors) con una tecnica de aceleracion de inferencia que, segun la model card, alcanza un speedup de 2,015x (de 26,6 a 53,6 tokens por segundo) manteniendo la calidad downstream: 91,14% a 93,67% en una evaluacion de 79 preguntas y respuestas sin regresiones registradas. El autor es explicito en que la concordancia de tokens es de 0,734, por lo que reivindica preservacion de capacidad, no losslessness bit-exacta.

La relevancia practica es doble: por un lado ofrece un checkpoint pequeno y permisivo para despliegue en hardware modesto; por otro, documenta un estudio empirico completo (incluidos resultados negativos) en el repositorio de GitHub, lo que lo convierte en material util para quienes investigan decodificacion especulativa en modelos pequenos. No se dispone de informacion sobre composicion del dataset, numero de tokens de entrenamiento ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`), con soporte de decodificacion especulativa Amoeba-DA |
| Parametros totales | 2.516.756.480 (2,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card identifica el modelo como parte de la familia Amoeba con base 2B y lo etiqueta como `llama`, lo que sugiere una arquitectura transformer decoder-only con los componentes habituales de esa familia (atención multi-cabeza, RoPE, capas feed-forward). El tag `speculative-decoding` y la referencia a Amoeba-DA indican que el release incluye un mecanismo de decodificacion especulativa orientado a acelerar la generacion, con un modelo borrador o cabezal asociado que propone tokens verificados por el modelo principal. El autor reporta una concordancia de tokens de 0,734 en el modelo de 2B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni detalles sobre inicializacion o destilacion. La model card menciona explicitamente que el corpus "CCI3 dirty" no se utilizo en el entrenamiento liberado, lo que constituye una nota de procedencia pero no permite reconstruir la mezcla de datos. La innovacion tecnica destacable es el propio esquema Amoeba-DA, cuyo estudio empirico (incluyendo resultados negativos) se remite al paper alojado en el repositorio de GitHub.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas no especificados (no se documenta la cobertura linguistica).
- Aceleracion mediante decodificacion especulativa Amoeba-DA, con speedup declarado de 2,015x (26,6 a 53,6 tok/s).
- Preservacion de capacidad downstream en tareas de pregunta-respuesta: 91,14% a 93,67% sobre 79 preguntas, sin regresiones.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- No se documenta una ventana de contexto concreta ni capacidades multilingues verificadas.

## Casos de uso

- Generacion de texto en produccion con latencia ajustada: el speedup de 2,015x reportado permite servir respuestas a mayor throughput en el mismo hardware, lo que resulta adecuado para APIs de texto con presupuesto de computo limitado.
- Despliegue en hardware de consumo: con 2,5 B de parametros y pesos safetensors de 5,1 GB, el modelo puede ejecutarse en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en configuraciones con cuantizacion una vez generados los pesos correspondientes.
- Investigacion en decodificacion especulativa: el release incluye el estudio empirico de Amoeba-DA, por lo que sirve como banco de pruebas reproducible para medir speedups y concordancia de tokens en modelos pequenos.
- Prototipado rapido de asistentes conversacionales: un checkpoint Apache-2.0 de este tamano permite iterar sobre prompts y flujos de dialogo sin costes de licencia ni infraestructura dedicada.
- Evaluacion comparativa de tecnicas de aceleracion: al publicar resultados negativos y metricas de concordancia (0,734), el modelo facilita replicar experimentos frente a baselines no especulativos.
- Fine-tuning ligero y adaptacion de dominio: el tamano y la licencia permisiva hacen viable el ajuste supervisado o LoRA sobre datasets propios en una sola GPU, aunque no se documentan recetas oficiales.
- Educacion y demos: su huella de 5,1 GB permite incluirlo en entornos docentes o demos locales donde modelos de mayor tamano no caben.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Speedup Amoeba-DA | 2,015x (26,6 a 53,6 tok/s) |
| Evaluacion QA (79 preguntas) | 91,14% a 93,67% |
| Regresiones registradas | 0 |
| Concordancia de tokens (2B) | 0,734 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5-6 GB solo para pesos, mas overhead de activaciones y cache KV (no documentado).
- VRAM estimada con cuantizacion de 8 bits: en torno a 3 GB; con 4 bits, en torno a 1,5-2 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para serving de alta concurrencia; RTX 4090, RTX 3090 o similares para uso individual.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 26,6 tok/s en modo base y 53,6 tok/s con Amoeba-DA, segun la model card (hardware de referencia no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Amoeba-2B | 2,5 B | no disponible | Apache-2.0 | Decodificacion especulativa Amoeba-DA, speedup 2,015x |
| Alternativas de ~2-3 B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La concordancia de tokens de 0,734 implica que la salida con Amoeba-DA no es identica a la del modelo base; el autor reivindica preservacion de capacidad, no losslessness bit-exacta.
- No se documentan sesgos conocidos, pero al no especificarse la composicion del dataset ni los idiomas, no es posible evaluar sesgos linguisticos o culturales.
- Riesgo de alucinacion inherente a modelos de 2,5 B, sin datos de evaluacion de factualidad.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Idiomas soportados no disponibles; el uso en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta procedencia completa de los datos de entrenamiento (solo indica que no uso el corpus CCI3 dirty).
- El modelo tiene 45 descargas y 0 likes en el momento de la ficha, por lo que la validacion comunitaria es practicamente inexistente.
- No se documentan recetas de cuantizacion oficiales; las estimaciones de VRAM son teoricas.

## Enlaces

- Hugging Face: https://huggingface.co/leexamp/Amoeba-2B
- Repositorio GitHub del release Amoeba: https://github.com/leexamp/Amoeba
- Paper (referenciado en el repositorio GitHub, no se proporciona URL directa): no disponible
