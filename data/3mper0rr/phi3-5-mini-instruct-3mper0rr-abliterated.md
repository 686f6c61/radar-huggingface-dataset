# 3MPER0RR/Phi3.5-mini-instruct-3MPER0RR-abliterated

## Resumen

Phi3.5-mini-instruct-3MPER0RR-abliterated es un ajuste fino del modelo Phi-3.5-mini-instruct de Microsoft, publicado por el usuario 3MPER0RR en Hugging Face. Se trata de una variante "abliterated", es decir, un modelo al que se le han eliminado o atenuado los mecanismos de rechazo y las capas de alineacion de seguridad mediante una tecnica de edicion de pesos conocida como abliteration. El modelo base inmediato es SicariusSicariiStuff/Phi-3.5-mini-instruct_Uncensored, que a su vez deriva del Phi-3.5-mini-instruct original de Microsoft.

El modelo conserva la arquitectura transformer densa del Phi-3.5-mini, con aproximadamente 3.821 millones de parametros (3,8 mil millones) y un contexto nominal de 128.000 tokens heredado del modelo original. Su relevancia es fundamentalmente de investigacion: sirve para estudiar el comportamiento de modelos sin alineacion, auditar la eficacia de las tecnicas de seguridad y analizar el acoplamiento espectral de los pesos modificados.

La model card indica que se aplico un proceso de "abliteration multi-ronda" y que se compararon 195 tensores entre el modelo base y el resultado, de los cuales 42 (21,54%) fueron modificados y 153 (78,46%) permanecieron inalterados, sin discrepancias estructurales ni de formas o tipos de datos. El checkpoint aparece citado en el paper "Cleave: Severing Guardrails and Auditing Spectral Coupling in Open-Weight LLMs" (arXiv:2611.27426), que lo clasifica como "Decoupled Multi-Rank Edit" con una puntuacion Cleave-Audit (D4) de 0,0915.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3.5-mini) |
| Parametros totales | 3.821.079.552 (3,8 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Phi-3.5-mini-instruct; no confirmado en la model card de este checkpoint) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code; requiere transformers con confianza remota) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Phi-3.5-mini-instruct de Microsoft: un transformer denso decoder-only con atencion de tipo LongRoPE para soportar contextos largos, disenado originalmente para 128.000 tokens. El modelo base de Microsoft fue entrenado sobre una mezcla de datos web filtrados, datos sinteticos y datos de codigo, con fases de ajuste supervisado y optimizacion por preferencias (DPO) para alineacion.

Sobre esa base, el autor aplica un proceso de abliteration multi-ronda. La abliteration consiste en identificar la direccion en el espacio de activaciones asociada al rechazo de peticiones y proyectar los pesos para eliminar esa direccion, reduciendo la probabilidad de respuestas de negativa. La model card reporta que se modificaron 42 de 195 tensores (21,54%), lo que sugiere una edicion selectiva de capas de atencion y proyecciones, no un reentrenamiento completo. No se detalla el dataset de calibracion, el numero de tokens ni si hubo RLHF o DPO adicional en este checkpoint.

