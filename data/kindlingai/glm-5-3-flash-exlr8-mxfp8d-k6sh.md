# kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh

## Resumen

GLM-5.3-Flash exlr8 (MXFP8 Dense + K6 Shared) es una cuantizacion del modelo multimodal GLM-5.3-Flash-BF16 de zai-org, publicada por kindlingai bajo licencia MIT. Se trata de una variante comprimida de un modelo MoE (mixture of experts) con capacidad de entrada imagen-texto y salida de texto, orientada a despliegue en hardware de gama alta con memoria limitada.

La publicacion emplea el formato propietario exlr8/exl3 y el runtime `tesserax` del proyecto Tessera, con manifiestos que permiten seleccionar distintos niveles de compresion (bit248, bit349, etc.) segun el presupuesto de memoria disponible. El repositorio ocupa 363,4 GB e incluye pesos cuantizados en MXFP8 para las capas densas y un esquema K6 compartido para los expertos.

Es relevante porque permite ejecutar un modelo de la familia GLM-5.3 en equipos con 128 GB de memoria unificada (Mac Studio, DGX Spark) o en configuraciones de doble GPU profesional (2x RTX PRO 6000), algo inviable con los pesos BF16 originales. El autor indica que este repositorio queda como legado y recomienda migrar al repositorio unificado `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal imagen-texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 / exl3 (MXFP8 dense + K6 shared); manifiestos bit248, bit349, bit370, k4-k6sh |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | formato propietario exlr8/exl3 gestionado por `tesserax` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es `zai-org/GLM-5.3-Flash-BF16`, un modelo de arquitectura MoE con pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. La model card no detalla el numero de expertos, la dimension de las capas ni el volumen de tokens de entrenamiento del modelo original.

La innovacion de esta publicacion es el esquema de cuantizacion exlr8: las capas densas se almacenan en MXFP8 (formato de punto flotante de 8 bits con escalado por bloque) y los expertos emplean un esquema K6 compartido (shared). El autor reporta metricas de divergencia KL frente al modelo BF16 de referencia para cada manifiesto: bit248 obtiene KL de 0,16886 en 32x2048 y 0,16505 en 64x2048; bit349 obtiene 0,06992; k4-k6sh obtiene 0,05002. A mayor huella de memoria, menor divergencia respecto al modelo original. No se documenta si el modelo base recibio RLHF, DPO u otro tipo de ajuste.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base GLM-5.3-Flash, aunque la model card no las detalla explicitamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en Mac Studio de 128 GB: el manifiesto bit248 ocupa 103,40 GB y permite ejecutar el modelo completo en memoria unificada, ideal para prototipos locales de asistente multimodal sin depender de la nube.
- Despliegue en DGX Spark: el mismo manifiesto bit248 encaja en una unica unidad DGX Spark, habilitando inferencia de un MoE multimodal en un equipo de escritorio.
- Servicio de analisis de imagenes en produccion: el pipeline image-text-to-text permite construir APIs de descripcion de imagenes, extraccion de informacion de documentos escaneados o moderacion visual, con la ventaja de correr en hardware propio.
- Configuracion de doble GPU profesional: el manifiesto bit349 (142,10 GB) esta pensado para 2x RTX PRO 6000 (192 GB), adecuado para entornos de investigacion que necesitan menor divergencia respecto al BF16 (KL 0,06992).
- Evaluacion comparativa de cuantizaciones: los distintos manifiestos con metricas KL publicadas permiten estudiar el compromiso entre huella de memoria y fidelidad al modelo original, util en investigacion sobre cuantizacion de MoE.
- Integracion en pipelines con runtime tesserax: los comandos documentados (`tesserax fetch`, `tesserax serve --kv-dtype fp8`) permiten automatizar el despliegue en infraestructura propia con cache KV en fp8 para reducir memoria.
- Chat multimodal de contexto conversacional: el tag `conversational` indica uso previsto en dialogos multi-turno con imagenes, aplicable a asistentes de soporte tecnico que reciben capturas de pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de divergencia KL respecto al modelo BF16:

| Manifiesto | Huella | KL 32x2048 | KL 64x2048 | Hardware objetivo |
|---|---:|---:|---:|---|
| bit248 | 103,40 GB | 0,16886 | 0,16505 | 128 GB Mac Studio / 1x DGX Spark |
| bit349 | 142,10 GB | 0,06992 | no disponible | 2x RTX PRO 6000 (192 GB) |
| bit248-opt-joint-k6sh | 103,40 GB | 0,18014 | no disponible | 128 GB Mac Studio / 1x DGX Spark |
| bit349-opt-joint-k6sh | 142,10 GB | 0,07357 | no disponible | 2x RTX PRO 6000 |
| bit370-opt-joint-k6sh | 149,42 GB | 0,06402 | no disponible | 2x RTX PRO 6000 |
| k4-k6sh | 161,42 GB | 0,05002 | no disponible | 2x RTX PRO 6000 |

## Requisitos de hardware

- VRAM/memoria por manifiesto: bit248 requiere 103,40 GB (105,38 GB con `tesserax size`); bit349 requiere 142,10 GB (144,07 GB); bit370 requiere 149,42 GB; k4-k6sh requiere 161,42 GB.
- GPU recomendadas: 2x RTX PRO 6000 (192 GB) para bit349 y superiores; DGX Spark (1 unidad) o Mac Studio de 128 GB para bit248.
- Cabe en GPU de consumo: no, el modelo mas pequeno ocupa mas de 100 GB, por lo que no entra en RTX 4090 (24 GB) ni en GPUs consumer convencionales.
- Opciones de despliegue: runtime `tesserax` (proyecto Tessera) con `tesserax fetch` y `tesserax serve --kv-dtype fp8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash exlr8 (este) | no disponible (MoE) | no disponible | MIT | exlr8/exl3 (tesserax) | Cuantizacion MXFP8 + K6 shared; 103-161 GB segun manifiesto |
| zai-org/GLM-5.3-Flash-BF16 | no disponible (MoE) | no disponible | no disponible | BF16 | Modelo base sin cuantizar; requiere mas memoria |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Repositorio legado: el autor recomienda usar el repositorio unificado `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` (rama `v0.3-mul1`) para despliegues nuevos con `tesserax >= 52cb1f09`; este repositorio solo mantiene compatibilidad con `tesserax` v0.7.0.
- Formato propietario: los pesos no estan en safetensors ni GGUF, por lo que no son utilizables con herramientas estandar (vLLM, llama.cpp, Ollama, TGI). Requieren el runtime `tesserax`.
- Divergencia respecto al BF16: los manifiestos mas comprimidos presentan mayor KL (bit248: 0,16886 frente a k4-k6sh: 0,05002), lo que implica perdida de fidelidad medible en la salida.
- Sin datos de benchmarks de tarea: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento real en tareas concretas no esta verificado.
- Idiomas no declarados: la model card no especifica que idiomas soporta el modelo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion de un modelo base, hereda los sesgos y riesgos del original, que tampoco se detallan.
- Licencia MIT: permite uso comercial, pero la model card no incluye clausulas adicionales sobre responsabilidad ni uso aceptable mas alla de la licencia del modelo base.
- Memoria minima elevada: incluso el manifiesto mas pequeno (103,40 GB) exige hardware de gama alta; no es desplegable en equipos de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh
- Repositorio unificado recomendado: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4/tree/v0.3-mul1
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Repositorio Tessera (runtime tesserax): https://github.com/kindlingai/tessera
- Issue de referencia en Tessera: https://github.com/kindlingai/tessera/issues/3006
