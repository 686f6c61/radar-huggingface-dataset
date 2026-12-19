# jgaos2026/ava-trenches-server

## Resumen

`jgaos2026/ava-trenches-server` no es un modelo de lenguaje en sentido estricto, sino un repositorio de tipo *Space* de Hugging Face (SDK Docker, puerto 7860) que empaqueta una API de servidor para AVA (Artificial Virtual Assistant), un asistente personal desarrollado por el usuario `jgaos2026`. El servicio expone un endpoint `POST /propose` que traduce comandos de texto en acciones estructuradas (`action`, `preset`, `args`, `reason`) para el juego Trenches, y un endpoint `POST /chat` para conversación con historial, voz e imagen opcional.

La parte de interpretación de intenciones para el juego es un mapa determinista de comandos *offline*, sin LLM, y cada propuesta pasa por una función `authorize()` de política *fail-closed*. La generación de lenguaje real, cuando existe, se delega en la API externa de Gemini; sin clave de Gemini operativa, el sistema responde con un "órgano offline" que no puede procesar imágenes. El repositorio incluye además una PWA instalable, un wrapper Android (WebView), un modo "After Hours" con control parental por PIN, y una capa de persistencia de estado sobre un dataset privado de Hugging Face con cadenas de hash y verificación de integridad.

Es relevante como ejemplo de arquitectura de asistente personal con separación estricta entre política de autorización, estado durable y proveedor de LLM externo, más que por sus capacidades de modelado. No se publican parámetros, arquitectura de red neuronal ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio: servidor Docker (SDK Space) con parser determinista de comandos y proxy a la API de Gemini para chat |
| Parametros totales | no disponible (no aplica; no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo Gemini configurado en el backend) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible (la model card está en inglés; el soporte multilingüe dependería de Gemini) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de código/servidor, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente no contiene un transformer entrenado por el autor. La arquitectura es un servicio HTTP con dos superficies principales: `POST /propose`, que resuelve comandos mediante un mapa determinista *offline* (comandos `cinema <id>`, `graphics low|medium|high|ultra`, `mission start <id>`, `weather <clear|rain|storm|fog|snow|night|dusk|dawn|overcast>`, `pause`, `resume`, `status`, `help`) y aplica la política `authorize()` *fail-closed* vendorizada sin modificar desde el repositorio `github.com/jgaos2026-gif/Artificial-virtual-assistant-` (commit `8a848d5`); y `POST /chat`, que acepta `image` (base64 JPEG/PNG/WebP, ~300 KB máximo, enviada a Gemini como `inline_data` y no almacenada, solo se registra su SHA-256 y tamaño), `history` y `mode` (`text` o `call`).

La capa de estado ("Durable Stitch v0") persiste `manifest.json`, `identity.json`, `ledger.jsonl`, `memory.jsonl` y `checkpoint.json` en un dataset privado de Hugging Face (`jgaos2026/ava-state` por defecto), verificando hashes y cadena de hashes al arrancar; el estado manipulado se mueve a `ava_data/quarantine/` y el sistema entra en *lockdown* (`DEGRADED_CONTAINMENT`). Los commits usan `POST /api/datasets/{repo}/commit/main` con `parentCommit`, con retroceso exponencial ante errores 429 y detección de escritor ajeno (*split brain*). La memoria es un `memory.jsonl` append-only con cadena de hashes, tipos `fact`, `preference`, `correction` y `guess`, con procedencia y nivel de confianza; las correcciones enlazan sin sobrescribir y las contradicciones probables se marcan. No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto conversacional delegada a Gemini (modo texto y modo llamada), con historial guardado en el dispositivo.
- Entrada y salida de voz: reconocimiento mediante Web Speech o el reconocedor nativo de la app Android, síntesis con `speechSynthesis` o `TextToSpeech`.
- Visión opcional: envío de imagen base64 a Gemini como `inline_data`; sin clave de Gemini, el órgano offline indica que no puede ver imágenes.
- Interpretación determinista de comandos para el juego Trenches (sin LLM) con salida estructurada `{action, preset, args, reason}`.
- Política de autorización *fail-closed* aplicada a cada propuesta de comando.
- Memoria persistente con recuperación por palabras clave inyectada en el prompt de texto/llamada.
- Modo "After Hours" con personalidad alternativa, PIN de 4-6 dígitos almacenado como SHA-256 con sal en `localStorage`, autobloqueo tras 30 minutos de inactividad y morfos de ánimo ponderados (35/25/25/15) vía `GET /after-hours/mood`.
- PWA instalable desde Chrome y wrapper Android (WebView, paquete `com.jga.ava`).
- Persistencia durable con verificación de integridad y cuarentena ante manipulación.

