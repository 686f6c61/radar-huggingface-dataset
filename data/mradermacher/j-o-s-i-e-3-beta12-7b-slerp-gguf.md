# mradermacher/J.O.S.I.E.3-Beta12-7B-slerp-GGUF

## Resumen

J.O.S.I.E.3-Beta12-7B-slerp-GGUF es la distribucion en formato GGUF del modelo J.O.S.I.E.3-Beta12-7B-slerp, un merge de modelos de 7B parametros creado por Goekdeniz-Guelmez y cuantizado por mradermacher. El modelo original combina, mediante la tecnica SLERP implementada con mergekit y lazymergekit, los pesos de Weyaxi/Einstein-v6-7B y argilla/CapybaraHermes-2.5-Mistral-7B. Esta publicacion no entrena un modelo nuevo, sino que ofrece el merge en cuantizaciones estaticas listas para usar con llama.cpp y derivados.

El interes practico de esta ficha reside en que permite ejecutar un modelo conversacional de 7.241.748.480 parametros en hardware de consumo, con un rango de cuantizaciones que va desde Q2_K (2,8 GB) hasta f16 (14,6 GB). Esta orientado a generacion de texto conversacional y soporta seis idiomas declarados (ingles, aleman, espanol, frances, japones y chino), lo que lo hace util para prototipos multilingues de bajo coste.

La licencia Apache 2.0 y la disponibilidad de pesos en GGUF facilitan su integracion en pipelines locales. No obstante, conviene tener presente que se trata de un merge experimental (Beta12) sin benchmarks publicados en la informacion disponible, por lo que su calidad debe validarse en el caso de uso concreto antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Mistral-7B, via merge SLERP) |
| Parametros totales | 7.241.748.480 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, de, es, fr, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un merge de tipo SLERP (spherical linear interpolation) construido con mergekit y lazymergekit. La interpolacion combina los tensores de dos modelos base: Weyaxi/Einstein-v6-7B y argilla/CapybaraHermes-2.5-Mistral-7B. Ambos derivan de la familia Mistral-7B, lo que garantiza compatibilidad de tokenizer y arquitectura, y permite que el merge se realice capa por capa sin necesidad de reentrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en los modelos de origen. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) mas alla del propio proceso de merge. La cuantizacion la realiza mradermacher con cuantizaciones estaticas; segun la model card, las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos asistenciales.
- Razonamiento basico y respuesta a instrucciones, heredado de los modelos base del merge.
- Generacion de codigo y matematicas a nivel de modelo de 7B (sin garantias especificas documentadas).
- Soporte multilingue declarado en seis idiomas: ingles, aleman, espanol, frances, japones y chino.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su exposicion mediante APIs compatibles con OpenAI.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Prototipado de asistentes conversacionales locales: con la cuantizacion Q4_K_M (4,5 GB) el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos de dialogo sin coste de API.
- Atencion al cliente en entornos con requisitos de privacidad: al ejecutarse en local o en servidores propios, los datos no salen de la infraestructura; el contexto disponible debe confirmarse antes de disenar conversaciones largas.
- Generacion de texto multilingue: el soporte declarado de espanol, frances, aleman, japones y chino permite redactar borradores o resumir en varios idiomas con un unico modelo.
- Asistente de documentacion tecnica: puede integrarse en herramientas internas para responder preguntas sobre manuales y guias, con la cuantizacion Q8_0 (7,8 GB) si se prioriza calidad.
- Educacion y experimentacion: util en cursos y talleres para ilustrar el proceso de merge de modelos y cuantizacion GGUF con hardware asequible.
- Despliegue en edge o entornos sin GPU dedicada: las cuantizaciones Q2_K y Q3_K permiten ejecucion en CPU con llama.cpp, adecuado para demos y pruebas de concepto.
- Base para fine-tuning ligero: al estar bajo Apache 2.0, puede servir como punto de partida para adaptaciones con LoRA en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Q4_K_M ronda 4,5 GB; Q8_0 unos 7,8 GB; f16 unos 14,6 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; A100 o H100 solo si se busca throughput alto con muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q3_K o IQ4_XS, y de 8-12 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de OpenAI (por el tag endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| J.O.S.I.E.3-Beta12-7B-slerp-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Merge SLERP de Einstein-v6-7B y CapybaraHermes-2.5-Mistral-7B |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32k (segun model card original) | Apache 2.0 | safetensors, GGUF | Modelo de referencia de la familia; ampliamente testeado |
| argilla/CapybaraHermes-2.5-Mistral-7B | 7,24B | 32k (segun model card original) | Apache 2.0 | safetensors | Uno de los modelos base del merge, afinado para instrucciones |
| Weyaxi/Einstein-v6-7B | 7,24B | no disponible | no disponible | safetensors | Otro de los modelos base del merge |

La comparativa se limita a los modelos de los que se dispone informacion en la busqueda; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Modelo experimental (Beta12) sin benchmarks publicados; la calidad real en tareas concretas no esta validada.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo o datos factuales.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de disenar flujos con contexto largo.
- El soporte multilingue es declarado por el autor, pero no hay evaluaciones publicadas de calidad por idioma; el espanol puede presentar un rendimiento inferior al ingles.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en produccion sin pruebas.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para uso real se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, los modelos base del merge podrian tener condiciones adicionales; conviene revisar las licencias de Weyaxi/Einstein-v6-7B y argilla/CapybaraHermes-2.5-Mistral-7B antes de un uso comercial.
- El repositorio ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/J.O.S.I.E.3-Beta12-7B-slerp-GGUF
- Modelo base: https://huggingface.co/Goekdeniz-Guelmez/J.O.S.I.E.3-Beta12-7B-slerp
- Modelo base del merge 1: https://huggingface.co/Weyaxi/Einstein-v6-7B
- Modelo base del merge 2: https://huggingface.co/argilla/CapybaraHermes-2.5-Mistral-7B
- Pagina de descargas del autor: https://hf.tst.eu/model#J.O.S.I.E.3-Beta12-7B-slerp-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
