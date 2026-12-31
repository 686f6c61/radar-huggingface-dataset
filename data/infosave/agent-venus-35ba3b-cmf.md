# infosave/Agent-Venus-35BA3B-cmf

## Resumen

Agent-Venus-35BA3B en formato CMF es una distribucion cuantizada del modelo Agent-Venus-35BA3B del equipo Venus (Ant Group, `inclusionAI`), un modelo multimodal de tipo imagen-texto a texto orientado a uso de herramientas, llamadas a funciones y control de escritorio. El original es un fine-tune de Qwen4-35B-A3B con arquitectura MoE de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, capaz de leer imagenes y responder con llamadas a herramientas.

Esta version la publica el usuario `infosave` dentro del proyecto CMF, un formato y motor de inferencia escrito en Rust (`cortiq`) sin dependencia de Python, con backend CUDA, Vulkan, DX12 y Metal. El repo ocupa 125,2 GB e incluye tres cuantizaciones (`nvfp4`, `q4tp` y `q8_2f`), un codificador de vision separado (`agent-venus-35ba3b.vision.cmf`) y dos borradores para decodificacion especulativa: la cabeza MTP del propio modelo y DFlash 2 de RadixArk.

Es relevante ahora porque demuestra que un MoE de 35B con vision y capacidad de agente puede servirse en una unica GPU Blackwell desde 16 GB de VRAM con velocidades de decodificacion de 560 tok/s en `nvfp4` (778 tok/s en codigo), manteniendo una perplejidad en wikitext-2 de 9,042 frente a 8,968 de los pesos bf16 originales, y exponiendo una API compatible con OpenAI (`/v1/chat/completions` y `/v1/responses`) directamente desde el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto a texto), fine-tune de Qwen4-35B-A3B |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 32 768 tokens por defecto (`CMF_MAX_SEQ`), configurable hasta 131 072 en el ejemplo de servidor de la model card |
| Tipos de cuantizacion | `nvfp4`, `q4tp`, `q8_2f` (formato CMF) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (`.cmf`) consumido por el motor `cortiq`; archivos auxiliares `.mtp.cmf`, `.dflash.cmf` y `.vision.cmf` |

Otros datos de la model card: libreria `cortiq`, pipeline `image-text-to-text`, tamano del repo 125,2 GB, version minima del motor 0.9.76 (la 0.9.75 envia `point` como cadena en las llamadas de computer use). El modelo base es `inclusionAI/Agent-Venus-35BA3B`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con 35B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. Incorpora un codificador de vision que procesa imagenes en linea dentro de la conversacion (`image_url` en la API, `--image` en CLI) y devuelve texto y llamadas a herramientas. Segun la model card, no procesa video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la ficha proporcionada corresponde a la cuantizacion y no al modelo original. Lo que si se documenta es el mecanismo de aceleracion: decodificacion especulativa con dos borradores alternativos, la cabeza MTP propia (`<file>.mtp.cmf`) y DFlash 2 de RadixArk (`<file>.dflash.cmf`, solo CUDA), que se cargan junto al archivo principal y se localizan por nombre. Tambien existe un modo de razonamiento configurable (`--reasoning-effort` con `xhigh`, `high`, `low` u `off`, y en la API `reasoning_effort` y `enable_thinking`), con `xhigh` como valor por defecto del modelo, aunque las mediciones publicadas se hicieron con el pensamiento desactivado.

## Capacidades

- Generacion de texto multimodal: lee imagenes (capturas de pantalla, fotos) y responde sobre ellas; entrada `image-text-to-text`.
- Llamadas a herramientas y funciones (`tool-use`, `function-calling`) en formato compatible con la API `tools` de OpenAI.
- Uso de ordenador (`computer-use`) con 19 herramientas (`Click`, `Type`, `Hotkey`, `Screenshot`, etc.) y coordenadas normalizadas de 0 a 999 en ambos ejes.
- Razonamiento en varios pasos y flujos de agente, con el conjunto `conversation`, `previous_response_id` y streaming de la API Responses.
- Modo de razonamiento con esfuerzo ajustable: `xhigh` (por defecto), `high`, `low` y `off`.
- Generacion de codigo y de estructuras JSON (la model card reporta las velocidades mas altas en codigo y JSON).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa integrada con dos borradores (MTP y DFlash 2 en CUDA).
- Generacion de puntos de clic precisos sobre pestañas de escritorio (verificacion de escritorio de los autores con una captura y 19 herramientas).

