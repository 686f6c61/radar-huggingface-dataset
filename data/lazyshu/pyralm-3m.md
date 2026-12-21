# Lazyshu/PyraLM-3M

## Resumen

PyraLM-3M es un modelo de lenguaje causal de muy pequeno tamano (2.974.952 parametros) desarrollado por Lazyshu como el miembro mas pequeno de la familia PyraLM, orientada a modelos de lenguaje de escala reducida (SLM, *small language models*). Su proposito es servir como plataforma de investigacion para explorar arquitecturas hibridas eficientes en regimenes de parametros por debajo de los 3 millones, donde cada decision arquitectonica tiene impacto medible.

El modelo combina una arquitectura hibrida de 8 capas en dos etapas: las 3 primeras capas emplean Gated DeltaNet-2 (una capa de atencion lineal con estado recurrente) y las 5 ultimas usan atencion GQA con 4 cabezas de consulta y 2 de clave-valor. Incorpora innovaciones como FFNs ReLU² con anchura decreciente, Full Attention Residuals, Token Smear y mezcla local Canon A/C. Con un tamano oculto de 160 y un contexto nativo de 1.024 tokens, esta disenado para tareas de generacion de texto en ingles y para benchmarking comparativo dentro de su categoria de tamano.

Su relevancia actual radica en que compite en las clasificaciones Open SLM y BETU SLM dentro de la categoria de 1M-3M de parametros, donde ocupa posiciones destacadas (#3 en Open SLM con indice II de 7,54 y #3 en BETU con puntuacion global de 14,59), lo que lo convierte en una referencia util para estudiar el rendimiento de arquitecturas hibridas a escala minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida causal de 8 capas en dos etapas: 3 capas Gated DeltaNet-2 + 5 capas GQA |
| Parametros totales | 2.974.952 (655.360 en embeddings atados + 2.319.592 en el backbone) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

PyraLM-3M es un transformer causal hibrido de una sola pasada (*single-pass*) con 8 capas y tamano oculto de 160. Las tres primeras capas utilizan Gated DeltaNet-2 con 4 cabezas de 40 dimensiones y una convolucion local de kernel 4, lo que introduce mecanismos de atencion lineal con estado recurrente para reducir el coste computacional. Las cinco capas restantes emplean atencion GQA con 4 cabezas de consulta y 2 de clave-valor (head_dim=40), complementada con QK-Norm, puerta de salida (*output gate*) y Value Residual entre capas.

Las FFN usan activacion ReLU² con anchuras progresivamente decrecientes: [656, 624, 592, 560, 528, 496, 464, 448]. El modelo incorpora Full Attention Residuals, Token Smear y mezcla local Canon A/C con k=4, y codificacion posicional Partial RoPE con fraccion 0,5. El tokenizador es un BPE byte-level de vocabulario 4.096 con digitos individuales, sin token BOS, PAD=0 y EOS=1. La clase de transformers es `PyraLM3Mv3ForCausalLM`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto causal en ingles.
- Razonamiento basico de escala reducida, medido mediante tareas de sentido comun y conocimiento (HellaSwag, ARC-Easy, ARC-C, PIQA).
- Aritmetica basica evaluada con ArithMark-4 (AM4) y ArithMark-3 (AM3).
- Teoria de la mente (ToM) y benchmark BMB, segun la evaluacion BETU.
- Capacidad multilingue limitada: solo ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion de arquitecturas hibridas a escala minima: el modelo sirve como banco de pruebas reproducible para comparar capas Gated DeltaNet-2 frente a atencion GQA en regimenes de menos de 3M de parametros, con arquitectura y codigo abiertos (MIT).
- Experimentos de destilacion y ablacion: al tener solo 2,97M de parametros y un contexto de 1.024 tokens, permite ejecutar ciclos completos de entrenamiento y evaluacion en hardware muy modesto, facilitando estudios controlados de decisiones de diseno (FFN ReLU², RoPE parcial, Token Smear).
- Evaluacion comparativa en leaderboards SLM: el modelo esta oficialmente listado en Open SLM y BETU, por lo que puede usarse como referencia base en pruebas de categorias 1M-3M.
- Prototipado de pipelines de generacion de texto en transformers: al exponer la clase `PyraLM3Mv3ForCausalLM` con custom_code y pesos en safetensors, se integra directamente en flujos estandar de la libreria transformers para pruebas de concepto.
- Educacion y divulgacion sobre modelos de lenguaje: su tamano permite inspeccionar pesos, capas y tokenizador en un portatil, siendo util para explicar mecanismos de atencion hibrida y codificacion posicional.
- Generacion de texto corto en ingles para tareas sinteticas o de juguete: con contexto de 1.024 tokens y vocabulario de 4.096, es adecuado para completar secuencias cortas en entornos de demostracion o pruebas automatizadas.

## Benchmarks y rendimiento

Resultados en Open SLM Leaderboard (protocolo de referencia: FP32, TF32 desactivado, sin BOS, contexto 512; precisiones en porcentaje):

| Modelo | Parametros | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | 7,54 | 27,72 | 37,58 | 22,01 | 58,27 | 26,71 | 34,90 |
| GPT-S3.2-3M | 2,97M | 9,07 | 28,45 | 37,75 | 23,12 | 61,43 | 24,30 | 35,50 |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25 | 38,09 | 22,61 | 59,19 | 24,53 | 37,60 |
| Nexus-v1-3M | 2,99M | 6,92 | 27,04 | 37,08 | 21,84 | 58,38 | 25,54 | 36,00 |
| TinyBrainBot-3M-v2-Base | 2,94M | 6,73 | 27,38 | 37,21 | 25,00 | 56,58 | 25,76 | 44,60 |
| GPT-S3-3M | 2,97M | 6,19 | 27,68 | 34,76 | 23,12 | 57,02 | 25,34 | 39,10 |
| Purrence-3M | 2,99M | 5,86 | 27,81 | 34,55 | 23,63 | 56,64 | 24,50 | 34,80 |
| pulvis-v2 | 2,96M | 5,40 | 27,93 | 31,86 | 22,78 | 56,86 | 24,53 | 37,40 |
| pulvis-v1 | 2,96M | 5,35 | 27,91 | 31,61 | 22,27 | 55,93 | 26,74 | 36,90 |

Resultados en BETU SLM Leaderboard:

| Modelo | Parametros | Overall | Quality | HS | ARC-E | PIQA | AM3 | ToM | BMB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | 14,59 | 13,58 | 27,72 | 37,58 | 58,27 | 34,90 | 32,60 | 41,71 |
| LX6-V0.2-3M | 2,99M | 21,97 | 19,49 | 27,53 | 32,66 | 54,03 | 81,40 | 31,75 | 36,86 |
| LX6-3M | 2,99M | 16,57 | 15,16 | 27,53 | 32,15 | 53,54 | 63,20 | 31,65 | 35,71 |
| GPT-S3-3M | 2,97M | 13,54 | 12,74 | 27,68 | 34,76 | 57,02 | 38,90 | 33,65 | 38,00 |
| Lemma-2.2M | 2,19M | 13,50 | 12,35 | 28,22 | 38,30 | 55,60 | 37,60 | 30,10 | 39,14 |

El resto de la tabla BETU aparece truncado en la informacion disponible. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,97M de parametros en FP32 los pesos ocupan aproximadamente 12 MB, y en FP16 aproximadamente 6 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en cualquier modelo actual.
- Opciones de despliegue: libreria transformers con custom_code (clase `PyraLM3Mv3ForCausalLM`). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | II (Open SLM) | Overall (BETU) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | MIT | Hugging Face, ModelScope |
| GPT-S3.2-3M | 2,97M | no disponible | 9,07 | no disponible | no disponible | Hugging Face |
| GPT-S3.1-3M | 2,97M | no disponible | 7,83 | no disponible | no disponible | Hugging Face |
| Nexus-v1-3M | 2,99M | no disponible | 6,92 | no disponible | no disponible | Hugging Face |
| LX6-V0.2-3M | 2,99M | no disponible | no disponible | 21,97 | no disponible | Hugging Face |
| TinyBrainBot-3M-v2-Base | 2,94M | no disponible | 6,73 | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Tamano extremadamente reducido (2,97M de parametros): la calidad de generacion es propia de un modelo de investigacion, no de un asistente de produccion.
- Contexto nativo de solo 1.024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion alto por la escala del modelo y la ausencia de datos sobre alineacion (RLHF/DPO no documentados).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial sin restricciones, pero la idoneidad practica del modelo para produccion no esta respaldada por datos de robustez.
- Requiere custom_code en transformers, lo que anade dependencia de codigo del autor y posible fragilidad en versiones futuras de la libreria.
- El tokenizador usa PAD=0 y EOS=1 sin BOS; los pipelines deben configurarse en consecuencia.
- Las puntuaciones de leaderboards pueden variar con la cohorte y el protocolo de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-3M
- Coleccion de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Open SLM Leaderboard (snapshot fijado): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/e065a026a352782f5360e4e203d38cb616b6d873
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- Modelos comparables citados: https://huggingface.co/AxiomicLabs/GPT-S3.2-3M, https://huggingface.co/AxiomicLabs/GPT-S3.1-3M, https://huggingface.co/Nexus-Labs/Nexus-v1-3M, https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base, https://huggingface.co/AxiomicLabs/GPT-S3-3M, https://huggingface.co/Jonnester/Purrence-3M, https://huggingface.co/bench-labs/pulvis-v2, https://huggingface.co/bench-labs/pulvis-v1, https://huggingface.co/lix543/LX6-V0.2-3M, https://huggingface.co/lix543/LX6-3M, https://huggingface.co/oscar128372/Lemma-2.2M
