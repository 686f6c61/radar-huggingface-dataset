# DavidAU/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por el usuario DavidAU, es una adaptación comunitaria del modelo base que incorpora el sistema propietario "Turbo-Brilliance V 2.0", un conjunto de plantillas de prompt y modos de razonamiento que se superponen al comportamiento nativo del modelo sin modificar los pesos. El modelo base está diseñado para tareas de generación de texto, razonamiento, código y procesamiento multimodal (image-text-to-text), con soporte declarado para tool calling y flujos de agente.

La relevancia de esta ficha radica en que documenta una de las primeras adaptaciones comunitarias publicadas de la familia Qwen4, con un conjunto de cuantizaciones GGUF listas para consumo en hardware de consumo. El repositorio incluye cuantizaciones Q4_K_M, GSQ-RCO e IQ2_S, además de instrucciones para despliegue en llama.cpp, LM Studio y Unsloth Studio. El tamaño real de los pesos en safetensors es de 56.376.690.560 parámetros, aunque el nombre comercial del modelo indica 35B, lo que sugiere que la cifra de 35B corresponde a parámetros activos o a una convención de nomenclatura del autor.

La información disponible sobre el modelo base es limitada: no se detallan la composición del dataset de entrenamiento, el número de tokens procesados ni los resultados de benchmarks. La model card del repositorio se centra casi exclusivamente en el sistema Turbo-Brilliance y en las instrucciones de uso de las cuantizaciones, por lo que muchos datos técnicos del modelo subyacente deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; el autor indica explícitamente "Mixture of Experts" y "MOE" en los tags |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el nombre "A3B" sugiere 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 1.000.000 tokens (máximo declarado en la model card); se recomienda un mínimo de 32.000 tokens y 100.000+ para casos complejos |
| Tipos de cuantizacion | Q4_K_M (no imatrix), GSQ-RCO (4 variantes, incluida IQ2_S), NEO-CODER (imatrix, en construcción), Q6, Q8, IQ4_XS, BF16; archivos "hotswap" q4_0, Q8_0 y BF16 para el tensor NGRAM |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors; se menciona bfloat16 como precisión de referencia |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mixture of Experts, según los tags del repositorio ("Mixture of Experts", "MOE", "qwen4_moe"). El modelo base es Qwen/Qwen4-35B-A3B, del que no se proporcionan detalles sobre el número de expertos, la estrategia de enrutamiento ni la proporción de parámetros activos por token. El tamaño real de los pesos (56.376.690.560 parámetros) no coincide con la cifra de 35B del nombre, lo que podría deberse a que el nombre refleja parámetros activos o a una convención del autor; no hay información que lo aclare.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. La model card menciona que el modelo base soporta cuatro modos de razonamiento de Qwen 4 (off, low, high, xhigh) que se activan dinámicamente mediante chat, prompt o API, y que el sistema Turbo-Brilliance V 2.0 añade 54 modos de instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento xhigh, además de 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs". Estos constructos son plantillas de prompt predefinidas, no modificaciones de los pesos. El autor también menciona el uso de tensores MTP (Multi-Token Prediction) de Qwen y un tensor NGRAM con archivos "hotswap" para offload a RAM/SSD.

## Capacidades