El paper de referencia (arXiv:2611.27426) clasifica este checkpoint como "Decoupled Multi-Rank Edit" y le asigna una puntuacion Cleave-Audit (D4) de 0,0915, una metrica de auditoria estatica de pesos que no mide calidad general ni rendimiento de inferencia. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal en este ajuste.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredando el formato de chat de Phi-3.5-mini (etiquetas de rol de usuario y asistente).
- Razonamiento de complejidad media y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Generacion de codigo en lenguajes populares, con soporte de instrucciones multi-turno.
- Capacidad reducida o nula de rechazo de peticiones: el objetivo del abliteration es eliminar las respuestas de negativa ante contenido que el modelo original rechazaria.
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado en este checkpoint.
- Capacidades multilingues limitadas y no documentadas en esta ficha; el modelo base de Microsoft tiene cobertura principal en ingles.
- No incluye vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como sujeto de estudio para medir como la abliteration afecta a la tasa de rechazo, la coherencia y la utilidad en tareas controladas, comparandolo con el Phi-3.5-mini original.
- Auditoria de pesos y analisis espectral: util para reproducir o extender el analisis del paper Cleave, que evalua el acoplamiento espectral de checkpoints abliterated en Hugging Face.
- Generacion de datos sinteticos para entrenamiento: al reducir los rechazos, puede emplearse para producir datasets de conversacion en dominios donde el modelo original se negaria, siempre bajo supervision y filtrado posterior.
- Evaluacion de robustez de filtros de seguridad: permite probar clasificadores y guardrails de produccion frente a un modelo deliberadamente desalineado y medir su tasa de deteccion.
- Prototipado de chat conversacional en ingles: con 3,8 mil millones de parametros cabe en GPUs de consumo y sirve para iterar rapidamente en interfaces de chat, aunque sin garantias de seguridad.
- Experimentos academicos de edicion de pesos: como caso de referencia de "Decoupled Multi-Rank Edit" para comparar tecnicas de abliteration de una y multiples rondas.
- Analisis de sesgos y toxicidad: util para estudiar como la eliminacion de la direccion de rechazo afecta a la generacion de contenido toxico o sesgado en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la comparacion de pesos (42 tensores modificados de 195, 21,54%) y la puntuacion Cleave-Audit (D4) de 0,0915, que es una metrica de auditoria estatica de pesos y no un benchmark de calidad o rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para uso local en FP16.
- Cabe en GPUs de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores en FP16; en tarjetas de 8 GB requiere cuantizacion.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por el tag custom_code), text-generation-inference (TGI), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de alineacion | Disponibilidad |
|---|---|---|---|---|---|
| Phi3.5-mini-instruct-3MPER0RR-abliterated | 3,8 mil millones | 128.000 (heredado) | Apache 2.0 | Abliterated (sin rechazo) | Hugging Face, 1.007 descargas |
| microsoft/Phi-3.5-mini-instruct | 3,8 mil millones | 128.000 | MIT | Alineado (SFT + DPO) | Hugging Face, ampliamente usado |
| SicariusSicariiStuff/Phi-3.5-mini-instruct_Uncensored | 3,8 mil millones | 128.000 (heredado) | Apache 2.0 | Sin censura (modelo base directo) | Hugging Face |
| Llama-3.2-3B-Instruct | 3,2 mil millones | 128.000 | Llama 3.2 Community License | Alineado | Hugging Face, Meta |

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido toxico, ilegal o danino sin las salvaguardas del modelo original; no es apto para produccion orientada al publico sin guardrails externos.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por el tamano reducido del modelo (3,8 mil millones de parametros).
- La model card no documenta los idiomas soportados ni la composicion del dataset de calibracion, lo que dificulta evaluar sesgos y cobertura linguistica.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un aviso de investigacion (Disclaimer.md) que conviene revisar antes de cualquier despliegue.
- El tag `custom_code` obliga a ejecutar codigo remoto al cargar el modelo con transformers, lo que supone un riesgo de seguridad si no se audita el repositorio.
- La puntuacion Cleave-Audit (D4) de 0,0915 es una metrica de auditoria de pesos y no debe interpretarse como una medida de calidad o seguridad del modelo.
- No se han publicado benchmarks de rendimiento ni evaluaciones de seguridad independientes mas alla de la citada en el paper; falta validacion empirica de sus capacidades reales.
- El contexto de 128.000 tokens es herencia del modelo base y no esta confirmado en la documentacion de este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Phi3.5-mini-instruct-3MPER0RR-abliterated
- Modelo base inmediato: https://huggingface.co/SicariusSicariiStuff/Phi-3.5-mini-instruct_Uncensored
- Modelo original de Microsoft: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Paper de referencia: https://arxiv.org/abs/2611.27426
- PDF del paper (pagina 13, tabla 9): https://arxiv.org/pdf/2611.27426#page=13
- Aviso de investigacion del autor: https://huggingface.co/3MPER0RR/Phi3.5-mini-instruct-3MPER0RR-abliterated/blob/main/Disclaimer.md
- Licencia del repositorio: https://huggingface.co/3MPER0RR/Phi3.5-mini-instruct-3MPER0RR-abliterated/blob/main/License
