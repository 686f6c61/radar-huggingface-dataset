# dadu/cardiac-chat-16-webgpu

## Resumen

Tony 1 (Think Organically, NaturallY) es un modelo de lenguaje bilingue (ingles y aleman) de 294,55 millones de parametros con arquitectura de red neuronal de impulsos (spiking neural network, SNN) dispersa, desarrollado por LoseyLabs. La version publicada en Hugging Face bajo el identificador `dadu/cardiac-chat-16-webgpu` es la release optimizada para WebGPU, pensada para ejecutarse integramente en el navegador del usuario sin servidor.

Su rasgo diferencial es el metodo de entrenamiento: no utiliza retropropagacion extremo a extremo, ni BPTT (backpropagation through time), ni diferenciacion automatica. En su lugar emplea asignacion local de credito por bloques, con cuatro bloques desacoplados de dos capas cada uno, donde ningun gradiente cruza entre bloques. El modelo se entreno desde cero sobre aproximadamente 2.000 millones de tokens y alcanza un BPB de 0,977 y una perplejidad geometrica de 13,00 en el paso 122.000 del entrenamiento.

La relevancia de esta ficha radica en que documenta una propuesta poco habitual: un LM de ~295M con dinamica de impulsos, cuantizacion INT4/INT8 orientada a WebGPU y despliegue local en navegador. Es un artefacto de investigacion con licencia MIT, sin descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spiking neural network (SNN) dispersa por bloques, 4 bloques desacoplados de 2 capas; atencion causal RoPE Half-Induction; capa 0 LIF recurrente block-diagonal con adaptacion de frecuencia de disparo |
| Parametros totales | 294,55 M (L = 8, D = 1536, H = 12, n_sp = 4608, V = 12.288) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuerpo: INT4 asimetrico grupo 64 (`q4_g64`, 9 x uint32 por 64 pesos, cabecera fp16 scale/min + 8 palabras de nibbles); embeddings y LM head: INT8 asimetrico grupo 64 (`q8_g64`); tensores recurrentes y 1D: FP16/FP32 |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | MIT |
| Formato de pesos | Shards compatibles con navegador (9 shards de ~21-24 MB, ~188 MB total); cuantizacion WebGPU INT4/INT8 |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques desacoplados de dos capas, con L = 8 capas efectivas, dimension de modelo D = 1536, 12 cabezas de atencion y vocabulario de 12.288 tokens. La capa 0 ejecuta una capa recurrente leaky integrate-and-fire (LIF) block-diagonal de dimensiones 16 x 288 x 288 con adaptacion de frecuencia de disparo. Las capas 1 a 7 emplean compuertas de impulso multiplicativas con una dispersidad aproximada del 70 %, estabilizadas mediante umbrales homeostaticos (`bh`) que mantienen un 0,0 % de neuronas muertas. La atencion es causal con RoPE Half-Induction: las cabezas 0 a 5 indexan claves del token anterior y las cabezas 6 a 11 indexan claves del token actual.

