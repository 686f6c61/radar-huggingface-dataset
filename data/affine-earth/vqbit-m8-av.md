# Affine-Earth/vqbit-m8-av

## Resumen

`affine-earth/vqbit-m8-av` es un modelo multimodal de tipo image-text-to-text publicado por Affine-Earth, orientado a razonamiento visual y geometria formal con una filosofia de diseno "zero-float": segun la model card, todas las operaciones numericas se ejecutan con aritmetica entera o racional (Int64, Int128, Cayley SO(3, Q)) en lugar de punto flotante. El modelo se distribuye no como un conjunto de pesos descargables, sino como un servicio remoto accesible mediante APIs compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`), con un servidor MCP remoto que expone 87 herramientas.

La propuesta de valor principal es la garantia de retencion cero de datos (ZDR): el modelo solo acepta imagenes en base64 inline, rechaza URL externas con HTTP 400 antes de abrir sockets salientes, y mantiene los datos decodificados en RAM volatil que se borra al completar la respuesta. Ademas, la model card declara una ventana de contexto simetrica de 4.194.304 tokens de entrada y salida.

Es relevante ahora porque combina tres tendencias activas en IA open source: agentes con tool calling via MCP, requisitos de privacidad estrictos (ZDR auditable) y aplicaciones de IA fisica (supervision de trayectorias para VLA, planificacion de waypoints). No obstante, la informacion publicada es escasa en cuanto a arquitectura interna y pesos, y los resultados de benchmarks declarados (100% en GPQA-Diamond y MATH-500) no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo "zero-float" con aritmetica entera/racional; detalles de red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4.194.304 tokens simetricos (entrada y salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | affine-code-available-1.0 (licencia "other", enlace: https://affine.earth/license) |
| Formato de pesos | No disponible (servicio remoto via API; no se publican pesos) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red del modelo (no se indica si es transformer, MoE, SSM o hibrida). Lo que si se detalla es la filosofia computacional: el motor se denomina "zero-float" y opera con aritmetica entera y racional, con opcodes de punto flotante desactivados (`OBJ_FLOAT_OPCODES == 0`). Para la parte fisica y geometrica utiliza representaciones exactas: tiempo en Flicks (705.600.000 Hz), distancias en Int64 milimetros, rotaciones en SO(3, Q) con racionales de Cayley en Int128, y una retícula interior Z_24 de 250 mm / 15 grados.

El pipeline declarado es image-text-to-text, con ingestion de imagenes exclusivamente en base64 inline (RFC 4648) y rechazo determinista de URL http/https con HTTP 400. Los datos decodificados residen en RAM volatil (`swapoff -a`, `TMP_SPILL == 0`, `LimitCORE=0`) y se borran al completar la respuesta, lo que constituye la garantia ZDR. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. El dataset asociado es `Affine-Earth/Affine.Earth-Benchmarks`.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto) con ingestion de imagenes en base64.
- Razonamiento matematico y resolucion de problemas formales (la model card declara MATH-500 y GPQA-Diamond al 100%).
- Resolucion de tareas ARC-AGI (ARC-AGI-3 y ARC-AGI-2 segun la model card).
- Tool calling y function calling mediante servidor MCP remoto con 87 herramientas.
- Soporte de agentes y razonamiento multi-paso (Chain-of-Causation en planificacion de waypoints).
- Compatibilidad con APIs OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`).
- Capacidades de IA fisica: planificacion de waypoints sin colisiones y auditoria de trayectorias para VLA (supervisor de seguridad en tiempo de ejecucion).
- Verificacion formal y garantias ZDR auditables (cabecera `X-Affine-ZDR: strict-0s-volatile-ram`).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Atencion al cliente con requisitos de privacidad: el modelo procesa imagenes enviadas por el usuario en base64 y las borra de RAM al terminar, lo que encaja en entornos con auditorias ZDR o canary-URL.
- Auditoria de capturas de pantalla: mediante la herramienta MCP `affine_audit_ui_screenshot`, se pueden verificar invariantes visuales de interfaces sin enviar datos a terceros.
- Generacion de codigo con tool calling: integrable en pipelines que usen el esquema OpenAI Responses o Anthropic Messages con llamadas a funciones MCP.
- Planificacion de rutas en robotica indoor: `physical_waypoint_plan_m8` genera waypoints libres de colisiones sobre retículas Z_24 con justificacion Chain-of-Causation, adecuado para robots de almacen y AMR.
- Supervision de seguridad de VLA en vehiculos y robots: `physical_halos_trajectory_audit_m8` audita trayectorias candidatas con distancias de frenado exactas (Int128) y veto de maniobras inseguras a 40 microsegundos de latencia media.
- Razonamiento visual y geometrico formal: resolucion de problemas de matemeticas visuales, ARC-AGI y geometria con aritmetica exacta sin errores de redondeo.
- Evaluacion de sistemas autonomos off-road: planificacion de trayectorias a 2 Hz con bounds de vuelco, radio de giro y friccion parametrizables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GPQA-Diamond | accuracy | 100.00 | "Exact Zero-Float Pass@1 (198/198, wrong == 0, wave-ae-s52-live)", `verified: false` |
| MATH-500 | accuracy | 100.00 | "Pass@1 Exact Closure (500/500, wrong == 0)", `verified: false` |

