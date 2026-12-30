# ggufvault/Ministral-3-3B-Base-2512-i1-GGUF

## Resumen

Ministral-3-3B-Base-2512-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base MistralAI/Ministral-3-3B-Base-2512, publicado por el usuario ggufvault el 24 de diciembre de 2026. El modelo original es un transformer de la familia Mistral con 3.429.006.336 de parametros segun los metadatos del Hub (3,85B segun la model card), etiquetado con la arquitectura Mistral3ForConditionalGeneration y licencia Apache 2.0. Resuelve el problema de desplegar un modelo de ~3,4B de parametros en hardware de consumo mediante cuantizacion no lineal con calibracion iMatrix.

La relevancia de este repositorio reside en que ofrece tres cuantizaciones compactas (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp, orientadas a ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y compatibles con el prefijo de chat de Mistral (etiquetas INST). El modelo base soporta ocho idiomas declarados (en, fr, es, de, it, pt, nl, zh). No obstante, al tratarse de una variante base sin ajuste instructivo, no incorpora capacidades de chat alineado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer Mistral3) |
| Parametros totales | 3.429.006.336 (3,43B en metadatos del Hub; 3,85B segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de ejecucion usan 8192 tokens) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw), todas con proteccion Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio) |

## Arquitectura y entrenamiento

Este repositorio contiene exclusivamente pesos cuantizados, no un entrenamiento propio. El modelo subyacente declara la arquitectura Mistral3ForConditionalGeneration, propia de la linea Mistral3, que en la variante base del modelo original corresponde a un transformer denso de aproximadamente 3,4B de parametros. Las cuantizaciones se han producido con llama.cpp aplicando calibracion iMatrix y un perfil de proteccion de tensores denominado sota_protect con corpus de referencia bartowski_v6.

El corpus de calibracion, segun la model card, es un mix hibrido de chat, herramientas, codigo y cadena de razonamiento compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El proposito declarado es una mezcla estratificada multidominio que cubra conversacion multiturno, llamadas a funciones, matematicas con razonamiento y fragmentos de codigo. No se documenta el numero total de tokens de entrenamiento del modelo base ni si este recibio RLHF, DPO u otro ajuste de preferencias; la etiqueta "Base" sugiere que no. Tampoco se detallan innovaciones tecnicas del modelo original como decodificacion especulativa o atencion lineal: no disponible.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas declarados (en, fr, es, de, it, pt, nl, zh).
- Base para ajuste fino (fine-tuning) y para tareas de continuacion de texto, al tratarse de una variante base y no de un modelo instructivo.
- Capacidad potencial de razonamiento matematico y generacion de codigo heredada del modelo base, aunque no se documentan resultados especificos en este repositorio.
- Evaluacion multimodal no confirmada: el nombre de arquitectura Mistral3ForConditionalGeneration sugiere soporte de condiciones multimodales en la familia, pero la model card no describe entradas de imagen o audio y el repositorio solo contiene pesos GGUF de texto.
- Ejecucion local con soporte de Flash Attention y descarga completa a GPU (opcion -ngl 99) en los ejemplos proporcionados.
- Soporte de prefijo de chat Mistral con etiquetas SYSTEM_PROMPT, INST y tokens de parada propios, aunque el modelo es base y no esta alineado para seguir instrucciones.

## Casos de uso

- Prototipado rapido de aplicaciones de generacion de texto en portatil: con IQ4_XS (2,10 GB y ~2,7 GB de RAM/VRAM) el modelo se ejecuta en equipos sin GPU dedicada, lo que permite al desarrollador validar prompts y flujos antes de invertir en modelos mayores.
- Asistente de codigo en editor local: la calibracion iMatrix incluye instrucciones de Python (python_code_instructions_18k_alpaca) y el modelo puede integrarse en extensiones que consuman llama.cpp o un servidor compatible con la API de OpenAI, con la caveat de que al ser base requiere prompts muy estructurados para tareas de codigo.
- Ajuste fino ligero sobre tareas verticales: con 3,4B de parametros y licencia Apache 2.0, el modelo sirve como punto de partida para LoRA en dominios especificos (clasificacion, extraccion de informacion, resumen) en estaciones de trabajo con una sola GPU consumer.
- Razonamiento matematico con razonamiento encadenado: el corpus de calibracion incluye GSM8K, lo que mejora la fidelidad en generaciones de paso a paso, util para tutores automatizados o generacion sintetica de problemas matematicos.
- Traduccion multilingue offline entre los ocho idiomas soportados: aplicaciones privadas que no quieren enviar contenido a APIs en la nube, con ventana de contexto limitada al valor que el desarrollador configure (los ejemplos usan 8192 tokens).
- Backend de investigacion para estudiar efectos de la cuantizacion: la disponibilidad simultanea de IQ4_NL, IQ4_XS e IQ3_M permite medir degradacion de calidad por tamano de cuantizacion comparandolas entre si.
- Servicio local estilo OpenAI con llama-server: el repositorio indica compatibilidad con llama-server en el puerto 8080, util para entornos de desarrollo que quieren un endpoint local compatible con clientes OpenAI sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (Valores declarados por el autor en la model card):
  - IQ4_NL (2,19 GB de archivo): ~2,8 GB de RAM/VRAM minimos.
  - IQ4_XS (2,10 GB de archivo): ~2,7 GB de RAM/VRAM minimos.
  - IQ3_M (1,84 GB de archivo): ~2,4 GB de RAM/VRAM minimos.
