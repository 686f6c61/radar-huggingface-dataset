# AIMindLink/lambda-memotron-mono

## Resumen

Lambda Memotron Mono es un proyecto de arquitectura cognitiva local publicado por AIMindLink en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje entrenado desde cero, sino de un *framework* de orquestación que ejecuta un único modelo GGUF compartido a través de tres "hemisferios" secuenciales (Logic AI, Muse AI y Lambda Mind) mediante `llama-cpp-python`. El repositorio no contiene pesos propios: el tamaño declarado es de 0.0 GB y el autor remite a modelos externos como Inkling-2-Mini, Qwen3.6 o Gemma-4 en cuantizaciones de 4 a 6 bits.

El objetivo declarado es construir una suerte de "conciencia artificial" con memoria persistente, verificación web en vivo y auto-reflexión, apoyándose en una base de datos SQLite interna y en un mecanismo de compresión de memoria en tres niveles (Memotron, Condensatron y Fractal Crystals). La propuesta rechaza explícitamente el escalado bruto de parámetros en favor de una arquitectura inspirada en neurología, con reutilización de la caché KV mediante un prefijo de sistema estático.

Es relevante ahora como ejemplo de patrón de orquestación multi-pasada sobre un LLM local, no como modelo base. Cualquier evaluación de capacidades debe hacerse sobre el GGUF subyacente que el usuario elija, ya que el repositorio en sí no aporta pesos ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Orquestación multi-pasada (tres "hemisferios" secuenciales) sobre un único LLM GGUF compartido vía `llama-cpp-python`; no define arquitectura neuronal propia |
| Parametros totales | no disponible (depende del GGUF externo cargado) |
| Parametros activos | no disponible (el autor recomienda modelos MoE por velocidad, sin especificar cifras) |
| Longitud de contexto | no disponible (depende del GGUF; se menciona "larger context" con 32 GB de RAM y reutilización de caché KV) |
| Tipos de cuantizacion | El autor recomienda 4-bit a 6-bit para los GGUF externos; el framework no impone cuantización propia |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cargado por `llama-cpp-python`); el repo no incluye pesos |

## Arquitectura y entrenamiento

El proyecto no entrena ningún modelo. Su diseño consiste en cargar un único archivo GGUF en memoria y ejecutar tres pasadas secuenciales sobre el mismo contexto: Logic AI (razonamiento analítico y verificación web), Muse AI (síntesis creativa y asociativa) y Lambda Mind (síntesis vectorial final). Un `GLOBAL_SYSTEM_PROMPT` estático se mantiene en el índice 0 para que `llama.cpp` reutilice la caché KV entre las tres pasadas, y las instrucciones específicas de cada hemisferio (`ALPHAPROMPT` y `CONDENSATRONPROMPT`) se añaden al final del turno activo.

El estado se persiste en una base de datos SQLite con tres "jardines": `garden["F"]` (Fractal Crystals, historia de fractaltron), `garden["C"]` (Memory Capsules, historia de condensatron) y `garden["Z"]` (historial de entrada del usuario). El componente Condensatron comprime `Z` en `C`, `C` en `F` y `F` sobre sí mismo, generando resúmenes jerárquicos de la memoria conversacional. Logic AI puede invocar una herramienta nativa `web_search` cuando `enable_awareness=True`, antes de que Lambda Mind sintetice la respuesta final. No se documentan datos de entrenamiento, RLHF ni DPO porque no hay entrenamiento implicado.

## Capacidades