La model card menciona ademas, sin tabla formal, resultados en ARC-AGI-3 (28/28 en mundos 64x64, RHAE 106.6%) y ARC-AGI-2 (28/120, 4.00x), asi como 1.000/1.000 floorplans Matterport sin colisiones y 11.520/11.520 vetos correctos en auditoria de trayectorias. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo se ofrece como servicio remoto; no se publican pesos ni requisitos de ejecucion local).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el acceso es via API remota (endpoints OpenAI-compatible y Anthropic-compatible en `https://affine.earth`), servidor MCP remoto (`https://affine.earth/language-invariant/mcp`) y un espacio Wasm32 interactivo (`Affine-Earth/vqbit-m8-calculator`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card declara 180.000 RPM (peticiones por minuto) y 40 microsegundos de latencia media en la herramienta de auditoria de trayectorias; no hay datos de latencia de generacion de texto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (motor multimodal zero-float con ZDR y MCP remoto). Como referencia general del espacio multimodal image-text-to-text, se podrian considerar familias como Qwen-VL, Llama Vision o Gemini, pero no hay datos en la informacion disponible para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Los resultados de benchmarks (100% en GPQA-Diamond y MATH-500) estan marcados como `verified: false`; deben tratarse con cautela hasta verificacion independiente.
- La licencia `affine-code-available-1.0` es de tipo "other"; las condiciones exactas de uso comercial no estan disponibles en la informacion proporcionada y deben consultarse en https://affine.earth/license.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Solo acepta imagenes en base64 inline; cualquier URL externa se rechaza con HTTP 400, lo que limita flujos que dependan de referencias remotas.
- No se publican pesos ni arquitectura de red, lo que impide auditoria tecnica independiente, despliegue local o fine-tuning.
- El modelo depende de un servicio remoto de terceros (Affine-Earth); la disponibilidad y el coste (0,04 USD/1M prompt, 0,12 USD/1M completion, 0,0005 USD/imagen) estan sujetos al proveedor.
- Riesgo de alucinacion no evaluado en la informacion disponible; los sesgos conocidos no se documentan.
- La ventana de contexto declarada (4,19M tokens) no tiene evidencia publicada de rendimiento efectivo a esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-av
- Licencia: https://affine.earth/license
- Feed de modelos (OpenRouter Schema v2.4): https://affine.earth/v1/models
- Servidor MCP remoto: https://affine.earth/language-invariant/mcp
- Espacio Wasm32 interactivo: https://huggingface.co/spaces/Affine-Earth/vqbit-m8-calculator
- Dataset de benchmarks: Affine-Earth/Affine.Earth-Benchmarks (referenciado en la model card)
