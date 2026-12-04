# CrabMeatPot/Hy-MT3-1.8B-4bit-DWQ-mlx

## Resumen

Hy-MT3-1.8B-4bit-DWQ-mlx es una cuantizacion en 4 bits del modelo de traduccion tencent/Hy-MT3-1.8B, desarrollada por el usuario CrabMeatPot y publicada en Hugging Face. El modelo base es un transformer denso de la familia Hunyuan (arquitectura hunyuan_v1_dense) con 1.791.080.448 parametros, especializado en traduccion automatica. Esta version concreta aplica cuantizacion de pesos destilada (DWQ, distilled weight quantization) sobre una conversion estandar de 4 bits realizada con mlx-lm 0.32.2, con el objetivo de acercar la distribucion de salida del modelo cuantizado a la del modelo original en bf16.

La relevancia de esta ficha es practica: demuestra que una cuantizacion bien calibrada puede recuperar buena parte de la calidad perdida por la compresion sin aumentar el tamano ni reducir la velocidad. Segun la model card, el modelo ocupa aproximadamente 1,0 GB, alcanza unos 85 tokens por segundo y un pico de memoria de 1,7 GB en un Mac con chip M5, lo que lo hace desplegable en hardware de consumo Apple Silicon.

El modelo esta pensado para traduccion, en particular de japones y coreano a chino tradicional, y fue creado para la aplicacion lectora Yidu. La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, affine, con DWQ |
| Idiomas soportados | no disponibles (evaluado en japones y coreano hacia chino tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B emplea la arquitectura hunyuan_v1_dense, un transformer denso de aproximadamente 1.800 millones de parametros orientado a traduccion automatica. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

La innovacion de esta version concreta reside en el proceso de cuantizacion. Primero se realizo una conversion estandar a 4 bits (group size 64, affine) con mlx-lm 0.32.2 y, a continuacion, se aplico DWQ: el modelo en bf16 actua como profesor y se ajustan las escalas y los sesgos del estudiante de 4 bits para que su distribucion de salida coincida con la del profesor. La calibracion uso 224 muestras de chat en el formato de prompt oficial de traduccion del modelo, con pasajes de novelas web japonesas de capitulos publicos de Kakuyomu de hasta 400 caracteres cada uno y una longitud maxima de secuencia de 1024. La perdida de validacion (KL respecto al profesor bf16) termino en 0,068. El resultado mantiene el mismo tamano, formato y velocidad que una conversion simple a 4 bits, pero con mayor fidelidad al modelo original.

## Capacidades

- Traduccion automatica, con evaluacion especifica de japones y coreano hacia chino tradicional.
- Generacion de texto en el formato de prompt de traduccion oficial del modelo base.
- Inferencia optimizada para MLX sobre Apple Silicon.
- Ejecucion local con un pico de memoria de aproximadamente 1,7 GB.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de novelas web japonesas a chino tradicional: el modelo fue calibrado precisamente con pasajes de Kakuyomu y evaluado con textos de Re:Zero, por lo que encaja en la traduccion de ficcion seriada con vocabulario y estilo narrativo.
- Traduccion de literatura coreana a chino tradicional: la evaluacion incluye un relato corto de 1924, lo que indica utilidad para textos literarios clasicos.
- Integracion en aplicaciones de lectura (como Yidu): el modelo cabe en 1,7 GB de memoria y genera a unos 85 tok/s en un M5, adecuado para traduccion bajo demanda dentro de un lector.
- Traduccion local en portatiles Apple Silicon: al ejecutarse con MLX y ocupar 1,0 GB, permite traduccion sin conexion en equipos de consumo.
- Procesamiento por lotes de capitulos: con contexto de hasta 1024 tokens por secuencia en la calibracion, sirve para traducir fragmentos de hasta unos 400 caracteres de forma fiable.
- Prototipado de pipelines de traduccion: al ser Apache-2.0 y de tamano reducido, es util para experimentar con cuantizacion DWQ y comparar calidad frente a conversiones simples.

## Benchmarks y rendimiento

La model card presenta una evaluacion con chrF frente a las propias traducciones del modelo bf16 sobre 26 pasajes reservados de aproximadamente 1000 caracteres cada uno, con decodificacion greedy en Mac:

| Modelo | ja (Re:Zero) | ja (Kakuyomu) | ko (relato de 1924) |
|---|---|---|---|
| 4 bits simple | 44,5 | 55,7 | 34,9 |
| 4 bits DWQ (este) | 50,9 | 61,2 | 37,8 |
| 3 bits simple | 17,3 | 23,1 | 7,5 |
| 3 bits DWQ | 27,2 | 35,2 | 18,5 |

La velocidad de generacion y el pico de memoria son identicos a los de una conversion simple a 4 bits: aproximadamente 85 tok/s y 1,7 GB de pico en un Mac con M5. El propio autor advierte que el conjunto de prueba es pequeno y que los datos de calibracion son solo de japones. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,7 GB de pico en inferencia (dato medido en un M5).
- Tamano del repositorio: 1,0 GB de pesos.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4, M5) mediante MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 85 tok/s en un M5 con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (chrF ja Kakuyomu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-4bit-DWQ-mlx (este) | 1,79 B | no disponible | 61,2 | Apache-2.0 | Hugging Face, MLX |
| Hy-MT3-1.8B 4 bits simple | 1,79 B | no disponible | 55,7 | Apache-2.0 | Hugging Face, MLX |
| Hy-MT3-1.8B bf16 (base) | 1,79 B | no disponible | referencia (profesor) | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de traduccion de tamano similar.

## Limitaciones y advertencias

- El conjunto de evaluacion es pequeno (26 pasajes) y los datos de calibracion son exclusivamente de japones, por lo que el rendimiento en otros pares de idiomas esta menos validado.
- La evaluacion mide chrF frente a las traducciones del propio modelo bf16, no frente a referencias humanas, lo que puede favorecer al modelo destilado.
- Solo se documenta soporte para MLX; no hay pesos en GGUF ni compatibilidad con ecosistemas CUDA.
- No se documentan sesgos especificos, pero al ser una cuantizacion de un modelo de traduccion puede arrastrar los sesgos del modelo base.
- Riesgo de alucinacion y de omisiones en textos largos: la calibracion uso secuencias de hasta 1024 tokens y pasajes de hasta 400 caracteres.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/Hy-MT3-1.8B.
- El modelo fue creado para una aplicacion concreta (Yidu) y tiene un uso muy limitado en Hugging Face (32 descargas, 0 likes), por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrabMeatPot/Hy-MT3-1.8B-4bit-DWQ-mlx
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
