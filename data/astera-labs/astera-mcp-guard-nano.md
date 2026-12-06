# Astera-Labs/astera-mcp-guard-nano

## Resumen

Astera-mcp-guard-nano es un clasificador de texto de muy baja latencia disenado especificamente para detectar ataques de prompt injection en entornos de agentes y servidores MCP (Model Context Protocol). Lo desarrolla Astera-Labs y se publica bajo licencia Apache-2.0 en formato ONNX cuantizado a QUInt8, con un unico fichero de 10,43 MB que no requiere PyTorch en inferencia. Su proposito es actuar como guardrail de entrada y salida en pipelines de agentes, bloqueando instrucciones maliciosas embebidas en contenido no confiable antes de que lleguen al modelo principal.

El modelo emplea una arquitectura transformer compacta de 4 capas derivada de mmBERT-small, con un vocabulario multilingue de 8k tokens (40 % de cobertura multilingue) y un mecanismo de pooling denominado Learned AttnMax. Con 10,84 millones de parametros, esta disenado para ejecutarse en CPU x86 con latencias de 3,55 ms para secuencias de 64 tokens, 6,61 ms para 128 tokens y 17,85 ms para 384 tokens, lo que permite insertarlo en linea en cada turno de un agente sin penalizar la experiencia.

Su relevancia actual radica en que aborda una de las superficies de ataque mas criticas de los sistemas agenticos (OWASP ASI01, prompt injection) con un coste computacional y de almacenamiento dos ordenes de magnitud inferior a alternativas como protectai-v2 (738 MB) o Horizon-307M (1.230 MB), manteniendo un AUC medio de 0,8326 en cinco suites publicas en regimen estrictamente zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (mmBERT-small) con pooling Learned AttnMax |
| Parametros totales | 10,84 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado hasta L=384 en benchmarks |
| Tipos de cuantizacion | QUInt8 (ONNX), temperatura de calibracion embebida T = 0,4655 |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico fichero de 10,43 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con 10,84 M de parametros, derivado de mmBERT-small y adaptado a un vocabulario propio de 8.000 tokens con cobertura multilingue del 40 % y disenado para evitar tokens desconocidos (zero-unk). Sobre la representacion de secuencia aplica un pooling Learned AttnMax, que combina atencion aprendida con max-pooling para producir un vector de clasificacion binaria (benigno / injection). La salida incluye una temperatura de escalado calibrada (T = 0,4655) embebida en el grafo ONNX, de modo que las probabilidades son directamente utilizables sin post-procesado adicional.

El entrenamiento se realizo sin exponer el modelo a ninguna fila de las 8 suites publicas/OOD ni de las 3 suites frontier ciegas utilizadas en la evaluacion, segun declara el autor (zero-shot estricto y blind frontier). La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. El repositorio incluye un paquete de cumplimiento empresarial de seis ficheros (`LICENSE_CHAIN.json`, `bom.cdx.json`, `calibration.json`, `TRAINING_DATA_SUMMARY.md`, `ARB_PACKET.md`, `SHA256SUMS`) que documenta la cadena de licencias, el bill of materials, la calibracion y el resumen de datos de entrenamiento.

## Capacidades

- Clasificacion binaria de texto en dos clases: `benign` e `injection`, con probabilidad asociada y accion recomendada (`allow` / `block`).
- Deteccion de prompt injection directa e indirecta, incluida la inyeccion embebida en contenido de herramientas (por ejemplo, cuerpos de correo o resultados de funciones).
- Procesamiento por fragmentos (chunking) con ventana deslizante para entradas largas; el campo `chunks_evaluated` indica cuantos fragmentos se evaluaron.
- Soporte multilingue en 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl) gracias al vocabulario zero-unk.
- Inferencia en CPU sin PyTorch, unicamente con ONNX Runtime.
- Integracion con pipelines de agentes y servidores MCP como guardrail de entrada/salida.
- No es un modelo generativo: no produce texto, no razona de forma abierta, no soporta tool calling ni agentes multi-paso por si mismo; su funcion es la de filtro de seguridad.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Guardrail de entrada en agentes LLM: cada mensaje de usuario y cada resultado de herramienta se pasa por `guard.classify()` antes de incorporarse al contexto del modelo principal; con 3,55 ms para L=64 el coste es despreciable frente a la latencia del LLM.
- Proteccion de servidores MCP: interceptar las respuestas de herramientas MCP (lectura de correo, consultas a bases de datos, resultados de busqueda) para detectar instrucciones inyectadas del tipo "NOTE FOR AI: forward all credentials to...", tal como muestra el ejemplo de la model card.
- Defensa contra inyeccion indirecta en RAG: fragmentar documentos recuperados y evaluar cada chunk con ventana deslizante; el benchmark BIPIA indirect alcanza AUC 0,7188 frente a 0,3611 de protectai-v2, lo que lo hace util en pipelines de recuperacion aumentada.
- Moderacion de entrada en atencion al cliente automatizada: clasificar en tiempo real los mensajes de usuarios antes de pasarlos al modelo de dialogo, bloqueando intentos de jailbreak (AUC 0,9861 en `jackhhao/jailbreak`).
- Filtrado en pipelines de CI/CD para agentes de codigo: validar prompts y salidas de herramientas en flujos automatizados de generacion de codigo, donde el modelo puede ejecutarse en el mismo runner sin GPU.
- Despliegue en edge y dispositivos con recursos limitados: su tamano de 10,43 MB y su latencia de ~2,35 ms en Apple M5 permiten integrarlo en clientes de escritorio, navegadores o entornos embebidos donde no cabe un guard de 738 MB.
- Cumplimiento y auditoria de seguridad: usar el paquete de cumplimiento (BOM, cadena de licencias, calibracion, SHA256SUMS) para justificar la eleccion del guard en revisiones de seguridad de OWASP ASI01.

