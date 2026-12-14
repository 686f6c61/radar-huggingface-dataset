# lensetek/lensetek-edge-ai-agent

## Resumen

Lensetek Edge AI Agent es un repositorio de Hugging Face publicado por la organizacion lensetek que, pese a su nombre, no contiene pesos de un modelo de lenguaje en si mismo. Se trata de un *harness* (arnes) de aplicacion y un estudio local de IA en el borde (edge) que empaqueta una interfaz web, una API compatible con OpenAI (`/v1/chat/completions`), RAG sobre SQLite en modo air-gapped, orquestacion de agentes (LangChain, CrewAI, AutoGen) y un pipeline de voz en tiempo real con deteccion de interrupcion (barge-in). El repositorio funciona como hub de codigo de la suite y delega la inferencia en modelos GGUF externos de la propia organizacion, en concreto el `lensetek-edge-loop-3b-GGUF` en cuantizacion Q4_K_M.

El objetivo declarado es ofrecer un espacio de trabajo autocontenido que corra en hardware de consumo (mini PCs, SBCs, portatiles) con un consumo de RAM inferior a 2,5 GB, sin dependencia de servicios en la nube ni claves de API externas. Incluye un CLI de agente autonomo (`cli-agent/`), un orquestador MCP universal, busqueda web headless (Bing y Google) y un sistema de plugins bajo demanda (tutor, contabilidad por partida doble, IoT Studio, mesa de trading).

La relevancia actual radica en la propuesta de despliegue local de agentes con API compatible con OpenAI para integrarse en herramientas como Cursor o Continue.dev, y en la inclusion de voz manos libres con Whisper y Kokoro TTS. No obstante, la informacion disponible sobre el modelo subyacente es muy limitada: el repositorio no publica arquitectura, numero de parametros, contexto ni benchmarks, y el modelo base figura como "en cola de subida".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un harness de aplicacion; el modelo subyacente referenciado es `lensetek-edge-loop-3b`) |
| Parametros totales | no disponible (el modelo referenciado se denomina "3B" por nombre, sin confirmacion tecnica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~1,93 GB) para el modelo referenciado; BF16 Safetensors (~6 GB) para el base 16 bits |
| Idiomas soportados | no disponible (la documentacion del repositorio esta en ingles, indonesio y chino simplificado; no se especifican idiomas del modelo) |
| Licencia | MIT |
| Formato de pesos | no aplica a este repositorio (codigo de aplicacion); el modelo referenciado se distribuye en GGUF y Safetensors BF16 |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino el codigo de una aplicacion de escritorio/servidor que actua como capa de orquestacion. La inferencia se delega en `llama.cpp` (servidor `llama-server`) con soporte de multiples adaptadores LoRA en formato `.gguf` apilables con control de escala. La pila incluye un servidor HTTP compatible con la API de OpenAI, un motor de RAG sobre SQLite pensado para entornos sin conexion, busqueda web headless y un orquestador MCP que gestiona servidores Stdio (`fetch`, `playwright-headless`, etc.).

No se dispone de informacion sobre la arquitectura del modelo subyacente `lensetek-edge-loop-3b`: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF/DPO. La model card afirma "100% tool accuracy y cero alucinacion" para el modelo cuantizado, pero se trata de una afirmacion del autor sin evidencia publicada (benchmarks, evaluaciones reproducibles) en la informacion disponible.

## Capacidades

- Inferencia de texto local mediante modelos GGUF a traves de `llama.cpp`.
- Comprension de vision (mencionada en la descripcion del espacio de trabajo, sin detalle tecnico).
- Voz en tiempo real manos libres con deteccion de interrupcion (barge-in), usando Whisper para reconocimiento y Kokoro para sintesis (TTS).
- API compatible con OpenAI (`/v1/chat/completions`) para integracion con SDK de Python/Node, LangChain, CrewAI, AutoGen, Cursor y Continue.dev.
- Soporte de tool calling y function calling a traves de la capa compatible con OpenAI (la model card afirma alta precision en uso de herramientas).
- Orquestacion de agentes multi-paso mediante el harness CLI y el orquestador MCP universal.
- Busqueda web headless integrada (Bing y Google) sin claves de API externas.
- Sistema de plugins bajo demanda: Tutor Mode (PDF/DOCX/MD + SQLite + quiz + mapas mentales SVG), contabilidad por partida doble, IoT Studio (pyserial + arduino-cli) y mesa de trading (OHLCV + EMA/RSI/MACD).
- Soporte de multiples adaptadores LoRA `.gguf` apilables sobre `llama-server`.

## Casos de uso

