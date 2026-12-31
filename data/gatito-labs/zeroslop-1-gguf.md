# gatito-labs/zeroslop-1-gguf

## Resumen

zeroslop-1 es un modelo multimodal especializado en Roblox Studio, desarrollado por Gatito Labs (Estados Unidos). Resuelve un problema muy concreto: la generacion y auditoria de codigo Luau (el lenguaje de scripting de Roblox) y la inspeccion visual de interfaz y escenas 3D directamente dentro del flujo de trabajo de Roblox Studio, con capacidad de llamar a herramientas MCP del propio Studio. Su nombre lo indica: esta disenado para producir codigo modular y limpio ("anti-slop") en lugar de scripts genericos.

El modelo combina un modulo de lenguaje y razonamiento de la clase 4B con una torre de vision congelada de alta resolucion que procesa capturas de pantalla y tiras de 6 fotogramas para evaluar movimiento. Se distribuye unicamente en formato GGUF, con un archivo principal cuantizado Q4_K_M de 2,62 GB y un proyector de vision F16 de 641 MB, sin dependencia de Ollama.

Su relevancia actual reside en el patron de orquestacion local: pensado como trabajador de descarga (offload) para agentes frontera como Claude Code, Claude Desktop, Cursor o Gemini CLI a traves del arnes ZeroSlop por MCP, de modo que las tareas repetitivas de codigo Roblox y auditoria de capturas se ejecuten en una GPU de consumo (RTX 4060 de 8 GB) y solo los diffs aprobados lleguen al modelo de pago. Con 32.768 tokens de contexto, se posiciona como especialista de nicho con coste marginal practicamente nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje + torre de vision congelada); detalles internos de atencion no disponibles |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun configuracion recomendada de llama-server) |
| Tipos de cuantizacion | Q4_K_M (pesos principales); proyector de vision F16; KV cache Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp / llama-server) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del transformer base, el numero de capas, la configuracion de atencion ni el esquema de entrenamiento (tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO). Lo que la model card documenta es la arquitectura multimodal a nivel de producto: un modulo de lenguaje y razonamiento cuantizado Q4_K_M acompanado de un "vision tower" F16 congelado de alta resolucion, empaquetado como archivos GGUF independientes y ejecutado con llama.cpp (`--mmproj`). La torre de vision procesa capturas de pantalla de Roblox Studio y tiras de 6 fotogramas con resolucion temporal para evaluar movimiento.

