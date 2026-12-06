# mradermacher/Styx-12B-CyberAgent-GGUF

## Resumen

Styx-12B-CyberAgent es un modelo de lenguaje de aproximadamente 11.900 millones de parametros, ajustado especificamente para tareas de ciberseguridad (red-team, blue-team, pentesting y auditoria de seguridad). Lo desarrolla j4n4 como modelo base y lo cuantiza mradermacher para su distribucion en formato GGUF. Se construye sobre una arquitectura de la familia Gemma 4 (etiquetas gemma4 y gemma4_unified), afinada mediante LoRA sobre el modelo base y con un proceso de abliteration que elimina las capas de rechazo, lo que da lugar a una variante "uncensored".

El modelo esta orientado a flujos agenticos: incorpora soporte de tool calling y se ha entrenado con datasets como Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que lo hace adecuado para asistentes de seguridad que ejecutan herramientas y razonan en varios pasos. Su relevancia actual radica en la escasez de modelos abiertos de tamano medio (12B) especializados en dominios de seguridad ofensiva y defensiva, con licencia Apache 2.0 y disponible en cuantizaciones que caben en GPU de consumo.

Esta ficha describe la version GGUF publicada por mradermacher, que incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de un suplemento multimodal (mmproj) en f16 y Q8_0. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (etiquetas gemma4, gemma4_unified); ajuste LoRA sobre el modelo base |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 (variantes i1/imatrix en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de la familia Gemma 4, segun las etiquetas de la model card (gemma4, gemma4_unified). El ajuste se realizo mediante LoRA sobre el modelo base j4n4/Styx-12B-CyberAgent, que a su vez deriva de un modelo Gemma 4 de aproximadamente 12B de parametros. La model card menciona tambien el uso de Unsloth en el proceso de entrenamiento y de un paso de abliteration que elimina las capas de rechazo del modelo, dando lugar a la variante "uncensored" que figura entre sus etiquetas.

Los datos de entrenamiento declarados son tres datasets: Vyber07/cyber-security (contenido de dominio de seguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (llamada a funciones). No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La presencia del suplemento mmproj en las cuantizaciones sugiere capacidades multimodales heredadas de la arquitectura base, aunque la model card no detalla su alcance. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ciberseguridad (analisis de vulnerabilidades, redaccion de informes de auditoria, explicacion de tecnicas de ataque y defensa).
- Soporte de tool calling y function calling, entrenado explicitamente con el dataset hermes-function-calling-v1.
- Capacidades agenticas y razonamiento multi-paso, reforzadas con el dataset de trayectorias de agentes cx-cmu/agent_trajectories.
- Enfoque dual red-team y blue-team: tecnicas ofensivas (pentesting) y defensivas (deteccion, hardening, respuesta a incidentes).
- Variante abliterated/uncensored: menor tendencia a rechazar peticiones de contenido sensible de seguridad.
- Capacidades multimodales potenciales gracias al suplemento mmproj incluido en las cuantizaciones (alcance no documentado en la model card).
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Asistente de pentesting: el modelo puede razonar sobre el reconocimiento de un objetivo, proponer vectores de ataque y encadenar llamadas a herramientas (escaneo, explotacion) en un flujo agentico gracias a su entrenamiento en trayectorias de agentes.
- Auditoria de seguridad de codigo: analisis de fragmentos de codigo en busca de vulnerabilidades (inyeccion, desbordamientos, configuraciones inseguras) y generacion de recomendaciones de remediacion, aprovechando el dataset de dominio de ciberseguridad.
- Analisis de alertas SOC (blue-team): interpretacion de alertas de SIEM, correlacion de eventos y redaccion de resumenes de incidentes para analistas, con soporte de tool calling para consultar sistemas.
- Generacion de informes de evaluacion de riesgos: redaccion estructurada de hallazgos, clasificacion de severidad y planes de mitigacion a partir de datos de escaneo.
- Formacion y concienciacion: simulacion de escenarios de ataque y defensa para entrenamiento de equipos de seguridad, con la ventaja de una variante sin rechazos que permite discutir tecnicas ofensivas sin bloqueos.
- Automatizacion de respuesta a incidentes: integracion en pipelines que invocan herramientas de contencion o cuarentena mediante function calling, con el modelo como coordinador de pasos.
- Despliegue local en entornos aislados: al distribuirse en GGUF y caber en GPU de consumo, puede ejecutarse en laboratorios de seguridad sin conexion a servicios en la nube, lo que reduce la exposicion de datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_S ~8,4 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB (tamanos de fichero declarados en la model card; la VRAM real anade overhead de contexto y cache KV).
- Si se usa el suplemento multimodal, sumar ~0,2 GB (mmproj f16) o ~0,3 GB (mmproj Q8_0).
- GPU recomendadas: para Q8_0 o Q6_K, GPU con 16 GB o mas (RTX 4080/4090, A100 40 GB, H100); para Q4_K_M, GPU de 12 GB (RTX 3060 12 GB, RTX 4070) o incluso 8 GB con cuantizaciones Q2_K/Q3_K_S.
- Cabe en GPU de consumo: si, en tarjetas de 8-16 GB segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, ademas de servidores compatibles con endpoints (la model card incluye la etiqueta endpoints_compatible); vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent (esta ficha) | ~11,9B | no disponible | Ciberseguridad, agentico, uncensored | Apache 2.0 | GGUF, safetensors (base) |
| Modelos de dominio de seguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos genericos de ~12B de la familia Gemma | no disponible | no disponible | Proposito general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": la eliminacion de capas de rechazo aumenta el riesgo de generar contenido danino si se usa sin salvaguardas; requiere supervision humana y politicas de uso estrictas en produccion.
- Uso dual: las capacidades de red-team y pentesting pueden emplearse de forma maliciosa; el despliegue debe limitarse a entornos autorizados y con trazabilidad.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar vulnerabilidades, comandos o referencias (CVE, herramientas) inexistentes; conviene verificar toda salida tecnica.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no es posible planificar casos de uso con documentos largos sin verificacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene revisar las condiciones del modelo base y de los datasets empleados.
- Repo de 77 GB: descargar solo la cuantizacion necesaria; los ficheros multi-parte requieren concatenacion previa segun las instrucciones de la model card.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; la evaluacion debe hacerse con pruebas propias en el dominio objetivo.
- Fecha de creacion del repo (2026-12-06) y cero descargas: ecosistema de validacion practicamente inexistente, lo que incrementa el riesgo de comportamiento no documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Styx-12B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Styx-12B-CyberAgent-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Styx-12B-CyberAgent-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
