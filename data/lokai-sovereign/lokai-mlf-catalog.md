# Lokai-Sovereign/lokai-mlf-catalog

## Resumen

Lokai MLF Catalog es un repositorio de distribucion de paquetes de modelos (MLF, Lokai Model Format) publicado por Lokai-Sovereign para el runtime nativo modular de Lokai. No es un modelo de lenguaje individual, sino un catalogo de packs cuantizados de terceros (Prism Bonsai 27B, Qwen3.6 27B Dense, Qwen3.8 27B Dense, Qwen3 4B Instruct 2507, entre otros) empaquetados en un contenedor direccionable por shards que incluye tensores, tokenizer, configuracion, checksums, provenance y metadatos de enlace con el runtime.

El repositorio esta orientado a un flujo local-first: la aplicacion de escritorio Lokai selecciona, descarga, verifica y activa los packs segun el hardware disponible, y permite compartir capacidad de computo entre maquinas en la misma LAN (lan-swarm) sin depender de cuentas ni servicios en la nube. El repo ocupa 254,6 GB y fue creado el 10 de marzo de 2026. Su relevancia radica en proponer un formato de contenedor alternativo a GGUF/safetensors con verificacion criptografica y carga selectiva de shards, ademas de desacoplar los pesos del motor de ejecucion.

No se han publicado datos sobre arquitectura interna, numero de parametros del catalogo agregado ni contexto maximo. Tampoco hay resultados de benchmarks ni informacion sobre licencias por modelo mas alla de "other" para el repo en su conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (catalogo de packs MLF; modelos subyacentes de terceros: Prism Bonsai 27B, Qwen3.6 27B, Qwen3.8 27B, Qwen3 4B Instruct 2507, entre otros) |
| Parametros totales | no disponible (por pack individual: 27B en Prism Bonsai y Qwen3.6/3.8 27B; 4B en Qwen3 4B Instruct 2507) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0 G128, Q4_K, Q8 (segun packs listados) |
| Idiomas soportados | no disponible |
| Licencia | other (cada pack conserva la licencia y terminos de su modelo de origen) |
| Formato de pesos | MLF (contenedor shard-addressable con tensores, tokenizer, configuracion, checksums y provenance) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no entrena modelos nuevos, sino que distribuye pesos de terceros empaquetados en MLF, un formato de contenedor direccionable por shards. Cada pack incluye payloads MLF y metadatos pensados para el runtime modular nativo de Lokai, con verificacion de integridad y de limites de licencia antes de la activacion. El contenedor esta disenado para permitir que el runtime cargue solo los shards necesarios para la ruta de ejecucion seleccionada, en lugar de tratar al modelo como un archivo opaco.

El catalogo distingue entre packs instalables (que han pasado gates de runtime modular, provenance, licencia, instalacion y comportamiento) y artefactos candidatos descargables para desarrollo o extensiones de backend. El repositorio tambien menciona tipos de datos futuros (multimodales, video, imagen, audio y activos de sistema operativo) como capacidades en roadmap, no ejecutables en la vista previa actual.

No hay informacion sobre datos de entrenamiento, RLHF, DPO, tokens procesados ni innovaciones tecnicas de decodificacion especulativa o atencion lineal para los modelos empaquetados.

## Capacidades

- Distribucion verificada de packs de modelos cuantizados con checksums y provenance por shard.
- Carga selectiva de shards MLF por parte del runtime Lokai.
- Soporte de instalacion mediante la aplicacion de escritorio Lokai (sin Git, Cargo ni Python de desarrollo).
- Soporte de conversion de fuentes externas a MLF mediante el taller de modelos de Lokai (model workshop).
- Ejecucion local-first con posibilidad de compartir capacidad entre maquinas de la misma LAN (lan-swarm) con control de acceso a nivel de despliegue.
- Soporte de backends condicionales (se menciona Vulkan y CPU edge en la tabla de packs).
- Verificacion de fronteras de licencia y provenance antes de la activacion.
- Capacidades concretas de generacion de texto, codigo, razonamiento o tool calling dependen del modelo subyacente de cada pack, no del repositorio catalogo en si.

## Casos de uso