- Generación de texto y razonamiento en cuatro modos nativos de Qwen 4 (off, low, high, xhigh), activables mediante etiquetas de razonamiento en el prompt.
- Generación de código y tareas de programación, con un "Coder AI Construct" específico en el sistema Turbo-Brilliance.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face); requiere descargar el archivo mmproj y colocarlo en la misma carpeta que los GGUF.
- Tool calling y function calling, con recomendación del autor de usar temperaturas de 0,6 a 0,7 y modos de razonamiento medium o xhigh; se sugiere un mínimo de cuantización Q6 o Q8 para esta tarea.
- Soporte de agentes y razonamiento multi-paso, con un "Agent AI Construct" y una variante "007" (también en versiones AGI) que el autor advierte que puede reducir la velocidad.
- Capacidades multilingües en 16 idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita.
- Modos creativos y de escritura: "creative", "creative writing", "story", "fiction", "roleplaying", con cobertura declarada de "all genres".
- Sistema de ayuda interactiva: al escribir "help" en un chat nuevo, el modelo despliega instrucciones, ajustes y modos disponibles.
- "Brainstorm AI Construct", "Brainstorm Business AI Construct" y "Universal Teacher AI Construct" como plantillas adicionales de prompt.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1.000.000 de tokens (se recomiendan 100.000+ para casos complejos), lo que permite mantener el historial completo de un cliente sin truncar.
- Generación de código en producción: con soporte de tool calling y un "Coder AI Construct" específico, puede integrarse en pipelines de CI/CD para generar tests, revisar parches o autocompletar funciones, usando cuantizaciones Q6 o Q8 para maximizar la fiabilidad del function calling.
- Agentes autónomos de múltiples pasos: el "Agent AI Construct" y la variante "007" permiten orquestar tareas que requieren planificación, uso de herramientas y razonamiento encadenado, con el modo xhigh para los pasos que exijan mayor profundidad.
- Asistencia a la investigación y redacción técnica: el "Universal Teacher AI Construct" y los modos de razonamiento alto permiten resumir documentación extensa, generar explicaciones didácticas y contrastar fuentes dentro de una ventana de contexto amplia.
- Escritura creativa y roleplaying: los modos "creative", "story", "fiction" y "roleplaying" están pensados para generar narrativa larga con coherencia de personajes y tramas, aprovechando el contexto extendido para mantener consistencia en novelas o guiones.
- Análisis de documentos con imagen: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de datos de informes o revisión de interfaces.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ2_S permiten ejecutar el modelo en GPUs de 24 GB y 16 GB respectivamente, con offload parcial a SSD, lo que facilita prototipado local sin infraestructura de datacenter.
- Traducción y localización multilingüe: con 16 idiomas declarados, puede emplearse para traducir documentación técnica o contenido de producto, aunque la calidad por idioma no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes. El autor únicamente reporta datos de velocidad de inferencia en su hardware de prueba: entre 170 y 195 tokens por segundo en una RTX 5090 con cuantización Q4_K_M, contexto de 70.000 tokens y 23 GB de VRAM, con 20B de los 57B de parámetros offloaded a SSD.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 23,3 GB con contexto de 100.000 tokens en BF16 no comprimido; el autor indica que cabe en una tarjeta de 24 GB con offload de 10-15 GB a SSD.
- VRAM estimada para IQ2_S (GSQ-RCO): cabe en una tarjeta de 16 GB con contexto de 50.000 a 100.000 tokens, con el mismo esquema de offload.
- Contexto de 500.000 tokens con Q4_K_M: aproximadamente 31,5 GB de VRAM incluyendo pesos del modelo.
- GPU recomendadas: RTX 5090 (170-195 t/s reportados), RTX 4090 y GPUs de 24 GB para Q4_K_M; GPUs de 16 GB para IQ2_S; A100/H100 para despliegues sin offload y contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 con Q4_K_M y en GPUs de 16 GB con IQ2_S, siempre con offload parcial a SSD/RAM.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Unsloth Studio; el autor exige mantener la versión de llama.cpp actualizada. No se mencionan vLLM ni TGI para estas cuantizaciones.
- Latencia y throughput: 170-195 t/s en RTX 5090 con Q4_K_M y contexto de 70k; el uso del constructo "007" puede reducir la velocidad según el autor.
- Los cuantos GSQ-RCO requieren descargar dos archivos por GGUF y colocarlos en la misma carpeta; el segundo archivo se carga solo en SSD/RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DavidAU/Qwen4-35B-A3B (esta ficha) | 56,4B totales (35B nominales) | 1.000.000 | Apache 2.0 | GGUF, safetensors | Adaptación comunitaria con Turbo-Brilliance V 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible en la informacion | Apache 2.0 | safetensors | Modelo original de Qwen; sin los modos Turbo-Brilliance |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF | 27B nominales | no disponible | no disponible | GGUF | Otra adaptación del mismo autor, citada como referencia en la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre datos web multilingües es probable que herede sesgos de género, etnia y cultura; no hay evaluación publicada al respecto.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de factualidad ni de tasa de alucinación.
- El sistema Turbo-Brilliance V 2.0 es una capa de plantillas de prompt del autor, no una modificación de los pesos; su eficacia no está validada de forma independiente y los "54 modos" y "constructos" son afirmaciones del autor sin benchmarks que las respalden.
- La cifra de 35B del nombre no coincide con los 56,4B reales en safetensors; conviene verificar el número de parámetros activos antes de dimensionar infraestructura.
- El contexto máximo de 1.000.000 de tokens requiere hardware muy superior al de consumo; con Q4_K_M y 500k de contexto se necesitan unos 31,5 GB de VRAM más offload.
- El tool calling requiere cuantizaciones Q6 o Q8 según el autor; con Q4_K_M o IQ4_XS puede fallar en algunos casos, lo que limita su uso en producción con cuantizaciones bajas.
- El constructo "007" puede reducir la velocidad de inferencia; no se especifica cuánto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales que no se detallan en esta información; conviene revisar la licencia del modelo original.
- El repositorio está en estado "uploading in progress": algunas cuantizaciones (NEO-CODER, GSQ-RCO completas) pueden no estar disponibles o estar incompletas en el momento de la consulta.
- No hay información sobre el rendimiento en idiomas distintos del inglés; los 16 idiomas declarados no están evaluados por idioma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs del autor: https://huggingface.co/DavidAU/support
- Modelo de referencia citado en la model card: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Apoyo al autor: https://buymeacoffee.com/davidbelton
