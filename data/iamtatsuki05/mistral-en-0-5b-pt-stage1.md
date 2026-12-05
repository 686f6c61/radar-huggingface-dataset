# iamtatsuki05/Mistral-EN-0.5B-PT-stage1

## Resumen

Mistral-EN-0.5B-PT-stage1 es un modelo de lenguaje decoder-only de tipo Mistral, con 567.854.592 parametros reales, desarrollado por iamtatsuki05 dentro del proyecto MIREI. Se ha entrenado desde inicializacion aleatoria (no es un fine-tuning de un modelo existente) sobre el dataset HuggingFaceFW/fineweb-edu, observando aproximadamente 10.000 millones de tokens con ventanas de contexto de 1.024 tokens. El resultado es un backbone generativo en ingles pensado como punto de partida para tareas posteriores de ajuste.

El modelo forma parte de una serie experimental que compara recetas de entrenamiento identicas sobre arquitecturas distintas; el checkpoint hermano es Qwen2.5-Scratch-EN-0.5B-PT-stage1. Su relevancia es fundamentalmente academica: sirve para estudiar el comportamiento de la arquitectura Mistral a pequena escala, para reproducir experimentos de preentrenamiento y como base para fine-tuning ligero en entornos con recursos limitados.

Se distribuye con licencia MIT, en formato safetensors y con soporte nativo en transformers (>=4.51.0), lo que facilita su uso en pipelines estandar de Hugging Face. Al tratarse de un checkpoint de etapa 1 (preentrenamiento puro), no ha pasado por alineamiento tipo RLHF/DPO ni por instruccion, por lo que su comportamiento esperado es el de un modelo de continuacion de texto, no el de un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer decoder-only) |
| Parametros totales | 567.854.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (maximo); entrenado con ventanas de 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes, aunque no se documentan recetas oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.536 |
| Tokenizer | tokenizer Mistral, vocabulario de 32.000 tokens |
| Codificacion posicional | RoPE |
| Tokens de entrenamiento | ~10.000 millones |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral: un transformer decoder-only con atencion causal, codificacion posicional rotatoria (RoPE) y una dimension de embedding de 1.536. Con 567,8 millones de parametros y un vocabulario de 32.000 tokens, se situa en la gama de modelos pequenos orientados a experimentacion y despliegue en hardware modesto. La model card indica una longitud maxima de secuencia de 2.048 tokens, aunque el preentrenamiento se realizo con ventanas de 1.024 tokens.

El entrenamiento parte de inicializacion aleatoria y consume aproximadamente 10.000 millones de tokens de fineweb-edu, un corpus filtrado por calidad educativa. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineamiento; se trata, por tanto, de un checkpoint de etapa 1 de preentrenamiento. Tampoco se detallan hiperparametros, composicion exacta del dataset ni innovaciones tecnicas adicionales (como decodificacion especulativa o atencion lineal) mas alla de las propias de la arquitectura Mistral.

## Capacidades

- Generacion de texto en ingles mediante continuacion de prompt (modelo base, no instruido).
- Razonamiento basico y modelado de lenguaje derivado del preentrenamiento sobre fineweb-edu.
- Generacion de codigo y texto tecnico en la medida en que aparece en el corpus de entrenamiento; sin garantias especificas.
- Soporte de tool calling / function calling: no disponible (no se ha entrenado para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Integracion con text-generation-inference y endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Investigacion sobre preentrenamiento: permite reproducir y comparar recetas de entrenamiento identicas frente al checkpoint Qwen2.5-Scratch-EN-0.5B-PT-stage1, aislando el efecto de la arquitectura con el mismo dataset y numero de tokens.
- Fine-tuning para tareas especificas en ingles: al ser un modelo base de 567,8 M de parametros, sirve como punto de partida para ajuste supervisado en clasificacion, extraccion o generacion acotada con presupuesto de computo reducido.
- Generacion de texto asistida en local: con ~1,1 GB de pesos en bfloat16, puede ejecutarse en GPUs de consumo para prototipos de continuacion de texto y pruebas de concepto.
- Educacion y docencia: util para ilustrar el funcionamiento interno de un transformer tipo Mistral a escala manejable, con codigo de ejemplo directo en transformers.
- Baseline en evaluaciones: sirve como referencia de rendimiento para experimentos que comparen arquitecturas o volumenes de datos en la franja de 0,5 B de parametros.
- Experimentos de cuantizacion y eficiencia: su tamano permite probar tecnicas de cuantizacion, atencion con flash-attention 2 y despliegue en vLLM o llama.cpp sin grandes requisitos de infraestructura.
- Generacion de embeddings o representaciones (via el paper asociado): el trabajo MIREI analiza el uso de arquitecturas decoder para embeddings de frases, por lo que el checkpoint puede servir de base en esos estudios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,1-1,3 GB solo para pesos, mas overhead de activaciones y cache KV (moderado con contexto de 1.024-2.048 tokens).
- En cuantizacion de 8 bits: en torno a 0,6 GB; en 4 bits: en torno a 0,3-0,4 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Cabe en GPUs de consumo ampliamente.
- Despliegue: transformers (>=4.51.0) con accelerate y flash-attn (>=2.7.3); compatible con text-generation-inference segun los tags. No se documentan recetas oficiales para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-EN-0.5B-PT-stage1 | 567,8 M | 2.048 tokens (entrenado a 1.024) | MIT | Modelo base preentrenado desde cero, solo ingles |
| Qwen2.5-Scratch-EN-0.5B-PT-stage1 | ~0,5 B (segun denominacion) | no disponible | no disponible | Checkpoint hermano con la misma receta sobre arquitectura Qwen2.5 |
| Mistral 7B (referencia de la familia) | 7,2 B | 8.192 tokens (ampliable) | Apache 2.0 | Modelo base de mayor escala; no directamente comparable por tamano |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de preentrenamiento (etapa 1): no esta alineado ni instruido, por lo que no sigue instrucciones de forma fiable y puede generar contenido incoherente o inapropiado.
- Riesgo elevado de alucinacion: al no haber pasado por RLHF/DPO, no hay mecanismos de calibracion ni de rechazo de peticiones.
- Sesgos: el corpus fineweb-edu puede contener sesgos de genero, culturales o ideologicos no mitigados; no se documentan evaluaciones de sesgo.
- Idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Contexto limitado: 2.048 tokens maximos y entrenamiento a 1.024, lo que restringe tareas de contexto largo.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los datos de entrenamiento subyacentes.
- Para produccion se recomienda fine-tuning y evaluacion propios; el checkpoint tal cual no es adecuado como asistente final.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Mistral-EN-0.5B-PT-stage1
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Checkpoint hermano (Qwen2.5): https://huggingface.co/iamtatsuki05/Qwen2.5-Scratch-EN-0.5B-PT-stage1
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper asociado (arXiv): https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
