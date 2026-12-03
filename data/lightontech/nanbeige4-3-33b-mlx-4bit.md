# lightontech/Nanbeige4.3-33B-MLX-4bit

## Resumen

Nanbeige4.3-33B-MLX-4bit es la cuantizacion en 4 bits del modelo Nanbeige4.3-33B, publicada por lightontech para su ejecucion en Apple silicon mediante la libreria MLX. El modelo base, desarrollado por Nanbeige, es un transformer denso de 33.118.977.024 parametros (aproximadamente 33B) con arquitectura de tipo Llama, entrenado para generacion de texto conversacional en ingles y chino. Esta version cuantizada reduce el peso en disco a unos 18,6 GB y el pico de memoria a unos 19 GB para prompts cortos, lo que permite ejecutar un modelo de 33B en equipos Mac con memoria unificada de 24 GB o superior.

La relevancia de esta ficha radica en que ofrece una via practica para probar un modelo de 33B en hardware de consumo Apple sin necesidad de GPUs dedicadas. La cuantizacion es de tipo afina, 4 bits con tamano de grupo 64 (4,5 bits por peso), generada con `mlx_lm convert` sobre la revision `df919e1e2cf077a22204c78b6c826bf3db18bc08` en bf16. El modelo conserva la plantilla de chat del original, con soporte de etiquetas think y de llamadas a herramientas.

La licencia es Apache 2.0, lo que facilita el uso comercial. No obstante, la model card del cuantizador advierte de que la cuantizacion a 4 bits puede degradar la calidad respecto a los pesos originales, y remite a la model card del modelo base para benchmarks, limitaciones y detalles de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (segun tag `llama` del repositorio) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, grupo de 64 (4,5 bits por peso); pesos en safetensors MLX |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como `llama`, lo que indica una arquitectura transformer densa de tipo Llama con 33.118.977.024 parametros. Esta version es una cuantizacion del modelo base Nanbeige4.3-33B en bf16, convertida con `mlx_lm convert` (mlx-lm 0.32.0, mlx 0.32.4) a 4 bits con cuantizacion afina y tamano de grupo 64, lo que equivale a 4,5 bits por peso. El resultado ocupa unos 18 GB en disco y requiere aproximadamente 19 GB de memoria pico para un prompt corto.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del cuantizador remite explicitamente a la model card del modelo base para estos detalles.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Modo de razonamiento activable mediante etiquetas think, controlable con el parametro `enable_thinking` de la plantilla de chat.
- Soporte de llamadas a herramientas (tool calls) segun la plantilla de chat del modelo.
- Uso recomendado en escenarios de agente, con temperatura 1.0 y top_p 0.95 segun la model card original.
- Ajuste de generacion para chat con temperatura 0.6 y top_p 0.95.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno en ingles y chino ejecutandose integramente en Apple silicon con unos 19 GB de memoria pico, sin enviar datos a la nube.
- Agente con tool calling en escritorio: la plantilla de chat soporta llamadas a herramientas, por lo que puede integrarse en flujos de automatizacion local que consulten APIs o ejecuten acciones, usando temperatura 1.0 y top_p 0.95 como recomienda la model card.
- Razonamiento asistido con modo think: para tareas que requieran pasos intermedios de razonamiento, se puede activar `enable_thinking=True` y obtener cadenas de razonamiento antes de la respuesta final.
- Prototipado de aplicaciones de IA en macOS: desarrolladores que quieran validar prompts, plantillas de chat y flujos de agente con un modelo de 33B sin infraestructura GPU pueden usar MLX como entorno de desarrollo.
- Procesamiento de texto bilingue en/zh: traduccion asistida, resumen o reescritura de documentos en ingles y chino en entornos locales.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de la cuantizacion 4-bit MLX frente al modelo base bf16 en tareas concretas antes de decidir un despliegue.
- Generacion de texto por lotes en equipos de sobremesa Apple: con `mlx_lm.generate` se pueden procesar prompts de forma secuencial en un Mac Studio o MacBook Pro con memoria unificada suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador remite a la model card del modelo base para datos de rendimiento, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- Memoria: aproximadamente 19 GB de pico para un prompt corto; unos 18 GB en disco.
- Hardware objetivo: Apple silicon con memoria unificada, preferiblemente 24 GB o mas para dejar margen al sistema y al contexto.
- GPU dedicadas: no aplica; esta version esta pensada para MLX en Apple silicon. Para CUDA seria necesario usar los pesos originales o una cuantizacion GGUF/AWQ equivalente.
- Cabe en equipos de consumo Apple como MacBook Pro con M-series de 24 GB o superior, y con mas holgura en Mac Studio.
- Despliegue: `mlx-lm` (version 0.32.0 o compatible) mediante `mlx_lm.generate` o la API de Python `load`/`generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-MLX-4bit (este) | 33,1B | no disponible | 4 bits MLX (4,5 bpw) | Apache 2.0 | Hugging Face, MLX |
| Nanbeige4.3-33B (base) | 33,1B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de modelos de ~30B | no disponible | no disponible | 4 bits MLX | variable | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede reducir la calidad respecto a los pesos originales en bf16; la propia model card lo advierte.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en en/zh es esperable un sesgo cultural y linguistico hacia esos idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan tasas de error ni evaluaciones de fidelidad.
- La longitud de contexto no esta disponible, lo que impide planificar cargas con documentos largos sin verificacion previa.
- Uso comercial permitido por licencia Apache 2.0, pero conviene revisar la model card del modelo base por si hubiera terminos adicionales.
- El despliegue esta limitado a MLX en Apple silicon; no es directamente portable a CUDA sin reconvertir los pesos.
- La fecha de creacion del repositorio (2026-11-30) y el bajo numero de descargas (44) sugieren poca validacion comunitaria; conviene probar el modelo en el caso de uso concreto antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lightontech/Nanbeige4.3-33B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
