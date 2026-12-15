# alphaedge-ai/gemma-3-270m-it-tgk-32768

## Resumen

`gemma-3-270m-it-tgk-32768` es una version reducida (trimmed) del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai` y optimizada especificamente para el idioma tayiko (`tg`). La reduccion se ha realizado mediante la tecnica de trimming de vocabulario, que recorta el vocabulario original de 262.144 tokens hasta 32.768 tokens, eliminando los tokens poco frecuentes en tayiko. El resultado es un modelo un 54,76% mas pequeno en parametros (121.297.536 frente a 268.098.176) y con una huella de memoria mucho menor.

El modelo conserva la arquitectura y el entrenamiento del Gemma 3 270M instruct original, pero al reducir el vocabulario pierde cobertura para otros idiomas, por lo que su uso queda restringido practicamente al tayiko. Es relevante para despliegues en entornos con recursos muy limitados (CPU, movil, edge) donde se necesite generacion de texto conversacional en tayiko con un coste computacional minimo. El repositorio ocupa 0,2 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante herramientas estandar) |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 orientado a instrucciones. La modificacion aplicada es exclusivamente de vocabulario: se ha reducido el vocabulario de 262.144 a 32.768 tokens (una reduccion del 87,50%) mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". Para seleccionar los tokens a conservar se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, centrados en tayiko.

No se ha realizado un reentrenamiento completo del modelo; se trata de una version derivada y cuantizada en terminos de vocabulario (`base_model_relation: quantized`). El modelo original fue entrenado por Google con datos no detallados en la informacion disponible, e incluye ajuste de instrucciones (sufijo `-it`). No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset original ni uso de RLHF/DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en tayiko, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo `-it` original.
- Generacion de codigo y matematicas: capacidad limitada por el tamano (270M) y por el recorte de vocabulario, que puede haber eliminado tokens utiles para otros dominios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas al tayiko; el propio autor advierte que el rendimiento en otros idiomas puede degradarse por la eliminacion de tokens.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto en tayiko en dispositivos con recursos muy limitados: con 121M de parametros y 0,2 GB de repo, el modelo puede ejecutarse en CPU o en moviles para tareas de generacion de texto basica en tayiko, donde un modelo de 270M completo seria demasiado pesado.
- Asistentes conversacionales embebidos en tayiko: el modelo soporta plantilla de chat y puede gestionar conversaciones de un turno o varios con un coste de memoria minimo, adecuado para aplicaciones locales sin conexion.
- Prototipado rapido de pipelines de NLP en tayiko: util para validar flujos de generacion antes de escalar a modelos mayores, gracias a su baja huella de memoria y compatibilidad con `transformers`.
- Educacion y demostraciones: permite mostrar inferencia de un LLM en hardware modesto (portatil, Raspberry Pi) para fines formativos en comunidades de habla tayika.
- Filtrado y clasificacion ligera de texto en tayiko: aunque no es su tarea principal, el modelo puede usarse para generar etiquetas o resumenes cortos en un pipeline de preprocesado.
- Despliegue en entornos edge con requisitos de privacidad: al caber en memoria reducida, puede ejecutarse localmente sin enviar datos a la nube, lo que resulta adecuado para aplicaciones sensibles en tayiko.
- Integracion en endpoints compatibles con text-generation-inference: el modelo incluye el tag `endpoints_compatible`, lo que facilita su despliegue en infraestructura de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (aproximadamente 0,5 GB para 121M parametros en fp16/bf16); menos de 0,3 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en GPUs integradas y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (tag `endpoints_compatible`), y herramientas compatibles con safetensors como vLLM o llama.cpp tras conversion a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-tgk-32768` | 121.297.536 | no disponible | tayiko | Gemma | Version trimmed del Gemma 3 270M |
| `google/gemma-3-270m-it` | 268.098.176 | no disponible | multilingue | Gemma | Modelo base original, vocabulario completo de 262.144 tokens |
| Otros modelos trimmed para tayiko | no disponible | no disponible | tayiko | no disponible | No se dispone de alternativas comparables en la informacion proporcionada |

El modelo trimmed reduce a la mitad los parametros respecto al Gemma 3 270M original a cambio de perder cobertura multilingue. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: presente, como en cualquier LLM de 121M de parametros, y potencialmente mayor por la reduccion de vocabulario.
- Limitaciones de contexto o idioma: el modelo esta optimizado para tayiko; el autor advierte explicitamente que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en tayiko. La longitud de contexto no esta documentada.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: el modelo tiene muy pocas descargas (40) y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria. No hay benchmarks publicados que respalden su calidad. Se recomienda validar su comportamiento en tayiko antes de usarlo en produccion.
- Al ser una version derivada y cuantizada del modelo base, la calidad puede degradarse respecto al original incluso en tayiko.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tgk-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