- Asistente de voz local en dispositivos de borde: el pipeline Whisper + Kokoro con barge-in permite conversaciones manos libres en una SBC o mini PC, sin enviar audio a la nube, adecuado para entornos con requisitos de privacidad.
- Agente autonomo en portatiles con poca RAM: el harness CLI con modelos GGUF de ~1,93 GB y consumo inferior a 2,5 GB permite ejecutar tareas multi-paso (busqueda web, lectura de ficheros, llamadas a herramientas) en hardware sin GPU dedicada.
- Integracion en IDE con API compatible con OpenAI: apuntando Cursor o Continue.dev al endpoint `/v1/chat/completions` local, se obtiene autocompletado y asistencia de codigo sin coste por token ni salida de datos.
- RAG air-gapped sobre documentacion interna: el motor SQLite sin conexion permite indexar PDF/DOCX/MD y consultarlos con el modelo local en entornos sin acceso a internet (defensa, sanidad, industria).
- Automatizacion de navegacion web: el plugin `playwright-headless` via MCP permite scraping y extraccion de datos estructurados en pipelines de investigacion o monitorizacion.
- Docencia y formacion: el plugin Tutor Mode genera cuestionarios, tarjetas de memoria y mapas mentales SVG a partir de apuntes, ejecutandose en el equipo del estudiante sin cuotas de API.
- Prototipado de agentes con LangChain/CrewAI: el servidor local emula la API de OpenAI, de modo que los equipos pueden desarrollar y depurar agentes sin gastar credito en la nube y luego desplegar en produccion con el mismo codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "100% tool accuracy" y "zero-hallucination" para el modelo `lensetek-edge-loop-3b-GGUF`, pero no aporta metodologia, conjunto de evaluacion ni cifras verificables (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/RAM para inferencia: el modelo referenciado en Q4_K_M ocupa ~1,93 GB y la model card indica ejecucion con RAM inferior a 2,5 GB en mini PC, SBC o CPU.
- GPU recomendadas: no disponible. El diseno apunta a CPU como objetivo principal; para la variante BF16 (~6 GB) se requeriria una GPU con al menos 6-8 GB de VRAM (estimacion, no confirmada por el autor).
- Cabe en GPU de consumo: previsiblemente en RTX 3060/4060 y superiores para la variante BF16; la variante Q4_K_M esta pensada para CPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (nucleo del stack), API compatible con OpenAI, integracion con LangChain, CrewAI, AutoGen, SDK de OpenAI y clientes como Cursor o Continue.dev. Se menciona un toolkit de conversion para WebGPU ONNX y Apple Silicon MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Lensetek Edge AI Agent (este repo) | no disponible (modelo referenciado "3B") | no disponible | MIT | Harness de agentes + API OpenAI local + voz |
| Ollama | no aplica (runtime) | depende del modelo | MIT | Runtime local de modelos GGUF con API compatible |
| LocalAI | no aplica (runtime) | depende del modelo | MIT | Servidor compatible con OpenAI para modelos locales |
| llama.cpp (`llama-server`) | no aplica (runtime) | depende del modelo | MIT | Motor de inferencia GGUF con servidor HTTP |

La comparacion directa con modelos de lenguaje no es posible porque este repositorio no publica pesos propios ni especificaciones del modelo subyacente. Frente a Ollama o LocalAI, la propuesta de Lensetek anade una capa de aplicacion (voz, RAG SQLite, plugins, MCP) sobre `llama.cpp`, pero carece de la madurez, documentacion y comunidad de esos proyectos.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es codigo de aplicacion. Cualquier evaluacion del modelo debe hacerse sobre `lensetek-edge-loop-3b-GGUF`, cuyo repositorio base figura como "en cola de subida".
- Ausencia total de datos tecnicos verificables: arquitectura, parametros, contexto, datos de entrenamiento y benchmarks no estan publicados.
- Las afirmaciones de "100% tool accuracy" y "cero alucinacion" no estan respaldadas por evaluaciones reproducibles; deben tratarse como marketing hasta su verificacion independiente.
- Riesgo de alucinacion inherente a modelos de ~3B en tareas de razonamiento complejo; no se documentan mitigaciones.
- Idiomas soportados no especificados; el modelo podria tener un rendimiento desigual fuera del ingles.
- Proyecto con 0 descargas y 1 like en el momento de la consulta: madurez y mantenimiento inciertos, a pesar de la actividad reciente (actualizacion en noviembre de 2026).
- La licencia MIT del repositorio cubre el codigo, pero no se aclara la licencia del modelo subyacente ni de los datasets usados en su entrenamiento.
- Dependencia de `llama.cpp` y de scripts de instalacion remotos (`irm ... | iex`, `curl ... | bash`): riesgo de seguridad en entornos corporativos; conviene auditar los scripts antes de ejecutarlos.
- El soporte de voz requiere dependencias adicionales (Whisper, Kokoro, `edge-tts`) cuyo rendimiento en CPU no se cuantifica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lensetek/lensetek-edge-ai-agent
- Modelo GGUF referenciado: https://huggingface.co/lensetek/lensetek-edge-loop-3b-GGUF
- Modelo base BF16 referenciado: https://huggingface.co/lensetek/lensetek-edge-loop-3b
- Sitio web oficial: https://lensetek.com
- Organizacion en GitHub: https://github.com/lensetek-int
- Repositorio del harness CLI: https://github.com/lensetek-int/local-agent-harness
- Toolkit de conversion (referenciado en la model card): `converter/README.md` dentro del repositorio
- Notebook de auto-conversion en Colab (referenciado): `converter/lensetek_converter_colab.ipynb`