Las innovaciones destacadas por el autor son de dominio y flujo de trabajo, no de arquitectura generica: generacion de kits de interfaz Luau modulares con `--!strict`, componentes `UIStroke`, `UICorner`, `UIGradient` y `UIScale` con tweens, "grounding" de props 3D del Toolbox (eliminacion de scripts no confiables, anclaje de partes, calculo de la base con `Model:GetBoundingBox()`, `workspace:Raycast` hacia abajo y fijado con `Model:PivotTo()`) y disciplina de llamada a herramientas MCP de Roblox Studio (`list_roblox_studios`, `search_game_tree`, `script_read`, `multi_edit`, `execute_luau`, `screen_capture`, `get_console_output`) con uso estricto solo cuando se proporcionan herramientas. Tambien se mencionan etiquetas think para el modo de razonamiento, con nota expresa sobre evitar temperaturas inferiores a 0,45 para no entrar en bucles de repeticion. No hay datos publicados sobre decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de codigo Luau modular con `--!strict`, orientada a kits de interfaz reutilizables en lugar de scripts incrustados en `StarterGui`.
- Produccion de estilos de interfaz por genero: simuladores cartoon, RPG de accion anime, tactico, terror, western y disenos tipo cristal (glass).
- Vision de alta resolucion: lectura de texto real, contraste, jerarquia de layout y huecos entre props flotantes a partir de capturas de Roblox Studio.
- Critica temporal de movimiento a partir de tiras de 6 fotogramas.
- Grounding 3D de assets del Toolbox: securizacion, anclaje, deteccion de suelo por raycast y alineacion con `PivotTo()`.
- Llamada nativa a herramientas MCP de Roblox Studio y cadenas multi-turno de uso de herramientas.
- Integracion como trabajador local orquestado por agentes frontera via ZeroSlop MCP (`zeroslop_delegate_task`, `zeroslop_vision_audit`, auditoria de diffs con aceptar, modificar o denegar).
- Conversacion general en ingles con disciplina de herramientas en charla casual.
- Capacidad de razonamiento mediante modo think (etiquetas think), con recomendaciones de muestreo especificas.
- Capacidad multimodal de entrada imagen-texto a texto (pipeline `image-text-to-text`).
- No se reportan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Generacion de kits de interfaz Roblox: el modelo produce `ModuleScript` con `--!strict`, `UIStroke`, `UICorner`, `UIGradient` y `UIScale` escalables al viewport, lo que encaja directamente en proyectos de simuladores y RPG que reutilizan una misma libreria de UI.
- Auditoria visual de pantallas de Studio: se envia una captura de alta resolucion y el modelo senala problemas de contraste, jerarquia y texto mal renderizado; la torre de vision F16 esta entrenada para esta tarea concreta.
- Revision de animaciones por fotogramas: mediante tiras de 6 fotogramas se detectan saltos, interpolaciones pobres o props flotantes en secuencias de movimiento, una tarea dificil de cubrir con un modelo de texto.
- Grounding automatico de assets del Toolbox: el modelo elimina scripts no confiables, ancla partes, calcula la cota inferior con `Model:GetBoundingBox()`, lanza un `workspace:Raycast` descendente y ajusta con `Model:PivotTo()` para que el prop quede apoyado en el suelo.
- Automatizacion dentro de Roblox Studio via MCP: con las herramientas del Studio conectadas, el modelo encadena `search_game_tree`, `script_read`, `multi_edit`, `execute_luau` (con `ChangeHistoryService` para deshacer) y `get_console_output` en una misma sesion.
- Descarga de coste en orquestadores frontera: Claude Code, Claude Desktop, Cursor o Gemini CLI delegan la generacion pesada de Luau y las auditorias de capturas en zeroslop-1 ejecutado localmente, y el humano o el modelo frontera acepta, modifica o rechaza el diff antes de aplicarlo, reduciendo el gasto en API.
- Estacion de trabajo en GPU unica: con 4,52 GB de VRAM en una RTX 4060 de 8 GB a 71,1 tok/s en generacion de Luau, el modelo cabe junto a Roblox Studio abierto, lo que permite iterar en tiempo real sobre el proyecto.
- Integracion en pipelines de validacion: el ciclo de `execute_luau` mas `get_console_output` sirve como comprobacion automatica de errores de API menores antes de abrir la sesion de Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica mediciones locales de velocidad y VRAM en una RTX 4060 de 8 GB con llama-server (CUDA 12.4, FlashAttention activado, KV cache Q8_0 y 32.768 tokens de contexto):

| Carga de trabajo | Velocidad medida | Latencia | VRAM (RTX 4060, 8 GB) |
|---|---|---|---|
| Generacion de Luau modular `--!strict` (490 tokens) | 71,1 tok/s | 6,89 s | 4,52 GB / 8,00 GB |
| Descarga de tarea MCP (`zeroslop_delegate_task`) | 61,7 a 64,1 tok/s | 2,8 s a 3,1 s | 4,52 GB / 8,00 GB |
| Auditoria de vision de UI (captura de alta resolucion) | 56,6 a 64,9 tok/s | 1,91 s a 3,6 s | 4,52 GB / 8,00 GB |
| Cadena de herramientas MCP de 2 turnos | 65,1 a 68,6 tok/s | 0,55 s + 1,05 s | 4,52 GB / 8,00 GB |
| Turno directo de identidad y charla | 51,4 a 69,8 tok/s | 0,69 s a 0,99 s | 4,45 GB / 8,00 GB |

