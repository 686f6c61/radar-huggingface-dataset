# itlabsofficial/gazi-ai

## Resumen

Gazi AI es un repositorio publicado por itlabsofficial que distribuye el IDE de escritorio Gazi AI Desktop junto con el motor CUDA nativo Gazi Native CUDA 12.8 Engine y dos pesos de modelo locales en formato propietario `.gazi` con firma Ed25519: Frankenstein 35B Hybrid (16,76 GiB) y Gazi Core Qwen 4 35B (18,26 GiB). El repositorio tiene un tamano de 11,4 GB y se publica bajo licencia Apache 2.0.

El proyecto se presenta como un entorno de desarrollo local con capacidades de agente (edicion de archivos, terminal, RAG persistente, busqueda web y navegador en sandbox) y como soporte para ejecutar modelos MoE dispersos de 35B en GPU de consumo con 4-6 GB de VRAM. Incluye instaladores autocontenidos para Windows x64 (ZIP portable de 3,37 GiB) y Linux x86_64 (AppImage de 3,93 GiB) que no requieren Python, CUDA Toolkit ni Docker.

La relevancia actual del proyecto radica en su propuesta de inferencia local de modelos de 35B en VRAM reducida mediante arquitecturas MoE dispersas y un motor CUDA propio, aunque la informacion publicada en la model card es fundamentalmente comercial y no detalla la arquitectura interna de los pesos ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (segun la model card: "35B Sparse MoE"); detalles internos no disponibles |
| Parametros totales | 35B (segun la model card, para ambos pesos: Frankenstein 35B Hybrid y Gazi Core Qwen 4 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K-1,5M (segun la model card, para Gazi Core Qwen 4 35B); no disponible para Frankenstein 35B Hybrid |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato propietario `.gazi` con firma Ed25519) |
| Idiomas soportados | no disponible (la model card menciona velocidad en turco, TR, para Frankenstein 35B Hybrid) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.gazi` (formato propietario firmado con Ed25519); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible describe los pesos como modelos MoE dispersos de 35B de parametros totales, con capacidad declarada de ejecutarse en 4-6 GB de VRAM. La model card menciona dos variantes: Frankenstein 35B Hybrid, orientada a codigo y velocidad en turco, y Gazi Core Qwen 4 35B, orientada a contexto ultralargo y vision multilingue. No se publican detalles sobre el numero de expertos, los parametros activos por token, la dimension de las capas, el mecanismo de atencion ni si se emplea atencion lineal o hibrida.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas concretas mas alla de la propia arquitectura MoE dispersa y el motor CUDA propietario. El proyecto incluye una referencia a un DOI de Zenodo (10.5281/zenodo.24791700) que podria contener documentacion tecnica adicional, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y codigo, con enfasis declarado en tareas de programacion (HumanEval 97,6% y SWE-bench Mini 68,0% segun la model card para Frankenstein 35B Hybrid).
- Razonamiento multi-paso y soporte de agentes: la model card describe un agente local de archivos y terminal con vinculacion de carpetas de proyecto, checkpoints de deshacer y previsualizacion de diffs.
- Tool calling y function calling: el IDE incluye servidores MCP (Model Context Protocol) y extensiones, ademas de herramientas de agente integradas.
- Vision multimodal nativa: la model card indica vision multimodal con "0 MB de VRAM extra" y OCR de PDF y documentos de Office.
- RAG persistente (`/learn`, `/rag`) y memoria de perdida aprendida (`/loss`).
- Busqueda web integrada (`/search`, `/research`) y navegador de agente en sandbox.
- Capacidades multilingues: la model card menciona velocidad en turco (TR) para Frankenstein 35B Hybrid; no se detalla la lista completa de idiomas.
- Integracion con proveedores externos opcionales: Claude, OpenAI, Gemini y Ollama en el mismo espacio de trabajo.

## Casos de uso

- Desarrollo de codigo asistido en local: el IDE permite editar archivos de proyecto con previsualizacion de diffs y checkpoints de deshacer, usando Frankenstein 35B Hybrid con un rendimiento declarado de 83,7 tok/s en codigo sobre 6 GB de VRAM.
- Agente de terminal y automatizacion de tareas: el agente local con vinculacion de carpetas de proyecto puede ejecutar comandos y modificar archivos, adecuado para tareas de refactorizacion o scripts repetitivos en entornos sin conexion.
- Analisis de documentos con OCR y vision: la vision multimodal nativa y el OCR de PDF y Office permiten anotar y consultar documentos tecnicos sin enviar datos a la nube.
- Atencion al cliente o asistencia tecnica con contexto largo: Gazi Core Qwen 4 35B declara contextos de 64K a 1,5M tokens, adecuado para conversaciones multi-turno sobre documentacion extensa.
- Investigacion web asistida: las herramientas `/search` y `/research` con navegador en sandbox permiten recopilar y resumir informacion de la web dentro del flujo del IDE.
- Despliegue en estaciones de trabajo con GPU de consumo: los instaladores autocontenidos para Windows y Linux y el requisito de 4-6 GB de VRAM facilitan la ejecucion en equipos sin CUDA Toolkit ni Docker.
- Entornos con requisitos de privacidad: la model card indica que chats y codigo permanecen en el dispositivo, con APIs en la nube opcionales, adecuado para equipos que no pueden enviar codigo a servicios externos.

## Benchmarks y rendimiento

Los datos de benchmarks aparecen unicamente en la model card y corresponden a los pesos distribuidos por separado en otros repositorios, no al repositorio `gazi-ai` en si:

| Metrica | Frankenstein 35B Hybrid | Gazi Core Qwen 4 35B |
|---|---|---|
| SWE-bench Mini | 68,0% | no disponible |
| HumanEval | 97,6% | no disponible |
| Velocidad de generacion (6 GB VRAM) | 83,7 tok/s (codigo), 69,0 tok/s (turco) | 44,4-53,6 tok/s (27 tok/s con 4 GB) |
| Prefill | no disponible | 167,7 tok/s |
| Contexto | no disponible | 64K-1,5M |

No se han publicado resultados de benchmarks comparativos con modelos de referencia (MMLU, GSM8K, etc.) en la informacion disponible, ni detalles sobre el metodo de evaluacion de SWE-bench Mini o HumanEval.

## Requisitos de hardware

- VRAM estimada: 4-6 GB para ejecutar los modelos MoE de 35B segun la model card (27 tok/s con 4 GB para Gazi Core Qwen 4 35B; 83,7 tok/s con 6 GB para Frankenstein 35B Hybrid).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona CUDA 12.8 como requisito del motor nativo.
- Cabe en GPU de consumo: si, segun la model card, en el rango de 4-6 GB de VRAM.
- Opciones de despliegue: motor propietario Gazi Native CUDA 12.8 Engine incluido en los instaladores de escritorio (Windows x64 y Linux x86_64); no se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni otros runners, aunque el IDE puede conectarse a Ollama como proveedor externo.
- Latencia y throughput: 83,7 tok/s en codigo y 69,0 tok/s en turco para Frankenstein 35B Hybrid con 6 GB; 44,4-53,6 tok/s y 167,7 tok/s de prefill para Gazi Core Qwen 4 35B; 27 tok/s con 4 GB.
- Tamano en disco: pesos de 16,76 GiB (Frankenstein 35B Hybrid) y 18,26 GiB (Gazi Core Qwen 4 35B); instaladores de 3,37 GiB (Windows) y 3,93 GiB (Linux).

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no se conocen los parametros activos, la arquitectura interna ni los resultados en benchmarks estandar (MMLU, GSM8K, etc.) de los pesos de Gazi AI. Como referencia estructural, se comparan con modelos MoE de tamano similar en cuanto a parametros totales y contexto declarado:

| Modelo | Parametros totales | Contexto | Licencia | Formato de pesos |
|---|---|---|---|---|
| Gazi AI (Frankenstein 35B Hybrid) | 35B (MoE) | no disponible | Apache 2.0 | `.gazi` propietario |
| Gazi AI (Gazi Core Qwen 4 35B) | 35B (MoE) | 64K-1,5M | Apache 2.0 | `.gazi` propietario |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables; la comparativa queda como no disponible.

## Limitaciones y advertencias

- La model card es fundamentalmente material promocional: no detalla arquitectura interna, parametros activos, datos de entrenamiento ni metodologia de evaluacion.
- Los benchmarks declarados (HumanEval 97,6%, SWE-bench Mini 68,0%) no incluyen informacion sobre el conjunto de evaluacion, el prompt utilizado ni comparacion con modelos de referencia, por lo que deben tratarse con cautela.
- Los pesos se distribuyen en formato propietario `.gazi` firmado con Ed25519, lo que limita su uso con runners estandar (llama.cpp, vLLM, TGI) y ata la ejecucion al motor Gazi Native CUDA 12.8 Engine.
- El repositorio `gazi-ai` tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion de la comunidad.
- No se especifican sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; la unica referencia linguistica es la velocidad en turco.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario de pesos y el motor CUDA propio pueden introducir dependencias de facto no cubiertas por la licencia del modelo.
- No hay informacion sobre el pipeline de la tarea ni sobre el contenido exacto de los 11,4 GB del repositorio mas alla de los instaladores y las referencias a los pesos.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) son posteriores a la fecha habitual de consulta, lo que conviene verificar antes de usar el proyecto en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itlabsofficial/gazi-ai
- Pesos Frankenstein 35B Hybrid: https://huggingface.co/itlabsofficial/frankenstein-35b-hybrid
- Pesos Gazi Core Qwen 4 35B: https://huggingface.co/itlabsofficial/gazi-core-qwen4-35b
- GitHub: https://github.com/ITLABSofficial/gazi-ai
- Sitio web: https://itlabsai.com
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24791700
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
