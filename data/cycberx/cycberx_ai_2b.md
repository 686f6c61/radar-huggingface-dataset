# cycberx/CycberX_AI_2B

## Resumen

CycberX AI 2B es un modelo multimodal de tipo audio-text-to-text desarrollado por el usuario cycberx, obtenido mediante un ajuste fino con LoRA (posteriormente fusionado) sobre LiquidAI/LFM3-Omni-2B. Su proposito es traducir peticiones en hindi, hinglish (hindi romanizado) o ingles, tanto en audio como en texto, a comandos ejecutables de una sola linea para Windows CMD y PowerShell. Resuelve el problema de tener que encadenar un sistema ASR y un LLM separados: procesa el audio `.wav` en bruto en un unico paso hacia delante.

El modelo incorpora una capa de seguridad entrenada que devuelve la etiqueta `BLOCKED` ante peticiones destructivas (formateo de disco, borrado recursivo, manipulacion del registro, apagado forzado). Tambien soporta encadenamiento de multiples comandos mediante el separador `;`. Con 2.166.928.384 parametros y un repositorio de 4,5 GB, esta pensado como asistente de voz y texto para administradores y desarrolladores en entornos Windows.

Su relevancia actual radica en la combinacion de inferencia nativa de audio con un dominio muy acotado (comandos de Windows) y una licencia MIT permisiva, lo que facilita su integracion en clientes de escritorio. No obstante, el modelo tiene cero descargas y un unico "like" en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni (multimodal audio-texto, transformer con codificador de audio nativo; ajuste LoRA fusionado) |
| Parametros totales | 2.166.928.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, hi (hindi en devanagari), hinglish (hindi romanizado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal que combina un codificador de audio con un backbone de lenguaje. Sobre esa base, el autor aplico un ajuste fino con LoRA que posteriormente fusiono en los pesos, de modo que el checkpoint publicado es un modelo completo (no un adaptador separado). La carga requiere `trust_remote_code=True`, `attn_implementation="eager"` y `use_kernels=False` segun las instrucciones del autor, lo que sugiere que el codigo personalizado del modelo base condiciona el proceso de inferencia.

El entrenamiento se realizo sobre el dataset propio cycberx/CycberX_AI, orientado a mapear peticiones en hindi, hinglish e ingles a comandos de Windows. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la inferencia directa de audio a comando en un solo paso, sin pipeline ASR intermedio, junto con una salida de seguridad aprendida (`BLOCKED`) y el encadenamiento de comandos con `;`.

## Capacidades

- Conversion de voz (audio `.wav`) y texto a comandos de Windows CMD y PowerShell en una sola linea.
- Comprension multilingue de hindi en devanagari, hinglish romanizado e ingles.
- Encadenamiento de multiples comandos secuenciales mediante el separador `;`.
- Deteccion de intenciones destructivas y respuesta de seguridad `BLOCKED`.
- Cobertura de dominios de comandos: ajustes del sistema operativo, diagnostico de red y Wi-Fi, monitorizacion de procesos y recursos, y herramientas de desarrollo como `git`, `node`, `npm`, `pnpm`, `python`, `pip`, `winget`, `gh` y `docker`.
- Inferencia nativa de audio sin API de transcripcion externa.
- No se documenta soporte de tool calling generico, agentes multi-paso ni vision.

## Casos de uso

- Asistente de voz para administradores de Windows: el usuario dicta una peticion en hinglish ("dns flush karo aur ping test karo") y el modelo devuelve `ipconfig /flushdns ; ping ...`, eliminando la necesidad de recordar la sintaxis exacta.
- Automatizacion de tareas de diagnostico de red: integrado en un cliente de escritorio que captura el microfono y ejecuta el comando devuelto tras validacion contra una allowlist.
- Soporte a desarrolladores en entornos Windows: traduccion de peticiones en lenguaje natural a comandos de `git`, `npm`, `pip`, `winget` o `docker`, reduciendo errores de sintaxis en terminales PowerShell.
- Control por voz accesible: personas con movilidad reducida pueden operar ajustes del sistema y monitorizacion de procesos mediante dictado en hindi o ingles.
- Capa de seguridad en pipelines de automatizacion: el etiquetado `BLOCKED` permite filtrar peticiones destructivas antes de que lleguen a un ejecutor de comandos.
- Demostracion interactiva en navegador: el Space publicado permite probar entrada de microfono o texto sin infraestructura local, util para evaluacion rapida por parte de equipos.
- Localizacion para usuarios de hindi: un unico modelo cubre devanagari, hinglish e ingles, lo que simplifica el despliegue frente a soluciones que requieren varios modelos por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.166.928.384 parametros, en bfloat16 los pesos ocupan aproximadamente 4,3 GB; en float16, un valor similar. El repositorio completo ocupa 4,5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con al menos 8 GB de VRAM deberia poder cargar los pesos en precision reducida, aunque el codigo personalizado del modelo base puede anadir requisitos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), aunque no hay confirmacion oficial.
- Opciones de despliegue: la model card solo documenta `transformers` (version >= 5.20.2) con `trust_remote_code=True`, `attn_implementation="eager"` y `use_kernels=False`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CycberX AI 2B | 2,17 B | no disponible | audio-texto | MIT | Hugging Face |
| LiquidAI/LFM3-Omni-2B (base) | ~2 B | no disponible | audio-texto | no disponible en la informacion | Hugging Face |
| Modelos ASR + LLM en pipeline | variable | variable | audio a texto y texto a comando | variable | multiple |

No se dispone de datos de rendimiento comparativo entre CycberX AI 2B y alternativas, por lo que la comparacion se limita a parametros, modalidad y licencia. El modelo base LFM3-Omni-2B es la referencia directa mas cercana, del que este checkpoint hereda arquitectura y tamano.

## Limitaciones y advertencias

- Dominio muy restringido: esta especializado en comandos de Windows; no es un asistente generalista ni un modelo de razonamiento amplio.
- Idiomas limitados a ingles, hindi y hinglish; el castellano no esta soportado de forma declarada.
- Riesgo de alucinacion en la sintaxis de comandos: un comando mal generado podria tener efectos no deseados si se ejecuta sin validacion.
- La salvaguarda `BLOCKED` es aprendida, no determinista; puede fallar ante peticiones destructivas no vistas en entrenamiento.
- Requiere validacion externa (allowlist y confirmacion) antes de ejecutar comandos, tal como sugiere el propio flujo del autor.
- Sin benchmarks publicados ni datos de evaluacion de seguridad.
- Cero descargas y un unico "like": no hay evidencia de uso en produccion ni validacion por la comunidad.
- Dependencia de `trust_remote_code=True` y de un codigo personalizado del modelo base, lo que implica revisar el codigo antes de desplegar.
- No se documenta la longitud de contexto, lo que dificulta planificar conversaciones multi-turno largas.
- La licencia MIT permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cycberx/CycberX_AI_2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/cycberx/CycberX-AI
- Dataset de entrenamiento: https://huggingface.co/datasets/cycberx/CycberX_AI
- Licencia MIT: https://opensource.org/licenses/MIT