## Casos de uso

- Control de un juego por comandos de voz o texto: la app envía la transcripción a `POST /propose`, que devuelve una acción estructurada validada por `authorize()`, permitiendo cambiar cámara, gráficos, clima o iniciar misiones sin depender de un LLM.
- Asistente personal conversacional en móvil: la PWA mantiene historial en el dispositivo y `POST /chat` reenvía los turnos recientes a Gemini, útil como interfaz de chat con voz integrada.
- Llamada "de vídeo" simulada: la pantalla de llamada anima un rostro, captura voz y, opcionalmente, previsualiza la cámara frontal con una instantánea "Show AVA", sin almacenar la imagen en servidor.
- Diario o memoria personal con procedencia: el usuario guarda hechos y preferencias con "remember that ..." y corrige con "correct mem-…: ...", y puede auditar una entrada con `GET /memory/{mem_id}` viendo fuente, correcciones y contradicciones.
- Despliegue en hosting efímero (Render) con estado durable: configurando `AVA_STATE_TOKEN`, `AVA_STATE_REPO` y `AVA_STATE_PREFIX`, el servidor guarda checkpoints cada ~10 minutos solo si hubo cambios significativos, y verifica hashes al arrancar.
- Modo de conversación informal con control de acceso: el toggle After Hours activa una personalidad más coloquial con límites explícitos (sin contenido sexual, sin roleplay erótico, honestidad sobre ser una IA) y PIN local para bloquear el acceso en el dispositivo.
- Integración con app Android nativa: el wrapper WebView carga la misma página y usa el reconocedor y el TTS nativos, útil para distribuir el asistente fuera del navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el servidor (no ejecuta pesos localmente); el consumo de GPU depende del backend de Gemini, no del repositorio.
- GPU recomendadas: no disponible; el Space usa SDK Docker en CPU y el puerto 7860.
- Cabe en consumer GPU: no aplica al servidor; el cliente es una PWA o WebView Android, sin requisitos de GPU.
- Opciones de despliegue: Hugging Face Spaces (Docker), Render (mencionado en la model card), cualquier host con Docker; persistencia opcional en dataset privado de Hugging Face o en disco local vía `AVA_STATE_DIR`.
- Latencia y throughput estimados: no disponible; dependen de la latencia de la API de Gemini y de la red del cliente.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, arquitectura de red ni benchmarks propios; la calidad de las respuestas depende íntegramente de Gemini.
- Sin clave de Gemini operativa, el sistema solo responde con el órgano offline y no puede procesar imágenes.
- La interpretación de comandos del juego es un mapa determinista limitado a los comandos enumerados; cualquier frase fuera de ese conjunto no se resuelve.
- El repositorio del servidor es público y el dataset de estado debe ser privado; una configuración incorrecta de `AVA_STATE_REPO` expondría el estado.
- La memoria y el ledger se almacenan en un dataset de Hugging Face; la retención y el borrado dependen de la gestión manual del repositorio.
- El modo After Hours no retiene texto en servidor (solo hashes con sal y longitudes), pero el historial en el dispositivo sí persiste hasta que el usuario lo borra.
- El PIN de After Hours se guarda en `localStorage` como SHA-256 con sal; no es una protección criptográfica fuerte frente a un atacante con acceso al dispositivo.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del asistente ni sobre el cumplimiento de políticas de terceros (Gemini).
- No hay información sobre sesgos, alucinación o cobertura idiomática propia; esos riesgos recaen en el modelo Gemini subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jgaos2026/ava-trenches-server
- Repositorio de AVA (referenciado en la model card): https://github.com/jgaos2026-gif/Artificial-virtual-assistant-
- Dataset de estado por defecto (privado): https://huggingface.co/datasets/jgaos2026/ava-state
