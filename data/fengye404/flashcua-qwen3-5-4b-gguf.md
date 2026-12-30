# fengye404/FlashCUA-Qwen3.5-4B-GGUF

## Resumen

FlashCUA-Qwen3.5-4B-GGUF es la version cuantizada en formato GGUF de FlashCUA-Qwen3.5-4B, un modelo de vision-lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) especializado en computer use y operacion de interfaces graficas. Lo desarrolla el autor de Hugging Face fengye404 y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se ha realizado un post-entrenamiento especifico con el dataset FlashCUA-GUI-RIL-Dataset: 16.879 transiciones SFT auditadas visualmente a 1280x736 y 8.706 prompts de RL online verificable, cubriendo macOS, Windows, Linux y UIs web.

El problema que resuelve es la ejecucion local de agentes GUI: en lugar de emitir cadenas de razonamiento extensas, el modelo produce un lenguaje de instrucciones reducido sin CoT (zero-CoT Reduced Instruction Language) con acciones como `click!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!` o `fail!`, junto con coordenadas unificadas en el rango 0..999. Esto permite latencias de milisegundos por paso en un modelo de solo ~3 GB en 4 bits, lo que lo hace desplegable en portatiles y equipos de escritorio sin GPU de datacenter.

Es relevante ahora porque el repo se publico el 26 de diciembre de 2026 y acumula 4.113 descargas en dos dias, con una matriz de publicacion completa (0.8B / 2B / 4B en BF16, MLX 4-bit y GGUF) y mediciones propias de rendimiento en tareas de grounding de UI, formularios multi-paso y benchmarks de escritorio. La ficha cubre la variante GGUF, que es la via de despliegue multiplataforma mediante llama.cpp, LM Studio o el daemon flashcua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con torre de vision y proyector multimodal separado (mmproj); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de CLI usa `-c 4096` |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M; el proyector de vision se distribuye en F16 sin cuantizar |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-precision) + `mmproj-FlashCUA-Qwen3.5-4B-F16.gguf` |

Tamano del repositorio en el Hub: 38,2 GB (incluye todas las precisiones). Ficheros incluidos:

| Fichero | Tamano | Proposito |
|---|---:|---|
| `FlashCUA-Qwen3.5-4B-Q4_K_M.gguf` | 2,74 GB | Opcion por defecto recomendada: menor RAM y generacion mas rapida |
| `FlashCUA-Qwen3.5-4B-Q5_K_M.gguf` | 3,09 GB | Cuantizacion de 5 bits, mas margen en etiquetas densas de UI |
| `FlashCUA-Qwen3.5-4B-Q8_0.gguf` | 4,48 GB | Cuantizacion de 8 bits casi sin perdida |
| `FlashCUA-Qwen3.5-4B-F16.gguf` | 8,42 GB | Backbone de lenguaje de referencia en 16 bits |
| `mmproj-FlashCUA-Qwen3.5-4B-F16.gguf` | 0,67 GB | Proyector de la torre de vision, obligatorio y sin cuantizar |

## Arquitectura y entrenamiento

El modelo es un VLM puro de vision ("pure vision") construido sobre Qwen/Qwen3.5-4B: recibe una captura de pantalla de 1280x736 y devuelve una accion de GUI en coordenadas normalizadas 0..999. La salida no es texto libre sino el Reduced Instruction Language de FlashCUA, con instrucciones atomicas (`click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!`, `fail!`) y acciones compuestas como `type!"...">key!return`. El post-entrenamiento elimina el razonamiento encadenado (zero-CoT) para reducir la latencia a nivel de milisegundos por paso.

El entrenamiento combina dos fases segun la model card: 16.879 transiciones SFT auditadas visualmente a resolucion 1280x736 y 8.706 prompts de RL online verificable, sobre 29.417 capturas de pantalla repartidas entre macOS, Windows, Linux y UIs web, con 29.417 acciones RIL unificadas y sin solapamiento con el conjunto de evaluacion ("zero holdout overlap"). No se describe en la informacion disponible el algoritmo exacto de RL, la composicion detallada del dataset ni si se aplicaron otras tecnicas como DPO. El proyector de vision se mantiene en F16 para no degradar bordes finos de UI y texto de 11 px en las versiones cuantizadas.

## Capacidades

