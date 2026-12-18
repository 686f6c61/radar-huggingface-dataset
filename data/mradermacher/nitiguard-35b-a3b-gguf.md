# mradermacher/NitiGuard-35B-A3B-GGUF

## Resumen

NitiGuard-35B-A3B es un modelo de lenguaje especializado en seguridad y cumplimiento normativo (guardrail), desarrollado por akhilvarsh y cuantizado a GGUF por mradermacher. Su funcion principal es actuar como filtro de seguridad en aplicaciones de IA: detectar intentos de prompt injection, validar contenido conforme a requisitos regulatorios y clasificar entradas y salidas en entornos de produccion multilingues.

El modelo parte de una arquitectura de mezcla de expertos (MoE) con aproximadamente 34.660 millones de parametros totales y unos 3.000 millones de parametros activos por token, segun la nomenclatura A3B del identificador. Se ha entrenado con datos del corpus NitiCorpus y mediante tecnicas de SFT y DPO, y soporta mas de 50 idiomas, incluyendo espanol, ingles, arabe, chino, hindi y la mayoria de lenguas europeas.

Su relevancia actual radica en la creciente necesidad de mecanismos de proteccion independientes del modelo principal en pipelines de IA generativa. Al estar disponible en formato GGUF con cuantizaciones desde Q2_K hasta Q8_0, puede desplegarse en infraestructura local o en la nube con vLLM, llama.cpp u Ollama, lo que facilita su integracion como capa de defensa en sistemas de atencion al cliente, generacion de codigo y agentes autonomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | 51 idiomas: am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors segun libreria transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 34.660 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite un rendimiento computacional cercano al de un modelo denso de 3B mientras mantiene la capacidad representacional de un modelo de 35B. Esta configuracion reduce el coste de inferencia respecto a un modelo denso equivalente, algo critico para un guardrail que debe evaluar cada entrada y salida en tiempo real.

El entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization), segun las etiquetas de la model card, sobre el dataset NitiCorpus. Las etiquetas indican especializacion en safety, guardrail, prompt-injection y regulatory-compliance, lo que sugiere un ajuste orientado a tareas de clasificacion y filtrado de seguridad mas que a generacion abierta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de prompt injection y ataques de manipulacion de instrucciones.
- Evaluacion de cumplimiento normativo (regulatory compliance) en entradas y salidas de modelos.
- Clasificacion y filtrado de contenido como capa de guardrail en pipelines de IA.
- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Razonamiento de multiples pasos orientado a tareas de seguridad y validacion.
- Soporte multilingue en 51 idiomas, incluido espanol.
- Integracion con vLLM y llama.cpp para despliegue en produccion.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Ajuste mediante SFT y DPO para alineamiento con preferencias de seguridad.

## Casos de uso

- Filtro de prompt injection en aplicaciones de chat: el modelo se coloca como capa previa al LLM principal para clasificar cada mensaje del usuario y bloquear intentos de manipulacion antes de que lleguen al modelo generativo, aprovechando su entrenamiento especifico en prompt-injection.
- Cumplimiento normativo en sectores regulados: en banca, seguros o salud, el modelo evalua las respuestas generadas por otro LLM para verificar que no incurren en incumplimientos regulatorios, usando su ajuste en regulatory-compliance.
- Moderacion de contenido multilingue: al soportar 51 idiomas, puede desplegarse como moderador unico en plataformas globales sin necesidad de modelos separados por idioma, reduciendo la complejidad operativa.
- Guardrail en pipelines de agentes autonomos: en sistemas multi-paso, el modelo valida cada accion o tool call propuesta por el agente antes de ejecutarla, mitigando riesgos de ejecucion de acciones no deseadas.
- Generacion de codigo segura: integrado en pipelines de CI/CD o asistentes de programacion, filtra sugerencias de codigo que contengan patrones inseguros o intentos de inyeccion en prompts de desarrollo.
- Atencion al cliente automatizada: actua como capa de seguridad en conversaciones multi-turno, detectando intentos de jailbreak o extraccion de informacion sensible antes de que el modelo de atencion responda.
- Evaluacion de salidas en sistemas RAG: verifica que las respuestas generadas a partir de documentos recuperados no filtren informacion confidencial ni contenido no conforme, usando su capacidad de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo GGUF):
  - Q2_K: 13,0 GB
  - Q3_K_S: 15,3 GB
  - Q3_K_M: 16,9 GB
  - Q3_K_L: 18,2 GB
  - IQ4_XS: 19,0 GB
  - Q4_K_S: 20,0 GB (recomendada por el cuantizador por rapidez)
  - Q4_K_M: 21,3 GB (recomendada por el cuantizador por rapidez)
  - Q5_K_S: 24,1 GB
  - Q5_K_M: 24,8 GB
  - Q6_K: 28,6 GB (calidad muy buena)
  - Q8_0: 37,0 GB (mejor calidad)
- GPU recomendadas: no disponible de forma explicita; por tamano, las cuantizaciones Q4_K_S y Q4_K_M caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y en GPUs de datacenter como A100 40 GB, H100 o L40S. Q8_0 requiere al menos 40 GB de VRAM.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizaciones Q4_K_S, Q4_K_M o inferiores (hasta 24 GB). Las cuantizaciones Q6_K y Q8_0 requieren GPUs de mayor capacidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta vllm), transformers, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitamente referenciados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (guardrail de seguridad multilingue basado en MoE) con otros modelos de seguridad de la comunidad open source, pero no se han facilitado cifras comparativas verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NitiGuard-35B-A3B (GGUF) | 34,66B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado benchmarks que permitan verificar la eficacia real del modelo como guardrail; su rendimiento en deteccion de prompt injection o cumplimiento normativo no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de clasificacion donde una falsa negativa (dejar pasar contenido malicioso) puede tener consecuencias de seguridad.
- La longitud de contexto no esta especificada, lo que impide planificar su uso en documentos o conversaciones largas.
- Las cuantizaciones Q2_K y Q3_K_S sacrifican calidad; para tareas de seguridad criticas se recomienda Q4_K_M o superior.
- El modelo es una cuantizacion estatica de terceros (mradermacher); no se han publicado cuantizaciones ponderadas/imatrix en el momento de la ficha, lo que puede afectar la calidad en cuantizaciones bajas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y el dataset NitiCorpus deberian revisarse por separado para confirmar compatibilidad en despliegues comerciales.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de evaluacion de seguridad del modelo base.
- Al ser un modelo especializado en guardrail, no esta optimizado para generacion abierta de alta calidad; su uso principal debe ser clasificacion y filtrado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NitiGuard-35B-A3B-GGUF
- Modelo base: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NitiGuard-35B-A3B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
