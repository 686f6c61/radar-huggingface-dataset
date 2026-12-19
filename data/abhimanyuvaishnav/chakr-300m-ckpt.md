# AbhimanyuVaishnav/chakr-300m-ckpt

## Resumen

ChakrView (tambien denominado ChakrGenesis300M) es un modelo de lenguaje pequeno (SLM) de 253 millones de parametros desarrollado por AbhimanyuVaishnav, entrenado desde cero con una arquitectura transformer decoder-only propia. Se distribuye bajo licencia MIT y esta disenado para ejecutarse en hardware de bajos recursos, acompanado de una capa de agente aumentada con herramientas deterministas.

El modelo se encuentra en estado alpha temprano (v0.11.0-alpha). Su pretraining se realizo durante 20.000 pasos sobre el dataset HuggingFaceTB/cosmopedia (web_samples_v2, aproximadamente 0,32B tokens), seguido de un ajuste supervisado (SFT) de 3.000 pasos multi-turno sobre HuggingFaceH4/ultrachat_200k con enmascaramiento de perdida solo en el asistente. Soporta ingles y hindi, con enfasis en Hinglish, y ofrece cuantizacion INT8 para despliegue en CPU y dispositivos edge.

Su relevancia radica en ser un ejemplo de entrenamiento from-scratch completamente abierto, con codigo fuente publico, orientado a routing de herramientas en lenguaje natural, memoria de cuatro niveles y verificacion web multi-fuente, todo ello en un paquete de 261,7 MB en INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizada (ChakrGenesis300M) |
| Parametros totales | 253.031.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (chakr_300m_int8.pt); checkpoints en precision completa |
| Idiomas soportados | Ingles (en), hindi (hi), con soporte de Hinglish |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); GGUF no soportado actualmente |

## Arquitectura y entrenamiento

ChakrGenesis300M es un transformer decoder-only de arquitectura propia, no basado en ningun modelo preexistente. El pretraining se ejecuto durante 20.000 pasos sobre HuggingFaceTB/cosmopedia (subconjunto web_samples_v2), lo que supone aproximadamente 0,32B tokens. Posteriormente se aplico un ajuste supervisado (SFT) de 3.000 pasos multi-turno sobre HuggingFaceH4/ultrachat_200k (split train_sft), con enmascaramiento de perdida limitado a las respuestas del asistente.

El modelo se acompana de una capa de agente determinista con routing de herramientas en lenguaje natural, normalizador de erratas y gramatica, memoria de cuatro niveles (permanente en learned_facts.jsonl, por usuario con /user \<name\>, y contexto de sesion/temporal), verificacion web multi-fuente (DuckDuckGo y Wikipedia con puerta de confianza) y helpers de agente para codigo (/run_py con sandbox de 5 segundos de timeout, /edit_py). Las actualizaciones de pesos en vivo en un solo turno estan deshabilitadas para evitar sobreajuste; el feedback se encola para un script offline de DPO (dpo_300m.py).

## Capacidades

- Generacion de texto en ingles y hindi, con soporte especifico de Hinglish.
- Matematicas exactas sobre digitos y expresiones en palabras (por ejemplo, "99 + 99", "seven minus 2", "99 me 99 jod de").
- Normalizacion de erratas y gramatica, incluyendo abreviaturas Hinglish, antes del routing.
- Routing automatico de herramientas en lenguaje natural (busqueda, ajuste de modo thinking, activacion de humor, lectura de ficheros, ejecucion de Python).
- Verificacion web multi-fuente con DuckDuckGo y Wikipedia y puerta de confianza antes de guardar en memoria permanente.
- Memoria de cuatro niveles: permanente, por usuario, de sesion y temporal.
- Lectura, escritura y resumen universal de ficheros (/doc, /write, /summarize) con resumenes extractivos sin alucinacion.
- Helpers de agente de codigo: /run_py con sandbox de 5 segundos y /edit_py.
- Modo voz opcional mediante pyttsx3 y speech_recognition.
- Interfaz CLI interactiva y UI web local en http://127.0.0.1:7860.
- Soporte de tool calling mediante la capa de agente determinista.

## Casos de uso

