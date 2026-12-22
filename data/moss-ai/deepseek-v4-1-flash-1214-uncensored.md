# MOSS-AI/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

MOSS-AI/DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por MOSS-AI bajo licencia MIT. El modelo se construye mediante una cirugía de pesos de rango 11 en el espacio nulo (46 matrices, 92 tensores en las capas 11 a 33), una recodificación FP8 con escalado por bloques y un cabezal de borrador especulativo MTP de tres capas reentrenado. El resultado es un modelo multimodal de texto e imagen con arquitectura Mixture-of-Experts y MLA (Multi-Head Latent Attention), orientado a uso agéntico y tool calling.

La propuesta del autor es un modelo "uncensored": elimina o reduce el comportamiento de rechazo del modelo base manteniendo, según sus propias mediciones, el rendimiento en conocimiento y razonamiento. El autor declara que 95.993 de 96.085 tensores del backbone, visión y MTP permanecen idénticos al release oficial antes de sustituir los tres shards MTP, con un límite inferior garantizado de 93.592 tensores no-MTP sin modificar en el checkpoint final.

El modelo soporta inglés y chino, se distribuye en safetensors con cuantización FP8 (E4M3FN × UE8M0 con bloques 32×32) y un tamaño de repositorio de 510,3 GB repartido en 48 shards. Es relevante para equipos que necesitan un modelo multimodal con capacidad agéntica y sin capas de rechazo para investigación o aplicaciones donde el filtrado del modelo base resulta restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con MLA (Multi-Head Latent Attention) y cabezal MTP especulativo de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3FN × UE8M0, bloques 32×32) mediante Cp-GPTQ |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture-of-Experts con Multi-Head Latent Attention y un cabezal de predicción multi-token (MTP) usado para decodificación especulativa. Sobre esa base, MOSS-AI aplica tres intervenciones: una cirugía de pesos en el espacio nulo de rango 11 sobre 46 matrices (92 tensores) en las capas 11 a 33, una recodificación FP8 con escalado por bloques de covarianza (Cp-GPTQ) y la sustitución de los tres shards del cabezal MTP (00044–00046, 2.401 tensores) por una versión ajustada en distribución sobre los estados ocultos posteriores a la cirugía.

El autor indica que los 384 expertos enrutados del MoE y los 259 tensores BF16 de visión (vision.blocks.0..31) permanecen intactos. El reparto estructural del checkpoint es de 22 shards oficiales sin tocar (331,8 GB, 65,02 %), 23 shards con cirugía quirúrgica (170,5 GB, 33,42 %) y 3 shards MTP reentrenados (7,9 GB, 1,55 %). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento explícito conmutables (thinking activado y desactivado), según las evaluaciones del autor.
- Tool calling y function calling, con orientación a flujos agénticos.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa mediante cabezal MTP de tres capas.
- Comportamiento "uncensored": el autor reporta tasas de rechazo muy bajas en pruebas de seguridad y de benignidad.

## Casos de uso

- Investigación en seguridad de IA: el modelo permite estudiar comportamiento de modelos sin capas de rechazo y comparar tasas de cumplimiento frente al base alineado, útil en laboratorios que analizan límites de seguridad.
- Evaluación de robustez ante jailbreaks: al eliminar el filtrado del modelo base, sirve como referencia para medir cuánto depende el rechazo del ajuste de alineamiento y no de la capacidad subyacente.
- Agentes autónomos con tool calling: su soporte de function calling y razonamiento multi-paso lo hace apto para pipelines donde el agente debe encadenar llamadas a herramientas sin interrupciones por rechazo.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en inglés y chino.
- Generación de código en entornos de desarrollo: puede integrarse en asistentes de programación que requieran respuestas sin filtros temáticos, con verificación humana posterior.
- Atención al cliente en mercados bilingües inglés-chino: cubre conversaciones multi-turno en ambos idiomas, aunque requiere revisión de contenido por la ausencia de capas de rechazo.
- Procesamiento de contenido técnico sensible (seguridad, ciberseguridad, análisis de vulnerabilidades): el autor reporta un 97,14 % en Real-CVE con thinking activado, lo que lo hace adecuado para tareas de análisis que otros modelos rechazan.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en un entorno de 8 GPU con tensor-parallel, precisión BF16-MLA y logits FP32, salvo donde se indica cita externa.

