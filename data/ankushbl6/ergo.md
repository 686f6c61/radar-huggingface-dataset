# Ankushbl6/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el identificador Amazon-FMR) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, junto con una ventana de contexto de 1 millon de tokens, lo que lo situa en la categoria de modelos frontera para tareas de larga duracion.

El modelo esta disenado para resolver tareas complejas y prolongadas manteniendo un equilibrio entre velocidad y coste. Segun la model card, alcanza mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo turbo que llega a 2.200 tokens por segundo en vista previa limitada. Se distribuye bajo la licencia amazon-ergo-open-weight-license y esta disponible en precisiones MXFP4, MXFP8 y BF16.

La relevancia actual del modelo radica en su especializacion en coding agentico y su integracion inmediata en SGLang y vLLM, ademas de su disponibilidad gestionada en Amazon Bedrock con precios publicados. La ficha que sigue corresponde a la publicacion de Ankushbl6 en Hugging Face, que es una cuantizacion de 8 bits (mxfp4) del modelo base Amazon-FMR/Ergo-bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 598.207.921.920 (~598,2 mil millones segun safetensors; la model card declara 1,1 billones) |
| Parametros activos | 55.000 millones (segun model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (8-bit, este repo), MXFP8, BF16 en los repos oficiales |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (compatible con transformers) |

Nota: existe una discrepancia entre el recuento de parametros de safetensors del repo (598,2 mil millones) y la cifra declarada en la model card (1,1 billones). Se reflejan ambos datos sin resolver la discrepancia.

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 55.000 millones de parametros activos por token y una ventana de contexto de 1 millon de tokens. La model card no detalla el numero de capas, la configuracion de atencion ni el mecanismo de enrutamiento de expertos. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La informacion disponible indica que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad anunciado pero no publicado en el momento de la ficha. La innovacion tecnica destacada es su orientacion a tareas de horizonte largo (Ultra Long Horizon) y su rendimiento en benchmarks de ingenieria de software, junto con el modo turbo de inferencia en Bedrock. No se detallan innovaciones arquitectonicas especificas como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de coding, parcheo de repositorios y tareas de terminal (Terminal-Bench 4.0).
- Razonamiento agentico multi-paso y tareas de horizonte largo (Ultra Long Horizon).
- Soporte de contexto extremadamente largo (1M tokens) para repositorios y sesiones prolongadas.
- Capacidad de tool calling / function calling: no confirmada explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo turbo de inferencia (2.200 tokens/s) en vista previa limitada en Bedrock.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de parcheo y resolucion de issues en repositorios reales, con un 74,2% en DeepSWE y 31,5% en FrontierSWE v2, lo que lo hace adecuado para pipelines de CI/CD asistidos por IA.
- Automatizacion de terminal y operaciones: con un 46,2% en Terminal-Bench 4.0, puede gestionar sesiones de shell multi-paso para tareas de DevOps y diagnostico.
- Refactorizacion de codebases grandes: la ventana de 1M tokens permite cargar repositorios completos o grandes porciones de ellos en una sola sesion para analisis y modificacion coherente.
- Revision de codigo y control de calidad: su puntuacion de 32,1 en Code Quality (rubric score) lo hace util para revisiones automatizadas con criterios de estilo y mantenibilidad.
- Tareas de larga duracion con multiples pasos: el 20,5% en Ultra Long Horizon indica capacidad para mantener coherencia en flujos agenticos extendidos, util en automatizacion de back-office tecnico.
- Despliegue gestionado en produccion: disponible en Amazon Bedrock a 1 USD por millon de tokens de entrada y 3 USD por millon de salida, con retencion cero de datos, adecuado para empresas que requieren cumplimiento y no quieren gestionar infraestructura.
- Inferencia autoalojada de alto rendimiento: soportado por SGLang y vLLM desde el primer dia, permite integrar el modelo en stacks propios con precisiones MXFP4/MXFP8/BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indique):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE (pass@1) | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 (pass@1) | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo MXFP4 ocupa 626 GB de descarga; el MXFP8, 1,17 TB; el BF16, 2,22 TB. La inferencia requiere memoria agregada equivalente al tamano del checkpoint mas overhead.
- GPU recomendadas: no se especifican en la informacion disponible. Por el volumen de pesos, se requiere un cluster multi-GPU de alta gama (tipo A100/H100) o instancias con memoria agregada suficiente.
- No cabe en GPU de consumo (RTX 4090 u similares) en ninguna de las precisiones publicadas.
- Opciones de despliegue: SGLang y vLLM (soporte oficial desde el primer dia); Amazon Bedrock como servicio gestionado. No se confirma soporte de llama.cpp ni Ollama.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo turbo a 2.200 tokens/s en vista previa limitada. No se publican cifras de latencia para despliegue autoalojado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | DeepSWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 74,2 | amazon-ergo-open-weight-license | Bedrock, HF, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues confirmadas.
- Riesgo de alucinacion inherente a los modelos generativos; no se publican tasas de error en la informacion disponible.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; deben revisarse sus terminos para uso comercial antes de desplegar en produccion.
- Existe una discrepancia no resuelta entre los parametros declarados en la model card (1,1 billones) y los del checkpoint safetensors (598,2 mil millones); conviene verificar la configuracion real antes de planificar infraestructura.
- El repo corresponde a una cuantizacion MXFP4 de 8 bits del modelo base; puede haber degradacion de calidad respecto al BF16 original.
- El informe de seguridad (Ergo Frontier Model Safety Report) esta anunciado pero no publicado, por lo que no se dispone de evaluaciones de sesgo detalladas.
- El modo turbo de 2.200 tokens/s esta en vista previa limitada y su precio no se ha anunciado.
- No se confirma soporte de tool calling ni de agentes con protocolos estandarizados mas alla de lo descrito en benchmarks.

## Enlaces

- Repositorio Hugging Face (cuantizacion MXFP4): https://huggingface.co/Ankushbl6/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repo oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Repo oficial MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
