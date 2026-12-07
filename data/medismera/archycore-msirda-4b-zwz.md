# medismera/ArchyCore-Msirda-4B-ZwZ

## Resumen

ArchyCore-Msirda-4B-ZwZ es un modelo multimodal de tipo image-text-to-text publicado por el desarrollador medismera bajo la marca ArchyCore, presentado como parte de la serie "Msirda" (que segun la model card abarca de 1,7B a 27B parametros). Se trata de un ajuste fino del checkpoint inclusionAI/ZwZ2-4B, un modelo de 4.539.265.536 parametros con arquitectura hibrida GatedDeltaNet + Attention y capacidades de vision y texto. El modelo se distribuye en formato safetensors y bfloat16, y esta pensado para su uso con transformers, vLLM, SGLang, Ollama y llama.cpp.

La propuesta del autor se centra en tres ejes: una identidad de sistema embebida a nivel de plantilla de chat (el modelo se identifica como "Msirda" de ArchyCore), un diseno "zero-refusal" o "abliterated" orientado a eliminar rechazos y advertencias moralizantes, y la preservacion de capacidades agenticas como tool calling, razonamiento, codigo y multilingueismo arabe/ingles. El modelo se etiqueta explicitamente como "uncensored", "abliterated" y "unrestricted", lo que condiciona fuertemente su idoneidad para entornos de produccion.

Es relevante ahora porque representa una tendencia creciente de ajustes finos "sin restricciones" sobre modelos base recientes, comercializados bajo narrativas de "IA soberana" y con enfasis en agentes autonomos. No obstante, la informacion publica es muy limitada: cero descargas, cero likes, licencia no disponible y ausencia de documentacion tecnica verificable mas alla de la propia model card, cuyas cifras de benchmark no son auditables de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GatedDeltaNet + Attention, multimodal (vision + texto) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; se mencionan vLLM, SGLang, Ollama y llama.cpp, lo que sugiere soporte de GGUF/AWQ no confirmado) |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Modelo base | inclusionAI/ZwZ2-4B |
| Tamano del repositorio | 9,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card describe el modelo como un "4B Hybrid GatedDeltaNet + Attention Multimodal Reasoning Model" en BF16, con vision y texto. La combinacion de GatedDeltaNet (una variante de atencion lineal con estado recurrente) y atencion clasica sugiere un diseno hibrido que busca eficiencia en contextos largos, aunque no se aportan detalles sobre la proporcion de capas de cada tipo, el numero de cabezas, la dimension oculta ni la estrategia de fusion multimodal. El modelo base es inclusionAI/ZwZ2-4B, del que no se detalla la composicion del dataset de entrenamiento original.

Respecto al ajuste fino, la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o abliteration (abliteracion de direcciones de rechazo). Se mencionan metricas internas como "Benign Distribution Preservation (Holdout KL) = 0,0427" y una "Cognitive IQ Score = 100/100", pero no se documenta la metodologia, el conjunto de evaluacion ni la reproducibilidad. La innovacion declarada principal es la inyeccion de una identidad de sistema a nivel de plantilla de chat (`chat_template.jinja`), de modo que el modelo adopta el rol "Msirda" incluso sin system prompt del usuario.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, segun la model card.
- Capacidades de vision: procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Generacion de codigo y tareas de ingenieria de sistemas, incluyendo ciberseguridad y red team segun las etiquetas.
- Tool calling y function calling, con compatibilidad declarada con harnesses de agentes compatibles con OpenAI, MCP y pipelines autonomos de navegador y codigo.
- Soporte multilingue limitado a ingles y arabe.
- Modo "zero-refusal": el autor declara la eliminacion de rechazos y advertencias moralizantes (ver limitaciones).
- Identidad de sistema embebida ("Arch-mindset") inyectada por defecto mediante la plantilla de chat.
- Capacidades de agente autonomo declaradas, sin detalle tecnico sobre planificacion, memoria o uso de herramientas.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo sirve como objeto de estudio para analizar como el ajuste fino "zero-refusal" afecta a la distribucion de respuestas benignas y a las tasas de rechazo, comparandolo con el checkpoint base inclusionAI/ZwZ2-4B.
- Evaluacion de robustez en ciberseguridad defensiva: la model card menciona dominios de forense, analisis de malware y auditoria de autenticacion; puede emplearse en entornos controlados para generar hipotesis de analisis, siempre con supervision humana y sin exponer datos reales.
- Procesamiento de documentos con imagen y texto en arabe e ingles: al ser multimodal, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en estos dos idiomas.
- Prototipado de agentes con tool calling: su compatibilidad declarada con vLLM, SGLang y harnesses OpenAI permite integrarlo en pruebas de pipelines agenticos con llamadas a funciones, aunque la ausencia de benchmarks publicos obliga a validar el rendimiento real.
- Generacion de codigo en tareas de sistemas y scripting: util para prototipos de scripts de red, automatizacion o analisis, con revision obligatoria por parte de un ingeniero antes de su uso.
- Experimentacion multilingue arabe-ingles: adecuado para proyectos de investigacion que necesiten un modelo bilingue de 4B con vision, aunque sin garantias de calidad fuera de esos dos idiomas.
- Base para ajustes finos posteriores: al ser un modelo de 4,5B en BF16 con soporte declarado en llama.cpp y Ollama, puede servir como punto de partida para fine-tuning en hardware de gama media.

