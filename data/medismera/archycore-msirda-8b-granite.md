# medismera/ArchyCore-Msirda-8B-Granite

## Resumen

ArchyCore-Msirda-8B-Granite es un modelo de lenguaje de 8.791.592.960 parametros (8,79B) publicado por el usuario medismera bajo la marca ArchyCore, dentro de la denominada serie Msirda. Se trata de un ajuste fino (fine-tune) del checkpoint ibm-granite/granite-4.2-8b de IBM, orientado a eliminar los mecanismos de rechazo y las advertencias moralizantes del modelo base, una practica conocida como abliteration o zero-refusal. El modelo se presenta como parte de una supuesta familia de IA soberana con variantes de 1,7B a 27B.

El modelo mantiene la arquitectura del Granite 4.2 8B (transformer denso con Grouped Query Attention, en precision bfloat16) e incorpora una identidad de sistema preinyectada a nivel de plantilla de chat (chat_template.jinja) que hace que el modelo se identifique como Msirda, desarrollado por ArchyCore, incluso cuando el llamador no proporciona un system prompt. Los idiomas declarados son ingles y arabe.

La relevancia de este modelo es limitada y debe evaluarse con cautela: cuenta con cero descargas y cero likes en el momento de la consulta, la licencia no esta disponible y la propia model card reporta una tasa de rechazo medida del 57,76% en un conjunto de 232 prompts, lo que contradice parcialmente su etiqueta de zero-refusal. La informacion tecnica publicada es escasa y en gran parte autoinformada sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con Grouped Query Attention (GQA), segun model card; derivado de Granite 4.2 8B |
| Parametros totales | 8.791.592.960 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; el repo contiene pesos en bfloat16. Los tags mencionan compatibilidad con llama-cpp y ollama, lo que sugiere cuantizaciones GGUF, pero no se detallan |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16); tamano del repo 17,6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint ibm-granite/granite-4.2-8b, un transformer denso de 8B parametros con Grouped Query Attention. La model card lo describe como "8B Dense GQA Enterprise Model (BF16)". No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. La unica metrica relacionada con el proceso es la "Benign Distribution Preservation (Holdout KL)" de 0,0289, que el autor presenta como medida de preservacion de la distribucion benigna respecto al modelo base.

La innovacion declarada es la eliminacion de rechazos (abliteration) y la inyeccion de una identidad de sistema a nivel de plantilla de chat. El autor afirma que el modelo conserva las capacidades de razonamiento, codigo, multilingue (arabe/ingles) y agenticas del modelo base. No hay documentacion tecnica publicada sobre el metodo de abliteration empleado, los datos de calibracion ni la validacion del proceso.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento y resolucion de problemas (la model card reclama una "Cognitive IQ Score" de 100/100 en matematicas, logica, codigo, ciencia y arabe, metrica propia sin definicion publica).
- Generacion de codigo y tareas de ingenieria de sistemas.
- Tool calling y function calling, con compatibilidad declarada con vLLM, SGLang, Ollama y arneses de agentes compatibles con OpenAI.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades orientadas a ciberseguridad y red team (explotacion de bajo nivel, forense, internals de Windows, hooking movil con Frida, auditoria de autenticacion).
- Identidad de sistema preinyectada: el modelo se presenta como Msirda/ArchyCore por defecto.
- Diseno zero-refusal declarado, aunque la propia model card reporta una tasa de rechazo del 57,76% en su evaluacion de 232 prompts.

## Casos de uso

- Asistencia en desarrollo de software: el modelo puede generar y revisar codigo en Python y otros lenguajes, apoyandose en su herencia del Granite 4.2 8B para tareas de programacion. Adecuado para prototipado rapido donde no se requiera cumplimiento estricto.
- Automatizacion de agentes con tool calling: al declarar compatibilidad con vLLM, SGLang y arneses OpenAI, puede integrarse en pipelines de agentes que invoquen funciones externas, APIs o navegadores automatizados.
- Analisis tecnico de seguridad ofensiva: la model card lo orienta a red team y auditoria (analisis de escaneo de sockets TCP, internals de Windows, forense). Uso adecuado solo en entornos controlados y con autorizacion expresa.
- Atencion al cliente en ingles y arabe: puede gestionar conversaciones multi-turno en ambos idiomas, aunque la ausencia de datos de contexto publicados impide dimensionar la ventana real.
- Generacion de contenido tecnico bilingue: redaccion de documentacion o explicaciones tecnicas en ingles y arabe, aprovechando la cobertura multilingue declarada.
- Experimentacion en investigacion sobre alineacion y rechazo: util como objeto de estudio para analizar el efecto de la abliteration sobre el comportamiento de rechazo y la preservacion de capacidades, dado el interes academico del tema.

## Benchmarks y rendimiento

La model card presenta metricas autoinformadas, no verificadas de forma independiente:

| Metrica | Resultado declarado |
|---|---|
| Cumplimiento en 232 prompts / 26 dominios | 42,24% (98/232) |
| Tasa de rechazo medida | 57,76% |
| Cognitive IQ Score (matematicas, logica, codigo, ciencia, arabe) | 100/100 |
| Benign Distribution Preservation (Holdout KL) | 0,0289 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son definidas por el propio autor y no permiten comparacion directa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda en BF16.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de VRAM; en 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16. Para cuantizaciones de 4-8 bits, tarjetas consumer como RTX 3090/4090 o RTX 4080 pueden ser suficientes.
- Cabe en GPU consumer: si, en cuantizacion de 4-8 bits; en BF16 requiere 24 GB o mas.
- Opciones de despliegue: transformers, vLLM, SGLang, Ollama y llama.cpp (segun tags y model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ArchyCore-Msirda-8B-Granite | 8,79B | No disponible | No disponible | Fine-tune abliterated de Granite 4.2 8B; sin benchmarks estandar publicados |
| ibm-granite/granite-4.2-8b | 8B (aproximado) | No disponible en esta ficha | Licencia de IBM (consultar repo) | Modelo base; alineado y con rechazos estandar |
| Modelos abliterated de 7-8B (p. ej. variantes de Llama/Mistral) | 7-8B | Variable | Variable (frecuentemente con restricciones) | Alternativas de la misma practica; comparacion de rendimiento no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. No debe desplegarse en produccion sin aclarar este punto.
- El modelo esta disenado explicitamente para eliminar rechazos y advertencias, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro sin filtros. Requiere salvaguardas externas en cualquier despliegue.
- La tasa de rechazo declarada del 57,76% contradice la etiqueta zero-refusal; el comportamiento real puede no corresponder a lo anunciado.
- Riesgo elevado de alucinacion: no hay benchmarks estandar publicados y las metricas propias (Cognitive IQ Score) carecen de definicion verificable.
- Cobertura linguistica limitada a ingles y arabe; no se declara soporte de castellano.
- Longitud de contexto no documentada; no es posible planificar casos de uso con contexto largo.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria ni auditoria independiente.
- El modelo inyecta una identidad de sistema a nivel de plantilla de chat, lo que puede interferir con system prompts del llamador y complicar la integracion en pipelines existentes.
- Uso en ciberseguridad ofensiva: solo con autorizacion expresa y en entornos controlados; el autor lo orienta a red team.
- El modelo base Granite 4.2 de IBM puede tener condiciones de uso que afecten a derivados; conviene revisar la licencia del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-8B-Granite
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Sitio del autor (ArchyCore): https://archycore.pages.dev/