- Despliegue local de un agente con LLM en estaciones de trabajo sin conexion: la app Lokai descarga y activa un pack Qwen3.4B Q8 o 27B Q4_K y lo usa como nucleo de un asistente local sin enviar datos a servicios externos.
- Investigacion de repositorios en local: los packs Qwen3.6/Qwen3.8 27B Dense Q4_K estan etiquetados para "repo investigation" e "interactive", por lo que pueden usarse en un flujo de lectura, indexado y respuesta sobre una base de codigo alojada en disco.
- Inferencia en edge CPU con memoria limitada: el pack Prism Bonsai 27B Q1_0 G128 (3,53 GiB) esta etiquetado para "edge cpu" y "compressed capability", adecuado para demostraciones ahi donde no hay GPU.
- Flujos agenticos en primer plano: los packs de 27B estan etiquetados como "agentic foreground", orientados a interacciones de varios pasos dentro de la propia aplicacion.
- Distribucion offline en entornos restringidos: el catalogo permite descargar los zips de packs y sus checksums para trasladarlos por medios fisicos a redes aisladas.
- Evaluacion de formatos de contenedor: investigadores interesados en alternativas a GGUF o safetensors pueden inspeccionar la estructura MLF, sus mapas de tensores y su esquema de provenance.
- Desarrollo de kernels y backends: los artefactos candidatos del catalogo permiten a desarrolladores anadir soporte o mejorar velocidad sin reconvertir los pesos de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio enlaza a una pagina de resultados de hardware y modelos (https://lokai.io/performance.html), pero no se han proporcionado cifras concretas (MMLU, HumanEval, GSM8K, throughput ni latencia) en el material analizado.

## Requisitos de hardware

- VRAM estimada: depende del pack. Prism Bonsai 27B Q1_0 G128 ocupa 3,53 GiB en disco y, por el formato de cuantizacion, se ejecuta en CPU edge; Qwen3 4B Instruct 2507 Q8 ocupa 4,00 GiB; los Qwen3.6 y Qwen3.8 27B Q4_K ocupan 14,10 GiB cada uno.
- GPU recomendadas: no disponible de forma explicita. La tabla de packs menciona Vulkan como backend condicional y CPU edge, pero no enumera modelos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: previsiblemente si para los packs Q4_K de 27B (14,10 GiB) en tarjetas de 16-24 GB y para el Q8 de 4B en tarjetas de 6-8 GB; para el pack Q1_0 la ruta indicada es CPU edge.
- Opciones de despliegue: aplicacion de escritorio Lokai como via principal; compilacion desde fuente como ruta opcional de desarrollo. El repositorio indica que los packs no son releases de Transformers, GGUF, safetensors, PyTorch ni llama.cpp, por lo que vLLM, llama.cpp, Ollama y TGI no aplican directamente salvo reempaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Lokai MLF Catalog | Repos GGUF (llama.cpp) | Repos safetensors (Transformers) |
|---|---|---|---|
| Proposito | Distribucion de packs verificados para runtime Lokai | Distribucion de pesos cuantizados para llama.cpp | Publicacion de pesos para Transformers/vLLM/TGI |
| Formato | MLF shard-addressable con checksums y provenance | GGUF (archivo unico o shards) | safetensors + configuracion |
| Cuantizacion | Q1_0 G128, Q4_K, Q8 | Q2 a Q8, IQ, etc. | bf16/fp16 y cuantizaciones de terceros |
| Licencia | other (hereda la de cada modelo de origen) | variable por repo | variable por repo |
| Instalacion | App Lokai (o compilacion desde fuente) | Descarga manual + llama.cpp | pip + Transformers o servidor LLM |
| Rendimiento publicado | No disponible | Amplio ecosistema | Amplio ecosistema |
| Estado del proyecto | Vista previa publica; roadmap multimodal | Maduro | Maduro |

## Limitaciones y advertencias

- El repositorio no es un modelo individual, sino un catalogo; no debe interpretarse como un LLM unico evaluable con MMLU o HumanEval.
- No se han publicado especificaciones de arquitectura, contexto maximo ni benchmarks en el material disponible.
- La licencia "other" a nivel de repo no sustituye la licencia de cada pack: los derechos de uso comercial dependen del modelo empaquetado y deben verificarse pack por pack.
- Los packs no son ejecutables con herramientas estandar (Transformers, llama.cpp, Ollama, vLLM, TGI): requieren el runtime Lokai o una extension compatible.
- El formato MLF esta en fase de vista previa; las capacidades multimodales y de activos de sistema se describen como roadmap y no como funcionalidad operativa actual.
- Los datos de cuantizacion Q1_0 en modelos de 27B implican una perdida notable de calidad frente a Q4_K o Q8, aunque el fabricante no publique la degradacion exacta.
- No hay informacion sobre sesgos, alucinaciones o idiomas soportados para los modelos subyacentes en el material analizado.
- Riesgo de confusion de marca: la busqueda web devuelve resultados de empresas ajenas con el mismo nombre (pulseras Lokai, plataforma inmobiliaria Lokai.fr) sin relacion con este repositorio.
- El proyecto depende de la aplicacion y del motor de Lokai; no se documenta estabilidad a largo plazo del formato ni compatibilidad hacia atras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lokai-Sovereign/lokai-mlf-catalog
- Pagina oficial y descarga de la aplicacion: https://lokai.io/#download
- Repositorio del motor y runtime: https://github.com/Lokai-io/lokai-engine
- Resultados de hardware y modelos: https://lokai.io/performance.html
- Documentacion de importacion y compresion: docs/MODEL_IMPORT_AND_COMPRESSION.md (en el propio repositorio)
- Model cards individuales en el repo: model_cards/prism_bonsai_27b_q1_0_g128.md, model_cards/qwen3_6_27b_q4_k_pure.md, model_cards/qwen3_8_27b_q4_k_pure.md, model_cards/qwen3_4b_instruct_2507_q8.md
