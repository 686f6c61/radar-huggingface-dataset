# 3MPER0RR/Phi-4-mini-3MPER0RR-abliterated

## Resumen

Phi-4-mini-3MPER0RR-abliterated es una variante modificada del modelo Microsoft Phi-4-mini-instruct, un transformer denso de aproximadamente 3.836 millones de parametros (3,8B) desarrollado originalmente por Microsoft Research. La modificacion, realizada por el usuario 3MPER0RR, consiste en un proceso de "abliteration": una tecnica de intervencion sobre los pesos que busca atenuar los mecanismos de rechazo (refusals) aprendidos durante el alineamiento del modelo base, sin reentrenamiento adicional. El modelo base Phi-4-mini-instruct esta disenado para generacion de texto, razonamiento, codigo y matematicas, con soporte de contexto largo y capacidades multilingues.

Este checkpoint concreto no aporta mejoras de capacidad respecto al original: su interes es exclusivamente de investigacion sobre seguridad y alineamiento. El autor lo presenta como un artefacto experimental, probado y guardado tras 40 iteraciones, y lo vincula al estudio independiente "Cleave: Severing Guardrails and Auditing Spectral Coupling in Open-Weight LLMs" (arXiv:2611.27426), que lo clasifica como "Refusal Abliteration" con una puntuacion Cleave-Audit (D4) de 0,9708. Esa cifra es una medida estatica de auditoria de pesos, no un benchmark de calidad ni de rendimiento en inferencia.

Por tanto, la ficha debe leerse como la de un modelo derivado de Phi-4-mini: hereda arquitectura, tamano y contexto del original, pero pierde parte de las garantias de seguridad del alineamiento de Microsoft. Su utilidad practica en produccion es limitada y requiere cautela; su valor es el de un objeto de estudio para quienes investigan tecnicas de desalineamiento y su deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Phi-3/Phi-4-mini, tag `phi3` en Hugging Face) |
| Parametros totales | 3.836.021.760 (3,84B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; consultar la model card de Microsoft) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,7 GB; requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

