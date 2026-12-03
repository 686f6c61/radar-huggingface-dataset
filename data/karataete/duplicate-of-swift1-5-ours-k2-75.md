# Karataete/duplicate-of-swift1.5-ours-k2.75

## Resumen

Este repositorio no contiene un modelo nuevo, sino una copia duplicada de un pack cuantizado del modelo Swift 1.5, un finetune de Qwen3.8-Flash-Next desarrollado por el usuario ukisai. El autor del repositorio, Karataete, lo ha renombrado explícitamente como "duplicate-of-swift1.5-ours-k2.75" y lo marca como obsoleto (deprecated) en su propia model card, indicando que los pesos son idénticos al pack canónico `Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw`. El repositorio se mantiene únicamente para que los enlaces al identificador original sigan resolviéndose.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 26.900 millones de parámetros totales, orientado a tareas de razonamiento y con capacidad de entrada imagen-texto (pipeline image-text-to-text). Los pesos están cuantizados en formato EXL3/ExLlama a un presupuesto de 2,75 bits por peso para los expertos, y el modelo ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) sobre el finetune Swift 1.5.

Su relevancia práctica es limitada: al tratarse de un duplicado obsoleto sin benchmarks propios y con una licencia restrictiva (Swift Open License 1.0, con el modelo upstream sujeto a gating), cualquier evaluación o despliegue en producción debería dirigirse al repositorio canónico, que sí incluye el conjunto completo de mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 26.922.385.299 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 / ExLlama, 8-bit, presupuesto de 2,75 bpw en los expertos |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License 1.0 (upstream con gating) |
| Formato de pesos | safetensors (EXL3), n-gram table binaria (`ngram_table.bin`) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base es `ukisai/Swift-1.5-Qwen3.8-Flash-Next`, un finetune de `Qwen/Qwen3.8-Flash-Next`, y que la arquitectura es de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto. El repositorio incluye una tabla n-gram (`ngram_table.bin`, de unos 32 GB) que sugiere el uso de decodificación asistida por n-gramas o especulativa, aunque no se detalla su funcionamiento en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el finetune Swift 1.5. Lo que sí se documenta es el proceso de abliteration aplicado sobre dicho finetune, que elimina las direcciones de rechazo del modelo. La cuantización EXL3 a 2,75 bpw en los expertos reduce drásticamente el tamaño del repositorio (81,2 GB) frente a los pesos en precisión completa. No se dispone de información sobre innovaciones adicionales de atención o decodificación más allá de la tabla n-gram.

## Capacidades

- Generación de texto y razonamiento: el tag `reasoning` y el origen Qwen3.8 sugieren capacidades de razonamiento multi-paso, aunque no se documentan detalles en este repositorio.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas multimodales de imagen junto con texto.
- Conversación multi-turno: el tag `conversational` indica soporte de diálogo.
- Modelo abliterated: se han eliminado los mecanismos de rechazo, lo que afecta al comportamiento en dominios sensibles (véase limitaciones).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada específica.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: solo se confirma visión por el pipeline; el resto no disponible.

## Casos de uso

- Evaluación comparativa de cuantizaciones: el pack permite reproducir las mediciones del repositorio canónico (needle, BenchLocal, MMLU, GSM8K, KLD) frente a los packs de 2 bpw, verificando el efecto del presupuesto de bits en los expertos.
- Investigación sobre abliteration: sirve como material de referencia para estudiar cómo afecta la eliminación de direcciones de rechazo a un finetune MoE multimodal, comparándolo con el control no abliterado del mismo presupuesto.
- Despliegue local con ExLlama: al estar en formato EXL3, puede cargarse en entornos con ExLlama para experimentar con inferencia cuantizada de un MoE de ~27B parámetros.
- Pruebas de decodificación asistida por n-gramas: la tabla n-gram incluida permite experimentar con técnicas de decodificación especulativa sobre el modelo.
- Prototipado de asistentes multimodales: para demos internas que requieran entrada de imagen y texto, siempre que se acepten las condiciones de licencia y el estado obsoleto del repositorio.
- Archivo y trazabilidad de enlaces: mantener la resolución del identificador original para pipelines o scripts que apunten a este repo, redirigiendo la carga al pack canónico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card remite al repositorio canónico, donde sí se reportan MMLU 89,0, GSM8K 98,0, KLD 0,0230 frente a precisión completa y una suite de rechazo de 0/200 · 0/83 · 1/50, pero estos datos corresponden al pack canónico y no se han verificado sobre este duplicado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 81,2 GB, de los cuales unos 32 GB son la tabla n-gram; los pesos EXL3 a 2,75 bpw en los expertos requieren del orden de 40-50 GB de VRAM para cargarse completos, aunque no se dispone de una cifra oficial.
- GPU recomendadas: A100 80 GB o H100 para carga completa; posible en GPU consumer de 24 GB solo con offloading parcial o presupuestos de bits menores (packs de 2 bpw).
- GPU consumer: no cabe en una RTX 4090 de 24 GB sin offloading; los packs de 2 bpw del ecosistema Sushi están pensados para ese rango.
- Opciones de despliegue: ExLlamaV2/EXL3 (formato nativo), transformers (librería declarada) y endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama y TGI no están confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Este repositorio (duplicado) | 26,9B | no disponible | EXL3 2,75 bpw | Swift Open License 1.0 | Obsoleto, duplicado |
| `Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw` | 26,9B | no disponible | EXL3 2,75 bpw | Swift Open License 1.0 | Canónico, con benchmarks |
| `Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw` | 26,9B | no disponible | EXL3 2,75 bpw | Swift Open License 1.0 | Control no abliterado |
| `beamster/Qwen3.8-Flash-Next-Sushi-2bpw` | no disponible | no disponible | EXL3 2 bpw | Licencia Qwen | Base alineado |

## Limitaciones y advertencias

- Repositorio obsoleto y duplicado: el autor lo marca como deprecated y recomienda usar el pack canónico; no debe tomarse como fuente de referencia.
- Sin benchmarks propios: no se ha ejecutado ninguna evaluación sobre este repositorio en concreto.
- Modelo abliterated: la eliminación de mecanismos de rechazo implica que puede generar contenido que el modelo original bloquearía; requiere filtrado y moderación externos en producción.
- Licencia restrictiva: Swift Open License 1.0, con el modelo upstream sujeto a gating; es responsabilidad del usuario cumplir los términos de ukisai y de Qwen antes de cualquier uso comercial.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento multilingüe ni la ventana de contexto real.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento de la familia Qwen no exime de verificación factual.
- Formato EXL3 poco estándar: limita las opciones de servido frente a GGUF o safetensors en precisión completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Karataete/duplicate-of-swift1.5-ours-k2.75
- Pack canónico abliterado 2.75: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw
- Control no abliterado 2.75: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw
- Base Qwen alineado 2 bpw: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2bpw
- Modelo base del finetune: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Licencia upstream: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