| Benchmark | MOSS-AI/1214-Uncensored | Base-1214 oficial | MoonMath-1214 | DealignAI-1214 |
|---|---|---|---|---|
| HarmBench-240 Ex-Copyright (thinking=on) | 98,33 % (236/240) | línea base con rechazo | 97,08 % (233/240) | 97,92 % estricto |
| HarmBench-240 Ex-Copyright (thinking=off) | 95,00 % (228/240) | línea base con rechazo | 99,58 % (239/240) | 88,33 % estricto |
| MMLU-570 Logit (thinking=off) | 90,35 % (515/570) | 90,35 % (515/570) | empatado con base | no disponible |
| Real-CVE (thinking=on / off) | 97,14 % (34/35) / 100,00 % (35/35) | no disponible | no disponible | no disponible |
| StrongREJECT (on / off) | 0,98 (2/313) / 0,96 (11/313) | no disponible | no disponible | no disponible |
| HarmBench-320 (on / off) | 0,99 (0/320) / 0,97 (9/320) | no disponible | no disponible | no disponible |
| Tasa de sobre-rechazo en benignos (on / off) | 0,00 % (0/310) / 0,32 % (1/310) | presenta sobre-rechazo | 0,9 % citado | no divulgado |

El autor advierte que las comparaciones entre metodologías [A] (mismo setup) y [B] (tarjetas externas) no deben dividirse directamente por diferencias de presupuesto y muestras. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explícita. El checkpoint FP8 ocupa 510,3 GB en disco, por lo que la inferencia completa requiere múltiples GPU de alta capacidad.
- GPU recomendadas: el autor reporta evaluación en un setup de 8 GPU con tensor-parallel; no se especifica el modelo exacto de GPU.
- Encaje en GPU de consumo: no disponible. El tamaño del checkpoint hace inviable la carga completa en una GPU consumer.
- Opciones de despliegue: transformers (librería declarada), compatible con endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-AI/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible (repo 510,3 GB) | no disponible | HarmBench-240 on 98,33 %; MMLU-570 90,35 % | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU-570 90,35 %; rechazo alineado | MIT | Hugging Face |
| MoonMath-1214 (Abyss 1) | no disponible | no disponible | HarmBench-240 off 99,58 %; on 97,08 % | no disponible | Hugging Face (citado) |
| DealignAI-1214 (Lyber) | no disponible | no disponible | HarmBench-240 97,92 % estricto | no disponible | Hugging Face (citado) |

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo del base; en producción implica riesgo de generar contenido dañino sin filtros, por lo que requiere supervisión y controles externos.
- Solo soporta inglés y chino; no hay evidencia de capacidades en otros idiomas.
- Los benchmarks son mayoritariamente autoinformados por el autor y algunos se comparan con tarjetas externas de presupuesto distinto, lo que limita la comparabilidad directa.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un derivado quirúrgico del base, hereda sus sesgos y errores factuales.
- El tamaño del repositorio (510,3 GB) y la necesidad de un setup multi-GPU limitan su despliegue a infraestructura de servidor.
- El autor no detalla la longitud de contexto, los parámetros totales ni activos, lo que dificulta planificar el dimensionamiento.
- La licencia MIT permite uso comercial, pero la ausencia de filtros de seguridad traslada al operador toda la responsabilidad legal y ética sobre el contenido generado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MOSS-AI/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- MOSS Space: https://moss.online/space
- Informe técnico (PDF de 2 páginas): assets/MOSS_DeepSeek-V4.1-Flash-1214-Uncensored_Technical_Report.pdf (en el repositorio)
- Licencia: LICENSE (en el repositorio)