- Generacion de acciones de GUI por vision pura: grounding de elementos de interfaz y emision de comandos en lenguaje RIL con coordenadas 0..999.
- Click, doble click, click derecho, movimiento, arrastre, scroll, escritura de texto y pulsaciones de tecla, incluyendo compuestos tipo `type!"...">key!return`.
- Operacion multi-paso en bucle cerrado: los benchmarks reportan autenticacion de hitos en flujos de formularios.
- Autocorreccion visual en tareas encadenadas (se menciona "visual self-correction" en la prueba en vivo sobre 12306.cn).
- Control de flujo explicito: el modelo puede emitir `noop!`, `done!` y `fail!`.
- Capacidad multimodal image-text-to-text; soporte de conversacion multi-turno marcado como "conversational" en los metadatos del Hub.
- Idiomas: chino e ingles.
- No se documenta soporte de tool calling, function calling, agentes externos via API de herramientas, audio ni vision en video.

## Casos de uso

- Automatizacion de escritorio local en Windows, Linux y macOS: el modelo recibe una captura 1280x736 y emite la accion RIL correspondiente; con un daemon como flashcua la latencia escalonada va de 111 ms/paso (0.8B) a 322 ms/paso (4B) en Apple M5 Max, adecuado para tareas de un solo paso sin planificacion larga.
- Rellening automatizado de formularios de varios campos: el modelo logra 8/8 episodios en el benchmark de flujos cerrados de formularios (100 % de progreso de hitos), por lo que sirve para pipelines de entrada de datos repetitivos en aplicaciones de escritorio.
- Pruebas de regresion de UI y smoke tests de aplicaciones: por su salida determinista en `click!` y `type!`, puede integrarse en scripts que verifiquen botones y campos tras una compilacion, complementando herramientas como Playwright en la capa de escritorio.
- Operacion de interfaces web con contexto no textual: el modelo obtiene 5/7 hitos en una consulta en vivo de 12 pasos sobre kyfw.12306.cn en modo zero-shot, lo que encaja en automatizaciones sobre webs sin selectores estables.
- Agente de asistencia en maquinas sin GPU dedicada: con 3,03 GB en Q4_K_M mas 0,67 GB de proyector, el despliegue cabe en portatiles de 8 GB de RAM y permite ejecucion offline sin enviar capturas de pantalla a la nube.
- Clientes de accesibilidad por voz o lenguaje natural: la interfaz CLI acepta ordenes como "pulsar el boton verde de exportar", lo que permite construir asistentes que traduzcan instrucciones humanas a clics concretos sobre cualquier ventana del sistema.
- Automatizacion RPA interna en entornos regulados: al ser Apache 2.0 y ejecutarse localmente, encaja en organizaciones que no pueden usar APIs de terceros con capturas de pantalla de sus aplicaciones internas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, con vision pura a 1280x736, 4 bits, sobre Apple M5 Max:

| Modelo | Memoria activa | Paso mediano | Grounding UI (24) | Flujos de formularios (8) | Escritorio full-action (24) | Aim a 10 objetivos | Live 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | No disponible | No disponible | No disponible | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3 %) | 6/8 | 9/24 (37,5 %) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0 %) | 2/8 | 14/24 (58,3 %) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 218 ms | 24/24 (100,0 %) | 2/8 | 20/24 (83,3 %) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B | 3,03 GB | 322 ms | 24/24 (100,0 %) | 8/8 (100,0 %) | 21/24 (87,5 %) | 3,49 s (10/10) | 5/7 |

