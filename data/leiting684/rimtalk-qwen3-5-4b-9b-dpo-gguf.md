# leiting684/RimTalk-Qwen3.5-4B-9B-DPO-GGUF

## Resumen

RimTalk Qwen3.5 4B-9B DPO-GGUF es una coleccion de ajustes fine-tuning (SFT + DPO) de los modelos Qwen3.5-4B y Qwen3.5-9B, publicada por el usuario leiting684, orientada al rol por turnos en chino simplificado para el mod RimTalk v1.4.7 del videojuego RimWorld. Parte de una base "Uncensored HauhauCS Aggressive" y aplica un LoRA sobre la capa de lenguaje, dejando congelado el modulo visual (`model.visual`).

El objetivo concreto es mejorar la estabilidad de formato JSONL en modelos locales pequenos y reducir vicios de generacion como las descripciones entre parentesis, las frases hechas de novela web y los cierres moralizantes. Se distribuye en cuatro cuantizaciones GGUF (Q6_K, Q4_K_M para el 4B; IQ4_XS y Q4_K_M para el 9B), junto con los adaptadores LoRA y los Modelfile de Ollama y presets de RimTalk.

Es relevante ahora porque demuestra un flujo completo de entrenamiento (datos, SFT con enmascarado de ultimo turno, DPO con politica de referencia precalculada) y evaluacion (28 preguntas de conjunto dorado aislado) reproducible y ejecutable en GPU de consumo de 6 a 8 GB, un perfil poco cubierto por las fichas de modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste LoRA sobre la capa de lenguaje con `model.visual` congelado |
| Parametros totales | Dos variantes: 4B y 9B (segun denominacion del autor; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la configuracion recomendada de Ollama usa `num_ctx=4096` |
| Tipos de cuantizacion | GGUF `Q6_K`, `Q4_K_M` (4B); `Q4_K_M` e `IQ4_XS` con `imatrix` (9B) |
| Idiomas soportados | Chino simplificado (`zh`) |
| Licencia | Apache 2.0 para los pesos (sujeta a la licencia original de Qwen3.5 y del modelo base); scripts y presets bajo MIT |
| Formato de pesos | GGUF, safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

Arquitectura transformer de la familia Qwen3.5 con la torre visual congelada durante el ajuste. El entrenamiento se divide en dos fases. La SFT usa 854 muestras de entrenamiento y 46 de validacion, con una particion por componentes conexas al 95 %/5 % que evita fugas de datos; la funcion de perdida (entropia cruzada) se calcula unicamente sobre la capa LoRA del lenguaje y sobre el JSONL objetivo de la ultima vuelta mas el token `<|im_end|>` (enmascarado de ultimo turno). El punto de control elegido es `ep1.51` (`checkpoint-81`), es decir, 1,51 epocas.

La fase DPO utiliza 287 pares de preferencia de entrenamiento y 13 de validacion, con proporciones de parentesis del 11,71 % en las respuestas elegidas frente al 43,73 % en las rechazadas. La optimizacion se implementa en PyTorch puro con `logprobs` de la politica de referencia SFT precalculados, beta = 0,1, tasa de aprendizaje 5e-6 para el 4B y 3e-6 para el 9B, garantizando que la politica de referencia coincida con la SFT. Las cuantizaciones `IQ4_XS` se generan con una matriz de importancia calibrada con corpus del propio dominio RimTalk.

## Capacidades

- Generacion de texto conversacional en chino simplificado con salida estructurada en JSONL, optimizada para el formato que espera RimTalk v1.4.7.
- Rol por turnos y consistencia de personaje en conversaciones multirronda, con control de la proporcion de descripciones entre parentesis.
- Reduccion de salidas no deseadas: frases hechas de novela web y cierres moralizantes o didacticos.
- Ajuste especifico a 89 razas de DLC y mods populares mediante presets de inyeccion dinamica (versiones reducidas para 4B/9B y version completa para modelos mayores).
- Interfaz conversacional compatible con endpoints estilo OpenAI a traves de Ollama.
- No soporta de forma fiable razonamiento complejo, programacion ni matematicas; el autor recomienda desactivar el modo de pensamiento (etiquetas think) mediante `reasoning_effort="none"`.
- Capacidades multimodales: no disponibles en el ajuste (torre visual congelada, sin evaluacion reportada).

## Casos de uso

- Personajes de colonos en RimWorld con RimTalk v1.4.7: el modelo genera el JSONL de dialogo que consume el mod, con la tasa de acierto de formato medida (92,9 % en 4B Q6_K y 96,4 % en 9B Q4_K_M sobre 28 preguntas).
- Ejecucion local sin conexion en portatil con GPU de 6 GB: el 4B Q4_K_M ocupa 2,98 GB de VRAM al 100 % en GPU y produce 2,08 s por segmento de dialogo, adecuado para jugar sin coste de API.
- Prototipado rapido de mods de rol conversacional: los adaptadores LoRA permiten reexportar otras cuantizaciones o reentrenar sobre nuevos dialogos con el script de reproducibilidad publicado.
- Evaluacion de tecnicas de DPO en modelos pequenos: el repositorio incluye codigo, pares de preferencia y la implementacion de referencia precalculada, util como caso de estudio reproducible.
- Investigacion sobre control estilistico (formato y verbosidad) mediante DPO en idiomas no ingleses, con metricas objetivas como la proporcion de parentesis.
- Integracion en pipelines de Ollama mediante los Modelfile incluidos, con parametros de muestreo fijados (temperature 0,72, top_p 0,90, min_p 0,05, repeat_penalty 1,10, num_ctx 4096).

## Benchmarks y rendimiento

Evaluacion propia del autor sobre un conjunto dorado aislado de 28 preguntas, un solo seed (`seed=2718`), en un portatil con RTX 3060 6 GB y Ollama:

| Cuantizacion | Tamano | VRAM usada | GPU | Tiempo medio | Tasa de exito estricta |
|---|---|---|---|---|---|
| 4B DPO `Q6_K` | 3,23 GB | 3,67 GB | 100 % | 2,32 s/segmento | 92,9 % (26/28) |
| 4B DPO `Q4_K_M` | 2,55 GB | 2,98 GB | 100 % | 2,08 s/segmento | 92,9 % (26/28) |
| 9B DPO `IQ4_XS` | 4,90 GB | 4,18 GB | 76 % | 4,49 s/segmento | 78,6 % (22/28) |
| 9B DPO `Q4_K_M` | 5,29 GB | 4,94 GB | 71 % | 7,08 s/segmento | 96,4 % (27/28) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,98 GB (4B Q4_K_M), 3,67 GB (4B Q6_K), 4,18 GB (9B IQ4_XS) y 4,94 GB (9B Q4_K_M), medidos en Ollama.
- GPU recomendadas: el autor recomienda 6 GB para el 4B como uso diario y 8 GB o mas para el 9B Q4_K_M, que es la opcion de mayor calidad.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 Laptop 6 GB (verificado), GTX 1660/RTX 2060 con 6 GB o superiores; las variantes de 4 GB requieren las cuantizaciones Q4_K_M del 4B o IQ4_XS del 9B.
- Despliegue: Ollama con los Modelfile incluidos (metodo documentado), o llama.cpp/otros runners compatibles con GGUF; el ajuste de contexto recomendado es 4096.
- Latencia y throughput: 2,08 a 2,32 s por segmento de dialogo en 4B y 4,49 a 7,08 s en 9B sobre RTX 3060 Laptop 6 GB.
- Requisito operativo: desactivar el modo de pensamiento de Qwen3.5 (`reasoning_effort="none"`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RimTalk Qwen3.5 4B DPO | 4B | no disponible (uso a 4096) | 92,9 % en 28 preguntas, 2,08-2,32 s/segmento | Apache 2.0 | Hugging Face y ModelScope |
| RimTalk Qwen3.5 9B DPO | 9B | no disponible (uso a 4096) | 96,4 % en 28 preguntas, 4,49-7,08 s/segmento | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Hugging Face |

Nota: la comparativa se limita a la base declarada porque no hay datos de modelos de rol comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido al dominio: disenado exclusivamente para dialogo en chino simplificado de RimTalk; el propio autor lo desaconseja para programacion, matematicas o razonamiento complejo.
- Calidad de redaccion y logica multirronda objetivamente inferior a los modelos frontera de la nube.
- El 4B presenta derivas ocasionales de persona y de detalles; el 9B IQ4_XS puede exceder el limite de turno y llegar hasta 9 lineas.
- Requiere desactivar el modo de pensamiento de Qwen3.5; si se deja activo, la salida pierde el formato JSONL esperado.
- Riesgo de alucinacion y de contenidos inapropiados no evaluado por el autor; la base es una variante "Uncensored", sin filtros de seguridad documentados.
- La tasa de exito reportada (92,9 % y 96,4 %) proviene de solo 28 preguntas con un unico seed, por lo que la varianza no esta caracterizada.
- Licencia Apache 2.0 en los pesos, sujeta ademas a las condiciones originales de Qwen3.5 y del modelo base; los scripts son MIT.
- El recuento de descargas y likes en el momento de la ficha es 0, lo que limita la evidencia externa de uso en produccion.
- No hay documentacion sobre sesgos linguisticos ni sobre comportamiento fuera del dominio del rol.

## Enlaces

- Hugging Face: https://huggingface.co/leiting684/RimTalk-Qwen3.5-4B-9B-DPO-GGUF
- Dataset de entrenamiento y preferencias V3: https://huggingface.co/datasets/leiting684/rimtalk-chinese-roleplay-v3
- Repositorio de codigo, presets y script de reproduccion: https://github.com/leiting684/rimtalk-dataset-foundry
- Espejo en ModelScope: https://modelscope.cn/models/leiting684/RimTalk-Qwen3.5-4B-9B-DPO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B y https://huggingface.co/Qwen/Qwen3.5-9B
