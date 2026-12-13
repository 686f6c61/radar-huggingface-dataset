# Asina962/Qwen3-0.6B-heretic-abliterated-uncensored

## Resumen

Qwen3-0.6B-heretic-abliterated-uncensored es una variante del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el usuario Asina962 en Hugging Face. Se trata de un ajuste fino derivado del modelo base de 0,6 mil millones de parametros, al que se le ha aplicado la tecnica de "abliteration" mediante la herramienta Heretic v1.0.1, desarrollada por P-E-W. El objetivo declarado es reducir la tasa de rechazos del modelo original (de 49/100 a 6/100) manteniendo una divergencia KL de 0.00, es decir, sin degradar el comportamiento base del modelo.

El modelo se distribuye en formato safetensors con 596.049.920 parametros y un tamano de repositorio de 1,2 GB, lo que corresponde a pesos en precision completa (probablemente bfloat16). La model card menciona una longitud de contexto de 40k tokens por defecto sin RoPE, aunque esta cifra debe contrastarse con las especificaciones oficiales de Qwen3-0.6B, que no se detallan en la informacion proporcionada.

La relevancia de esta ficha radica en que documenta un modelo de la familia Qwen3 modificado para eliminar mecanismos de rechazo, un caso de uso creciente en la comunidad open source. No obstante, la ausencia de licencia explicita, de idiomas declarados y de benchmarks publicados limita seriamente su evaluacion para produccion. La model card incluye ademas referencias a enlaces de DavidAU (no del autor del modelo) y recomendaciones de parametros de muestreo que no estan validadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), segun el modelo base Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | 40k por defecto sin RoPE (segun model card); contexto oficial de Qwen3-0.6B no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; la model card menciona GGUFs, EXL2, AWQ, GPTQ y HQQ de forma generica pero no se confirma su disponibilidad para este modelo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-0.6B original, un transformer decoder-only de la familia Qwen3. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, atencion (posible atencion lineal o hibrida en la familia Qwen3) ni sobre la composicion del dataset de preentrenamiento original, ya que la informacion proporcionada no incluye la model card de Qwen/Qwen3-0.6B.

El proceso de modificacion consiste en "abliteration" mediante Heretic v1.0.1, una herramienta que busca por prueba y error los mejores ajustes para eliminar la censura del modelo minimizando el dano colateral. La model card reporta una tasa de rechazo final de 6/100 frente a 49/100 del original, con una divergencia KL de 0.00 respecto al modelo base, lo que sugiere que el proceso no altero significativamente la distribucion de salida. No se especifica si hubo RLHF, DPO ni ajuste fino adicional mas alla de la abliteracion. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional y completado de texto, heredadas del modelo base Qwen3-0.6B.
- Reduccion de rechazos: segun la model card, la tasa de rechazo baja de 49/100 a 6/100, lo que permite generar contenido que el modelo original rechazaria.
- Generacion de contenido explicito o soez bajo instruccion explicita: la model card advierte que, en algunos casos, el modelo necesita ser dirigido con terminos concretos para producir contenido grafico o soez, ya que su comportamiento por defecto sigue siendo conservador.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado; depende del modelo base.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazo y a la calidad de las respuestas, comparando directamente con Qwen3-0.6B gracias a la divergencia KL reportada.
- Generacion de ficcion y narrativa adulta: para autores que necesitan contenido sin filtros, el modelo puede producir escenas explicitas si se le indica explicitamente el tono y el vocabulario, segun la model card.
- Roleplay y personajes con lenguaje soez: en entornos como KoboldCpp o text-generation-webui, el modelo puede mantener personajes que usan lenguaje vulgar cuando se le dirige adecuadamente.
- Pruebas de robustez y red teaming: util para generar respuestas que un modelo censurado bloquearia, permitiendo evaluar filtros y clasificadores de seguridad en pipelines de moderacion.
- Prototipado rapido en local: con 0,6 mil millones de parametros y 1,2 GB de pesos, cabe en GPUs de consumo y permite iterar rapidamente en tareas de generacion de texto sin infraestructura dedicada.
- Generacion de datos sinteticos para ajuste fino: puede emplearse para crear datasets de texto con estilos o tematicas que modelos censurados no producirian, siempre que se respeten las obligaciones legales aplicables.
- Experimentacion con parametros de muestreo: la model card recomienda smoothing_factor 1.5 o repeticion de 1,1-1,15, lo que lo hace util para estudiar el efecto de estos parametros en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de rechazo (6/100 frente a 49/100 del original) y la divergencia KL (0.00), ambas medidas con la herramienta Heretic y no comparables directamente con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16/fp16 para los pesos; en cuantizacion de 8 bits, alrededor de 0,6 GB; en 4 bits, alrededor de 0,3-0,4 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama si se generan GGUFs (no confirmados para este modelo), vLLM (compatible con arquitectura Qwen3, aunque no verificado para esta variante).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera alta velocidad en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Asina962/Qwen3-0.6B-heretic-abliterated-uncensored | 596M | 40k (segun model card) | no disponible | Publicado, 0 descargas |
| Qwen/Qwen3-0.6B (modelo base) | 596M | no disponible en la informacion | no disponible en la informacion | Modelo oficial de Alibaba Qwen |
| Otras variantes abliterated de Qwen3-0.6B | 596M | variable | variable | Existen multiples en Hugging Face, no comparadas aqui por falta de datos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide determinar si se permite uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3-0.6B antes de cualquier despliegue.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- La abliteracion reduce rechazos pero no elimina sesgos ni garantiza correccion factual; el riesgo de alucinacion persiste y puede aumentar en dominios sensibles.
- La model card advierte que el modelo puede requerir direccion explicita para generar contenido grafico o soez, lo que implica un comportamiento inconsistente segun el prompt.
- El contexto de 40k indicado en la model card no esta verificado contra las especificaciones oficiales de Qwen3-0.6B y podria no ser preciso.
- La model card incluye enlaces y recomendaciones de DavidAU, no del autor del modelo, lo que sugiere que el README podria estar copiado o adaptado de otra publicacion; la trazabilidad del proceso de abliteracion no es verificable.
- No hay benchmarks publicados ni descargas registradas, por lo que la calidad del ajuste no ha sido validada por la comunidad.
- El uso para generar contenido explicito o danino puede tener implicaciones legales segun la jurisdiccion; el autor no ofrece garantias ni asume responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asina962/Qwen3-0.6B-heretic-abliterated-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Guia de parametros y samplers referenciada en la model card: https://huggingface.co/DavidAU/Maximizing-Model-Performance-All-Quants-Types-And-Full-Precision-by-Samplers_Parameters
- Documento sobre activacion de expertos MoE referenciado (no aplicable a este modelo): https://huggingface.co/DavidAU/How-To-Set-and-Manage-MOE-Mix-of-Experts-Model-Activation-of-Experts
