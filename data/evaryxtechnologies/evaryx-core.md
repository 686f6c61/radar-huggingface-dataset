# EvaryxTechnologies/Evaryx-Core

## Resumen

Evaryx-Core es un modelo de lenguaje causal de 8.000 millones de parametros (7.615.616.512 segun los metadatos del Hub) desarrollado por EVARYX TECHNOLOGIES. Se trata de un fine-tune sobre la arquitectura Qwen2 orientado a conversacion natural y razonamiento estructurado, con enfasis en respuestas fluidas y en el desglose paso a paso de problemas complejos.

El modelo se distribuye en formato safetensors con pesos en F16, lo que explica un repositorio de 15,2 GB para el checkpoint completo. Su propuesta diferencial no es arquitectonica, sino de ajuste fino: el autor lo presenta como un asistente conversacional capaz de mantener un tono humano mientras resuelve problemas de logica, programacion o explicaciones generales.

Es relevante ahora porque la familia Qwen2 dispone de un ecosistema maduro de herramientas (transformers, text-generation-inference, cuantizacion con bitsandbytes) y porque la model card documenta un camino de despliegue en 8 GB de VRAM mediante carga en 4 bits, lo que lo hace accesible en GPU de consumo. No obstante, el numero de descargas (57) y likes (1) indica un modelo nuevo y poco validado por la comunidad, por lo que la evaluacion independiente es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal, decoder-only) |
| Parametros totales | 7.615.616.512 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card ni en los metadatos |
| Tipos de cuantizacion | F16 nativo; carga en 4 bits documentada mediante bitsandbytes (load_in_4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | evaryx-community-license-1.0 (licencia personalizada, "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Evaryx-Core es un transformer causal decoder-only basado en Qwen2, con 7.615.616.512 parametros. La model card confirma que se trata de un modelo finetuneado, no de un pretraining desde cero, pero no detalla el proceso: no se especifica el numero de tokens de entrenamiento, la composicion del dataset (instrucciones, conversaciones, datos de razonamiento, etc.), la longitud de secuencias durante el ajuste ni si se emplearon tecnicas de alineamiento como RLHF, DPO o rechazo de muestras.

Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, atencion con ventana deslizante, embeddings divididos a nivel token) mas alla de las propias de la arquitectura Qwen2 de la que hereda el backbone. Se desconoce igualmente el tokenizador empleado en detalle, aunque al ser un fine-tune de Qwen2 se asume el vocabulario del tokenizador Qwen2, el cual no esta confirmado de forma explicita en la informacion disponible.

## Capacidades

- Generacion de texto causal en ingles con estilo conversacional, buscando respuestas fluidas y no roboticas segun el autor.
- Razonamiento explicito: descomposicion de preguntas complejas, acertijos logicos y problemas de varios pasos.
- Asistencia en programacion, brainstorming y explicaciones generales.
- Resolucion general de problemas y apoyo en decisiones cotidianas.
- Soporte de conversacion multi-turno via `apply_chat_template` con roles `user` y `assistant`.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta capacidad multimodal (vision, audio) ni modo de pensamiento estructurado con etiquetas especiales.
- Capacidades multilingues: solo ingles segun el campo `language` del Hub y la model card.

## Casos de uso

- Asistente conversacional en ingles para soporte interno: el modelo puede mantener conversaciones multi-turno via la plantilla de chat de Qwen2, util para resolver dudas tecnicas de baja criticidad donde la fluidez del tono importa.
- Explicacion de conceptos tecnicos y tutorizacion: el enfasis declarado en razonamiento paso a paso lo hace adecuado para explicar algoritmos, depurar errores de codigo o descomponer problemas.
- Generacion de codigo asistida en entornos de investigacion: aunque no se documenta tool calling, puede usarse como generador de fragmentos y explicaciones en pipelines de prototipado, con revision humana.
- Resolucion de acertijos y problemas logicos en aplicaciones educativas: el fine-tune apunta explicitamente a problemas multi-paso, escenario tipico de plataformas de practicas.
- Brainstorming y generacion de ideas en herramientas de productividad: el modelo puede actuar como asistente creativo en ingles dentro de asistentes personales o chats empresariales.
- Despliegue compacto en hardware de consumo para prototipos: con la carga en 4 bits documentada (8 GB de VRAM) puede ejecutarse en una RTX 3060/4060 Ti o similar para pruebas locales de asistentes conversacionales.
- Investigacion en alineamiento y evaluacion de fine-tunes: al ser un fine-tune sobre Qwen2 con licencia comunitaria, es un objeto de estudio para medir el efecto de ajustes conversacionales sobre benchmarks de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en F16: en torno a 16 GB para pesos e inferencia con `device_map="auto"` (la propia model card indica "16GB+ VRAM" para carga estandar); sumar espacio para la KV cache segun la longitud de contexto efectiva, que no esta documentada.
- VRAM en 4 bits (bitsandbytes): aproximadamente 8 GB segun la propia model card ("Low-Memory 4-Bit Loading (8GB VRAM)").
- GPU recomendadas para F16: A100 40/80 GB, H100, L40S, RTX A6000 o RTX 4090 (24 GB, con margen para contexto moderado).
- GPU de consumo: cabe en 4 bits en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en F16 cabe en tarjetas de 16 GB o mas (por ejemplo RTX 4090, RTX 5080 si se dispone de 16 GB).
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference segun el tag `text-generation-inference` y `endpoints_compatible` del Hub, y cuantizacion con bitsandbytes. No se mencionan GGUF, llama.cpp, Ollama ni vLLM en la informacion disponible, aunque al ser un checkpoint Qwen2 en safetensors serian compatibles con flujos estandar de conversion (no confirmado por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Evaryx-Core | 7,6B | no disponible | evaryx-community-license-1.0 | Hugging Face (57 descargas, 1 like) | Fine-tune de Qwen2, solo ingles |
| Qwen2-7B | 7,6B | 32.768 tokens en la version base de Qwen2 segun documentacion del autor original (no confirmado en este mensaje) | Licencia Qwen (Apache 2.0 en la mayoria de variantes segun el repositorio original; no verificado en esta busqueda) | Ampliamente disponible | Modelo base multilingue sobre el que se construye este fine-tune |
| Llama 3.1 8B | 8B | 128K tokens (segun documentacion publica de Meta, no verificada en esta busqueda) | Llama Community License | Muy extendido | Alternativa generalista con contexto largo |
| Mistral 7B | 7,2B | 32K tokens (segun documentacion de Mistral, no verificada en esta busqueda) | Apache 2.0 | Muy extendido | Alternativa ligera y permisiva |

Los datos de los modelos comparables proceden de conocimiento general y no de la informacion suministrada en esta consulta; se marcan como no verificados. No se han publicado comparaciones directas de Evaryx-Core frente a estos modelos.

## Limitaciones y advertencias

- Sesgos: no se documenta analisis de sesgos ni de datos de entrenamiento; al ser un fine-tune sobre Qwen2 y solo en ingles, es previsible la herencia de sesgos del modelo base y del corpus de ajuste, sin evidencia publicada.
- Riesgo de alucinacion: el autor advierte explicitamente de que las salidas deben verificarse en decisiones criticas (factuales, medicas, legales o financieras).
- Idioma: el campo `language` del Hub solo incluye ingles; no hay garantias de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada; no debe asumirse la del Qwen2 base sin verificar la configuracion del checkpoint.
- Licencia: la licencia `evaryx-community-license-1.0` es personalizada y del tipo "other" en el Hub; deben revisarse los terminos de `LICENSE.md` antes de cualquier uso comercial, ya que no se dispone del texto de la licencia en la informacion proporcionada.
- Madurez y validacion: 57 descargas y 1 like; sin benchmarks publicados, sin evaluaciones independientes y sin fecha de entrenamiento ni tamano de dataset documentados. No se recomienda su uso en produccion critica sin evaluacion propia.
- Repositorio de 15,2 GB para 7,6B parametros en F16, coherente con el checkpoint, pero sin variantes cuantizadas oficiales publicadas (GGUF, AWQ, GPTQ) en la informacion disponible.
- No se documenta soporte de tool calling; si la aplicacion depende de function calling, habria que validarlo empiricamente o usar el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Core
- Licencia (referenciada en la model card): archivo `LICENSE.md` en el repositorio de Hugging Face
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