## Casos de uso

- Automatizacion de escritorio (agentes de computer use): el modelo controla una interfaz grafica mediante 19 herramientas con coordenadas 0-999; se usaria como planificador de acciones en un bucle donde el programa anfitrion ejecuta las llamadas y aplica permisos y sandbox, ya que `cortiq` solo devuelve las llamadas.
- Agente de navegador con vision: procesar capturas de la pagina (`Screenshot`) y emitir clics y escritura para tareas de rellenado de formularios o extraccion de informacion, aprovechando la ventana configurable hasta 131 072 tokens para conservar historial de la sesion.
- Atencion al cliente con herramientas: atender conversaciones multi-turno donde el modelo consulta funciones (`get_weather` y similares) mediante `/v1/chat/completions` con `tools` y streaming; el flujo de Responses con `previous_response_id` reduce el estado gestionado por el cliente.
- Asistente de codigo en pipelines de CI/CD: la model card reporta 778 tok/s en `nvfp4` y 667 tok/s en `q4tp` sobre tareas de codigo, lo que permite servir revisiones, generacion de pruebas o parches con una sola GPU.
- Extraccion estructurada de datos a partir de documentos escaneados o capturas: el combo vision + tool calling permite devolver JSON (968 tok/s medidos en JSON con `nvfp4` sobre RTX PRO 6000) desde imagenes.
- Despliegue local con privacidad: `cortiq serve` expone la API OpenAI en `127.0.0.1` sin autenticacion, util para entornos donde no se puede enviar informacion a la nube; `CMF_GPU_VRAM_MB` permite limitar la VRAM y dejar expertos en RAM.
- Prototipado de agentes en portatil: la variante `q4tp` funciona en tarjetas no Blackwell, Mac y CPU, con decodificacion de 503 tok/s en la misma GPU de referencia y de 450 tok/s con la card limitada a 16 GB en `nvfp4`.

## Benchmarks y rendimiento

Rendimiento medido por los autores en una RTX PRO 6000 Blackwell Server Edition (96 GB), CUDA, `cortiq 0.9.75`, hasta 256 tokens nuevos, pensamiento desactivado, temperatura 1.0, top-p 0.95, top-k 20 y ambos borradores cargados. La columna de 16 GB fuerza el limite con `CMF_GPU_VRAM_MB=16000`.

| Metrica | `nvfp4` | `nvfp4`, 16 GB | `q4tp` | `q8_2f` |
|---|---|---|---|---|
| Decodificacion media (tok/s) | 560 | 450 | 503 | 446 |
| Codigo (tok/s) | 778 | 623 | 667 | no disponible en la informacion |
| JSON (tok/s) | 968 | no disponible | no disponible | no disponible |
| Prosa (tok/s) | 409 | no disponible | no disponible | no disponible |
| Perplejidad wikitext-2 | 9,042 | no disponible | 9,089 | 8,934 |

Referencia de perplejidad de los pesos bf16 originales en wikitext-2: 8,968. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la unica evaluacion de calidad descrita es una comprobacion de escritorio con una captura y 19 herramientas en la que las tres cuantizaciones aciertan el primer clic.

## Requisitos de hardware