El entrenamiento prescinde de retropropagacion extremo a extremo, BPTT y autodiff. Cada bloque de dos capas calcula internamente su propio gradiente local mediante asignacion analitica de credito, sin que ningun gradiente cruce entre bloques y con un 0 % de BPTT a traves del tiempo. Las salidas intermedias de cada bloque se proyectan directamente a traves de la cabeza de salida compartida con una mezcla de 0,45 x local + 0,55 x broadcast de capa superior. El checkpoint reportado corresponde al paso 122.000, tras aproximadamente 2.000 millones de tokens, con BPB de 0,977, perplejidad geometrica de 13,00 y 0,0 % de neuronas muertas. No se especifica en la informacion disponible la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles y aleman.
- Modelado de lenguaje con dinamica de impulsos (spiking) y compuertas multiplicativas dispersas.
- Razonamiento a traves de bloques desacoplados con proyeccion intermedia a la cabeza de salida.
- Ejecucion local en navegador mediante WebGPU, con fallback a CPU.
- Inferencia con cuantizacion INT4 en el cuerpo y INT8 en embeddings y LM head, con fidelidad de logits reportada (coseno 0,983-0,992 frente a FP16).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Demos interactivas en navegador: el modelo esta empaquetado en 9 shards de ~21-24 MB y cuantizado para WebGPU, lo que permite cargarlo y ejecutarlo en el cliente sin backend, util para demostraciones publicas y prototipos de chat.
- Investigacion sobre aprendizaje local: sirve como referencia reproducible para estudiar asignacion de credito por bloques sin BPTT ni autodiff, con metricas de checkpoint publicadas (BPB, perplejidad, neuronas muertas).
- Experimentos de SNN en procesamiento de lenguaje: su capa LIF recurrente y compuertas de impulso dispersas lo hacen adecuado para lineas de investigacion en redes de impulsos aplicadas a texto.
- Prototipado de asistentes bilingues EN/DE de baja huella: para escenarios donde el despliegue debe ser local y sin dependencias de servidor, con un modelo de ~295M parametros.
- Educacion y divulgacion tecnica: permite ilustrar en un navegador conceptos de cuantizacion INT4/INT8, atencion RoPE y dinamica de impulsos en un LM real.
- Evaluacion comparativa de formatos de cuantizacion: la combinacion q4_g64 en cuerpo y q8_g64 en embeddings/LM head es un caso de estudio para medir degradacion de logits frente a FP16.
- Integracion en pipelines de generacion de texto offline: mediante los shards publicados y un runtime WebGPU, puede embeberse en aplicaciones web que requieran inferencia sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas por el autor son de entrenamiento:

| Metrica | Valor |
|---|---|
| Paso de entrenamiento | 122.000 |
| Tokens aproximados | ~2,0 B |
| BPB | 0,977 |
| Perplejidad geometrica | 13,00 |
| Neuronas muertas | 0,0 % |
| Fidelidad de logits (coseno vs FP16) | 0,983-0,992 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete cuantizado ocupa ~188 MB en disco (9 shards de ~21-24 MB), por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifica una lista; el modelo esta disenado para WebGPU, lo que incluye GPUs de navegador compatibles con WebGPU (por ejemplo, GPUs integradas y dedicadas recientes) y fallback a CPU.
- Cabe en GPU consumer: si, al estar cuantizado en INT4/INT8 y ocupar ~188 MB, es viable en GPUs consumer y en GPUs integradas con soporte WebGPU.
- Opciones de despliegue: WebGPU en navegador (demo en loseylabs.ai/tony) con fallback a CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, un LM denso de ~295M parametros con licencia MIT y despliegue en navegador seria el comparable natural, pero no se han aportado datos de alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Tony 1 (dadu/cardiac-chat-16-webgpu) | 294,55 M | no disponible | MIT | WebGPU / CPU |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Entrenado solo en ingles y aleman; no se documenta soporte multilingue adicional.
- Longitud de contexto no disponible; no debe asumirse una ventana larga.
- Riesgo de alucinacion no evaluado; no hay benchmarks de fidelidad factual ni de seguridad.
- El metodo de entrenamiento sin BPTT ni autodiff puede limitar la calidad frente a transformers densos del mismo tamano; las metricas reportadas (BPB 0,977, PPL 13,00) corresponden a un checkpoint intermedio y no a una evaluacion estandar.
- La licencia MIT permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de sesgo.
- La cuantizacion INT4 en el cuerpo introduce degradacion respecto a FP16 (coseno 0,983-0,992 en logits), relevante para tareas sensibles a la precision.
- Dependencia de WebGPU para el rendimiento esperado; el fallback a CPU puede ser lento.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/dadu/cardiac-chat-16-webgpu
- Demo en navegador: https://loseylabs.ai/tony
- Sitio del autor: https://loseylabs.ai/tony
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos distintas de las anteriores.