Otras medidas declaradas para la variante 4B: error mediano de localizacion de 3,1 px en 24 objetivos de grounding de botones. No se han publicado en la informacion disponible resultados en benchmarks generales de texto como MMLU, HumanEval o GSM8K, ni metricas de throughput en tokens por segundo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB con Q4_K_M + `mmproj` F16 (2,74 GB + 0,67 GB); ~3,8 GB con Q5_K_M; ~5,2 GB con Q8_0; ~9,1 GB con F16. Corresponden a memoria activa de 3,03 GB en el modelo 4B a 4 bits segun los datos del autor.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 2060 6 GB, GTX 1660 Ti 6 GB, RTX 3060 12 GB); en configuraciones de 4 GB solo de forma ajustada con Q5_K_M y contexto reducido. Funciona tambien en CPU y en Apple Silicon (referencia medida: Apple M5 Max).
- GPU de datacenter recomendadas: no las requiere; para procesar varios episodios en paralelo, A100 40 GB u H100 permiten servir muchas instancias del modelo 4B en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` o `llama-server`), LM Studio, el daemon `flashcua` (pip install git+https://github.com/fengye404/flashcua-mlx.git) y, para la variante BF16/MLX, llama.cpp no; vLLM, TGI u Ollama no se mencionan como soportados en la informacion disponible (los tags del Hub incluyen `endpoints_compatible`).
- Latencia y throughput: 322 ms por paso mediano en Apple M5 Max (4B, 4 bits); las variantes 0.8B y 2B reportan 111 ms y 218 ms por paso respectivamente. El autor indica un rango de 150-350 ms para el reflejo atomico de un paso en el CLI.
- Precaucion del autor: el proyector de vision debe mantenerse en F16 para no difuminar bordes finos de UI ni texto de 11 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea (grounding UI, escritorio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-4B (esta variante, GGUF) | 4,2B | No disponible (ejemplo con 4096) | 24/24 grounding; 21/24 escritorio full-action; 8/8 formularios | Apache 2.0 | GGUF, BF16 y MLX 4-bit en HF |
| FlashCUA-Qwen3.5-2B | ~2B | No disponible | 24/24 grounding; 20/24 escritorio; 2/8 formularios | Apache 2.0 | GGUF, BF16 y MLX 4-bit en HF |
| FlashCUA-Qwen3.5-0.8B | ~0,8B | No disponible | 24/24 grounding; 14/24 escritorio; 2/8 formularios | Apache 2.0 | GGUF, BF16 y MLX 4-bit en HF |
| Qwen3.5-4B (base, sin post-entrenar) | 4,2B | No disponible | 14/24 grounding; 9/24 escritorio; 6/8 formularios | Segun modelo base (no disponible en esta ficha) | HF |
| Qwen4-35B-A3B (sin post-entrenar) | No disponible (MoE segun el nombre) | No disponible | 34,71 GB de memoria activa; 7/7 en live 12306.cn frente a 5/7 de FlashCUA-4B | No disponible | HF |

No se dispone en la informacion proporcionada de comparativas con otros agentes GUI (por ejemplo, modelos especializados en computer use de otros autores), por lo que la comparativa se limita a la matriz de variantes publicada por el propio autor.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en operacion de GUI: no es un modelo de proposito general y su utilidad fuera del dominio de acciones RIL y grounding visual no esta documentada.
- Idiomas limitados a chino e ingles; el chino aparece en los propios ejemplos de la model card (por ejemplo, "右下角绿色的开始导出按钮").
- No hay cifras publicadas de benchmarks generales de texto (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su rendimiento academico.
- La latencia de 322 ms/paso medida en Apple M5 Max es una referencia de un solo hardware; no hay datos de rendimiento en GPU x86.
- Dimension de imagen rigida de 1280x736 en los datos de entrenamiento y evaluacion; el comportamiento con otras resoluciones o pantallas HiDPI no esta documentado.
- La tarea de consulta en vivo sobre 12306.cn logra solo 5/7 hitos, lo que indica que fallos parciales son esperables en flujos largos y con estado cambiante; conviene acompanar el modelo con comprobaciones deterministas y reintentos.
- Al ser un modelo de accion sobre interfaces, un clic mal localizado puede producir efectos reales e irreversibles en el sistema: debe ejecutarse con permisos acotados y en entornos controlados.
- Se desconoce el dataset de RL y su composicion exacta, por lo que los sesgos derivados de los datos de entrenamiento no estan caracterizados en la informacion disponible.
- Riesgo de alucinacion sobre elementos de UI no presentes: la salida es una accion valida sintacticamente, por lo que el modelo puede emitir un clic sobre un objetivo inexistente sin senal de error salvo `fail!`.
- La licencia Apache 2.0 incluye la modificacion de Qwen/Qwen3.5-4B segun la model card; conviene revisar tambien los terminos del modelo base.
- Fechas de publicacion muy recientes (26 de diciembre de 2026) y cero "likes": el historial de calidad en produccion es corto.
- El repositorio ocupa 38,2 GB en total; descargar solo el fichero de cuantizacion necesario y su `mmproj` evita consumo de disco innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 4B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante 4B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 0.8B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Repositorio del daemon flashcua: https://github.com/fengye404/flashcua-mlx.git
- Paper, blog de lanzamiento y demos: no disponibles en la informacion proporcionada.
