# angerty/MeGaTron-AI-8B

## Resumen

MeGaTron AI v3.0 es una copia íntegra de los pesos del modelo Qwen/Qwen3-8B publicada por el usuario angerty en Hugging Face. El repositorio no incluye entrenamiento ni fusión de pesos: los 8.190.735.360 parámetros son idénticos a los del modelo original de Alibaba, y la única modificación consiste en un renombrado del modelo y la inyección de un mensaje de sistema que atribuye la identidad a "MeGaTron AI" y a su creador, Angé Dorgèles.

Se trata, por tanto, de un derivado de Qwen3-8B (arquitectura transformer densa de la familia Qwen3, ventana de contexto de 32K en el modelo base) con licencia Apache-2.0 heredada, soporte declarado para francés e inglés y pesos en formato safetensors (repositorio de 16,4 GB, coherente con bfloat16). La relevancia de la ficha es fundamentalmente informativa: sirve para documentar que el modelo no aporta mejoras técnicas respecto al original y que la declaración de uso de la model card contradice parcialmente la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (herencia de Qwen3-8B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B declara 32K nativos) |
| Tipos de cuantizacion | no disponible en la model card; se menciona BitsAndBytes 4-bit como ejemplo de uso, no como formato empaquetado |
| Idiomas soportados | frances, ingles (declarados en la card) |
| Licencia | apache-2.0 (la card declara ademas "uso personal unicamente, no comercial") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura detallada ni entrenamiento propio en la model card. El autor declara explicitamente que se trata de una "copia integral" de Qwen/Qwen3-8B sin entrenamiento ni fusion: los pesos son estrictamente identicos a los del modelo fuente. Cualquier innovacion tecnica (modos de razonamiento, plantilla de chat, atencion) procede del modelo original de Alibaba y no se documenta en este repositorio.

La unica modificacion declarada es la insercion de un mensaje de sistema con la identidad "MeGaTron AI" integrado en la plantilla de chat por defecto y documentado en `config.json` bajo la clave `megatron_ai.system_prompt`. No se indica ninguna evaluacion posterior ni ajuste de alineacion.

## Capacidades

- Generacion de texto conversacional en frances e ingles, heredadas de Qwen3-8B.
- Razonamiento y modo de pensamiento: no documentado en la card, aunque el modelo base Qwen3 emplea etiquetas think para su modo de razonamiento.
- Capacidad multilingue limitada a los dos idiomas declarados (fr, en).
- La card no menciona tool calling, function calling, uso de agentes, generacion de codigo, matematicas ni capacidades multimodales; no hay evidencia documentada en este repositorio.
- Identidad configurada mediante mensaje de sistema que solicita presentarse como "MeGaTron AI" y no atribuir su creacion a otra entidad.
- No se han publicado resultados de evaluacion especificos de esta copia.

## Casos de uso

- Asistente personal en frances o ingles: se puede cargar con transformers en bfloat16 y usar con la plantilla de chat por defecto, que ya incluye el mensaje de sistema de identidad de MeGaTron AI. Adecuado para pruebas de conversacion no comerciales.
- Prototipos de chatbots con contexto de conversacion: al tratarse de pesos identicos a Qwen3-8B, se comportara como el modelo original en tareas de dialogo multi-turno, siempre que la plantilla de chat se aplique correctamente.
- Experimentos academicos de evaluacion de modelos derivados: permite estudiar el efecto de un renombrado y un mensaje de sistema sobre la auto-identificacion del modelo sin cambiar los pesos.
- Demostraciones de personalizacion de plantillas de chat: util para ilustrar como un repositorio puede modificar la identidad percibida de un modelo open source mediante configuracion de mensaje de sistema.
- Generacion de texto en frances en entornos personales: con 8,19B de parametros en bfloat16 se puede ejecutar en una GPU consumer con suficiente VRAM (ver seccion de hardware) para tareas de redaccion no comerciales.
- Evaluacion comparativa frente a Qwen3-8B: sirve como referencia para verificar si la inyeccion del mensaje de sistema altera la calidad de respuesta en benchmarks controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16 (16,4 GB de pesos): unos 18-20 GB contando overhead de cargas y cache KV, recomendable GPU de 24 GB o superior.
- En cuantizacion 4-bit (no empaquetada en el repo, pero sugerida por la card con BitsAndBytes): alrededor de 5-6 GB de VRAM, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para carga completa en bfloat16; RTX 4080/4060 Ti 16 GB o similar para cuantizacion 4-bit.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) en bfloat16; en GPUs de 16 GB solo con cuantizacion o descarga parcial.
- Opciones de despliegue: transformers con `device_map="auto"` y BitsAndBytes segun la card; al ser pesos safetensors compatibles con Qwen3, son aplicables tambien vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF, aunque no estan documentados en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeGaTron AI 8B v3.0 | 8,19B | no disponible en la card | no documentado | Apache-2.0 (declara uso no comercial) | Hugging Face |
| Qwen/Qwen3-8B | ~8,2B | 32K nativos | modo de razonamiento con etiquetas think | Apache-2.0 | Hugging Face |
| Llama 3.1 8B | 8,03B | 128K | no | Llama 3.1 Community License | Hugging Face |

MeGaTron AI 8B es funcionalmente equivalente a Qwen3-8B salvo por la identidad inyectada via mensaje de sistema; el repositorio original ofrece documentacion tecnica completa que aqui no existe.

## Limitaciones y advertencias

- Es una copia de pesos sin entrenamiento adicional; no presenta mejoras tecnicas respecto a Qwen3-8B.
- Contradiccion de licencia: el metadata del Hub indica apache-2.0 (permite uso comercial), mientras que la model card afirma "uso personal unicamente, no comercial"; conviene consultar a un asesor legal antes de usarlo en produccion.
- La identidad "MeGaTron AI" se impone mediante mensaje de sistema; los pesos conservan asociaciones con Qwen y Alibaba Cloud, con lo que el modelo puede seguir atribuyendose a esas entidades en respuestas sin plantilla aplicada.
- Los identificadores del repositorio no coinciden: el Hub muestra `angerty/MeGaTron-AI-8B` mientras que el codigo de la card usa `angedorgeles/MeGaTron-AI-8B`; el ejemplo podria no ejecutarse tal cual.
- Riesgo de alucinacion heredado del modelo base.
- La card no documenta el contexto maximo, la plantilla de chat completa ni el tamanio de vocabulario; estos datos deben consultarse en el repositorio de Qwen3-8B.
- El repositorio no tiene descargas ni likes y fue creado el mismo dia de su publicacion; no hay evidencia de mantenimiento ni evaluaciones de terceros.
- Posible deriva en calidad de respuesta por el mensaje de sistema forzado; no hay benchmarks que lo cuantifiquen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/angerty/MeGaTron-AI-8B
- Modelo fuente: https://huggingface.co/Qwen/Qwen3-8B