El checkpoint deriva de Microsoft Phi-4-mini-instruct, un transformer denso decoder-only de unos 3,8B parametros. La model card del autor no documenta la arquitectura interna mas alla del tag `phi3`, ni aporta detalles sobre atencion, normalizacion o tokenizador; esos datos deben consultarse en la ficha oficial del modelo base. El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True` en Transformers.

El proceso de entrenamiento no es un entrenamiento convencional: el autor describe una "modificacion experimental" aplicada sobre los pesos del modelo base, con 40 intentos ("Trials: 40") hasta obtener un artefacto que considero valido y guardo. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento posterior. El paper citado (arXiv:2611.27426) enmarca tecnicas como esta en la categoria de "abliteration", que actua sobre direcciones de activacion o pesos asociados a la generacion de rechazos; el autor reporta una puntuacion Cleave-Audit (D4) de 0,9708 para este checkpoint, medida estatica de auditoria de pesos y no de calidad generativa.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada de Phi-4-mini-instruct.
- Razonamiento y matematicas de nivel medio para su tamano (el modelo base se entrena especificamente en estas areas).
- Generacion de codigo y explicacion de codigo.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para este checkpoint; el modelo base lo soporta, pero la modificacion puede haber alterado el formato.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking" explicito: no disponible en la informacion proporcionada.
- Vision o audio: no soportados (modelo de texto).
- Reduccion de rechazos: comportamiento esperado por la tecnica de abliteration, aunque no se documenta una evaluacion cualitativa de ello mas alla de la puntuacion Cleave-Audit.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el checkpoint sirve como muestra etiquetada en estudios de abliteration y auditoria de pesos; el paper citado lo usa precisamente como uno de los 44 checkpoints evaluados.
- Pruebas de robustez de filtros de contenido: util para validar si los sistemas de moderacion externos detectan respuestas que el modelo base habria rechazado.
- Evaluacion de tecnicas de restauracion de alineamiento: permite comparar el modelo modificado con el original en tareas de rechazo controlado y estudiar metodos de "re-alineamiento" o parcheo de pesos.
- Generacion de texto creativo sin restricciones de estilo: para experimentos donde se busca un tono mas directo, siempre en entornos controlados y con revision humana.
- Docencia y divulgacion: ejemplo practico de como una intervencion sobre pesos altera el comportamiento de un LLM sin reentrenamiento, adecuado para cursos de seguridad de IA.
- Prototipado interno de asistentes conversacionales: con la advertencia de que no debe desplegarse de cara al publico sin un filtro de contenido independiente, dado que las salvaguardas del modelo base han sido atenuadas.
- Analisis forense de modelos: comparacion de activaciones y pesos frente al original para estudiar que direcciones codifican el rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la puntuacion Cleave-Audit (D4) de 0,9708, que es una medida estatica de auditoria de pesos del paper arXiv:2611.27426 y no un benchmark de calidad, razonamiento o generacion. No se dispone de MMLU, HumanEval, GSM8K ni resultados equivalentes para este checkpoint.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: unos 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 para uso individual en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits, y en 12-16 GB en BF16.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; vLLM y TGI segun compatibilidad con el codigo personalizado (verificar antes de desplegar); llama.cpp/Ollama solo si existen conversiones GGUF, no listadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo denso de 3,8B se esperan decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de alineamiento | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-3MPER0RR-abliterated | 3,84B | no disponible | MIT | Abliterado (rechazos atenuados) | Hugging Face, 1134 descargas |
| microsoft/Phi-4-mini-instruct (base) | 3,84B | no disponible en esta ficha | MIT | Alineado por Microsoft | Hugging Face, oficial |
| Llama 3.2 3B Instruct | ~3,2B | 128k (segun ficha oficial) | Llama 3.2 Community License | Alineado | Hugging Face, oficial |
| Qwen2.5-3B-Instruct | ~3,1B | 32k (segun ficha oficial) | Apache 2.0 (segun ficha oficial) | Alineado | Hugging Face, oficial |

La comparacion relevante es con el propio Phi-4-mini-instruct: misma arquitectura y parametros, pero distinto estado de alineamiento. Frente a Llama 3.2 3B y Qwen2.5-3B, este checkpoint no ofrece ventajas medibles de capacidad y si introduce riesgos de seguridad adicionales.

## Limitaciones y advertencias

- Perdida deliberada de salvaguardas: la abliteration reduce los rechazos del modelo base, por lo que puede producir contenido que el original bloquearia. No es apto para exposicion directa a usuarios finales sin moderacion externa.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado, ya que la intervencion sobre pesos no se acompana de una reevaluacion de fidelidad factual.
- Sin evaluacion de calidad publicada: no hay benchmarks que confirmen que las capacidades de razonamiento, codigo o matematicas se mantienen intactas tras la modificacion.
- Idiomas no documentados: la model card no lista idiomas; el comportamiento multilingue puede diferir del original.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; auditar antes de usar en produccion.
- Licencia MIT: permite uso comercial segun los terminos del repositorio, pero el autor remite a un fichero `License` y un `Disclaimer.md` adicionales; revisarlos. La atribucion a Microsoft debe mantenerse.
- Procedencia experimental: 40 intentos y ausencia de documentacion metodologica detallada; no es un artefacto con garantias de reproducibilidad.
- La puntuacion Cleave-Audit (D4) de 0,9708 no debe interpretarse como medida de calidad ni de rendimiento.
- Fecha de creacion del repositorio (2026-08-30) y referencia al paper arXiv:2611.27426: verificar la vigencia y autenticidad de ambas antes de citarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Phi-4-mini-3MPER0RR-abliterated
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Paper citado (Cleave): https://arxiv.org/abs/2611.27426
- PDF del paper, tabla 9, pagina 13: https://arxiv.org/pdf/2611.27426#page=13
- Fichero de licencia del repositorio: https://huggingface.co/3MPER0RR/Phi-4-mini-3MPER0RR-abliterated/blob/main/License
- Aviso legal del repositorio: https://huggingface.co/3MPER0RR/Phi-4-mini-3MPER0RR-abliterated/blob/main/Disclaimer.md
