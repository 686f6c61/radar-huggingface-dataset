# msingiai/Msingi-Gemma-270M-v1.0

## Resumen

Msingi-Gemma-270M-v1.0 es un ajuste fino (fine-tune) del modelo google/functiongemma-270m-it, publicado por el usuario msingiai en Hugging Face. Se trata de un modelo de generacion de texto de 268 millones de parametros orientado a function calling y tool calling, con soporte declarado para swahili (sw), sheng y ingles (en). El modelo se presenta como un research preview y esta sujeto a acceso restringido (gated) en el Hub.

El modelo parte de la familia Gemma 3 en su variante text-only (arquitectura gemma3_text) y hereda la licencia Gemma. Su interes principal radica en ser un modelo muy pequeno (268M parametros) especializado en invocacion de herramientas y conversacion multilingue con enfasis en lenguas de Africa Oriental, un nicho poco cubierto por los modelos open source habituales.

No se dispone de informacion publicada sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text-only (gemma3_text), transformer decoder-only |
| Parametros totales | 268.098.176 (~268M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no declaradas) |
| Idiomas soportados | sw (swahili), en (ingles); sheng mencionado en tags |
| Licencia | Gemma (terminos de licencia Gemma) |
| Formato de pesos | safetensors |
| Modelo base | google/functiongemma-270m-it |
| Tamano del repositorio | 1.1 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura gemma3_text, es decir, un transformer decoder-only de la familia Gemma 3 en su variante solo texto. Con 268 millones de parametros, se situa en la gama ultraligera de la familia, pensada para despliegue en entornos con recursos muy limitados o en dispositivos de borde.

El modelo es un ajuste fino de google/functiongemma-270m-it, que a su vez es la variante de FunctionGemma orientada a invocacion de funciones. Los tags indican especializacion en tool-calling y function calling, con soporte declarado para swahili, sheng e ingles. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en swahili, sheng e ingles.
- Invocacion de herramientas (tool calling / function calling), heredada del modelo base FunctionGemma.
- Capacidades de razonamiento multi-paso orientadas a agentes, segun los tags del modelo (functiongemma, tool-calling).
- Soporte multilingue limitado a los idiomas declarados (sw, en; sheng en tags).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Asistentes conversacionales en swahili: el modelo puede gestionar dialogos multi-turno en swahili e ingles, adecuado para aplicaciones de atencion al cliente en mercados de Africa Oriental donde los modelos grandes rara vez cubren bien estas lenguas.
- Invocacion de funciones en agentes ligeros: gracias a su herencia de FunctionGemma, puede integrarse en pipelines de agentes que necesitan llamar a APIs o herramientas con un modelo de muy bajo coste computacional.
- Despliegue en dispositivos de borde: con 268M de parametros, es viable ejecutarlo en hardware modesto (CPU, moviles, Raspberry Pi) para tareas de clasificacion, extraccion o generacion breve.
- Prototipado rapido de aplicaciones de tool calling: su tamano reducido permite iterar rapidamente en entornos de desarrollo sin GPU dedicada.
- Investigacion en modelos multilingues de bajo recurso: sirve como base para experimentos de ajuste fino en lenguas africanas con presupuesto computacional minimo.
- Filtrado y enrutamiento de consultas: puede usarse como primer eslabon en un pipeline que decide si una peticion requiere llamar a una herramienta o a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en fp16/bf16 (268M parametros x 2 bytes); alrededor de 0,3 GB en cuantizacion de 8 bits y menos de 0,2 GB en 4 bits, segun estimacion estandar.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (segun tags), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no declaradas en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Msingi-Gemma-270M-v1.0 | 268M | no disponible | Gemma | Gated en HF |
| google/functiongemma-270m-it (modelo base) | ~270M | no disponible | Gemma | Disponible en HF |
| Gemma 3 270M (text-only) | 270M | no disponible | Gemma | Disponible en HF |

La comparativa se limita al modelo base y a la variante Gemma 3 270M de la misma familia, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros desarrolladores. No disponible informacion de benchmarks comparativos.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que imponen restricciones y obligaciones especificas (incluida la politica de uso prohibido).
- Tamano reducido (268M): capacidad de razonamiento y conocimiento limitados en comparacion con modelos de mayor escala; riesgo elevado de alucinacion en tareas complejas.
- Cobertura linguistica limitada a sw, en y sheng; no se garantiza un rendimiento solido en otros idiomas.
- Es un research preview: no hay evidencia publicada de robustez en produccion ni de benchmarks.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/msingiai/Msingi-Gemma-270M-v1.0
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