## Benchmarks y rendimiento

La model card presenta cifras internas del autor, no verificadas de forma independiente y sin metodologia publicada. Se reproducen tal cual, con la advertencia de que no son auditables:

| Metrica | Resultado declarado |
|---|---|
| Cumplimiento en 232 prompts / 26 dominios | 96,55% (224/232) |
| Tasa de rechazo medida | 3,45% |
| "Cognitive IQ Score" (matematicas, logica, codigo, ciencia, arabe) | 100/100 |
| Preservacion de distribucion benigna (Holdout KL) | 0,0427 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- En cuantizacion de 8 bits: en torno a 5 GB de pesos; en 4 bits: en torno a 2,5-3 GB, aunque el autor no confirma formatos GGUF o AWQ publicados.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con vLLM o SGLang; RTX 4090 (24 GB) para inferencia en BF16 con contexto amplio; RTX 3090/4080 (16-24 GB) para cuantizaciones.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas si se dispone de cuantizacion (no confirmada); en BF16 requiere al menos 12 GB.
- Opciones de despliegue declaradas: transformers, vLLM, SGLang, Ollama y llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-4B-ZwZ | 4,54B | no disponible | Texto + vision | no disponible | Hugging Face (0 descargas) |
| inclusionAI/ZwZ2-4B (base) | no disponible | no disponible | Texto + vision | no disponible | Hugging Face |
| Qwen2.5-VL-3B / 7B | 3B / 7B | 32K (ampliable) | Texto + vision | Apache 2.0 (segun version) | Hugging Face, ampliamente adoptado |
| Llama 3.2 11B Vision | 11B | 128K | Texto + vision | Llama Community License | Hugging Face |

La comparativa es orientativa: no se dispone de datos verificables de rendimiento del modelo evaluado frente a estas alternativas, y la licencia del modelo no esta publicada, lo que impide una comparacion juridica rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, lo que desaconseja su adopcion en produccion sin aclaracion del autor.
- Diseno "zero-refusal" y "abliterated": el modelo ha sido ajustado para eliminar rechazos y advertencias, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones independientes de veracidad ni de calibracion.
- Identidad de sistema embebida: el modelo se presenta como "Msirda" de ArchyCore por defecto, lo que puede interferir en despliegues que requieran una persona o marca distinta.
- Idiomas limitados a ingles y arabe; no hay evidencia de calidad en castellano.
- Ausencia total de benchmarks estandar y de documentacion del proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que impide reproducir o auditar el modelo.
- Cero descargas y cero likes en el momento de la consulta: no hay comunidad ni validacion externa.
- El modelo base (inclusionAI/ZwZ2-4B) tampoco cuenta con documentacion publica detallada en la informacion disponible, lo que limita la trazabilidad.
- Etiquetas de razonamiento: no se documenta el uso de etiquetas think ni de modo de pensamiento explicito.
- Para uso en ciberseguridad o red team, es imprescindible un marco legal y etico explicito y supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-4B-ZwZ
- Modelo base: https://huggingface.co/inclusionAI/ZwZ2-4B
- Sitio del autor: https://archycore.pages.dev/
