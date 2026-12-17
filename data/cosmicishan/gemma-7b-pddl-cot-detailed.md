# cosmicishan/gemma-7b-PDDL-CoT-detailed

## Resumen

`cosmicishan/gemma-7b-PDDL-CoT-detailed` es un ajuste fino (fine-tune) del modelo Gemma 7B de Google, desarrollado por el usuario cosmicishan, orientado a la generacion de planes en formato PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought). El modelo parte de un ajuste previo del mismo autor, `cosmicishan/gemma-7b-PDDL-CoT-SFT`, y anade un entrenamiento adicional orientado a producir trazas de razonamiento detalladas antes de emitir el plan final.

El modelo resuelve el problema de la planificacion automatica simbolica: dado un dominio PDDL y un problema concreto (estado inicial y objetivo), genera el plan de acciones y el razonamiento intermedio que lo justifica. Es relevante porque combina el conocimiento de un LLM generalista de 7B parametros con la sintaxis estricta de PDDL, un formato donde los modelos genericos fallan con frecuencia por errores de sintaxis o planes invalidos.

Con 8.537.680.896 parametros (aproximadamente 8,5B), una ventana de contexto no especificada en la informacion disponible y distribucion en formato safetensors bajo licencia Gemma, el modelo esta pensado para investigacion en planificacion neuro-simbolica y como componente de agentes que necesitan generar secuencias de acciones verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 7B) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors |
| Modelo base | cosmicishan/gemma-7b-PDDL-CoT-SFT |
| Tamano del repositorio | 17,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 7B, un transformer decoder-only denso de Google con 8.537.680.896 parametros. El modelo no introduce cambios arquitectonicos propios: el ajuste se realiza mediante fine-tuning sobre el checkpoint `cosmicishan/gemma-7b-PDDL-CoT-SFT`, que a su vez deriva de Gemma 7B. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset PDDL utilizado, ni si se emplearon tecnicas de RLHF, DPO o SFT puro en esta fase concreta.

La innovacion tecnica declarada en el nombre y las etiquetas es el uso de chain-of-thought aplicado a PDDL: el modelo genera primero un razonamiento detallado (analisis del dominio, identificacion de predicados, precondiciones y efectos de las acciones) y despues el plan final en sintaxis PDDL. Las etiquetas del repositorio incluyen `pddl`, `planning` y `chain-of-thought`, lo que confirma el enfoque, aunque no se publican hiperparametros, receta de datos ni detalles del proceso de entrenamiento.

## Capacidades

- Generacion de texto especializada en planificacion automatica en formato PDDL.
- Razonamiento en cadena de pensamiento (chain-of-thought) detallado antes de emitir el plan.
- Generacion de planes de acciones a partir de dominios y problemas PDDL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por el enfoque CoT, pero no documentado formalmente.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento detallado orientado a PDDL; no se documentan vision, audio ni thinking mode explicito.

## Casos de uso

- Planificacion automatica en entornos simbolicos: dado un dominio PDDL (por ejemplo, logistica o torres de Hanoi) y un problema con estado inicial y objetivo, el modelo genera el plan de acciones valido y la traza de razonamiento que lo justifica, aprovechando el ajuste especifico en sintaxis PDDL.
- Investigacion en planificacion neuro-simbolica: como generador de candidatos de plan que luego se validan con un planificador clasico (Fast Downward, VAL), permitiendo estudiar la calidad de los planes generados por LLMs.
- Agentes que necesitan secuencias de acciones verificables: en pipelines donde un agente debe descomponer un objetivo en pasos ejecutables y expresarlos en un lenguaje formal, el modelo produce la secuencia en PDDL para su posterior ejecucion o validacion.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares (problema, plan, razonamiento) para aumentar datasets de planificacion y entrenar otros modelos o planificadores.
- Educacion y documentacion tecnica: explicar paso a paso como se resuelve un problema de planificacion PDDL, gracias a las trazas detalladas de chain-of-thought.
- Prototipado de asistentes para dominios formales: integrado en un asistente que ayuda a redactar dominios y problemas PDDL, el modelo puede proponer planes y razonamientos que el usuario revisa.
- Evaluacion comparativa de LLMs en tareas formales: como baseline ajustado en PDDL para medir la brecha entre modelos genericos y especializados en razonamiento simbolico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 17 GB de pesos, por lo que se necesitan al menos 20-24 GB de VRAM para cargar el modelo con margen para el contexto.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 9-10 GB; con 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamano de pesos, no confirmadas por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para precision completa; RTX 3090/4080 o GPUs con 12-16 GB para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 a precision completa y en GPUs de 12-16 GB con cuantizacion (no documentado por el autor).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmicishan/gemma-7b-PDDL-CoT-detailed | 8,54B | No disponible | Gemma 7B ajustado a PDDL + CoT | Gemma | Gated en Hugging Face |
| cosmicishan/gemma-7b-PDDL-CoT-SFT | No disponible | No disponible | Gemma 7B ajustado a PDDL + CoT (fase previa) | Gemma | Hugging Face |
| google/gemma-7b | 8,54B | 8.192 tokens (segun documentacion de Gemma 7B) | Modelo base generalista | Gemma | Hugging Face (gated) |

La comparativa se limita al modelo base y a la fase previa del mismo autor, ya que no se dispone de informacion sobre otros modelos especializados en PDDL en la busqueda realizada. El modelo hereda el tamano y la licencia de Gemma 7B, pero anade especializacion en planificacion y razonamiento detallado.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Gemma 7B, hereda los sesgos del modelo base; no se documentan evaluaciones de sesgo especificas para este fine-tune.
- Riesgo de alucinacion: los planes PDDL generados pueden contener acciones invalidas, precondiciones incorrectas o sintaxis erronea; se recomienda validar con un planificador o verificador externo (VAL, Fast Downward).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible; los idiomas soportados tampoco se declaran.
- Restricciones de licencia: la licencia Gemma impone terminos de uso de Google, incluida la politica de uso prohibido; el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion de entrenamiento; no se recomienda su uso en produccion sin validacion exhaustiva previa.
- El repositorio ocupa 17,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No se documenta si el modelo soporta tool calling, agentes multi-paso o modos de razonamiento estructurado mas alla del CoT implicito en el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-detailed
- Modelo base (fase previa): https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-SFT
- Modelo original Gemma 7B: https://huggingface.co/google/gemma-7b
