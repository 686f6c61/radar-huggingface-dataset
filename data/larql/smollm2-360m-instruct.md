# larql/smollm2-360m-instruct

## Resumen

`larql/smollm2-360m-instruct` es un contenedor VINDEX3 publicado por el autor larql que empaqueta los pesos BF16 sin modificar de HuggingFaceTB/SmolLM2-360M-Instruct junto con la estructura del modelo como grafo ejecutable e inspeccionable. No se trata de un modelo nuevo ni de un fine-tuning: es una recodificación del checkpoint oficial de SmolLM2 instruct de 360 millones de parámetros para el runtime LARQL, una herramienta orientada a la inspección y la intervención sobre mecanismos internos del transformer (captura y manipulación de estados en lo que el proyecto denomina LQL).

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de 360M en CPU o en Apple Silicon vía Metal con el runtime LARQL, y a la vez exponer la estructura interna del modelo para análisis mecanicista (captura de activaciones, intervenciones sobre capas o cabezas de atención). El repositorio ocupa 0,7 GB y requiere LARQL v0.7.0 o superior.

Al estar construido sobre SmolLM2-360M-Instruct, hereda la licencia Apache 2.0 del modelo base y las limitaciones propias de un modelo de 360M parámetros orientado a instrucciones cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct, base del contenedor) |
| Parametros totales | 360M (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos BF16 sin modificar (segun la model card del contenedor); no se listan cuantizaciones adicionales |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 para LARQL (pesos BF16 + grafo ejecutable del modelo) |

## Arquitectura y entrenamiento

El contenedor no introduce cambios arquitectónicos: expone el transformer decoder-only de SmolLM2-360M-Instruct con sus pesos BF16 originales, codificados desde la revisión `a10cc1512eabd3dde888204e902eca88bddb4951` del modelo base. Lo diferencial es la codificación VINDEX3, que añade la estructura del modelo como un grafo ejecutable e inspeccionable sobre el que LARQL puede realizar capturas y intervenciones (LQL). Los digests y la verificación de la codificación se documentan en el archivo PROVENANCE.md del repositorio.

No se dispone de información sobre el entrenamiento del modelo base en la información proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). El contenedor, por su parte, no añade entrenamiento alguno: solo repaquetado con verificación de integridad.

## Capacidades

- Generación de texto en modo instruct/chat: `larql run` y `larql chat` aplican automáticamente la plantilla de chat del modelo.
- Captura e intervención con LQL sobre la estructura interna del modelo (inspección de estados y manipulación en ejecución).
- Ejecución en CPU, con soporte de aceleración Metal mediante `larql run --metal` en Apple Silicon.
- Fidelidad numérica: en secuencias de más de 300 tokens, el error máximo de log-probabilidad es de 5,7e-05 en Metal frente a 5,3e-05 en CPU.
- Capacidades heredadas del modelo base SmolLM2-360M-Instruct (generación de texto, respuesta a instrucciones), sujetas a las limitaciones de un modelo de 360M.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Ejecución local de un modelo instruct en CPU: permite levantar un asistente de texto básico sin GPU usando `larql run hf://larql/smollm2-360m-instruct`, adecuado para pruebas rápidas de prompts y prototipado.
- Análisis mecanicista del transformer: investigadores pueden capturar activaciones e intervenir capas o componentes concretos mediante LQL para estudiar cómo el modelo representa la información, algo que el formato VINDEX3 expone de forma directa.
- Experimentos de interpretabilidad reproducible: los digests y la verificación documentados en PROVENANCE.md permiten reproducir exactamente el mismo grafo a partir de una revisión fijada del modelo base.
- Depuración de comportamientos del modelo: con cargo de 0,7 GB y soporte en Apple Silicon, es viable inspeccionar cómo cambian las predicciones ante intervenciones concretas sin necesidad de infraestructura de servidor.
- Aprendizaje y docencia sobre transformers: el formato de grafo ejecutable permite recorrer la estructura del modelo desde una CLI, sirviendo como material didáctico para explicar atención, capas MLP y flujos de activación.
- Pipelines de experimentación en CI: la verificación mediante `larql run` con el identificador de revisión del modelo base permite integración ligera en tests de regresión de interpretabilidad o de consistencia numérica (comparando errores de log-probabilidad en CPU y Metal).
- Base para experimentos de edición de modelos: al separar pesos y grafo, el contenedor es un punto de partida para pruebas de intervención (por ejemplo, edición de representaciones internas) sobre un modelo pequeño y rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad numérica del contenedor frente al modelo original: error máximo de log-probabilidad de 5,7e-05 en Metal y 5,3e-05 en CPU para secuencias de más de 300 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: al ejecutarse en CPU o Metal con pesos BF16, el contenedor de 0,7 GB cabe holgadamente en equipos con 2-4 GB de memoria disponible (cifra orientativa no publicada en la model card).
- GPU recomendadas: no se especifican; la ruta de aceleración documentada es Apple Silicon mediante `larql run --metal`. No se mencionan A100, H100 ni RTX.
- Cabe en GPU de consumo: no es una GPU CUDA en el sentido estricto, pero cualquier equipo con 1-2 GB de VRAM o un Mac con Metal podría alojarlo; no se dan datos de latencia ni throughput.
- Opciones de despliegue: LARQL v0.7.0 o superior (CLI `larql run` / `larql chat`, uso directo desde el repositorio de Hugging Face). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| larql/smollm2-360m-instruct | 360M | No disponible | Error max log-prob 5,7e-05 (Metal) / 5,3e-05 (CPU) frente a BF16 | Apache 2.0 | VINDEX3 para LARQL; HF |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | No disponible | Sin datos en la informacion | Apache 2.0 | Safetensors/Transformers; HF |
| SmolLM2 (otros tamanos, 1.7B) | 1,7B | No disponible | Sin datos en la informacion | Apache 2.0 | Safetensors; HF |
| Otros contenedores VINDEX3 de LARQL | Segun modelo base | No disponible | Fidelidad numerica segun contenedor | Heredada del base | VINDEX3; HF (autor larql) |

## Limitaciones y advertencias

- Dependencia estricta de herramienta: requiere LARQL v0.7.0 o superior; no es utilizable directamente con Transformers, llama.cpp, Ollama, vLLM ni TGI.
- Herencia directa de las limitaciones de SmolLM2-360M-Instruct: con 360M parámetros, la capacidad de razonamiento complejo, matemáticas y código es reducida y el riesgo de alucinación en consultas factuales es alto.
- No se proporcionan datos de idiomas soportados, longitud de contexto ni cuantizaciones; conviene consultar la documentación del modelo base antes de desplegar en producción.
- El contenedor no añade entrenamiento ni ajuste alguno: los sesgos y errores son los del modelo base.
- La licencia Apache 2.0 en el contenedor replica la del base; el uso comercial está permitido, pero conviene revisar también los términos del propio framework LARQL.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha: es un artefacto recién publicado (creado el 2026-12-24) con poca validación comunitaria externa.
- El pipeline no está especificado en la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larql/smollm2-360m-instruct
- Modelo base (SmolLM2-360M-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Verificación y digests: https://huggingface.co/larql/smollm2-360m-instruct/blob/main/PROVENANCE.md
- Licencia: https://huggingface.co/larql/smollm2-360m-instruct/blob/main/LICENSE
