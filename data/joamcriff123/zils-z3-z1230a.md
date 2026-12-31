# joamCriff123/zils-z3-z1230a

## Resumen

`zils-z3-z1230a` es un modelo de pesos abiertos publicado por el usuario `joamCriff123` en Hugging Face el 30 de diciembre de 2026, bajo licencia Apache 2.0. Se distribuye en formato safetensors con un total de 26.085.330.160 parámetros (aproximadamente 26.100 millones), lo que lo sitúa en la categoría de modelos de gran tamaño, en la misma escala que otros modelos de unos 26-27B parámetros. El repositorio ocupa 52,2 GB, coherente con pesos en precisión de 16 bits para ese número de parámetros.

La model card no aporta documentación técnica: únicamente incluye el bloque de metadatos con la licencia. No hay información sobre arquitectura interna (si es denso, MoE o híbrido), datos de entrenamiento, longitud de contexto, idiomas soportados ni capacidades declaradas. Tampoco consta ningún resultado de benchmarks ni descargas o valoraciones en el Hub en el momento de la consulta.

Su relevancia actual es limitada pero no nula: se trata de un checkpoint recién publicado (dos días antes de la fecha de esta ficha), sin validación comunitaria, que puede interesar a desarrolladores que quieran inspeccionar los pesos, hacer fine-tuning o evaluar el modelo por su cuenta. Dada la ausencia de documentación, cualquier uso en producción debe ir precedido de una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 26.085.330.160 (~26,1 mil millones) |
| Parámetros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card ni en los metadatos del Hub. El único dato estructural derivable es el número de parámetros (26.085.330.160) y el tamaño del repositorio (52,2 GB), compatibles con un checkpoint en fp16/bf16 de un modelo denso de ~26B parámetros. No hay confirmación de si emplea attention estándar, atención lineal, mezcla de expertos, arquitectura híbrida o alguna variante de state space model.

Tampoco constan datos de entrenamiento: número de tokens, composición del corpus, método de alineación (RLHF, DPO, RLVR u otros), ni innovaciones técnicas declaradas. Cualquier afirmación sobre estas cuestiones requeriría inspeccionar el `config.json` y los archivos del repositorio, o contactar con el autor.

## Capacidades

La model card no declara capacidades. No hay evidencia publicada de:

- Generación de texto, razonamiento, código o matemáticas.
- Soporte de tool calling o function calling.
- Capacidades de agente o razonamiento multi-paso.
- Multilingüismo (los idiomas figuran como "no disponibles").
- Modo de razonamiento extendido (etiquetas think), visión, audio u otras modalidades.

Cualquier capacidad debe considerarse no verificada hasta que exista una evaluación independiente o documentación del autor.

## Casos de uso

Dado que no hay documentación de capacidades ni benchmarks, los siguientes casos son hipótesis de trabajo a validar por el usuario, no recomendaciones cerradas:

- Evaluación interna de un checkpoint nuevo: cargar los pesos en un entorno controlado (por ejemplo, vLLM o Transformers) y ejecutar una batería propia de prompts para determinar si el modelo genera texto coherente y en qué idiomas.
- Fine-tuning supervisado (SFT) sobre dominio propio: con licencia Apache 2.0 y pesos safetensors, el checkpoint puede servir como base para ajuste con LoRA o QLoRA en tareas específicas (atención al cliente, extracción de datos, resumen documental) una vez verificado su comportamiento base.
- Investigación sobre escalado y reproducibilidad: un modelo de ~26B parámetros sin documentar es útil para estudiar diferencias de comportamiento frente a checkpoints equivalentes bien documentados.
- Experimentos académicos de cuantización: convertir los pesos a GGUF, AWQ o GPTQ y medir la degradación de calidad en tareas estándar (perplejidad, MMLU, HumanEval) para caracterizar el checkpoint.
- Análisis forense de modelos: inspeccionar `config.json`, tokenizer y tensores para determinar la arquitectura real y si el modelo está emparentado con alguna familia conocida.
- Banco de pruebas para pipelines de despliegue: usar el checkpoint para validar infraestructura (servidores de inferencia, monitorización, cuantización) antes de invertir en un modelo documentado.
- Prototipado de asistentes conversacionales de dominio: si la evaluación inicial muestra un rendimiento razonable, podría integrarse en prototipos con RAG y tool calling, siempre con verificación humana de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 52 GB solo para pesos, más overhead de KV cache; se necesitan del orden de 60-70 GB para inferencia práctica con contexto moderado.
- En cuantización de 8 bits: ~26 GB de pesos, más cache; cabe en una GPU de 40-48 GB (A100 40GB, A6000, L40S).
- En cuantización de 4 bits: ~13-15 GB de pesos; podría caber en GPUs consumer de 24 GB (RTX 3090/4090) con contexto limitado, aunque el modelo no declara variantes cuantizadas oficiales.
- GPUs recomendadas: A100 80GB, H100, L40S; para 8 bits, A100 40GB o A6000. Para 4 bits, RTX 4090 con precaución por la ventana de contexto.
- Opciones de despliegue: Transformers (carga directa de safetensors), vLLM o TGI si la arquitectura resulta estándar; llama.cpp u Ollama requerirían conversión previa a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponibles. No hay datos de hardware de referencia ni de rendimiento publicado.

## Comparativa con modelos similares

No hay datos suficientes del modelo (arquitectura, contexto, benchmarks) para una comparativa rigurosa. La tabla siguiente recoge solo lo verificable: parámetros, licencia y formato, frente a referencias de escala similar en el ecosistema abierto.

| Modelo | Parámetros | Longitud de contexto | Licencia | Formato de pesos |
|---|---|---|---|---|
| zils-z3-z1230a (este modelo) | ~26,1B | no disponible | Apache 2.0 | safetensors |
| Gemma 2 27B (referencia de escala) | ~27B | 8.192 tokens | Gemma Terms | safetensors / GGUF |
| Mistral Small 22B (referencia de escala) | ~22B | 32.768–128k según versión | Apache 2.0 (según versión) | safetensors / GGUF |
| Qwen2.5 32B (referencia de escala) | ~32B | 32.768–128k según versión | Apache 2.0 (según versión) | safetensors / GGUF |

Nota: los valores de los modelos de referencia corresponden a sus fichas públicas habituales y pueden variar por versión; el propósito es únicamente situar la escala de parámetros y licencia. El rendimiento comparado no está disponible porque este modelo carece de benchmarks.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre entrenamiento, datos, arquitectura ni idiomas; el modelo debe tratarse como no documentado.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, publicado apenas dos días antes de esta ficha.
- Riesgo alto de alucinación y comportamiento impredecible: al desconocer datos de entrenamiento y alineación, no se puede estimar la fiabilidad de las salidas.
- Sesgos desconocidos: sin información sobre composición del corpus ni filtros de seguridad.
- Sin garantía de soporte multilingüe: los idiomas figuran como no disponibles; puede fallar en castellano u otros idiomas distintos del predominante en sus datos (desconocido).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; aun así, el usuario asume la responsabilidad de verificar el origen de los datos de entrenamiento, que el autor no declara.
- Sin variantes cuantizadas oficiales: el despliegue en hardware consumer requiere cuantización propia y asumir la pérdida de precisión correspondiente.
- No usar en producción sin evaluación previa: ausencia total de benchmarks y de contexto declarado hace imprescindible una batería de pruebas propia (calidad, seguridad, idioma, contexto real).
- Tamaño de 52,2 GB: la descarga y el almacenamiento requieren infraestructura de al menos 64 GB libres de disco y un enlace razonable.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-z3-z1230a
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
