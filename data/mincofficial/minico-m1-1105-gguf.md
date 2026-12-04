# Mincofficial/Minico-M1-1105-GGUF

## Resumen

Minico M1 1105 es un modelo de lenguaje de 354.483.968 parámetros (aproximadamente 350M) especializado en razonamiento, desarrollado por Mincofficial como un fine-tuning del modelo LiquidAI/LFM2.5-350M de Liquid AI. Su rasgo más distintivo es la incorporación de cinco niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`, `max`) que permiten al usuario controlar cuántos tokens dedica el modelo a "pensar" antes de emitir una respuesta, equilibrando latencia y calidad según la tarea.

El modelo está diseñado explícitamente para ejecución en dispositivo (on-device), con pesos en formato GGUF que van desde los 229 MB en cuantización Q4_K_M hasta los 711 MB en F16/BF16. Esto lo hace viable en hardware de consumo modesto, portátiles e incluso entornos embebidos, un nicho donde los modelos de razonamiento de mayor tamaño no pueden desplegarse.

La relevancia actual del modelo reside en su propuesta de razonamiento configurable a muy baja escala: en lugar de un único modo de pensamiento, el usuario elige el coste computacional. Esta ficha documenta la versión GGUF (Minicofficial/Minico-M1-1105-GGUF), que es la variante distribuida para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en LFM2.5-350M (familia LFM2 de Liquid AI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, F16, BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (repo); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre LiquidAI/LFM2.5-350M, un modelo de 350M parámetros de la familia LFM2 de Liquid AI. La model card indica que Minico M1 1105 es una versión modificada del modelo base, obtenida mediante fine-tuning con SFT, DPO y GRPO, además de fusión de pesos (weight merging). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni los detalles internos de la arquitectura (tipo de atención, capas, etc.).

La innovación técnica destacable es el sistema de niveles de esfuerzo de razonamiento, implementado a través de la plantilla de chat. El modelo fue entrenado con conversaciones que mantienen un único ajuste de esfuerzo de principio a fin, y la plantilla acepta valores como `off`, `low`, `medium`, `high`, `max`, además de alias (`none`, `minimal`, `xhigh`) y el parámetro `enable_thinking=False` (equivalente a `off`). Los valores desconocidos recaen en `medium`. El nivel `off` rellena previamente un bloque think vacío para forzar una respuesta directa.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con esfuerzo configurable en cinco niveles: `off` (sin pensamiento), `low`, `medium` (por defecto), `high` y `max`.
- Modo de pensamiento controlable mediante la plantilla de chat (etiquetas think) o mediante mensaje de sistema en Ollama (`Reasoning effort: high`, etc.).
- Ejecución en dispositivo (on-device) gracias a su reducido tamaño y a los pesos GGUF.
- Compatibilidad con llama.cpp, Ollama y LM Studio.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistentes locales en portátiles y equipos de consumo: con cuantización Q4_K_M (229 MB), el modelo puede ejecutarse en CPU o GPU integrada para tareas de chat y respuesta a preguntas sin conexión, usando el nivel `off` o `low` para minimizar latencia.
- Clasificación y extracción de información en pipelines de borde: el nivel `off` permite respuestas directas y rápidas para tareas de etiquetado o extracción de campos en inglés, adecuado para despliegues con recursos limitados.
- Razonamiento ligero en aplicaciones móviles o embebidas: el nivel `medium` o `high` ofrece un compromiso entre calidad de razonamiento y consumo de tokens, útil en asistentes integrados en aplicaciones.
- Prototipado rápido de agentes conversacionales: la compatibilidad con Ollama y LM Studio permite integrar el modelo en flujos de prueba con mensajes de sistema que fijan el esfuerzo de razonamiento.
- Filtrado y moderación de contenido en inglés: el modelo puede clasificar o resumir texto en entornos con presupuesto computacional muy ajustado, usando cuantización Q4_K_M o Q6_K.
- Educación y demostraciones de razonamiento configurable: sirve para ilustrar cómo el esfuerzo de razonamiento afecta a la salida y al coste, con niveles que van de 640 a 4608 tokens máximos de nueva generación según la tabla de la model card.
- Inferencia en entornos sin GPU dedicada: al caber en menos de 1 GB en F16, puede desplegarse en servidores pequeños o contenedores con llama.cpp y `--jinja`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal (Mincofficial/Minico-M1-1105) para consultar benchmarks y detalles, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 229 MB (Q4_K_M), 293 MB (Q6_K), 379 MB (Q8_0) y 711 MB (F16/BF16) solo para los pesos; añadir overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU de consumo reciente (por ejemplo, RTX 3060 en adelante) o incluso GPU integradas pueden alojarlo.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; también es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/Mincofficial/Minico-M1-1105-GGUF:Q8_0`) y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada. La model card sugiere límites máximos de tokens nuevos por nivel de esfuerzo (1024 en `off`, 640 en `low`, 1152 en `medium`, 2368 en `high`, 4608 en `max`), lo que da una idea del coste relativo.
- Muestreo recomendado: temperatura 0,1–0,3, top_k 50, repetition penalty 1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Minico M1 1105 | 354M | no disponible | LFM Open License v1.0 | GGUF / safetensors | Razonamiento con 5 niveles de esfuerzo |
| LiquidAI/LFM2.5-350M | ~350M | no disponible | no disponible en la informacion | no disponible | Modelo base del que deriva Minico M1 1105 |
| Alternativas de ~350M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a un modelo de 350M; la calidad de razonamiento es limitada en comparación con modelos de mayor escala.
- El cambio de nivel de esfuerzo a mitad de conversación no está recomendado: el modelo fue entrenado con un ajuste constante por conversación; para cambiarlo hay que iniciar un chat nuevo.
- La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos establecido en la licencia; es necesario leerla antes de un uso comercial.
- Es una versión modificada del modelo base; se mantienen los avisos de atribución en el archivo LICENSE.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.
- La longitud de contexto no está especificada en la información disponible, lo que impide garantizar conversaciones largas.
- El uso de `--jinja` es necesario en llama.cpp para que se aplique la plantilla de chat con los niveles de esfuerzo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mincofficial/Minico-M1-1105-GGUF
- Modelo base (Minicofficial): https://huggingface.co/Mincofficial/Minico-M1-1105
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-350M
