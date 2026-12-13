# mradermacher/hemma-inkling-2-mini-v0.5-GGUF

## Resumen

Hemma Inkling 2 Mini v0.5 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por NAISS-SE (National Academic Infrastructure for Supercomputing in Sweden), una infraestructura academica sueca de supercomputacion. Se distribuye bajo licencia Apache 2.0 y esta orientado principalmente a sueco e ingles, con un enfasis declarado en conversacion. El modelo base cuenta con aproximadamente 26.070 millones de parametros totales, aunque al tratarse de una arquitectura MoE solo una fraccion de ellos se activa por token, lo que reduce el coste computacional en inferencia.

La version aqui descrita es una cuantizacion GGUF estatica producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye un conjunto amplio de cuantizaciones (desde Q2_K hasta Q8_0) y un modulo multimodal (mmproj) en Q8_0 y f16, lo que sugiere capacidades de vision en el modelo base. Los tags de la model card mencionan tecnicas de entrenamiento como RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), asi como el uso de precision NVFP4 en el entrenamiento o distribucion original.

La relevancia de este modelo radica en su combinacion de tamano moderado, arquitectura eficiente MoE, licencia permisiva y soporte multilingue sueco-ingles, lo que lo hace atractivo para despliegues en produccion dentro del ecosistema nordico y para experimentacion con modelos abiertos en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts, segun indican los tags del repositorio (`moe`). Con 26.070 millones de parametros totales, la activacion dispersa por token permite que el coste de inferencia sea inferior al de un modelo denso del mismo tamano. Los tags tambien mencionan `nvfp4`, lo que apunta al uso de precision de 4 bits (formato NVFP4 de NVIDIA) en alguna fase del entrenamiento o en la distribucion original de pesos, una tecnica orientada a reducir huella de memoria y acelerar el calculo en GPUs modernas.

En cuanto al entrenamiento, la model card referencia RLVR y GRPO, dos tecnicas de aprendizaje por refuerzo. RLVR emplea recompensas verificables (por ejemplo, correccion de respuestas matematicas o de codigo) y GRPO es un algoritmo de optimizacion de politica relativa a grupos, popularizado por DeepSeek, que reduce la necesidad de un modelo critico separado. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. El modelo incluye un modulo multimodal (`mmproj`), lo que confirma capacidades de vision, aunque no se detalla la arquitectura del encoder visual.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con enfasis declarado en dialogos multi-turno.
- Razonamiento y resolucion de tareas de tipo instructivo, potenciado por el entrenamiento con RLVR y GRPO.
- Capacidades multimodales (vision) gracias al modulo `mmproj` incluido en el repositorio GGUF.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues limitadas a sueco e ingles segun los metadatos del modelo base.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con calidad nativa, adecuado para empresas nordicas que necesitan un asistente local sin depender de APIs externas.
- Traduccion sueco-ingles: util para pipelines de localizacion de documentacion tecnica y contenido web entre ambos idiomas.
- Procesamiento de documentos con imagenes: gracias al modulo `mmproj`, puede extraer informacion de facturas, formularios o capturas en flujos de digitalizacion.
- Asistente interno para desarrolladores: con 26B parametros totales y activacion MoE, puede desplegarse en infraestructura propia para responder consultas sobre bases de codigo y documentacion interna.
- Investigacion academica en PLN sueco: al ser Apache 2.0 y estar desarrollado por una infraestructura academica, es adecuado para experimentos reproducibles y fine-tuning en dominio.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (17,6 GB) y Q5_K_M (20 GB) permiten ejecucion en GPUs de gama alta para prototipos y demos.
- Chatbot educativo o de soporte en entornos con requisitos de soberania de datos, al poder ejecutarse on-premise sin envio de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_M: ~20 GB
  - Q8_0: ~27,9 GB
  - f16 (no incluido en el repo, estimado): ~52 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y f16; multiples GPUs para el modelo sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE, se espera un throughput superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, parametros activos) de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Cualitativamente, se puede situar frente a otros MoE abiertos de tamano similar (por ejemplo, familias tipo Mixtral o Qwen MoE), pero sin cifras verificables no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Idiomas limitados a sueco e ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- No se especifica la longitud de contexto, lo que impide planificar despliegues con documentos largos sin pruebas previas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en dominios especializados se recomienda validacion humana.
- El entrenamiento con RLVR puede introducir sesgos hacia respuestas "verificables" y afectar a tareas creativas o abiertas.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar los terminos del modelo base y de los datasets de entrenamiento, no detallados aqui.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El modulo multimodal requiere gestion separada del `mmproj` y su soporte depende de la herramienta de inferencia.
- No hay informacion publica sobre sesgos demograficos, toxicidad o evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.5-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- NAISS (infraestructura academica sueca): https://www.naiss.se/
