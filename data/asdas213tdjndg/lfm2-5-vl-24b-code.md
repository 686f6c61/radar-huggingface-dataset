# asdas213tdjndg/LFM2.5-VL-24B-Code

## Resumen

LFM2.5-VL-24B-Code es un modelo vision-language especializado en generacion de codigo y tareas de terminal, derivado de LFM2.5-VL-24B de Liquid AI. Combina un backbone MoE LFM2.5-24B-A2B con una torre de vision SigLIP2 NaFlex y un proyector multimodal, lo que permite procesar imagenes (capturas de pantalla, diagramas) junto con texto para resolver tareas de programacion.

El autor (asdas213tdjndg) lo ha afinado en dos fases: alineacion del proyector sobre Cauldron image QA y un SFT con QLoRA sobre un corpus mixto de codigo Python/Rust/C++, trayectorias de agentes de terminal (OpenHands, SWE-Gym, terminal-bench), datos de instruction-following, vision QA y conversacion informal en ingles y ruso. Ademas, aplica extension de contexto mediante YaRN RoPE (factor 2.0) hasta 262 144 posiciones.

Su relevancia radica en la combinacion de capacidades de agente de terminal con vision y tool calling nativo en formato LFM2, distribuido tanto en safetensors bf16 como en un GGUF cuantizado de 4,55 BPW pensado para GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE LFM2.5-24B-A2B + vision tower SigLIP2 NaFlex + proyector |
| Parametros totales | 24B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 2B (denominacion A2B del backbone) |
| Longitud de contexto | 262 144 posiciones (extension YaRN factor 2.0 sobre 131 072) |
| Tipos de cuantizacion | bf16 (safetensors); GGUF NVFP4/MXFP4/FP8 a 4,55 BPW; mmproj F16 |
| Idiomas soportados | Ingles y ruso (datos de entrenamiento); no disponible lista completa |
| Licencia | other (derivado de LFM Open License v1.0) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-VL-24B, con un backbone Mixture-of-Experts LFM2.5-24B-A2B (24B parametros totales, 2B activos) y una torre de vision SigLIP2 NaFlex conectada mediante un proyector. El entrenamiento se estructura en tres etapas: alineacion del proyector sobre Cauldron image QA, SFT con QLoRA (r16, incluyendo LoRA en expertos fusionados) sobre codigo, trayectorias de agentes de terminal con llamadas a herramientas nativas simples y paralelas, datos de instruction-following y conversacion EN/RU, y finalmente extension de contexto con YaRN RoPE. Los LoRA se fusionan sobre la base bf16.

Destaca el formato de razonamiento adaptativo compatible con la plantilla de chat LFM2: planificacion breve con etiquetas think solo cuando es necesario, y think vacio para emitir llamadas a herramientas de forma inmediata. Las llamadas a herramientas usan el formato nativo LFM2 (`<|tool_call_start|>...<|tool_call_end|>`), con llamadas paralelas separadas por comas en un mismo bloque.

## Capacidades

- Generacion de codigo en Python, Rust y C++ a partir de instrucciones y de imagenes (capturas de pantalla).
- Comprension de imagenes mediante SigLIP2 NaFlex (image-text-to-text), incluyendo multi-tile.
- Tool calling y function calling en formato nativo LFM2, con soporte de llamadas paralelas.
- Comportamiento de agente de terminal: trayectorias de tipo OpenHands, SWE-Gym y terminal-bench.
- Razonamiento adaptativo con etiquetas think: planificacion breve cuando se requiere, salto directo a accion cuando no.
- Soporte multilingue limitado a ingles y ruso segun los datos de entrenamiento.
- Conversacion multi-turno e instruction-following.

## Casos de uso

- Agente de terminal autonomo: el modelo puede ejecutar tareas de tipo terminal-bench y SWE-Gym emitiendo llamadas `bash(...)` nativas, lo que permite integrarlo en entornos de resolucion de bugs y automatizacion de shell.
- Reparacion de codigo a partir de capturas de pantalla: con la torre SigLIP2 y el proyector, se le puede pasar una imagen de un error o de una interfaz y pedirle que corrija el bug (ejemplo explicito de la model card: `--image screenshot.png -p "Fix the bug in this screenshot"`).
- Asistente de programacion multimodal en IDE: combinando vision y tool calling, puede leer capturas de trazas de error y proponer parches en Python, Rust o C++.
- Pipelines de CI/CD con agentes: las llamadas a herramientas paralelas permiten lanzar varias comprobaciones o comandos en un solo turno, reduciendo latencia en flujos automatizados.
- Analisis de diagramas y documentacion tecnica: interpretacion de esquemas y textos en imagen para generar codigo o explicaciones.
- Atencion tecnica en ingles y ruso: el corpus de conversacion informal EN/RU permite desplegarlo en soporte tecnico bilingue con contexto largo de hasta 262k posiciones.
- Evaluacion de agentes de investigacion: util como base para experimentos de razonamiento multi-paso con planificacion think adaptativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el recuento de parametros es sin verificar y el tamano del repo (0,9 GB) no refleja el tamano real de pesos. La model card advierte que en GPUs de 16 GB hay que usar offload parcial (`-ngl 20-40`) porque el offload completo produce OOM al codificar imagenes multi-tile en builds actuales de Blackwell.
- GPU recomendadas: no disponible; la cuantizacion GGUF NVFP4/MXFP4/FP8 esta pensada para GPUs Blackwell.
- Cabe en consumer GPU: si, con offload parcial en GPUs de 16 GB segun la model card, usando el GGUF cuantizado a 4,55 BPW.
- Opciones de despliegue: llama.cpp (llama-cli con `--mmproj`), transformers (safetensors), GGUF; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni comparativas con modelos alternativos.

## Limitaciones y advertencias

- El contexto de 262k es una extrapolacion YaRN a nivel de configuracion; la calidad degrada gradualmente mas alla de las longitudes entrenadas.
- La vision depende de mmproj; en GPUs de 16 GB el offload completo produce OOM al codificar imagenes multi-tile en builds actuales de Blackwell.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Licencia "other" derivada de LFM Open License v1.0: es un derivado modificado y no esta afiliado a Liquid AI; hay que revisar LICENSE para restricciones de uso comercial.
- Idiomas limitados a ingles y ruso segun los datos de entrenamiento; no hay garantia de calidad en castellano.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; aplican los riesgos habituales de modelos SFT sobre corpus mixtos.
- Modelo con 67 descargas y 0 likes: ecosistema de validacion muy limitado; conviene evaluar antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/asdas213tdjndg/LFM2.5-VL-24B-Code
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