La seccion de comparativa de ahorro frente a Claude esta marcada como pendiente de ejecucion en la model card, por lo que no hay cifras de coste comparadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,52 GB en el setup medido (Q4_K_M 2,62 GB + proyector de vision F16 641 MB + KV cache Q8_0 a 32.768 tokens + overhead de CUDA). El autor afirma que "encaja comodamente" en 4,5 GB.
- GPU de consumo: si, cabe en GPUs de 8 GB; la medicion se hizo en una RTX 4060 de 8 GB. Con 6 GB el margen seria muy ajustado por el KV cache; con 12 GB o mas se puede retirar la presion de contexto.
- Configuraciones de doble GPU: probado en RTX 5070 + RTX 4060 con `CUDA_VISIBLE_DEVICES=1`, dejando 0 MiB de uso de VRAM de IA en la GPU principal.
- Opciones de despliegue: llama-server de llama.cpp (comando de ejemplo con `--mmproj`, `--flash-attn on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--jinja`, `--ctx-size 32768`) y el arnes de escritorio ZeroSlop con servidor MCP activo en `http://127.0.0.1:47821/mcp`. Se menciona `endpoints_compatible` en los tags del Hub. No se menciona soporte de vLLM, TGI ni Ollama (el autor indica explicitamente "cero dependencia de Ollama").
- Latencia y throughput: 51,4 a 71,1 tok/s en RTX 4060 segun la carga; latencias de primera respuesta de 0,55 s a 6,89 s segun los casos de la tabla anterior.
- Parametros de muestreo recomendados: `temperature` 0,6 (no bajar de 0,45), `top_p` 0,95, `top_k` 20, `repeat_penalty` 1,05, `max_tokens` 4096 a 8192 para modulos Luau multicomponente.

## Comparativa con modelos similares

No se han proporcionado datos de comparativa directa; el autor no incluye tablas con alternativas. Como referencia de la misma categoria (modelos multimodal de ~4B cuantizados en GGUF para vision-texto con licencia permisiva), se incluyen filas sin cifras inventadas:

| Modelo | Parametros | Contexto | Idoneidad demostrada | Licencia |
|---|---|---|---|---|
| zeroslop-1 (GGUF) | 4,33B | 32.768 | Roblox Studio / Luau / MCP (medido en RTX 4060) | Apache 2.0 |
| Alternativas genericas multimodal ~4B | no disponible | no disponible | Vision-texto generalista, sin especializacion en Luau ni MCP de Roblox Studio | variable |
| Debida comparativa frente a modelos frontera (Claude) | no disponible | no disponible | Benchmark pendiente segun la model card | no disponible |

## Limitaciones y advertencias

- Al ser un modelo de la clase 4B cuantizado en Q4_K_M, pueden aparecer errores tipograficos menores en APIs de Luau en modulos complejos de una sola pasada; el propio autor recomienda combinarlo con `luau_audit_code` o un ciclo de `get_console_output` para detectarlos.
- Especializacion muy estrecha: se posiciona como especialista local de Roblox Studio y trabajador de descarga, no como enciclopedia de proposito general. No se documenta calidad en otros dominios.
- Solo ingles publicado como idioma soportado; cualquier trabajo en castellano queda fuera de lo documentado.
- Riesgo de bucles de repeticion en el modo de razonamiento si se usan temperaturas inferiores a 0,45.
- La torre de vision esta fijada en F16, lo que anade ~641 MB obligatorios si se quiere usar la capacidad visual.
- La seccion de comparativa de ahorro frente a Claude esta pendiente de publicar; no hay evidencia independiente de sus afirmaciones de velocidad de flujo de trabajo.
- El servidor MCP de ZeroSlop expone por defecto un endpoint local HTTP; debe restringirse a `127.0.0.1` en entornos compartidos, aunque la model card no lo advierte explicitamente.
- La licencia Apache 2.0 permite uso comercial sin restricciones documentadas, pero el modelo se entrega solo en GGUF; no se proporcionan pesos en safetensors.
- Numero de descargas y likes en el Hub en el momento de la consulta: 0, lo que impide validar el modelo con evidencia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatito-labs/zeroslop-1-gguf
- Repositorio y papers: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
- Arnes ZeroSlop (mencionado en la model card, sin URL): no disponible