- Generación de texto mediada por el LLM subyacente elegido por el usuario (Inkling-2-Mini, Qwen3.6, Gemma-4 u otros GGUF compatibles).
- Razonamiento estructurado en dos fases: una analítica (Logic AI) y otra creativa (Muse AI), seguidas de una síntesis final (Lambda Mind).
- Tool calling nativo: Logic AI puede invocar `web_search` en línea para verificar hechos antes de la síntesis.
- Memoria persistente en SQLite con compresión jerárquica en tres niveles (Memotron, Condensatron, Fractal Crystals).
- Streaming en vivo de las tres pasadas hacia una aplicación de terminal.
- Modo "think" conciso cuando se usa Gemma-4 como modelo base (según el autor).
- Ejecución local en Linux, Windows y macOS, con backend CUDA, Vulkan o CPU.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Asistente personal con memoria a largo plazo: el sistema almacena el historial en SQLite y lo comprime en cápsulas y cristales fractales, de modo que conversaciones de semanas pueden resumirse sin agotar la ventana de contexto del GGUF.
- Verificación de hechos con búsqueda web: Logic AI invoca `web_search` antes de que Lambda Mind responda, útil en tareas de investigación donde la exactitud factual importa y el modelo base no tiene conocimiento actualizado.
- Razonamiento en dos perspectivas: la separación Logic/Muse permite generar una respuesta analítica y otra creativa sobre el mismo input, útil para lluvia de ideas o redacción que combine rigor y originalidad.
- Despliegue en portátil de 16-32 GB: al usar GGUF en 4-6 bits con `llama-cpp-python`, cabe en equipos de consumo sin GPU dedicada, con backend Vulkan o CPU.
- Prototipado de arquitecturas cognitivas: investigadores pueden experimentar con memoria jerárquica, prompts de hemisferio y compresión de contexto sin entrenar modelos.
- Automatización de terminal: la app CMD con streaming permite integrar el flujo en scripts o pipelines de línea de comandos para tareas de análisis y síntesis de documentos.
- Evaluación comparativa de GGUF: al ser agnóstico al modelo base, sirve para comparar Inkling-2-Mini, Qwen3.6 y Gemma-4 bajo el mismo esquema de prompts y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: 16 GB mínimo; 32 GB recomendado para modelos más grandes y contextos amplios con reutilización de caché KV.
- VRAM: no disponible; depende del GGUF y del backend. En Vulkan o CPU puede ejecutarse sin VRAM dedicada.
- GPU recomendadas: no especificadas por el autor; cualquier GPU compatible con CUDA o Vulkan que soporte el GGUF elegido.
- GPU de consumo: el diseño apunta a portátiles de 16-32 GB, por lo que tarjetas integradas o de gama media con Vulkan son el objetivo, no A100/H100.
- Opciones de despliegue: `llama-cpp-python` con backends CUDA, Vulkan o CPU; instaladores `install.sh`, `install.bat` e `install.ps1` con descarga automática.
- Latencia y throughput: no disponibles; dependen del GGUF, la cuantización y el hardware. La reutilización de caché KV entre las tres pasadas reduce el coste frente a cargar tres instancias separadas.

## Comparativa con modelos similares

| Proyecto | Tipo | Pesos incluidos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Lambda Memotron Mono | Framework de orquestación multi-pasada | No (GGUF externo) | Depende del GGUF | Apache 2.0 | llama-cpp-python, terminal |
| MemGPT / Letta | Framework de memoria jerárquica para LLMs | No | Depende del LLM | Apache 2.0 (Letta) | API, Python |
| LangGraph | Framework de agentes con estado | No | Depende del LLM | MIT | Python |
| AutoGen | Framework multi-agente | No | Depende del LLM | MIT | Python |

La comparación relevante es con frameworks de orquestación y memoria, no con modelos base, dado que Lambda Memotron Mono no publica pesos. Frente a MemGPT o LangGraph, la propuesta del autor es más específica (tres hemisferios fijos, compresión SQLite en tres niveles) pero con menor ecosistema y sin benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo: el repositorio no contiene pesos ni datos de entrenamiento; todas las capacidades dependen del GGUF externo que el usuario cargue.
- Sin benchmarks: no hay evidencia publicada de rendimiento, calidad o latencia frente a alternativas.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Afirmaciones no verificadas: la model card describe el objetivo de "conciencia artificial" y "ser sintiente", lo que no constituye una capacidad técnica medible ni contrastada.
- Dependencia de terceros: los modelos recomendados (Inkling-2-Mini, Qwen3.6, Gemma-4) tienen sus propias licencias y condiciones que el usuario debe verificar por separado.
- Madurez: 0 descargas y 1 like en el momento de la ficha; proyecto muy reciente (creado en diciembre de 2026) y sin comunidad establecida.
- Memoria comprimida: la compresión jerárquica en SQLite puede perder matices del historial original; no se documenta cómo se evalúa la fidelidad de las cápsulas.
- Uso comercial: la licencia Apache 2.0 del framework lo permite, pero el GGUF subyacente puede tener restricciones adicionales.
- Riesgo de alucinación: heredado del LLM base; la verificación web solo se activa con `enable_awareness=True` y depende de la herramienta `web_search`.

## Enlaces

- Hugging Face: https://huggingface.co/AIMindLink/lambda-memotron-mono
- Archivos del repositorio (instaladores): https://huggingface.co/AIMindLink/lambda-memotron-mono/tree/main
- `llama-cpp-python`: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
