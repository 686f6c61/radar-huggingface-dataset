# antoniopelusi/quark

## Resumen

Quark (repo `antoniopelusi/quark`) es un modelo de lenguaje pequeño de tipo decoder-only, identificado en su model card como CAST (Character-Awaiting Small Transformer), desarrollado por el autor independiente antoniopelusi. Se trata de un modelo base en inglés entrenado desde cero sobre el dataset CAST-dataset, con 105.426.432 parámetros, 14 capas y una ventana de contexto de 1.472 tokens. Su propósito no es ser un asistente generalista, sino servir de base sin identidad que pueda ser "fundida" en un rol concreto mediante ajuste fino (fine-tuning).

El modelo emplea una arquitectura transformer convencional con RoPE, Pre-LayerNorm, activación GELU y embeddings de entrada y salida compartidos (tied). Genera conversaciones con la plantilla ChatML y se detiene al emitir el token `<|im_end|>`. Su tamaño reducido lo hace adecuado para experimentación educativa, prototipado rápido y despliegue en entornos con recursos muy limitados.

Es relevante ahora como ejemplo de entrenamiento from-scratch reproducible y completamente documentado (el repositorio de GitHub incluye el log de entrenamiento y el código), y porque se distribuye en formato GGUF listo para ejecutarse con llama.cpp u Ollama, además de una demo de chat que corre íntegramente en el navegador. El repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiquetada gpt_neox en el repo), Pre-LayerNorm, RoPE, GELU |
| Parametros totales | 105.426.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.472 tokens |
| Tipos de cuantizacion | F16 (matrices en float16, resto en float32) segun el archivo publicado; no disponible otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`cast-F16.gguf`) y safetensors (tag del repo) |

Notas adicionales de la model card: 14 capas, hidden size 768, 12 cabezas de atencion (head size 64), feed-forward de 4x hidden size, vocabulario de 8.192 tokens BPE byte-level que incluye `<|pad|>`, `<|im_start|>` e `<|im_end|>`. El archivo GGUF contiene tokenizer, plantilla de chat y token de parada. El recuento de parametros declarado no debe usarse de forma infalible para inferir el tamano real de pesos, segun el propio aviso del repo.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de tipo GPT-NeoX, con Pre-LayerNorm, embeddings posicionales rotatorios (RoPE), activacion GELU en el bloque feed-forward (4x el tamano oculto) y embeddings de entrada/salida compartidos. El vocabulario byte-level BPE de 8.192 tokens incluye tokens especiales de plantilla ChatML. El modelo predice el siguiente token de una conversacion formateada con ChatML y finaliza al generar `<|im_end|>`.

El entrenamiento fue desde cero (from-scratch) sobre el dataset CAST-dataset en dos etapas: primero con texto, historias y algunas conversaciones; despues, mayoritariamente con conversaciones mas un pequeno replay de texto e historias. Las perdidas de validacion reportadas son 2.113 al final de la etapa 1 y 2.164 al final de la etapa 2 (perplejidad aproximada de 8,7). No se indica en la informacion disponible el uso de RLHF, DPO u tecnicas de alineamiento similares, ni el numero exacto de tokens de entrenamiento.

El archivo GGUF usa la arquitectura GPT-NeoX, por lo que puede ejecutarse en llama.cpp; los sesgos de atencion y feed-forward se almacenan como ceros y el embedding compartido se guarda dos veces, de modo que las herramientas que cuentan tensores reportan mas de 105.426.432 parametros.

## Capacidades

- Generacion de texto en ingles y mantencion de conversaciones en plantilla ChatML.
- Modelo base sin identidad, disenado para ser adaptado a roles concretos por fine-tuning.
- Capacidad conversacional multi-turno dentro del limite de 1.472 tokens de contexto.
- Detencion controlada al emitir el token `<|im_end|>`.
- Ejecucion local en llama.cpp, Ollama y demo en navegador.
- No se reporta soporte de tool calling / function calling.
- No se reporta soporte nativo de agentes ni razonamiento multi-paso.
- No se reporta vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Prototipado de personajes conversacionales: el modelo base se puede ajustar para un rol concreto (personaje, asistente tematico) sin partir de un modelo grande, ya que CAST fue construido deliberadamente sin identidad.
- Experimentacion academica y docencia: permite estudiar el ciclo completo de entrenamiento desde cero (tokenizacion, plantilla, perdidas de validacion) con un modelo pequeno y log de entrenamiento publicado.
- Chat embebido en el navegador: la demo oficial ejecuta el modelo completamente en el navegador, adecuado para aplicaciones web sin backend.
- Pruebas de integracion de pipeline GGUF: sirve para validar flujos con llama.cpp u Ollama antes de escalar a modelos mayores.
- Generacion de respuestas cortas de bajo coste en tareas cerradas, aprovechando la ventana de 1.472 tokens.
- I+D en eficiencia: base para estudiar tecnicas de cuantizacion o destilacion aplicadas a SLMs.
- Educacion sobre plantillas ChatML y tokens de parada, al estar integrados en el archivo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de validacion (2.113 al final de la etapa 1 y 2.164 al final de la etapa 2; perplejidad aproximada 8,7).

## Requisitos de hardware

- VRAM estimada: con 105.426.432 parametros en float16, el peso ronda los 211 MB (sin contar tokenizer ni overhead de runtime); el repo completo ocupa 0,4 GB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente o incluso CPU es suficiente.
- Compatibilidad con consumer GPU: si, cabe en practicamente cualquier GPU consumer (por ejemplo, GTX/RTX con 2 GB o menos de VRAM libre).
- Opciones de despliegue: llama.cpp (arquitectura GPT-NeoX), Ollama (`ollama run antoniopelusi/cast`), navegador (demo oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Modelo muy pequeno (105M) con contexto corto (1.472 tokens); no apto para tareas que requieran razonamiento complejo o contexto largo.
- Riesgo alto de alucinacion y respuestas poco fundamentadas, al tratarse de un modelo base sin alineamiento reportado.
- Idioma limitado al ingles; su uso en castellano no esta garantizado.
- Sesgos no documentados: no se reporta analisis de sesgos ni evaluacion de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el repositorio y la model card completos por si hay condiciones adicionales.
- El recuento de parametros en el archivo GGUF puede parecer mayor del real por el embedding duplicado y los sesgos almacenados en ceros; tenerlo en cuenta en estimaciones de memoria.
- La plantilla ChatML y el token `<|im_end|>` forman parte del contrato de inferencia; usar otra plantilla degradara la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/antoniopelusi/quark
- Dataset: https://huggingface.co/datasets/antoniopelusi/cast-dataset
- Demo de chat en navegador: https://antoniopelusi.github.io/cast/
- Codigo de entrenamiento y log: https://github.com/antoniopelusi/cast
- Ollama (comando de la model card): `ollama run antoniopelusi/cast`
