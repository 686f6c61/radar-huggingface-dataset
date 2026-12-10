# mradermacher/ArchyCore-Msirda-4B-OneJev-GGUF

## Resumen

ArchyCore-Msirda-4B-OneJev-GGUF es la publicacion de cuantizaciones estaticas en formato GGUF del modelo multimodal medismera/ArchyCore-Msirda-4B-OneJev, realizada por el usuario mradermacher. El modelo base es un VLM de aproximadamente 4.205 millones de parametros (4,2B) orientado a tareas de agente autonomo, tool calling, codigo, ciberseguridad ofensiva y razonamiento multilingue (ingles y arabe), con una orientacion explicita hacia la ausencia de rechazos ("zero-refusal", "abliterated"). Esta publicacion no introduce pesos nuevos: su valor esta en ofrecer el modelo en una bateria de cuantizaciones listas para llama.cpp, Ollama y otros runners GGUF.

La relevancia practica de este repositorio es el despliegue: el modelo original en safetensors y bfloat16 ocupa aproximadamente 8,5 GB, mientras que las cuantizaciones Q4_K_M y Q4_K_S reducen el peso a 2,8 y 2,7 GB respectivamente, lo que permite ejecutarlo en GPU de consumo con VRAM modesta. El repositorio incluye ademas los ficheros mmproj (Q8_0 y f16) necesarios para la parte visual del modelo, lo que confirma que la torre de vision se conserva en la conversion.

La informacion disponible sobre el modelo base es escasa: no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni resultados de benchmarks. La model card del cuantizador se limita a listar los ficheros generados y a remitir a la pagina del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), segun tags del modelo base; tag "qwen3.5" sugiere linaje Qwen |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles y arabe (segun model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors y bfloat16 |

## Arquitectura y entrenamiento

El modelo base se presenta como un VLM (pipeline image-text-to-text) con torre de vision, dado que las cuantizaciones incluyen ficheros mmproj separados. El tag "qwen3.5" en la model card apunta a una arquitectura derivada de la familia Qwen, aunque no se confirma de forma explicita en la informacion disponible. El tamano de 4,2B parametros y el formato bfloat16 son los unicos datos tecnicos verificables del modelo original.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Los tags "abliterated" y "uncensored" indican que el modelo base fue sometido a un proceso de eliminacion de direcciones de rechazo, pero no se detalla la metodologia. El repositorio de mradermacher es unicamente una conversion de formato: no reentrena ni modifica los pesos mas alla de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun los tags "reasoning" y "ai-agent".
- Procesamiento de imagen y texto (image-text-to-text), con soporte multimodal a traves de los ficheros mmproj.
- Tool calling y function calling, orientado a integracion en agentes autonomos.
- Generacion de codigo, con enfasis declarado en ciberseguridad y red team.
- Capacidades multilingues limitadas a ingles y arabe segun la model card.
- Modo sin rechazos ("zero-refusal", "abliterated"): el modelo no aplica filtros de rechazo en sus respuestas.
- No se documenta modo de razonamiento explicito (etiquetas think) ni soporte de audio.

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a funciones en flujos multi-paso, adecuado para orquestacion de tareas donde se requiere que el modelo no bloquee acciones por politicas de rechazo.
- Automatizacion de tareas de red team y pentesting asistido: su orientacion a ciberseguridad y ausencia de rechazos lo hace util en entornos controlados de evaluacion de seguridad, siempre con autorizacion explicita.
- Asistencia de codigo en pipelines internos: con 4,2B parametros y cuantizacion Q4_K_M (2,8 GB) puede desplegarse en estaciones de trabajo para autocompletado y generacion de scripts.
- Procesamiento de documentos con imagen en arabe e ingles: la torre de vision permite extraer y razonar sobre capturas, formularios o diagramas en ambos idiomas.
- Despliegue en local con Ollama o llama.cpp: las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor, lo que facilita prototipado en portatiles con GPU de consumo.
- Chat conversacional sin filtros para investigacion: util en estudios sobre comportamiento de modelos abliterated y evaluacion de sesgos, en entornos aislados.
- Inferencia en servidores con vLLM o SGLang: el modelo base en safetensors y bfloat16 es compatible con estos runners para despliegue de mayor throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~2,5 GB; Q4_K_M ~3,5 GB; Q8_0 ~5,5 GB; f16 ~9,5 GB. Los ficheros mmproj anaden 0,5-0,8 GB cuando se usa la parte visual.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantizaciones Q4 o Q5. En 8 GB de VRAM es viable Q4_K_S con contexto moderado.
- GPU profesionales: A100, H100 y L40S para despliegue en bfloat16 con vLLM o SGLang y mayor concurrencia.
- Opciones de despliegue: llama.cpp, Ollama, y el modelo base en safetensors con transformers, vLLM y SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-4B-OneJev | 4,2B | no disponible | Si (VLM) | no disponible | GGUF + safetensors |
| Qwen2.5-VL-3B | 3B | 32K (referencia publica) | Si | Apache 2.0 (referencia) | GGUF + safetensors |
| Qwen2.5-VL-7B | 7B | 32K (referencia publica) | Si | Apache 2.0 (referencia) | GGUF + safetensors |
| Llama 3.2 11B Vision | 11B | 128K (referencia publica) | Si | Llama license (referencia) | GGUF + safetensors |

Los datos de los modelos comparables corresponden a informacion publica de sus respectivas familias y no a benchmarks medidos contra este modelo. No se dispone de evaluaciones comparativas directas.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay datos publicados que permitan estimar su calidad real frente a alternativas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo critico para produccion.
- Modelo "abliterated" y "zero-refusal": no aplica filtros de seguridad, lo que lo hace inadecuado para aplicaciones orientadas al usuario final sin capas de moderacion externas.
- Riesgo de alucinacion elevado: los procesos de abliteration suelen degradar la calibracion del modelo.
- Soporte limitado a ingles y arabe; no se documenta castellano.
- Contexto no documentado, lo que impide planificar cargas de contexto largo.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable segun las notas del propio autor.
- El repositorio no incluye informacion sobre sesgos conocidos ni evaluaciones de seguridad.
- Fecha de creacion del repositorio (2026) posterior a la fecha actual de referencia, lo que sugiere que los metadatos pueden no ser fiables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-OneJev-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-4B-OneJev
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-OneJev-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-4B-OneJev-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
