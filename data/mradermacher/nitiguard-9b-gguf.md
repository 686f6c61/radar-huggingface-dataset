# mradermacher/NitiGuard-9B-GGUF

## Resumen

NitiGuard-9B-GGUF es la version cuantizada en formato GGUF del modelo NitiGuard-9B, desarrollado por el usuario akhilvarsh y cuantizado por mradermacher. Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) especializado en tareas de seguridad y guardrail: deteccion de prompt injection, cumplimiento normativo (regulatory compliance) y moderacion multilingue. Su relevancia radica en que ofrece una capa de proteccion desplegable localmente en entornos con requisitos regulatorios estrictos, sin depender de APIs externas.

El modelo base fue entrenado con tecnicas de SFT y DPO sobre el dataset NitiCorpus (akhilvarsh/NitiCorpus), y esta etiquetado como compatible con vLLM y transformers. La version GGUF permite ejecucion en CPU y GPU de consumo mediante llama.cpp y motores derivados, con cuantizaciones desde Q2_K (4,0 GB) hasta f16 (18,0 GB), lo que facilita su despliegue en infraestructura modesta.

La ficha se centra en esta variante cuantizada; los detalles de arquitectura del modelo base no estan documentados en la informacion disponible, por lo que se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: akhilvarsh/NitiGuard-9B; familia transformer segun tag `transformers`) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 50 idiomas segun la model card: am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas de un solo archivo por variante) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base akhilvarsh/NitiGuard-9B. Los tags del repositorio indican que se trata de un modelo de la familia transformers, con un total de 8.953.803.264 parametros. No se especifica si emplea atencion estandar, atencion lineal u otra variante, ni la longitud de contexto nativa.

En cuanto al entrenamiento, la model card y los tags indican que el modelo fue ajustado mediante SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre el dataset akhilvarsh/NitiCorpus. El modelo esta orientado a tareas de safety, guardrail, prompt-injection y regulatory-compliance, lo que sugiere que el dataset de entrenamiento contiene ejemplos etiquetados de intentos de inyeccion de prompt, contenido normativo y casos de moderacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF. La cuantizacion GGUF fue realizada por mradermacher con cuantizaciones estaticas (sin imatrix ponderada disponible en el momento de la publicacion).

## Capacidades

- Deteccion de prompt injection y clasificacion de entradas maliciosas como guardrail.
- Evaluacion de cumplimiento normativo (regulatory compliance) sobre contenido generado o recibido.
- Moderacion de contenido multilingue en 50 idiomas, incluyendo espanol, ingles, arabe, hindi, chino y la mayoria de lenguas europeas.
- Generacion de texto conversacional (tag `conversational`).
- Capacidad de razonamiento multi-turno orientada a tareas de seguridad.
- Compatibilidad con vLLM y transformers para despliegue en servidor.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Filtro de entrada en chatbots: el modelo puede actuar como primera capa de defensa analizando los mensajes del usuario antes de pasarlos al LLM principal, detectando intentos de prompt injection o jailbreak en cualquiera de los 50 idiomas soportados.
- Cumplimiento normativo en generacion de contenido: integrado como verificador posterior a la salida de otro modelo, evalua si el texto cumple con politicas regulatorias sectoriales (finanzas, salud, legal) antes de mostrarlo al usuario final.
- Moderacion de comunidades multilingues: despliegue en foros o plataformas con usuarios de multiples paises para clasificar mensajes potencialmente daninos con una unica instancia del modelo, evitando mantener clasificadores por idioma.
- Auditoria de prompts en pipelines de agentes: como paso intermedio en un agente autonomo, revisa las instrucciones y respuestas intermedias para bloquear manipulaciones antes de que el agente ejecute acciones.
- Despliegue en entornos air-gapped: al estar disponible en GGUF y con licencia Apache 2.0, puede ejecutarse en infraestructura on-premise sin conexion a internet, requisito habitual en banca y administracion publica.
- Evaluacion de riesgo en contenido generado por usuarios: clasificacion de publicaciones o comentarios en plataformas UGC para marcar casos que requieran revision humana, usando la cuantizacion Q4_K_M (5,8 GB) en GPU de consumo.
- Prototipado de guardrails en estaciones de trabajo: la cuantizacion Q2_K (4,0 GB) permite ejecutar el modelo en portatiles con 8 GB de RAM o GPUs modestas para validar politicas antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 4,0 GB; Q3_K_S 4,4 GB; Q3_K_M 4,8 GB; Q3_K_L 5,1 GB; IQ4_XS 5,4 GB; Q4_K_S 5,5 GB; Q4_K_M 5,8 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 18,0 GB. A estas cifras hay que sumar el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para f16 o Q8_0, GPU de 16-24 GB (RTX 4090, A10, L4); para Q4_K_M o Q5_K_M, GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070); para Q2_K-Q3_K, GPU de 6-8 GB o incluso CPU con suficiente RAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; en 6 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en transformers; para GGUF, llama.cpp y servidores compatibles), y cualquier runtime que soporte GGUF. El modelo base es compatible con transformers y vLLM.
- Latencia y throughput estimados: no disponibles. Dependeran del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de guardrail de tamano similar, pero no se aportan cifras de rendimiento verificables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NitiGuard-9B-GGUF | 8,95B | no disponible | Apache 2.0 | GGUF | Especializado en safety, prompt injection y compliance; 50 idiomas |
| Llama Guard (variantes 8B) | aproximadamente 8B | no disponible en esta ficha | Llama Community License | safetensors, GGUF (terceros) | Guardrail generalista de Meta; menor cobertura idiomatica declarada |
| Qwen3Guard (variantes 8B) | aproximadamente 8B | no disponible en esta ficha | Apache 2.0 (segun variante) | safetensors, GGUF (terceros) | Guardrail multilingue de Alibaba; cobertura amplia de idiomas |

Los datos de los modelos comparativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas fichas antes de usarse en decisiones de produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo de guardrail entrenado con datos etiquetados, puede heredar sesgos de las anotaciones de NitiCorpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasa de falsos positivos o falsos negativos en tareas de clasificacion de seguridad.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide garantizar el comportamiento en prompts largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base akhilvarsh/NitiGuard-9B por si difiere.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K pueden degradar la precision en tareas de clasificacion sensible; se recomienda Q4_K_M o superior para produccion.
- No hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion, lo que puede afectar la calidad relativa frente a cuantizaciones dinamicas.
- El modelo esta disenado como guardrail, no como LLM generalista; no debe usarse como sustituto de un modelo conversacional principal.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que su integracion en pipelines de agentes debe hacerse como componente de clasificacion, no como planificador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NitiGuard-9B-GGUF
- Modelo base: https://huggingface.co/akhilvarsh/NitiGuard-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#NitiGuard-9B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa de mradermacher: https://www.nethype.de/