- VRAM estimada: `q4tp` y el codificador de vision ocupan 32,8 GB de tarjeta con ventana de 131 072 tokens; `nvfp4` puede funcionar desde 16 GB de memoria de tarjeta; `q8_2f` requiere 64 GB de memoria o mas.
- GPU recomendadas: NVIDIA Blackwell (RTX 50, RTX PRO) para `nvfp4`; cualquier otra GPU, Mac o CPU para `q4tp`; `q8_2f` para equipos con 64 GB o mas.
- Cabe en GPU de consumo: si, con `nvfp4` desde 16 GB en RTX 50 o superiores; `q4tp` en tarjetas no Blackwell y en Apple Silicon via Metal.
- Despliegue: motor `cortiq` (Rust) con `cargo install cortiq-cli --features cuda` o sin CUDA para Vulkan, DX12 y Metal; modo servidor `cortiq serve` con API OpenAI en el mismo puerto y chat web. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato es CMF propio.
- Aceleracion: dos borradores de decodificacion especulativa (`<file>.mtp.cmf` y `<file>.dflash.cmf`), este ultimo solo en CUDA. La vision funciona en CUDA, Metal y CPU.
- Latencia y throughput: 560 tok/s de media en `nvfp4` (778 en codigo, 968 en JSON, 409 en prosa), 450 tok/s con 16 GB de VRAM en `nvfp4`, 503 tok/s en `q4tp` y 446 tok/s en `q8_2f`, con una sola peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (CMF, este) | 35B totales, ~3B activos | 32 768 por defecto, hasta 131 072 | 560 tok/s `nvfp4`; 503 `q4tp`; 446 `q8_2f` | Apache 2.0 | Hugging Face (`infosave`), motor `cortiq` |
| inclusionAI/Agent-Venus-35BA3B (bf16) | 35B totales, ~3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen4-35B-A3B (base de arquitectura) | 35B totales, ~3B activos | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |
| RadixArk/Qwen4-35B-A3B-Dflash2 (borrador) | no disponible | no disponible | no disponible | no disponible | Hugging Face (usado como borrador CUDA) |

Los datos del modelo base, Qwen4-35B-A3B y DFlash 2 no aparecen en la informacion proporcionada: solo se confirman el modelo del que se cuantiza y el borrador externo. No se dispone de comparativas de calidad (benchmarks) entre alternativas.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se contemplan otros idiomas.
- No procesa video, solo imagenes estaticas.
- El modelo base todavia no tiene datos publicados de sesgos, composicion del dataset ni tasas de alucinacion; la perplejidad ligeramente superior de las cuantizaciones (9,089 en `q4tp`, 9,042 en `nvfp4`) respecto a bf16 (8,968) indica perdida de precision esperable.
- Las cifras de velocidad son de los autores, en una unica GPU RTX PRO 6000 Blackwell, con `cortiq`, una peticion simultanea y pensamiento desactivado; en produccion con concurrencia o con el modo de razonamiento activo (`xhigh` es el valor por defecto), el throughput sera menor.
- Licencia Apache 2.0 en este repo, pero no se documenta la licencia del modelo base en la informacion disponible; verificar antes de uso comercial.
- El servidor `cortiq serve` no comprueba clave de API y por defecto escucha en todas las interfaces; usar `--host 127.0.0.1` o aislar el servicio.
- Requiere `cortiq` 0.9.76 o superior: la version 0.9.75 envia el campo `point` como cadena en las llamadas de computer use y rompe el esquema.
- `cortiq` solo devuelve las llamadas a herramientas; la ejecucion de acciones sobre el escritorio, permisos y sandbox son responsabilidad del programa anfitrion.
- El formato CMF es propietario del proyecto y no es interoperable con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible.
- Casos como el control de escritorio implican riesgo de acciones destructivas; la verificacion publicada de los autores es una comprobacion minima con 19 herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Agent-Venus-35BA3B-cmf
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Repositorio CMF / cortiq: https://github.com/infosave2007/cmf
- Documentacion del servidor (API Responses y agentes): https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Skill de computer use (herramientas, prompt de sistema y ejemplo macOS): https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Borrador externo DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Referencia externa sin relacion tecnica con el modelo (nota de prensa de Adobe Firefly AI Assistant, abril de 2026): https://news.adobe.com/news/2026/04/adobe-new-creative-agent
