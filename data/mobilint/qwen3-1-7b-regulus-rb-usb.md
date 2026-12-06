# mobilint/Qwen3-1.7B-regulus-rb-usb

## Resumen

Qwen3-1.7B-regulus-rb-usb es una compilación del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Mobilint y optimizada para ejecutarse sobre la pila de aceleración de sus NPU (unidades de procesamiento neuronal) propietarias. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de Qwen3-1.7B se han compilado y empaquetado para el stack "regulus" de Mobilint, de ahí el sufijo del identificador.

El modelo base Qwen3-1.7B es un transformer denso de la familia Qwen3, con capacidades de generación de texto, razonamiento y conversación, y modo de pensamiento (etiquetas think) activable. Esta versión mantiene la licencia Apache 2.0 del original y se distribuye en formato safetensors con código personalizado (custom_code) y la librería `mobilint` como dependencia de carga.

Su relevancia es acotada pero específica: permite desplegar Qwen3-1.7B en hardware NPU de Mobilint dentro de entornos de borde o servidores con aceleradores dedicados, algo útil para equipos que ya trabajan con esa plataforma. Para inferencia convencional en GPU, en cambio, resulta preferible el repositorio original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado para NPU Mobilint |
| Parametros totales | 311.164.928 (pesos del artefacto safetensors); el modelo base Qwen3-1.7B declara 1,7 mil millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen3-1.7B soporta contexto largo nativo, pero no se confirma en este artefacto) |
| Tipos de cuantizacion | No disponible; el artefacto esta compilado para NPU, no se documentan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible en la model card de este repositorio (heredados del base Qwen3, multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con custom_code; libreria `mobilint` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso decoder-only de la familia Qwen3, entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento a gran escala y posteriores fases de ajuste (SFT y preferencias). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO de esta variante concreta.

La contribucion de Mobilint no es de entrenamiento sino de compilacion: los pesos se transforman y empaquetan para el runtime "regulus" de sus NPU, con kernels y grafos optimizados para ese hardware. Esto implica que el artefacto no es portable a otros backends sin reconversion y que su comportamiento numerico puede diferir ligeramente del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Qwen3-1.7B.
- Razonamiento con modo de pensamiento (etiquetas think) del modelo base; no se confirma si la compilacion preserva el modo thinking completo.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del base.
- Soporte multilingue heredado del base Qwen3; la model card de este repositorio no detalla idiomas.
- Tool calling y function calling: capacidad del base Qwen3, no verificada en este artefacto compilado.
- Ejecucion en NPU Mobilint mediante la libreria `mobilint`; no orientado a GPUs convencionales.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Despliegue en borde con NPU Mobilint: usar el modelo como generador de texto en dispositivos o servidores equipados con aceleradores de Mobilint, aprovechando la compilacion especifica para reducir consumo y latencia.
- Asistentes conversacionales embebidos: integrar el modelo en productos con hardware Mobilint para atención al cliente o asistentes de interfaz, con la ventaja de ejecucion local y sin dependencia de la nube.
- Prototipado en el stack Mobilint: validar pipelines de inferencia y medir rendimiento del runtime regulus antes de escalar a modelos mayores de la misma familia.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en hardware dedicado local, permite procesar datos sensibles sin enviarlos a APIs externas.
- Tareas de resumen y extraccion de informacion: el tamano de 1,7B permite procesar documentos cortos y medios en un dispositivo de borde con presupuesto de memoria limitado.
- Educacion e investigacion sobre compilacion de modelos: sirve como ejemplo practico de como se empaqueta un transformer para un backend NPU propietario, util para estudiar portabilidad y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el runtime regulus; no se especifican modelos concretos de acelerador en la model card.
- VRAM/GPU convencional: no aplica directamente; el artefacto esta compilado para NPU y no se garantiza su ejecucion en CUDA.
- Memoria estimada del artefacto: el repositorio ocupa 3,9 GB, lo que da una idea del espacio en disco necesario.
- Opciones de despliegue: libreria `mobilint` con custom_code; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-regulus-rb-usb (este) | 311 M en safetensors (base 1,7 B) | No disponible | Apache 2.0 | Hugging Face, requiere NPU Mobilint |
| Qwen/Qwen3-1.7B | 1,7 B | Contexto largo nativo (segun model card del base) | Apache 2.0 | Hugging Face, GPU/CPU estandar |
| Llama 3.2 1B | 1,2 B | 128k | Llama 3.2 Community License | Hugging Face, amplio ecosistema |
| Gemma 2 2B | 2,6 B | 8k | Gemma Terms of Use | Hugging Face, GPU/TPU |

La comparativa con Llama 3.2 1B y Gemma 2 2B se ofrece como referencia de categoria (modelos pequenos de proposito general); no se dispone de datos de rendimiento de este artefacto para comparar numericamente.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo solo esta pensado para la pila de aceleracion de Mobilint; no es portable a GPU o CPU sin reconversion.
- Deriva del base: al ser una compilacion, pueden existir diferencias numericas y de comportamiento respecto a Qwen3-1.7B original.
- Sesgos y alucinaciones: hereda los sesgos y el riesgo de alucinacion del modelo base Qwen3-1.7B, agravados por su tamano reducido.
- Idiomas y contexto: la model card no documenta idiomas ni longitud de contexto de este artefacto; conviene verificar ambos antes de usarlo en produccion.
- Tool calling y modo thinking: no confirmados en esta compilacion.
- Licencia: Apache 2.0 permite uso comercial, pero el despliegue practico queda condicionado a la disponibilidad del hardware y runtime de Mobilint.
- Madurez: 91 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-1.7B-regulus-rb-usb
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
