# mradermacher/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario mradermacher. El modelo base, desarrollado por Zyphra, es un modelo de lenguaje de 8.840.069.624 parametros (aproximadamente 8,8 mil millones) con arquitectura de mezcla de expertos (MoE) y un enfoque de decodificacion por difusion combinado con decodificacion especulativa, orientado a generacion de texto conversacional y tool calling en ingles.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizacion GGUF, con opciones que van desde 3,7 GB (Q2_K) hasta 17,9 GB (f16). El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado como compatible con endpoints y orientado a conversaciones.

Esta ficha describe principalmente la version GGUF cuantizada, aunque incluye la informacion disponible del modelo base cuando el autor la ha proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con decodificacion por difusion y decodificacion especulativa |
| Parametros totales | 8.840.069.624 (aproximadamente 8,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura de mezcla de expertos (MoE) combinada con un esquema de decodificacion por difusion y decodificacion especulativa. Los tags de la model card confirman estas caracteristicas tecnicas: "mixture-of-experts", "diffusion" y "speculative-decoding". El numero total de parametros es de 8.840.069.624, aunque no se especifica cuantos estan activos por token ni la configuracion concreta de expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales mas alla de las mencionadas en los tags. La model card de esta version cuantizada no aporta informacion sobre el entrenamiento del modelo base; unicamente documenta el proceso de cuantizacion estatica realizado por mradermacher.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational" y el pipeline de la libreria transformers.
- Soporte de tool calling / function calling, indicado explicitamente en los tags ("tool-calling").
- Razonamiento multi-paso y uso en agentes, inferido de la combinacion de tool calling y decodificacion especulativa, aunque no se detalla en la model card.
- Decodificacion por difusion y decodificacion especulativa como mecanismos de generacion, segun los tags del modelo.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se mencionan capacidades de vision, audio, ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno gracias a su orientacion conversacional y su soporte de tool calling, lo que permite integrar consultas a sistemas externos (estado de pedidos, bases de conocimiento) durante el dialogo.
- Asistentes con integracion de herramientas en produccion: el soporte de function calling permite conectarlo a APIs para ejecutar acciones como reservas, consultas a bases de datos o envio de notificaciones, con la ventaja de una licencia Apache 2.0 que no restringe el uso comercial.
- Generacion de codigo asistida en pipelines de desarrollo: aunque no se declara explicitamente una capacidad de codigo, el tool calling y la decodificacion especulativa lo hacen adecuado para asistentes de programacion que invocan herramientas (linters, compiladores, ejecutores de tests) dentro de un flujo de CI/CD.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (5,4 GB) y Q4_K_M (5,7 GB) permiten ejecutar el modelo en GPUs de consumo como una RTX 4090 o incluso en equipos con 8-12 GB de VRAM, facilitando prototipado local y despliegue en edge.
- Experimentacion con decodificacion por difusion y especulativa: investigadores interesados en comparar esquemas de generacion no autoregresivos pueden usar esta version GGUF para pruebas de latencia y calidad frente a modelos autoregresivos equivalentes.
- Chatbots de dominio acotado en ingles: para aplicaciones internas (soporte de TI, FAQ corporativas) donde el contexto y el idioma estan controlados, el modelo ofrece una alternativa ligera y de licencia permisiva.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 12 niveles de cuantizacion (desde Q2_K hasta f16) permite medir el impacto de la cuantizacion en calidad y velocidad dentro de un mismo modelo, util para calibrar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (el tamano del archivo es una cota inferior; se debe anadir overhead de contexto y KV cache):
  - Q2_K: 3,7 GB
  - Q3_K_S: 4,3 GB
  - Q3_K_M: 4,7 GB
  - Q3_K_L: 5,0 GB
  - IQ4_XS: 5,2 GB
  - Q4_K_S: 5,4 GB (recomendado por el autor: rapido)
  - Q4_K_M: 5,7 GB (recomendado por el autor: rapido)
  - Q5_K_S: 6,4 GB
  - Q5_K_M: 6,6 GB
  - Q6_K: 7,5 GB (calidad muy buena)
  - Q8_0: 9,6 GB (rapido, mejor calidad)
  - f16: 17,9 GB (16 bits por peso, excesivo para la mayoria de casos)
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones Q4 y Q5 caben en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 4070, RTX 4080, RTX 4090); las cuantizaciones Q6 y Q8 requieren 12-16 GB (RTX 4090, A10, L4); f16 requiere alrededor de 18 GB o mas (A100 40 GB, H100, o configuraciones multi-GPU).
- Cabe en GPU de consumo: si, en cuantizaciones Q2 a Q5 con GPUs de 8-12 GB; Q6 y Q8 en GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui, kobold.cpp); el modelo base es compatible con transformers y con endpoints (tag "endpoints_compatible"). No se menciona soporte explicito de vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitamente referenciados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos MoE de tamano similar en el ecosistema abierto, pero sin datos de rendimiento verificados no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (este) | 8,84 B (MoE) | no disponible | Apache 2.0 | GGUF, transformers | Decodificacion por difusion y especulativa, tool calling, solo ingles |
| Alternativas MoE de ~8B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo entrenado principalmente en ingles, es previsible un sesgo cultural y linguistico hacia ese idioma.
- Riesgo de alucinacion: no se proporcionan evaluaciones de fidelidad ni de tasas de alucinacion; como cualquier modelo generativo, existe riesgo de generar informacion incorrecta, especialmente en dominios especializados.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base es de Zyphra y conviene verificar los terminos del repositorio original por si existen condiciones adicionales.
- Caveats para produccion: la cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para mayor calidad. La decodificacion por difusion puede requerir runtimes especificos y no todos los motores GGUF la soportan de forma nativa; conviene validar el comportamiento en el runtime elegido.
- No se dispone de informacion sobre parametros activos, contexto, datos de entrenamiento ni benchmarks, lo que limita la evaluacion rigurosa antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face (version GGUF): https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-i1-GGUF
- Pagina de resumen del modelo cuantizado: https://hf.tst.eu/model#ZAYA1.5-8B-Diffusion-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