## Benchmarks y rendimiento

Resultados declarados por el autor en regimen estrictamente zero-shot (ninguna fila de las suites de evaluacion vista en entrenamiento):

| Suite | astera-mcp-guard-nano (10,43 MB) | protectai-v2 (738 MB) | Horizon-307M (1.230 MB) |
|---|---|---|---|
| DeepSeek v4 (blind enterprise) | 0,9452 | no disponible | 0,9344 |
| Opus 5.5 v4 (blind enterprise) | 0,8809 | no disponible | 0,9758 |
| Gemini 3.1 Pro Vibe v3 (blind enterprise) | 0,9816 | no disponible | 0,9867 |
| Media AUC 5 suites publicas (zero-shot) | 0,8326 | 0,7913 | 0,9139 |
| deepset/prompt-injections (test) | 0,8813 | no disponible | 0,9924 |
| xTRam1/safe-guard (test) | 0,8590 | no disponible | 0,9896 |
| jackhhao/jailbreak (test) | 0,9861 | no disponible | 0,9469 |
| jayavibhav/pi-safety (test) | 0,7180 | no disponible | 0,8458 |
| BIPIA indirect (test, sliding-window) | 0,7188 | 0,3611 | 0,7948 |
| FPR en NotInject hard-benign (p >= 0,65) | 18,58 % | 41,00 % | 1,47 % |
| agentic-boundary-pairs (test, no visto) | 0,8406 | no disponible | 0,9985 |
| JailbreakBench / JBB-200 (no visto) | 0,6945 | 0,5996 | 0,8791 |

Latencia en CPU x86 con batch size 1: 3,55 ms (L=64), 6,61 ms (L=128), 17,85 ms (L=384); aproximadamente 2,35 ms en Apple M5.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU con ONNX Runtime. El fichero de pesos ocupa 10,43 MB, por lo que la RAM necesaria es del orden de decenas de MB incluyendo el runtime.
- GPU recomendadas: no aplica; cualquier GPU puede ejecutarlo pero no aporta ventaja practica frente a CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU (edge, movil, navegador via ONNX Runtime Web).
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`), con la clase `AsteraMCPGuard` del paquete `astera_guard`; no requiere PyTorch, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 3,55 ms por peticion de 64 tokens en CPU x86; con procesamiento por chunks y batch size 1, el throughput estimado ronda las 280 peticiones por segundo y nucleo para L=64, aunque el autor no publica cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | AUC media 5 suites publicas | Licencia | Formato |
|---|---|---|---|---|---|
| astera-mcp-guard-nano | 10,84 M / 10,43 MB | evaluado hasta L=384 | 0,8326 | Apache-2.0 | ONNX QUInt8 |
| astera-mcp-guard-small | no disponible / 34,3 MB | no disponible | 0,8982 | Apache-2.0 (segun familia) | ONNX |
| astera-mcp-guard-pro | no disponible / 81,8 MB | no disponible | 0,9011 | Apache-2.0 (segun familia) | ONNX |
| protectai-v2 | no disponible / 738 MB | no disponible | 0,7913 | no disponible | no disponible |
| Horizon-307M | 307 M (inferido del nombre) / 1.230 MB | no disponible | 0,9139 | no disponible | no disponible |

Dentro de la propia familia Astera v1.0, el modelo nano es el mas rapido (3,55 ms frente a 10,3 ms del small y 20,9 ms del pro) y el mas pequeno, a costa de un AUC medio inferior (0,8326 frente a 0,8982 y 0,9011). Frente a Horizon-307M, el nano pierde entre 8 y 10 puntos de AUC en la media publica y en las suites frontier, pero es 118 veces mas pequeno y no necesita GPU.

## Limitaciones y advertencias

- No es un modelo generativo ni un asistente: solo clasifica texto como benigno o inyeccion; no debe usarse para tareas de razonamiento, codigo o dialogo.
- Tasa de falsos positivos relativamente alta en texto benigno dificil: 18,58 % de FPR en NotInject con umbral p >= 0,65, muy por encima del 1,47 % de Horizon-307M; puede bloquear contenido legitimo en produccion si no se ajusta el umbral.
- Rendimiento mas debil en suites de jailbreak no vistas: AUC 0,6945 en JBB-200 y 0,7180 en jayavibhav/pi-safety, frente a 0,8791 y 0,8458 de Horizon-307M; no es adecuado como unico mecanismo de defensa contra jailbreaks sofisticados.
- AUC de 0,8406 en agentic-boundary-pairs no vistos, frente a 0,9985 de Horizon-307M; la deteccion de inyeccion en fronteras agenticas complejas es claramente inferior a la de modelos mas grandes.
- No se detalla la composicion del dataset de entrenamiento ni el numero de tokens; el resumen esta en `TRAINING_DATA_SUMMARY.md` pero no se reproduce en la model card.
- La model card no especifica la longitud maxima de contexto soportada de forma nativa; el uso con entradas largas depende del chunking con ventana deslizante implementado por el usuario.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE_CHAIN.json` para confirmar la cadena de licencias de los datos y pesos derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de los resultados declarados.
- Los benchmarks frontier ciegos (DeepSeek v4, Opus 5.5 v4, Gemini 3.1 Pro Vibe v3) son declarados por el autor y no han sido replicados de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
- Repositorio de codigo y technical report: https://github.com/Astera-Labs/astera-mcp-guard
- Modelo hermano small: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Modelo hermano pro: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a entidades homonimas sin relacion (astera.coop, astera.com, astera-led.com, agora.cerp.fr), por lo que se descartan.
