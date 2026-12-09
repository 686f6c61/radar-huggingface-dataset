# mradermacher/NitiGuard-4B-GGUF

## Resumen

NitiGuard-4B-GGUF es la distribucion en formato GGUF del modelo NitiGuard-4B, un modelo de guardarrail (guardrail) orientado a la seguridad y al cumplimiento normativo, desarrollado originalmente por el usuario akhilvarsh y cuantizado por mradermacher. El modelo esta disenado para detectar y clasificar contenido problematico, ataques de inyeccion de prompt y posibles incumplimientos regulatorios en entornos conversacionales multilingues. Con aproximadamente 4.205 millones de parametros, se posiciona como un modelo compacto que puede desplegarse en hardware de consumo.

El modelo se ha afinado mediante SFT y DPO sobre el corpus NitiCorpus y evaluado con NitiBench-50, segun declara el autor. Su relevancia actual radica en la necesidad creciente de capas de seguridad dedicadas en pipelines de LLM, donde un modelo pequeno y especializado puede filtrar entradas y salidas sin el coste de un modelo grande de proposito general. La licencia Apache 2.0 facilita su integracion comercial.

Esta ficha describe la version GGUF, que ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) para adaptarse a distintos presupuestos de memoria y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante concreta) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 50 idiomas, entre ellos am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer con aproximadamente 4.200 millones de parametros. El modelo base akhilvarsh/NitiGuard-4B se entreno con un pipeline que combina SFT (supervised fine-tuning) y DPO (direct preference optimization), segun las etiquetas de la model card. Los datos de entrenamiento provienen del dataset NitiCorpus, y la evaluacion se realiza con NitiBench-50. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La especializacion del modelo es la seguridad y el cumplimiento normativo: se orienta a tareas de clasificacion de contenido, deteccion de inyeccion de prompt y evaluacion de conformidad regulatoria. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2), generando cuantizaciones estaticas sin versiones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Deteccion de prompt injection: clasificacion de entradas que intentan manipular el comportamiento de un LLM.
- Evaluacion de guardarrailes: identificacion de contenido que viola politicas de seguridad.
- Cumplimiento normativo: etiquetado de respuestas o peticiones segun criterios regulatorios.
- Multilingue: cobertura declarada de 50 idiomas, incluidos espanol, ingles, arabe, chino, hindi y la mayoria de lenguas europeas.
- Clasificacion conversacional: formato conversacional (tag conversational) apto para turnos multiples.
- Integracion con vLLM: etiqueta vllm presente, lo que sugiere compatibilidad con dicho motor de inferencia.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Filtro de entrada en un chatbot: colocar NitiGuard-4B delante del LLM principal para detectar intentos de prompt injection antes de que lleguen al modelo generativo, aprovechando su especializacion en seguridad.
- Moderacion de salidas: evaluar las respuestas generadas por otro modelo para bloquear contenido que incumpla politicas antes de mostrarlo al usuario.
- Cumplimiento normativo en atencion al cliente: clasificar conversaciones segun requisitos regulatorios (por ejemplo, sectores financiero o sanitario) y generar alertas para revision humana.
- Despliegue en el borde: gracias a sus cuantizaciones Q4_K_M (2,8 GB) puede ejecutarse en portatiles o mini-PC con llama.cpp u Ollama, sirviendo como capa de seguridad local sin conexion.
- Pipeline de moderacion multilingue: al cubrir 50 idiomas, puede clasificar contenido en plataformas internacionales con un unico modelo en lugar de varios especializados por idioma.
- Evaluacion de calidad de datasets: usar el modelo para etiquetar conversaciones de un corpus y filtrar ejemplos toxicos o no conformes antes del entrenamiento.
- Auditoria de agentes: monitorizar las trazas de un agente multi-paso para detectar desviaciones de politica o intentos de manipulacion en las herramientas invocadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el dataset NitiBench-50 como referencia de evaluacion, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF): Q2_K 2,1 GB; Q3_K_S 2,2 GB; Q3_K_M 2,4 GB; Q3_K_L 2,6 GB; Q4_K_S 2,7 GB; IQ4_XS 2,7 GB; Q4_K_M 2,8 GB; Q5_K_S 3,1 GB; Q5_K_M 3,2 GB; Q6_K 3,6 GB; Q8_0 4,6 GB; f16 8,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q5/Q6; RTX 4090, A100 o H100 no son necesarias para este tamano, salvo para alto throughput en f16.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6 GB o mas; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta presente), y cualquier runtime compatible con GGUF. El modelo base tambien puede servirse con transformers y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NitiGuard-4B-GGUF | 4,2 B | no disponible | Apache 2.0 | GGUF | Guardarrail multilingue especializado |
| Llama Guard 3 (8B) | 8 B | 128k (segun documentacion publica de Meta) | Llama 3 Community License | safetensors, GGUF | Guardarrail de Meta, mas grande y con licencia restrictiva |
| ShieldGemma (2B/9B) | 2 B / 9 B | no disponible | Gemma Terms of Use | safetensors | Guardarrail de Google, licencia no comercial en la practica |

La comparacion con Llama Guard 3 y ShieldGemma se basa en conocimiento general de esos modelos; no se dispone de datos de rendimiento de NitiGuard-4B para contrastar. La principal ventaja de NitiGuard-4B-GGUF es su licencia Apache 2.0 plenamente permisiva y su tamano compacto con 50 idiomas declarados.

## Limitaciones y advertencias

- No se han publicado benchmarks que permitan validar la eficacia real del modelo como guardarrail; las capacidades declaradas no estan cuantificadas.
- Riesgo de alucinacion y falsos positivos/negativos en la clasificacion de contenido, especialmente en idiomas de bajos recursos dentro de los 50 declarados.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en conversaciones o documentos largos.
- El modelo es una cuantizacion de terceros (mradermacher); la calidad puede degradarse en las variantes Q2 y Q3, y el autor advierte que las cuantizaciones ponderadas/imatrix no estan disponibles.
- Aunque la licencia es Apache 2.0, el uso como guardarrail en produccion requiere validacion propia con datos del dominio; no debe asumirse cumplimiento regulatorio automatico.
- No se documentan sesgos especificos, pero al ser un modelo multilingue entrenado con un corpus no descrito en detalle, es probable que presente sesgos culturales y linguisticos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/NitiGuard-4B-GGUF
- Modelo base: https://huggingface.co/akhilvarsh/NitiGuard-4B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Dataset NitiBench-50: https://huggingface.co/datasets/akhilvarsh/NitiBench-50
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#NitiGuard-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