- GPU recomendadas: no se especifican modelos concretos en la model card. Por el tamano (~2,4-2,8 GB), el modelo cabe en cualquier GPU consumer con 3,5-4 GB de VRAM libres, incluidas NVIDIA GTX 1650 de 4 GB, RTX 3050 de 4 GB, RTX 3060 de 12 GB, RTX 4060 de 8 GB y superiores; tambien en A100/H100 para entornos de investigacion con paralelismo de lotes.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. La model card tambien menciona compatibilidad con vLLM y las etiquetas mistral-common.
- Ajustes recomendados en los ejemplos: -ngl 99 (descarga completa a GPU) y -fa auto (Flash Attention automatico), con -c 8192 como contexto de ejemplo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Ministral-3-3B-Base-2512-i1-GGUF (este) | 3,43B en Hub / 3,85B segun model card | no disponible | IQ4_NL, IQ4_XS, IQ3_M | apache-2.0 | Hugging Face, Ollama, LM Studio, llama.cpp |
| ggufvault/Ministral-3-3B-Base-2512-GGUF | mismos que el base | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Hugging Face (referenciado por el autor) |
| mistralai/Ministral-3-3B-Base-2512 | 3,43B en Hub | no disponible | pesos originales | apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks para comparar el rendimiento efectivo frente a alternativas de la misma categoria (modelos de ~3B de parametros), por lo que la comparativa queda limitada a parametros, licencia y disponibilidad. Referencia adicional no disponible.

## Limitaciones y advertencias

- Modelo base sin alineacion instructiva: no esta optimizado para seguir instrucciones ni para conversacion natural. El usuario debe usar plantillas de prompt muy estructuradas o aplicar ajuste fino.
- Riesgo de alucinacion propio de modelos de 3B de parametros, agravado por cuantizaciones de 3 y 4 bits: IQ3_M sacrifica precision significativa respecto a los pesos originales.
- Idiomas declarados: en, fr, es, de, it, pt, nl, zh; no se garantiza calidad fuera de este conjunto.
- La model card etiqueta la arquitectura como Mistral3ForConditionalGeneration con etiqueta mistral3, pero no describe modos multimodales; el repositorio solo contiene pesos GGUF de texto y el comportamiento con entradas de imagen no esta documentado.
- La longitud de contexto del modelo base no aparece en la informacion proporcionada; los ejemplos usan 8192 tokens como valor de configuracion, no como limite del modelo.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se recomienda revisar las condiciones del modelo base mistralai/Ministral-3-3B-Base-2512.
- Los ejemplos de ejecucion mencionan compatibilidad con llama.cpp y vLLM; no se documenta soporte especifico para TensorRT-LLM ni para despliegue con safetensors (este repositorio no contiene el formato original).
- El repositorio tiene 0 likes y 1825 descargas en el momento de la redaccion: no hay validacion comunitaria extensa del resultado de las cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de cuantizaciones estandar K-Quants del mismo autor: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos directos:
  - IQ4_NL: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF/blob/main/Ministral-3-3B-Base-2512.i1-IQ4_NL.gguf
  - IQ4_XS: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF/blob/main/Ministral-3-3B-Base-2512.i1-IQ4_XS.gguf
  - IQ3_M: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF/blob/main/Ministral-3-3B-Base-2512.i1-IQ3_M.gguf
