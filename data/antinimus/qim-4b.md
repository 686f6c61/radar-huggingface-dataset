# Antinimus/Qim-4B

## Resumen

Qim-4B es un ajuste fino (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario Antinimus. Con 4.022.468.096 parametros, se especializa en generacion de codigo C++20 y Dear ImGui 1.93.1, ademas de Python, con soporte bilingue ingles y ruso. El modelo parte de un checkpoint base que originalmente no soporta razonamiento explicito, por lo que el autor ha realizado una calibracion de embeddings y un entrenamiento LoRA para restaurar el modo de razonamiento bajo demanda mediante etiquetas think.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en benchmarks generalistas, optimiza el rendimiento en un dominio muy concreto (interfaces graficas con Dear ImGui y C++ moderno) donde los modelos pequenos suelen fallar. El autor reporta mejoras medibles en su propio benchmark EIPB, pasando de 28 a 42 tareas compiladas de 100 y de 4 a 7 tareas resueltas completamente, con un incremento del score estricto de 2.59% a 4.66%.

El modelo mantiene la ventana de contexto nativa de 262.144 tokens del Qwen3-4B-Instruct-2507, aunque el entrenamiento SFT se realizo con un corte de secuencia de 1.536 tokens. Se distribuye en formato safetensors BF16 fusionado y en cuantizaciones GGUF verificadas (Q4_K_M, Q5_K_M, Q8_0), lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), GQA 32Q / 8KV, 36 capas |
| Parametros totales | 4.022.468.096 (4.02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) nativos; corte de entrenamiento SFT de 1.536 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; pesos BF16 originales |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado, sin LoRA separado), GGUF |

## Arquitectura y entrenamiento

Qim-4B hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507, con 36 capas y atencion con query grouping (GQA) de 32 cabezas de query y 8 de key/value. El modelo base es un checkpoint no-thinking de Qwen, en el que los embeddings de las etiquetas think estan colapsados cerca de los de tool_call (coseno de similitud 0.9901). El autor aplico una calibracion dirigida de embeddings y de las filas correspondientes del LM-head, junto con un entrenamiento LoRA, para separar dichos embeddings (coseno 0.4454) y restaurar el razonamiento explicito bajo demanda. Los pesos finales se publican fusionados en BF16, de modo que no es necesario cargar el adaptador LoRA por separado.

El entrenamiento SFT se realizo sobre un dataset curado de codigo C++20 y Dear ImGui 1.93.1, verificado con compilador y ejecucion headless. Segun la model card, la curacion garantiza cero truncamientos a mitad de respuesta (missing_eos = 0) y los datos se validaron con g++ 16.2.0 con el flag -std=c++20 y -DIMGUI_DISABLE_OBSOLETE_FUNCTIONS, ademas de una ejecucion headless de 3 frames con ImGui::NewFrame() y Render() (57 de 57 modulos de Dear ImGui 1.93.1 superados). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. Tampoco se documenta el uso de RLHF o DPO; el autor indica explicitamente SFT.

## Capacidades

- Generacion de codigo C++20 con enfasis en Dear ImGui 1.93.1 (docking, widgets, layout, tablas, input y popups).
- Generacion de codigo Python.
- Razonamiento explicito bajo demanda mediante etiquetas think, restaurado tras la calibracion de embeddings.
- Conversacion general y asistencia en chat, con respuestas concisas cuando no se solicita razonamiento.
- Capacidades bilingues en ingles y ruso.
- Soporte de tool calling y function calling heredado del modelo base Qwen3-4B-Instruct-2507.
- Capacidad de razonamiento multi-paso y uso en flujos de agente, heredada del modelo base.
- Generacion de texto general y respuesta a instrucciones.

## Casos de uso

- Generacion de interfaces Dear ImGui en produccion: el modelo puede producir codigo C++20 que compila y ejecuta con Dear ImGui 1.93.1, lo que lo hace util para prototipar paneles de herramientas internas, editores o dashboards sin escribir el boilerplate a mano.
- Asistencia en migracion de codigo legacy de ImGui: gracias a su entrenamiento con IMGUI_DISABLE_OBSOLETE_FUNCTIONS, puede ayudar a actualizar llamadas obsoletas a la API 1.93.1 y a corregir errores de compilacion en ese contexto.
- Autocompletado y revision de codigo C++ en editores: al estar ajustado sobre C++20, puede integrarse en asistentes de IDE para sugerir fragmentos, detectar errores de API y proponer alternativas compatibles con el estandar.
- Generacion de scripts Python para automatizacion: util en pipelines de herramientas y utilidades de build, con la ventaja de un modelo pequeno que cabe en GPU de consumo.
- Atencion al cliente y asistentes conversacionales bilingues (ingles/ruso): su ventana de contexto de 256K permite gestionar conversaciones multi-turno largas o documentos extensos en esos dos idiomas.
- Razonamiento bajo demanda en tareas de depuracion: al poder activar el modo think solo cuando se necesita, el modelo mantiene respuestas rapidas en consultas simples y profundiza en problemas complejos de codigo.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada de gama alta, manteniendo el foco en generacion de codigo.
- Evaluacion y experimentacion en investigacion: como punto de partida para estudiar el efecto de la calibracion de embeddings de razonamiento en checkpoints no-thinking.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al benchmark propio del autor, Europa ImPlus BenchMark (EIPB): 100 tareas ejecutables de C++20 y Dear ImGui 1.93.1 en 8 categorias (31 faciles, 45 medias, 24 dificiles), con pesos de dificultad 1, 2 y 3 y un maximo de 193 puntos. La evaluacion local se realizo en Windows 11 con MinGW-W64 WinLibs g++ 16.2.0, decodificacion greedy (temperature=0.0, max_new_tokens=2048).

