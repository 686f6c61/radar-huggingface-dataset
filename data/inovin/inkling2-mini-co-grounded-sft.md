# Inovin/inkling2-mini-co-grounded-sft

## Resumen
`Inovin/inkling2-mini-co-grounded-sft` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el equipo Inovin para la competición Halo ("White Circle", pista `ft-inkling`). El objetivo es un contrato de lectura verificado mecánicamente para uso legal: el modelo debe citar literalmente el pasaje suministrado entre comillas dobles con su etiqueta `[n]` o, si los pasajes no contienen la respuesta, rechazar la pregunta de forma limpia con la frase "The provided passages do not answer this question.".

La relevancia del modelo reside en que el ajuste LoRA eleva la tasa de cumplimiento del contrato de un 57,8 % (base sin entrenar) y un 61,4 % (solo prompting) hasta el 86,06 % (±0,50 % en tres semillas), con un 0,0 % de autoridades inventadas detectadas en 306 ítems de test retenidos. Además, transfiere fuera de dominio: de un 53,3 % a un 83,3–86,7 % en 60 ítems no vistos de ámbito federal, cinco estados y contratos sintéticos. Está pensado para inferencia local en una sola GPU, de modo que los documentos confidenciales del cliente no salgan de la organización.

El modelo se publica con licencia Apache 2.0 y el repositorio ocupa 0,0 GB (solo los pesos del adaptador, no el modelo base completo). No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA SFT sobre `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | no disponible (la model card está en inglés y los benchmarks son en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento
El repositorio contiene un adaptador LoRA entrenado mediante SFT en una sola etapa (denominada `cf-v1` en la model card) sobre el modelo base `thinkingmachines/Inkling-2-Mini` (revisión fijada `fcd43a42`). Se trata, por tanto, de un ajuste paramétrico eficiente sobre un modelo pequeño abierto, no de un entrenamiento desde cero. La arquitectura del modelo base (transformer, MoE, híbrida, etc.) no se detalla en la información disponible.

El conjunto de entrenamiento está formado por opiniones judiciales de dominio público de Colorado, usadas como corpus de referencia limpio. El conjunto de evaluación principal consta de 306 ítems retenidos (36 casos no vistos, 153 respondibles y 153 de rechazo) más 60 ítems fuera de dominio (federal FRCP/FRE/FRAP, California, Texas, Nueva York, Washington, Florida y contratos/agencias sintéticos). El entrenamiento se repitió con tres semillas para medir estabilidad (86,06 % ± 0,50 %). No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. La verificación de la salida se realiza con un script determinista (`check.py --style grounded`), sin juez LLM, lo que constituye la innovación metodológica destacada: un contrato de lectura comprobable mecánicamente.

## Capacidades
- Lectura de pasajes suministrados y respuesta fundamentada (grounded QA) con citas literales entre comillas dobles y etiqueta `[n]`.
- Rechazo limpio cuando los pasajes no contienen la respuesta: "The provided passages do not answer this question.", sin citas ni referencias posteriores.
- Seguridad de citas: 0,0 % de autoridades inventadas detectadas en 306 ítems de test retenidos.
- Transferencia fuera de dominio a textos legales federales, de cinco estados y contratos sintéticos (53,3 % → 83,3–86,7 %).
- Capacidad de conversación general mantenida tras el ajuste: 87 → 92 sobre 100 en una comprobación de chat general.
- Capacidad de sugerir dónde buscar cuando rechaza (por ejemplo, recomendar una guía de arrendador-inquilino de California o el estatuto correspondiente).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Revisión de contratos y arrendamientos: el modelo lee los pasajes de un contrato o lease y responde únicamente citando literalmente la cláusula relevante con su referencia `[n]`, lo que permite a un abogado verificar la cita en segundos.
- Verificación de citas en borradores jurídicos: dado un escrito y los pasajes de las sentencias citadas, el modelo comprueba si la cita literal existe palabra por palabra o rechaza, reduciendo el riesgo de sanciones por citas fabricadas.
- Búsqueda de respuestas en expedientes de discovery: con fragmentos de declaraciones y documentos aportados como pasajes, el modelo extrae la frase exacta que responde a una pregunta concreta y su referencia.
- Asistencia en consulta de estatutos y normativa: el modelo responde preguntas sobre textos legales suministrados (por ejemplo, plazos de preaviso) citando el artículo literal, y rechaza cuando el dato decisivo falta en los pasajes.
- Despliegue local con confidencialidad: al ejecutarse en una sola GPU dentro de la organización, permite procesar documentos de clientes sin enviarlos a APIs en la nube, cumpliendo restricciones de secreto profesional.
- Filtrado previo en pipelines de atención legal: el modelo actúa como primera capa que descarta preguntas no respondibles por los pasajes disponibles antes de escalar a un abogado, gracias a su ~99 % de rechazos correctos.
- Evaluación de contratos sintéticos y plantillas: por su transferencia fuera de dominio (83,3–86,7 % en ítems no vistos), sirve para comprobar cláusulas en contratos y documentos de agencia no vistos durante el entrenamiento.

## Benchmarks y rendimiento
Los resultados publicados en la model card (decodificación greedy, sin juez LLM) son los siguientes:

| Modelo | CO-306 balanceado | Acierto en respondibles (153) | Acierto en rechazos (153) | Autoridades inventadas detectadas | Chat general (100) |
|---|---:|---:|---:|---:|---:|
| Base sin entrenar (`Inkling-2-Mini`) | 57,84 % | 28,10 % | 87,58 % | no disponible | 87 / 100 (87,0 %) |
| Solo prompting (base) | 61,44 % | 22,88 % | 100,00 % | 3,6 % | no disponible |
| SFT base (`ckpt-219`, 3.419 filas) | 85,29 % | 71,24 % | 99,35 % | 0,0 % | no disponible |
| Halo SFT (`cf-v1`, este adaptador) | 86,06 % ± 0,50 % (3 semillas) | ~73 % de los respondibles pasan el chequeo estricto | ~99 % de rechazos correctos | 0,0 % | 92 / 100 |

Resultados fuera de dominio (60 ítems: federal, cinco estados y trampas sintéticas):

| Modelo | Transferencia fuera de dominio |
|---|---:|
| Base / prompting | 53,3 % |
| Halo SFT (dos semillas) | 83,3–86,7 % |

Comparación con modelos frontera en citación literal (60 ítems): 56 de 60 pasan la citación literal frente a 58 de 60 de GPT-6.2 Astra y Grok 4.7. En el contrato estricto de citar o rechazar, el adaptador obtiene 83,3–86,7 % frente a 61,7 % de Grok 4.7 y 60,0 % de GPT-6.2 Astra, con el mismo prompt (que no explicitaba dos de las reglas del contrato). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; la model card indica inferencia en una sola GPU ("1-GPU Offline Legal AI") y "Local 1-GPU Inference", pero no especifica el tamaño del modelo base ni la VRAM necesaria.
- GPU recomendadas: no disponibles; el diseño apunta a despliegue local en una única GPU dentro de la organización.
- ¿Cabe en GPU de consumo? No se especifica qué GPU de consumo se ha probado; el modelo base es descrito como "small open model", lo que sugiere viabilidad en GPUs de gama media-alta, pero no hay confirmación en la información disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI). Al ser un adaptador LoRA en safetensors, requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contrato estricto citar-o-rechazar | Citación literal (60 ítems) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Halo SFT (`cf-v1`, este adaptador) | LoRA sobre modelo pequeño abierto | 83,3–86,7 % | 56 / 60 | Apache 2.0 | Hugging Face (adaptador) |
| Grok 4.7 | Modelo frontera propietario | 61,7 % | 58 / 60 | propietaria | API |
| GPT-6.2 Astra | Modelo frontera propietario | 60,0 % | 58 / 60 | propietaria | API |
| Base `Inkling-2-Mini` sin ajustar | Modelo pequeño abierto | 57,84 % | no disponible | no disponible | Hugging Face |

La comparación se limita a los datos publicados en la model card; no hay información sobre parámetros, contexto ni licencia de los modelos frontera citados.

## Limitaciones y advertencias
- Tasa de acierto de ~73 % en ítems respondibles: aproximadamente 1 de cada 4 preguntas respondibles no pasa el chequeo mecánico estricto, en su mayoría por citas literales reales de menos de 6 palabras; solo un 2–3 % son rechazos falsos.
- Es una ayuda de lectura y verificación de citas, no asesoramiento jurídico; no sustituye a un abogado colegiado ni verifica si la autoridad citada sigue vigente ("good law").
- Entrenado exclusivamente con opiniones de Colorado; aunque transfiere fuera de dominio, el rendimiento en otras jurisdicciones es inferior al del dominio de entrenamiento.
- El prompt de evaluación compartido con los modelos frontera no explicitaba dos reglas del contrato (citar solo el pasaje que responde; tras un rechazo, no incluir citas), lo que debe tenerse en cuenta al comparar resultados.
- Riesgo de alucinación: la model card reporta 0,0 % de autoridades inventadas detectadas en 306 ítems, pero no se documentan sesgos conocidos ni comportamiento en idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia no disponible en la información proporcionada, que debe verificarse antes de producción.
- El repositorio contiene solo el adaptador LoRA (0,0 GB), no el modelo completo; es necesario descargar el base y aplicar el adaptador.
- No se documentan limitaciones de longitud de contexto ni de idioma por falta de datos.

## Enlaces
- Hugging Face: https://huggingface.co/Inovin/inkling2-mini-co-grounded-sft
- Demo (Space): https://huggingface.co/spaces/Inovin/halo-ft-inkling-demo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
