# AmanoShizukikun/NSLM-2-90M-1206-GGUF

## Resumen

NSLM-2-90M-1206-GGUF es la version cuantizada en formato GGUF del modelo NSLM-2-90M-1206, un modelo de lenguaje de 89,25 millones de parametros desarrollado por AmanoShizukikun. Se trata de un modelo conversacional de generacion de texto orientado a chino tradicional, ingles y japones, con una arquitectura personalizada denominada `nslm` que no es compatible con llama.cpp estandar.

Su relevancia radica en que es un modelo extremadamente ligero (112 MB en cuantizacion Q8_0, 180 MB en F16) que puede ejecutarse en CPU, GPU integrada o GPU dedicada, incluso en el navegador mediante una version ONNX fp16. Incluye soporte para tool calling mediante un archivo `capabilities.json` y una plantilla de chat propia (`nslm-chat/1.1`). El autor ha publicado versiones mas recientes (1224) tanto de 90M como de 300M, lo que sugiere un ciclo de desarrollo activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada `nslm` (atencion local/global, value residual, output gate por cabeza) |
| Parametros totales | 89.255.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (embeddings en F16), F16 |
| Idiomas soportados | zh (chino tradicional), en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien ONNX fp16 para uso en navegador) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer personalizada denominada `nslm`, que segun la model card incorpora atencion local/global, value residual y output gate por cabeza. Esta arquitectura no es compatible con llama.cpp estandar: requiere aplicar el parche `apps/nslm-app/llama/nslm.patch` (basado en llama.cpp b12986) y compilar con `scripts/build-llama.ps1`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite al modelo original NSLM-2-90M-1206 para detalles de entrenamiento y evaluacion. La cuantizacion Q8_0 mantiene un 98% de coincidencia en el siguiente token respecto a PyTorch, medido en 40 posiciones de texto en chino, ingles y japones; la version F16 alcanza el 100%.

## Capacidades

- Generacion de texto conversacional en chino tradicional, ingles y japones.
- Soporte de tool calling / function calling mediante el archivo `capabilities.json`, que define la tabla de herramientas aprendida por el modelo.
- Formato de chat propio (`nslm-chat/1.1`, `chat_template.jinja`).
- Capacidad de ejecucion en navegador mediante la version ONNX fp16 (demo "Chat with Nagato Sakura").
- No se ha documentado soporte de vision, audio, modo thinking ni razonamiento multi-paso avanzado.

## Casos de uso

- Chat conversacional ligero en local: el modelo puede gestionar conversaciones multi-turno en chino tradicional, ingles y japones con un consumo de memoria minimo (112 MB en Q8_0), adecuado para aplicaciones de escritorio o demos en navegador.
- Asistente embebido en aplicaciones Windows: la NS-LM App permite descargar el modelo directamente y ejecutarlo en CPU, GPU dedicada o GPU integrada via Vulkan, con cambio dinamico de dispositivo.
- Prototipado rapido de agentes con tool calling: el archivo `capabilities.json` permite a la capa de despliegue decidir si habilitar herramientas, lo que facilita experimentar con function calling en un modelo de bajo coste.
- Educacion e investigacion sobre arquitecturas personalizadas: el modelo sirve como caso de estudio de una arquitectura `nslm` con atencion local/global y output gate por cabeza, con codigo y parche de llama.cpp disponibles.
- Despliegue en entornos con recursos muy limitados: al caber en 112 MB, puede ejecutarse en dispositivos edge, Raspberry Pi o contenedores sin GPU.
- Evaluacion de cuantizacion: la comparativa Q8_0 vs F16 con metricas de coincidencia de siguiente token (98% vs 100%) permite estudiar el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la tasa de coincidencia del siguiente token respecto a PyTorch: 98% para Q8_0 y 100% para F16, medida en 40 posiciones de texto en chino, ingles y japones.

## Requisitos de hardware

- VRAM estimada: 112 MB en Q8_0, 180 MB en F16 (practicamente despreciable).
- GPU recomendadas: cualquier GPU, incluida GPU integrada via Vulkan; no requiere GPU dedicada.
- Cabe en cualquier consumer GPU y tambien en CPU.
- Opciones de despliegue: NS-LM App (Windows), NSLM-2 WebUI, llama.cpp con parche `nslm.patch` (base b12986), navegador via ONNX fp16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NSLM-2-90M-1206-GGUF | 89,25M | no disponible | Apache-2.0 | Hugging Face, ONNX, GGUF |
| NSLM-2-90M-1224-GGUF | no disponible | no disponible | Apache-2.0 | Hugging Face (version mas reciente) |
| NSLM-2-300M-1224-GGUF | no disponible | no disponible | Apache-2.0 | Hugging Face (version mas reciente, mayor tamano) |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de terceros de la misma categoria (modelos conversacionales de ~90M parametros).

## Limitaciones y advertencias

- El modelo esta etiquetado como `not-for-all-audiences`, lo que indica contenido potencialmente no apto para todo publico.
- No es compatible con llama.cpp estandar; requiere aplicar un parche especifico y compilar, lo que anade friccion al despliegue.
- El contexto maximo no esta documentado en la informacion disponible.
- Al ser un modelo de 89M parametros, es previsible una tasa elevada de alucinacion y una capacidad de razonamiento limitada; no se han publicado evaluaciones que lo cuantifiquen.
- El soporte multilingue se limita a chino tradicional, ingles y japones.
- Existen versiones mas recientes (1224) que el autor recomienda; la version 1206 puede considerarse obsoleta.
- La licencia Apache-2.0 permite uso comercial, pero el etiquetado `not-for-all-audiences` debe tenerse en cuenta en productos orientados a publico general.

## Enlaces

- Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206-GGUF
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206
- Version 1224 (90M): https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1224-GGUF
- Version 1224 (300M): https://huggingface.co/AmanoShizukikun/NSLM-2-300M-1224-GGUF
- Demo en navegador: https://amanoshizukikun.github.io/apps/sakura-chat/
- Repositorio GitHub: https://github.com/AmanoShizukikun/NSLM-2