- Asistente de calculo en Hinglish: el modelo resuelve operaciones aritmeticas exactas tanto en digitos como en palabras, lo que lo hace adecuado para interfaces conversacionales en hindi-ingles donde el usuario escribe expresiones como "99 me 99 jod de" sin necesidad de parseo adicional.
- Routing de herramientas en lenguaje natural: al escribir frases como "search elon musk" o "run python print(2+2)", el modelo enruta la peticion a la herramienta correspondiente, util para prototipos de agentes ligeros en entornos sin GPU.
- Verificacion de hechos con memoria persistente: la capa de agente cruza resultados de DuckDuckGo y Wikipedia con una puerta de confianza antes de almacenar hechos en learned_facts.jsonl, adecuado para asistentes personales que acumulan conocimiento verificado entre sesiones.
- Procesamiento de documentos en edge: con el checkpoint INT8 de 261,7 MB, el modelo puede ejecutarse en CPU y dispositivos de bajos recursos para leer, escribir y resumir ficheros (/doc, /write, /summarize) con resumenes extractivos sin alucinacion.
- Sandbox de ejecucion de codigo: el helper /run_py permite ejecutar fragmentos de Python con un timeout de 5 segundos, util para validar expresiones o scripts pequenos dentro de un flujo de agente sin exponer el sistema anfitrion.
- Interfaz de voz local: el modo voz con pyttsx3 y speech_recognition permite conversaciones habladas en local, orientado a prototipos de asistente personal en escritorio.
- Normalizacion de texto previa a busqueda: el normalizador de erratas y gramatica corrige abreviaturas Hinglish antes del routing, lo que mejora la precision de las consultas generadas en entornos informales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision completa para el checkpoint SFT de 1,01 GB; aproximadamente 262 MB para el checkpoint INT8.
- Checkpoint de pretraining: chakr_300m_latest.pt ocupa 3,04 GB e incluye estado del optimizador, por lo que no es adecuado para inferencia directa.
- GPU recomendadas: no disponibles de forma explicita; el checkpoint SFT en precision completa esta pensado para GPU y el checkpoint INT8 para CPU y dispositivos edge.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM para el checkpoint SFT, y en CPU para el checkpoint INT8.
- Opciones de despliegue: scripts propios del repositorio (chat_300m.py para CLI, web_ui.py para UI web en el puerto 7860, voice_chat.py para modo voz). GGUF y llama.cpp no estan soportados actualmente para esta arquitectura personalizada. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoria. A modo de referencia estructural, los modelos SLM de tamano comparable en el ecosistema abierto incluyen Qwen2.5-0.5B, SmolLM2-360M y Gemma-2-2B, pero no se dispone de resultados de benchmarks de ChakrView para contrastarlos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ChakrView (ChakrGenesis300M) | 253M | no disponible | MIT | PyTorch (.pt), INT8 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado alpha temprano (v0.11.0-alpha): el chat multi-turno abierto y la generacion de codigo complejo pueden desviarse del tema, ya que el pretraining actual es de aproximadamente 0,32B tokens (20.000 pasos).
- Riesgo de alucinacion en generacion abierta; la capa de agente mitiga parcialmente este riesgo mediante resumenes extractivos y verificacion web con puerta de confianza, pero solo en las rutas de herramientas.
- GGUF (llama.cpp) no esta soportado para esta arquitectura personalizada; para CPU y edge debe usarse chakr_300m_int8.pt.
- Las actualizaciones de pesos en vivo en un solo turno estan deshabilitadas para evitar sobreajuste; el feedback se procesa offline mediante dpo_300m.py.
- Longitud de contexto no disponible en la informacion proporcionada, lo que limita la planificacion de despliegues con conversaciones largas.
- Soporte multilingue limitado a ingles y hindi (con Hinglish); no se mencionan otros idiomas.
- La licencia MIT permite uso comercial, pero el estado alpha y la ausencia de benchmarks publicados desaconsejan su uso en produccion sin evaluacion previa.
- El checkpoint de pretraining incluye estado del optimizador (3,04 GB) y no esta pensado para inferencia directa.

## Enlaces

- Hugging Face: https://huggingface.co/AbhimanyuVaishnav/chakr-300m-ckpt
- Codigo fuente: https://github.com/Abhimanyu-Vaishnav/ChakrViewLLM
- Dataset de pretraining: HuggingFaceTB/cosmopedia (web_samples_v2)
- Dataset de SFT: HuggingFaceH4/ultrachat_200k (train_sft)
