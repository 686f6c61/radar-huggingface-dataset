# Mykel26/Ergo-mxfp8-respaldo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon (etiquetado en Hugging Face bajo el autor Mykel26) orientado a ingeniería de software y flujos de trabajo agénticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55 mil millones de parámetros activos, disenado para abordar tareas complejas y de larga duracion manteniendo velocidad y eficiencia de coste. Su ventana de contexto alcanza el millon de tokens.

El repositorio concreto que nos ocupa, `Mykel26/Ergo-mxfp8-respaldo`, es una cuantizacion en formato MXFP8 del checkpoint base `Amazon-FMR/Ergo-bf16`. El tamano del repositorio es de 1167,3 GB, coherente con la precision de 8 bits sobre los 1,14 billones de parametros. Su proposito es ofrecer una version de pesos reducida respecto al BF16 original (2,22 TB) para facilitar el despliegue en infraestructura propia con menor huella de memoria.

La relevancia del modelo radica en su enfoque especifico hacia tareas de ingenieria de software de horizonte largo y su disponibilidad tanto en Amazon Bedrock como en pesos abiertos para despliegue propio con SGLang y vLLM. La licencia es la Amazon Ergo Open Weight License, que impone condiciones particulares de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.139.373.801.216 (1,14 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (este repositorio); MXFP4 y BF16 disponibles en otros repositorios |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. La ventana de contexto de un millon de tokens esta pensada para tareas de ingenieria de software de horizonte largo, donde el modelo debe mantener el estado de repositorios completos o sesiones agénticas prolongadas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se menciona que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad en preparacion. El repositorio aqui descrito es una cuantizacion MXFP8 del checkpoint BF16, no un modelo entrenado de forma independiente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo, con resultados destacados en benchmarks como DeepSWE (74,2%) y FrontierSWE v2 (31,5%).
- Trabajo agéntico de horizonte largo: 46,2% en Terminal-Bench 4.0 y 20,5% en Ultra Long Horizon.
- Razonamiento multi-paso orientado a tareas de ingenieria y terminal.
- Calidad de codigo evaluada mediante rubrica (32,1 en Code Quality).
- Soporte de contexto extremadamente largo (hasta 1M tokens) para sesiones agénticas y repositorios completos.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan en la informacion disponible capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede ejecutar tareas de modificacion de codigo en repositorios reales mantenidendo el contexto completo gracias a su ventana de 1M tokens, lo que encaja con su rendimiento en FMR-Bench AI SWE.
- Automatizacion de tareas de terminal: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que operan shells y ejecutan comandos en entornos controlados.
- Refactorizacion y revision de codigo a gran escala: la ventana de contexto permite cargar modulos o repositorios enteros para analisis y reescritura coherente.
- Pipelines de integracion continua asistidos por IA: puede integrarse mediante vLLM o SGLang para generar parches y sugerencias en flujos de CI/CD.
- Tareas de ingenieria de larga duracion: su rendimiento en Ultra Long Horizon lo hace apto para agentes que mantienen estado durante sesiones prolongadas.
- Despliegue en infraestructura propia con requisitos de memoria reducidos: la version MXFP8 (1,17 TB) facilita el alojamiento frente al BF16 (2,22 TB) en clusters con GPUs de gran memoria.
- Evaluacion comparativa de modelos de codigo: util para investigadores que necesiten reproducir o comparar resultados en benchmarks de SWE agentico.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |

Ademas, la model card cita 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0, sin tabla comparativa detallada para estos tres. En cuanto a velocidad, se reportan mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en vista previa limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantizacion MXFP8 ocupa aproximadamente 1,17 TB en disco, por lo que la inferencia requiere agregados de memoria de ese orden; el BF16 requiere 2,22 TB y el MXFP4 unos 626 GB.
- No cabe en GPUs de consumo (RTX 4090, etc.); requiere clusters multi-GPU de clase centro de datos.
- GPUs recomendadas: A100, H100 y aceleradores de gran memoria en configuraciones multi-nodo; no se especifican configuraciones exactas en la informacion disponible.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; para inferencia o ajuste fino con Hugging Face Transformers se recomienda el checkpoint BF16.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se documentan cifras de throughput para despliegue propio.
- Precio en Bedrock (referencia): 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,14 B totales / 55 B activos | 1M | 65,4 | Amazon Ergo Open Weight License | Pesos abiertos (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no aparecen en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks de la model card.

## Limitaciones y advertencias

- Idioma: la model card solo declara soporte de ingles, lo que limita su uso en castellano u otros idiomas.
- Licencia restrictiva: la Amazon Ergo Open Weight License impone condiciones especificas; es necesario revisar el texto completo antes de cualquier uso comercial.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion en la informacion disponible; como todo modelo generativo, puede producir codigo o afirmaciones incorrectas.
- Sesgos: no se detallan sesgos conocidos en la model card; el informe de seguridad de Amazon esta pendiente de publicacion.
- Requisitos de hardware extremos: incluso en MXFP8 el modelo exige agregados de memoria del orden de terabytes, lo que descarta su uso en equipos de consumo.
- Este repositorio concreto es una cuantizacion de respaldo de un tercero (Mykel26), no el checkpoint oficial de Amazon; conviene verificar su integridad frente a `Amazon-FMR/Ergo-mxfp8`.
- No se documentan capacidades multimodales ni de audio.
- El rendimiento en tareas fuera del dominio de ingenieria de software no esta evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mykel26/Ergo-mxfp8-respaldo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Tarjeta en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