| Modelo | Compiladas | Resueltas (pass@1) | Score estricto (EIPB) | Score parcial (EIPB Partial) |
|---|---|---|---|---|
| Antinimus/Qim-1.5B | 25 / 100 | 1 / 100 (1.0%) | 0.52% | 1.99% |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 28 / 100 | 4 / 100 (4.0%) | 2.59% | 5.79% |
| Qim-4B (este modelo) | 42 / 100 | 7 / 100 (7.0%) | 4.66% | 7.69% |
| Claude Opus 5.5 (referencia) | 94 / 100 | 89 / 100 (89.0%) | 88.08% | 90.07% |

Desglose por categoria (score parcial, score estricto, resueltas):

| Categoria (tareas / puntos max.) | Qim-1.5B | Qwen3-4B-Instruct-2507 (base) | Qim-4B | Claude Opus 5.5 |
|---|---|---|---|---|
| Core Widgets (15 / 19) | 11.4% (5.3%, 1/15) | 27.2% (21.1%, 3/15) | 49.1% (31.6%, 5/15) | 100.0% (100.0%, 15/15) |
| Input & Popups (15 / 31) | 2.2% (0.0%, 0/15) | 12.4% (3.2%, 1/15) | 7.5% (3.2%, 1/15) | 100.0% (100.0%, 15/15) |
| Layout & Tables (15 / 30) | 1.7% (0.0%, 0/15) | 1.7% (0.0%, 0/15) | 6.7% (6.7%, 1/15) | 100.0% (100.0%, 15/15) |
| Custom Rendering (15 / 30) | 0.0% (0.0%, 0/15) | 0.0% (0.0%, 0/15) | 0.0% (0.0%, 0/15) | 100.0% (100.0%, 15/15) |
| Fonts, Style & IO (12 / 24) | 0.0% (0.0%, 0/12) | 0.0% (0.0%, 0/12) | 0.0% (0.0%, 0/12) | 70.8% (66.7%, 9/12) |
| Architecture C++ (13 / 29) | 0.0% (0.0%, 0/...) | no disponible | no disponible | no disponible |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.02B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contexto moderado.
- Cuantizacion Q8_0: aproximadamente 4,3 GB de pesos; Q5_K_M: aproximadamente 2,9 GB; Q4_K_M: aproximadamente 2,5 GB.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 o RTX 3090 para BF16 con contexto moderado; RTX 4070/4080 o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, especialmente en cuantizaciones Q4_K_M y Q5_K_M (8 GB de VRAM o menos para contexto corto).
- Opciones de despliegue: llama.cpp (probado por el autor con b12843, llama-cli -ngl 99 -st), Ollama, vLLM, TGI (el repo incluye la etiqueta text-generation-inference y endpoints_compatible), transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qim-4B | 4.02B | 256K | C++20, Dear ImGui, Python, bilingue en/ru | Apache 2.0 | Hugging Face, GGUF verificado |
| Qwen/Qwen3-4B-Instruct-2507 | 4.06B | 256K | Asistente general, no-thinking | Apache 2.0 | Hugging Face |
| Antinimus/Qim-1.5B | no disponible (familia Qim) | no disponible | C++20, Dear ImGui | Apache 2.0 (presumible) | Hugging Face |

Frente a su modelo base, Qim-4B mejora el rendimiento en el dominio especifico de Dear ImGui (42 vs 28 compiladas, 7 vs 4 resueltas) a costa de un entrenamiento SFT acotado a 1.536 tokens de secuencia. Frente a Qim-1.5B, ofrece mayor capacidad absoluta pero no se dispone de datos comparativos de contexto o licencia en la informacion proporcionada. No se dispone de comparativas con otros modelos de codigo de tamano similar (por ejemplo, variantes de 4B especializadas en C++) en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento en benchmarks generalistas no esta documentado; no se puede asumir un comportamiento equivalente al de modelos generalistas del mismo tamano.
- El entrenamiento SFT se realizo con un corte de secuencia de 1.536 tokens, muy por debajo de la ventana nativa de 256K; el comportamiento en contextos largos no esta validado y puede degradarse.
- El benchmark EIPB es propio del autor y de dominio muy especifico; los resultados no son directamente comparables con benchmarks estandar.
- El modelo esta especializado en C++20 y Dear ImGui 1.93.1; fuera de ese dominio su calidad puede ser inferior a la del modelo base.
- Idiomas soportados limitados a ingles y ruso; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en APIs de ImGui no cubiertas por el dataset de entrenamiento, especialmente en modulos con score 0% en el benchmark (Custom Rendering, Fonts, Style & IO).
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B-Instruct-2507; conviene revisar la licencia enlazada por el autor.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad.
- El numero de descargas (1.817) y la ausencia de likes sugieren una adopcion limitada; no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinimus/Qim-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Modelo hermano Qim-1.5B: https://huggingface.co/Antinimus/Qim-1.5B
- Perfil del autor: https://huggingface.co/Antinimus
