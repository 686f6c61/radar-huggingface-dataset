# benANONYMOUS/Qwopus-3.5-9B-Uncensored-GGUF.MLX

## Resumen

Qwopus-3.5-9B-Uncensored-GGUF.MLX es una cuantizacion GGUF en formato Q3_K_XL del modelo Qwopus3.5-9B, un derivado de Qwen3.5-9B de arquitectura transformer densa con 9.197 millones de parametros. Lo publica el usuario benANONYMOUS y deriva de una cadena de ajustes comunitarios: el modelo base Qwen/Qwen3.5-9B, la variante orientada a codigo Jackrong/Qwopus3.5-9B-Coder-Flash-v2 y la version "abliterated" de DavidAU (The Defiant Fable Uncensored Heretic NEO IMATRIX MAX MTP). El resultado es un modelo de texto conversacional con capacidades de razonamiento y uso agentico, al que se le han eliminado aproximadamente el 99% de los mecanismos de rechazo y filtros moralizantes.

El objetivo del autor es ofrecer una unica release cuantizada que quepa en menos de 5 GB y mantenga las cadenas de razonamiento multi-paso del modelo FP16 original. Para ello emplea la cuantizacion dinamica de Unsloth, que combina precision de 3 bits en la mayoria de pesos feed-forward con precision de 5 bits (Q5) en las capas de atencion, embeddings y proyecciones criticas para la coherencia logica. El repositorio ocupa 25,9 GB en total, aunque el archivo GGUF individual es mucho menor.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 9B en hardware de gama de entrada (GPU consumer, CPU o RAM) con una ventana de contexto recomendada de 64k tokens para uso con Hermes Agent, y porque su naturaleza "uncensored" lo orienta a escritura creativa sin restricciones, red-teaming y consultas que otros modelos alineados rechazan. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 64k recomendado para Hermes Agent; 32.768 en el ejemplo de llama.cpp |
| Tipos de cuantizacion | Q3_K_XL (base Q3 con capas criticas en Q5); unica release |
| Idiomas soportados | ingles (en), chino (zh), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; el repo incluye variante MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3.5-9B, con 9.197 millones de parametros. No es un modelo de mezcla de expertos (MoE), por lo que todos los parametros se activan en cada pasada. La cadena de derivacion incluye ajustes comunitarios orientados a razonamiento, codigo y uso agentico, y una fase de "abliteration" que elimina los vectores de rechazo del modelo alineado original. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las etapas intermedias; esos datos no estan disponibles.

La innovacion tecnica destacable esta en la cuantizacion: se usa el pipeline dinamico de Unsloth con estrategia hibrida de profundidad de bits. Los pesos feed-forward masivos se comprimen a 3 bits, mientras que las capas de atencion, los embeddings de tokens y las proyecciones de salida conservan precision de 5 bits. El autor afirma que esto preserva las cadenas de razonamiento multi-paso del modelo FP16, algo que segun el se suele perder al comprimir modelos de razonamiento de 9B a 3 bits. Los tags mencionan "MTP" (multi-token prediction) y "imatrix" en el modelo base de DavidAU, aunque la model card de esta release no detalla su implementacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 64k recomendado).
- Razonamiento multi-paso y cadenas de pensamiento, segun la model card; el modelo base usa etiquetas think para el modo de razonamiento.
- Capacidades agenticas y compatibilidad con Hermes Agent.
- Generacion y asistencia de codigo, heredada de la variante Coder-Flash-v2 de la cadena base.
- Soporte de tool calling y function calling (tag "Agentic", "endpoints_compatible").
- Multilingue en ingles, chino y japones.
- Salida sin restricciones: rechazos y avisos moralizantes reducidos en torno al 99%, orientado a escritura creativa y red-teaming.
- Compatible con llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI.

## Casos de uso

- Escritura creativa sin filtros: el modelo produce narrativa, dialogos y ficcion sin los rechazos ni las advertencias que emiten los modelos alineados, gracias a la abliteracion aplicada sobre la cadena base.
- Red-teaming y evaluacion de seguridad: util para generar prompts adversarios y contenido de prueba controlado, ya que responde a consultas que otros modelos rechazan; debe usarse en entornos aislados y con supervision.
- Asistente de codigo en local: hereda capacidades de la variante Coder-Flash-v2 y soporta tool calling, por lo que puede integrarse en flujos de edicion y generacion de codigo sobre llama.cpp u Ollama en una maquina de desarrollo.
- Agente conversacional con contexto largo: con 64k tokens de ventana y soporte agentico, encaja en Hermes Agent para tareas de varios pasos que requieren mantener estado a lo largo de conversaciones extensas.
- Despliegue en hardware de gama de entrada: al ocupar menos de 5 GB en Q3_K_XL, permite inferencia en GPU consumer modestas, CPU o equipos con poca VRAM, cubriendo prototipado y demos sin infraestructura dedicada.
- Procesamiento multilingue EN/ZH/JA: util para traduccion, resumen o atencion al cliente en esos tres idiomas, aunque sin garantias de calidad en otros.
- Generacion de contenido para investigación: permite estudiar el comportamiento de modelos sin alineacion y comparar respuestas frente a sus equivalentes alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 5 GB con el archivo Q3_K_XL segun el autor; el repo completo ocupa 25,9 GB, pero la release individual es mucho menor.
- GPU recomendadas: no especificadas en la informacion disponible; el autor indica que funciona en "entry-level GPUs" y en CPU/RAM.
- Cabe en GPU consumer: si, segun el autor, en tarjetas de gama de entrada; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI; el repo incluye variante MLX.
- Latencia y throughput: no disponibles.
- Parametros de muestreo sugeridos: temperatura 0.6, top-p 0.95, contexto 32.768 en el ejemplo de llama.cpp.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base Qwen3.5-9B comparte arquitectura y tamano, y las variantes de Jackrong y DavidAU son los antecesores directos de esta cuantizacion, pero no se dispone de cifras comparativas.

## Limitaciones y advertencias

- La eliminacion del 99% de los mecanismos de rechazo implica que el modelo puede generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico sin filtros externos.
- Riesgo elevado de alucinacion, agravado por la cuantizacion a 3 bits en la mayoria de pesos y por la perdida de coherencia que el propio autor reconoce como tipica en modelos de razonamiento comprimidos.
- La cuantizacion Q3_K_XL puede degradar tareas de razonamiento complejo y matematicas frente al modelo FP16 original, pese a la retencion de capas en Q5.
- Idiomas limitados a ingles, chino y japones; no hay soporte declarado de castellano, por lo que el rendimiento en espanol es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin alineacion puede acarrear responsabilidad legal y de reputacion para quien lo despliegue.
- Es una release unica sin alternativas de cuantizacion; no hay opciones de mayor precision en el mismo repositorio.
- Modelo derivado de una cadena de ajustes comunitarios; la trazabilidad de los datos de entrenamiento intermedios no esta documentada.
- La fecha de creacion (2026) y el bajo numero de likes (1) sugieren poca validacion externa; conviene evaluar su comportamiento antes de integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwopus-3.5-9B-Uncensored-GGUF.MLX
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante Coder-Flash-v2: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2-GGUF
- Variante de DavidAU: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Canal del autor (Frozen North): https://www.youtube.com/@frozennorthproductions
