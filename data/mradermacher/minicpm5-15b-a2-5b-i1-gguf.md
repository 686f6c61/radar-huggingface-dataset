# mradermacher/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por OpenBMB, con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token. Esta pensado para despliegue en dispositivo y entornos de borde (edge-ai), combinando una huella de computo reducida con capacidades de contexto largo y tool calling. La version aqui descrita es una cuantizacion comunitaria en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo se distribuye bajo licencia Apache 2.0 y esta entrenado principalmente en ingles y chino, segun los metadatos de la model card. La relevancia actual radica en la combinacion de arquitectura MoE con un ratio de activacion bajo (2.5B de 15B), lo que reduce el coste de inferencia manteniendo la capacidad representacional de un modelo de mayor tamano.

Esta ficha cubre la cuantizacion i1-GGUF (quants ponderados con imatrix), que incluye 24 variantes desde IQ1_S (3,3 GB) hasta Q6_K (12,4 GB), lo que la hace accesible a GPUs de consumo con 8-16 GB de VRAM y a CPU con suficiente RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (aprox., segun nombre del modelo) |
| Longitud de contexto | no disponible (la model card solo indica la etiqueta long-context) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | ingles (en) y chino (zh), segun metadatos de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts, en el que cada token activa aproximadamente 2.500 millones de parametros de un total de 15.000 millones. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, el mecanismo de routing ni la configuracion exacta de capas y atencion.

El entrenamiento se apoya en un conjunto de datasets publicos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y de RL sugiere fases de ajuste supervisado y de aprendizaje por refuerzo, aunque no se especifican el numero de tokens, la composicion exacta ni los hiperparametros. La cuantizacion i1 emplea un fichero imatrix (0,3 GB) para ponderar la cuantizacion de los tensores.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas, apoyado por el dataset UltraData-Math.
- Generacion de codigo, apoyado por UltraData-Code.
- Tool calling y function calling, segun la etiqueta tool-calling y el dataset UltraData-SFT-Agent-2609.
- Soporte para agentes y razonamiento multi-paso, segun el dataset de agente y de RL.
- Contexto largo, segun la etiqueta long-context (longitud exacta no disponible).
- Orientado a despliegue en dispositivo y borde (on-device, edge-ai).
- No se indica soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo: con cuantizaciones de 8-9 GB (IQ4_XS, Q4_K_M) el modelo puede ejecutarse en una GPU de consumo de 12-16 GB o en CPU con RAM suficiente, ofreciendo un asistente local sin dependencia de la nube.
- Automatizacion de agentes con tool calling: el modelo puede integrarse en pipelines de agentes que invocan APIs y herramientas, gracias al entrenamiento sobre UltraData-SFT-Agent-2609.
- Generacion de codigo en entornos con recursos limitados: la variante Q4_K_M (9,2 GB) permite autocompletado y generacion de codigo en estaciones de trabajo sin GPU de datacenter.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas paso a paso, apoyado por el dataset UltraData-Math.
- Procesamiento de documentos largos: la etiqueta long-context sugiere uso en resumen y extraccion sobre documentos extensos, aunque la longitud exacta debe verificarse en el modelo base.
- Despliegue en edge-ai: por su bajo numero de parametros activos (2,5B), es adecuado para dispositivos con recursos acotados donde un modelo denso de 15B no cabria.
- Traduccion y atencion bilingue ingles-chino: los dos idiomas soportados cubren casos de soporte y localizacion entre ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~3,3 GB; IQ2_M ~5,1 GB; IQ3_M ~6,8 GB; IQ4_XS ~8,2 GB; Q4_K_M ~9,2 GB; Q5_K_M ~10,8 GB; Q6_K ~12,4 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB para cuantizaciones medias y altas; A100/H100 para el modelo base sin cuantizar o contextos muy largos.
- Cabe en GPU de consumo: si, desde 8 GB con IQ3/IQ4 y desde 12-16 GB con Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15,0B | ~2,5B | no disponible | Apache 2.0 | GGUF, safetensors |
| Modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan la calidad de forma notable, segun las propias notas del cuantizador.
- Longitud de contexto no confirmada en la informacion disponible; verificar en el modelo base antes de usarlo en produccion con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets empleados.
- La cuantizacion es una contribucion de la comunidad (mradermacher), no oficial de OpenBMB; los resultados pueden diferir del modelo original.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Cuantizacion i1-GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
