# mradermacher/ThoxAssist-0.8B-GGUF

## Resumen

ThoxAssist-0.8B-GGUF es la version cuantizada en formato GGUF de ThoxAssist-0.8B, un modelo de lenguaje conversacional de aproximadamente 752 millones de parametros desarrollado por Thox-ai y distribuido en cuantizaciones por mradermacher. El modelo base esta etiquetado como un fine-tune de Qwen3.5 con entrenamiento SFT (supervised fine-tuning) y esta disenado explicitamente para despliegue on-device y entornos edge, con enfasis en operacion local-first.

La relevancia de esta ficha radica en que ofrece una via de despliegue en llama.cpp y Ollama de un modelo sub-1000M pensado para ejecucion en hardware modesto, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. El repositorio incluye 12 cuantizaciones estaticas que cubren desde Q2_K (0,5 GB) hasta f16 (1,6 GB), lo que facilita ajustar el equilibrio entre calidad y huella de memoria.

La informacion publicada es limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5, segun etiquetas del autor) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base ThoxAssist-0.8B es un transformer de aproximadamente 752 millones de parametros derivado de Qwen3.5, segun las etiquetas declaradas por el autor (qwen3.5, fine-tune, sft). El entrenamiento indicado es SFT (supervised fine-tuning) sobre el modelo base, orientado a uso conversacional y despliegue en dispositivos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La version distribuida por mradermacher es una conversion a GGUF mediante llama.cpp con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). Ademas de esta familia de cuantizaciones estaticas, el autor ofrece cuantizaciones ponderadas/imatrix en un repositorio separado (ThoxAssist-0.8B-i1-GGUF). No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Razonamiento y asistencia general de chat, segun la orientacion SFT del modelo.
- Despliegue on-device y en entornos edge, con enfasis en operacion local-first.
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles (etiqueta endpoints_compatible).
- Soporte de cuantizacion amplio para ajustar calidad y memoria.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion publicada.

## Casos de uso

- Asistente conversacional local en dispositivos de gama baja: con cuantizaciones Q4_K_S o Q4_K_M (0,6 GB), el modelo cabe en portatiles sin GPU dedicada o en mini-PC, permitiendo un asistente de chat que no envia datos a la nube.
- Integracion en aplicaciones de escritorio con Ollama: el modelo puede servirse via Ollama para ofrecer respuestas conversacionales en herramientas locales (editores, terminales) con un footprint inferior a 1 GB.
- Prototipado rapido de pipelines de IA generativa: al ser un modelo de 0,8B con licencia Apache 2.0, sirve para validar arquitecturas de aplicacion (RAG ligero, clasificacion conversacional) antes de escalar a modelos mayores.
- Despliegue en entornos embebidos o edge con recursos restringidos: la cuantizacion Q2_K (0,5 GB) permite ejecucion en dispositivos con poca RAM, adecuada para tareas de asistencia simple.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en calidad y velocidad para un caso de uso concreto.
- Filtrado y preprocesado de texto en pipelines locales: un modelo pequeno y rapido puede usarse para tareas auxiliares (reescritura, resumen corto) dentro de un flujo mayor sin consumir GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0) para los pesos; f16 requiere 1,6 GB. Conviene anadir margen para el contexto y el runtime de llama.cpp.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2-4 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores con endpoints compatibles). El modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxAssist-0.8B-GGUF | 0,75B | No disponible | Apache 2.0 | GGUF | Fine-tune de Qwen3.5, orientado a edge |
| Qwen3.5 (base) | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva el fine-tune |
| Alternativas de 0,5B-1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- Modelo de 0,8B: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion elevado en tareas que requieren conocimiento especifico, dado el tamano reducido y la ausencia de datos de entrenamiento documentados.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para conversaciones multi-turno largas.
- Cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el propio autor recomienda Q4_K_S o Q4_K_M como opciones rapidas y equilibradas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base Qwen3.5 si se redistribuye.
- No hay benchmarks publicados que respalden afirmaciones de rendimiento; cualquier evaluacion en produccion debe hacerse con datos propios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThoxAssist-0.8B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxAssist-0.8B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/ThoxAssist-0.8B-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#ThoxAssist-0.8B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
