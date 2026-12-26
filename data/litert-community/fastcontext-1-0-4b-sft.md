# litert-community/FastContext-1.0-4B-SFT

## Resumen

FastContext-1.0-4B-SFT en formato LiteRT-LM es una conversion del modelo microsoft/FastContext-1.0-4B-SFT realizada por la comunidad litert-community para ejecucion on-device con el runtime LiteRT-LM de Google. FastContext es un sub-agente ligero especializado en exploracion de repositorios de codigo: descubre ficheros y reune evidencia mediante llamadas paralelas a herramientas (READ, GLOB y GREP). Su backbone es Qwen3-4B-Instruct con arquitectura Qwen3ForCausalLM, de 4.000 millones de parametros.

El modelo resuelve un problema concreto de los agentes de programacion: la busqueda y lectura de contexto dentro de repositorios grandes sin saturar la ventana del modelo principal ni requerir infraestructura en la nube. Al estar cuantizado en int4 por bloques y empaquetado en `.litertlm`, puede ejecutarse en el GPU de un telefono, en un Raspberry Pi 5 o en un Mac, con velocidades medidas de 18-20 tok/s de decodificacion en un Galaxy S26 y 74,5 tok/s en un Mac Studio M4 Max.

Es relevante ahora por dos motivos: la disponibilidad de un runtime movil maduro (LiteRT-LM 0.19+) que delega todas las operaciones en GPU, y porque el modelo original y su paper han sido retirados (repositorio archivado el 2026-06-28, paper retirado de arXiv el 2026-06-30), lo que convierte esta conversion bajo licencia MIT en uno de los pocos puntos de acceso practicos al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, Qwen3ForCausalLM (backbone Qwen3-4B-Instruct) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card advierte de degradacion en GPU con prompts superiores a ~2.048 tokens |
| Tipos de cuantizacion | int4 por bloques (blockwise int4; variante block128 en `model_block128.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); `model.litertlm` 2,67 GB y `model_block128.litertlm` 2,48 GB |
| Libreria | litert-lm |
| Pipeline | text-generation |
| Tamano del repo | 15,4 GB |
| Modelo base | microsoft/FastContext-1.0-4B-SFT |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de 4B parametros en configuracion `Qwen3ForCausalLM`, lo que permite reutilizar directamente el conversor y el runtime existentes de Qwen3 sin modificaciones estructurales. La conversion a LiteRT-LM aplica cuantizacion int4 por bloques: la variante `block128` usa bloques de 128 y esta destinada al GPU de telefonia movil; la variante estandar `model.litertlm` esta orientada a GPU de Mac o CPU.

Respecto al entrenamiento del modelo original, la model card de esta conversion no documenta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en la fase SFT. No hay datos disponibles al respecto, agravado por el hecho de que el paper asociado (arXiv:2606.14066) fue retirado el 2026-06-30 y los repositorios fuente de Microsoft ya no estan disponibles en Hugging Face Hub. La unica innovacion tecnica documentada en esta ficha corresponde a la conversion: el 2026-11-16 se reescribio el grafo de prefill y decode de ambos ficheros para el backend GPU, sin modificar ningun peso.

## Capacidades

- Generacion de texto orientada a un proposito muy especifico: exploracion de repositorios y recopilacion de evidencia.
- Tool calling y function calling, con enfasis en llamadas paralelas a las herramientas READ, GLOB y GREP.
- Razonamiento multi-paso como sub-agente dentro de un pipeline de agente de programacion.
- Descubrimiento de estructura de proyectos: identificacion de ficheros de entrada, configuracion (`pyproject.toml`, `setup.py`, `setup.cfg`) y rutas relevantes.
- Ejecucion on-device sin conexion mediante LiteRT-LM, con delegacion completa de operaciones al GPU (1.674 operaciones delegadas medidas en Galaxy S26).
- Compatibilidad con el runtime WebGPU para ejecucion en navegador a traves del demo de chat de LiteRT-LM.
- Capacidades multilingues: no disponibles.
- No se documentan modos de razonamiento extendido, vision, audio ni etiquetas think.

## Casos de uso

- Sub-agente de descubrimiento de repositorio: integrado en un agente de codigo mayor, el modelo recibe la tarea de localizar los ficheros relevantes para entender un punto de entrada y emite llamadas paralelas GLOB/GREP/READ. Es adecuado porque esta especializado exactamente en esa tarea y es lo bastante pequeno para no competir por recursos con el modelo principal.
- Asistentes de IDE en telefono o tableta: con 2,48-2,67 GB de peso y 20,4 tok/s en un Galaxy S26, puede ofrecer busqueda semantica sobre un proyecto local sin enviar codigo a la nube.
- Revision de codigo en Edge y CI con restricciones de conectividad: ejecutado en un Raspberry Pi 5 via CPU con 4 hilos (1,5 tok/s, prefill 10 tok/s), sirve para tareas de descubrimiento no sensibles a la latencia en entornos aislados.
- Clasificacion y enumeracion de ficheros en pipelines de documentacion: dado un arbol de directorios, el modelo puede enumerar que ficheros hay que leer para documentar un modulo, tal como se demuestra en el ejemplo de la CLI con `main.py`, `__main__.py`, `pyproject.toml`, `setup.cfg` y `setup.py`.
- Demo interactivo en navegador para evaluacion rapida: el demo WebGPU de LiteRT-LM carga `model.litertlm` desde la rama `web` (2,66 GB) y permite probar el modelo sin instalacion local, util para equipos que evaluan modelos antes de adoptarlos.
- Enrutamiento previo en sistemas RAG sobre codigo: el modelo puede decidir que ficheros recuperar antes de invocar un LLM mas grande, reduciendo el coste de tokens de contexto en el modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT | Fichero |
|---|---|---:|---:|---:|---:|---|
| Mac Studio M4 Max | LiteRT-LM 0.14.0 | GPU | 74,5 tok/s | 964 tok/s | 279 ms | `model.litertlm` (fichero anterior) |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 7,5 tok/s | 86 tok/s | 2,47 s | `model_block128.litertlm` |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 7,1 tok/s | 37 tok/s | 5,61 s | `model.litertlm` |
| Galaxy S26 | LiteRT-LM 0.19.0 | GPU | 18,4 tok/s | 168 tok/s | no disponible | `model.litertlm` (24-11-16 y posteriores) |
| Galaxy S26 | LiteRT-LM 0.19.0 | GPU | 20,4 tok/s | 170 tok/s | no disponible | `model_block128.litertlm` |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 1,5 tok/s | 10 tok/s | 26,04 s | `model_block128.litertlm` |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 1,4 tok/s | 10 tok/s | 28,46 s | `model.litertlm` |

## Requisitos de hardware

- VRAM/RAM: alrededor de 2,5-2,7 GiB en disco para los ficheros cuantizados; el consumo en ejecucion debe contemplar el estado KV adicional, aunque no se documenta una cifra precisa.
- GPU recomendadas: any GPU con soporte LiteRT/WebGPU; el caso movil medido con exito es el Galaxy S26 con GPU delegada al 100% de las operaciones (1.674 ops).
- Equipos de escritorio: Mac Studio M4 Max via backend GPU de LiteRT-LM 0.14.0 (74,5 tok/s de decodificacion). No se documentan datos para A100, H100 ni RTX 4090.
- Consumer GPU: el formato `.litertlm` esta disenado para moviles y Mac; no se mide RTX ni tarjetas de consumidor en la ficha. Un peso de ~2,5 GB cabria en practicamente cualquier GPU consumer moderna, pero no hay pruebas documentadas en el material disponible.
- CPU: Raspberry Pi 5 con 4 hilos funciona con 1,4-1,5 tok/s de decodificacion y TTFT de ~26-28 s.
- Despliegue: CLI de LiteRT-LM (`pip install litert-lm`; `litert-lm run --from-huggingface-repo litert-community/FastContext-1.0-4B-SFT model.litertlm --prompt "..."`), runtime Android, y el demo de chat WebGPU en navegador. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia esperada: TTFT de 279 ms en Mac Studio, 2,47 s en Galaxy S26 GPU y 26-28 s en Raspberry Pi 5 CPU.
- Requisito de version: LiteRT-LM 0.21.0 requiere Python 3.11 o superior; el backend GPU en Android necesita LiteRT-LM 0.19.0 o superior; los ficheros de 2026-11-16 se probaron con 0.19.0 (moviles y Mac) y 0.19.1-0.19.2 (Mac).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/FastContext-1.0-4B-SFT | 4B | no disponible | solo mediciones en dispositivo (ver tabla) | MIT | HF + LiteRT-LM, 1.270 descargas |
| microsoft/FastContext-1.0-4B-SFT | 4B | no disponible | no disponible | MIT | retirado de HF el 2026-06-28 |
| microsoft/FastContext-1.0-4B-RL | 4B | no disponible | no disponible | no disponible | retirado de HF el 2026-06-28 |
| Qwen3-4B-Instruct (modelo base) | 4B | no disponible en el material | no disponible en el material | no disponible en el material | no verificado en el material |

## Limitaciones y advertencias

- Riesgo de fallo silencioso en GPU con prompts largos: con la configuracion por defecto, `model.litertlm` y `model_block128.litertlm` pueden copiar cifras largas de forma erronea o entrar en bucles de repeticion cuando el prompt supera ~2.048 tokens, sin lanzar error. Se recomienda usar la ruta CPU para prompts largos; el autor indica que otras conversiones similares copiaron correctamente un numero de 48 digitos en 9 prompts largos con CPU.
- Degradacion de contexto: la ventana de contexto real no esta documentada y la advertencia anterior acota su uso fiable en GPU por debajo de ~2.048 tokens.
- Repositorio fuente retirado: microsoft/FastContext-1.0-4B-SFT y -RL ya no estan en HF y el paper fue retirado de arXiv, de modo que no se puede reconstruir la evaluacion original ni auditar el proceso de entrenamiento desde este repo.
- Ficheros no ejecutados en iPhone: los ficheros publicados el 2026-11-16 no se probaron en iPhone (si los anteriores).
- Cache de la CLI: `litert-lm` entre 0.14.0 y 0.19.2 reutiliza un `model.litertlm` descargado previamente sin comprobarlo contra el repo; una copia anterior a 2026-11-16 o una descarga incompleta permanece en uso. Hay que borrar el fichero y repetir la ejecucion.
- Idiomas no documentados: no se especifican idiomas soportados ni datos de rendimiento multilingue.
- Generalidad limitada: al tratarse de un SFT especializado en exploracion de repositorios, no es un modelo generico para chat abierto, matematicas o creatividad.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos; el riesgo de alucinacion existe en cualquier LLM generativo y no se documenta analisis especifico.
- Licencia MIT: permite uso comercial sin restricciones documentadas, aunque proviene de una conversion comunitaria sobre un modelo base cuyo repositorio ya no esta disponible para verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/FastContext-1.0-4B-SFT
- Demo WebGPU en navegador: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/FastContext-1.0-4B-SFT
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Modelo base (no resuelve, retirado): https://huggingface.co/microsoft/FastContext-1.0-4B-SFT
- Ficha edge-compat de `model_block128`: https://github.com/john-rocky/edge-compat/blob/main/cards/fastcontext-1.0-4b-sft-model-block128/CARD.md
- Ficha edge-compat de `model.litertlm`: https://github.com/john-rocky/edge-compat/blob/main/cards/fastcontext-4b/CARD.md
- Paper retirado: arXiv:2606.14066v4
