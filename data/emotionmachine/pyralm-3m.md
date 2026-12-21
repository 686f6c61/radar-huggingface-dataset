# EmotionMachine/PyraLM-3M

## Resumen

PyraLM-3M es un modelo de lenguaje causal de tipo SLM (small language model) desarrollado por EmotionMachine, con 2.974.952 parámetros. Es el miembro más pequeño de la familia PyraLM y se presenta como un modelo de investigación con una arquitectura híbrida poco convencional: de 8 capas, las 3 primeras emplean Gated DeltaNet-2 y las 5 restantes usan atención GQA, combinadas con FFN ReLU² de tamaño decreciente y técnicas de mezcla local como Token Smear y Canon A/C.

El modelo está orientado a experimentación en arquitecturas híbridas (atención lineal + atención clásica) en el régimen de menos de 3 millones de parámetros, con un contexto nativo de 1.024 tokens y un tokenizador BPE byte-level de 4.096 tokens. Su relevancia radica en que explora alternativas a la atención cuadrática completa en modelos extremadamente pequeños, un área activa de investigación en eficiencia y diseño arquitectónico.

Se distribuye con licencia MIT en Hugging Face (pesos y código) y aparece listado en los leaderboards Open SLM y BETU dentro de la categoría de menos de 3M de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida causal de 8 capas en dos etapas: 3 capas Gated DeltaNet-2 + 5 capas GQA |
| Parámetros totales | 2.974.952 (655.360 de embeddings atados + 2.319.592 de backbone) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido de una sola pasada y dos etapas con tamaño oculto de 160. Las 3 primeras capas usan Gated DeltaNet-2 con 4 cabezas de 40 dimensiones y convolución local de kernel 4; las 5 últimas usan atención GQA con 4 cabezas de consulta y 2 de clave/valor (head_dim=40), QK-Norm, puerta de salida y Value Residual entre capas. Las FFN emplean activación ReLU² con dimensiones progresivamente decrecientes [656, 624, 592, 560, 528, 496, 464, 448]. Incorpora Full Attention Residuals, Token Smear y Canon A/C (k=4) para mezcla local, y codificación posicional Partial RoPE con fracción 0,5.

El tokenizador es un BPE byte-level de 4.096 tokens con dígitos individuales, sin token BOS, PAD=0 y EOS=1. La clase de Transformers es `PyraLM3Mv3ForCausalLM`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 1.024 tokens.
- Razonamiento básico y tareas de conocimiento general a escala de modelo de menos de 3M de parámetros (puntuaciones moderadas en ARC-E, PIQA y HumanEval-like según los leaderboards).
- Aritmética elemental (ArithMark-4: 26,71%).
- Capacidad de modelado de teoría de la mente (ToM: 32,60 en BETU) y BMB (41,71).
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas para comparar Gated DeltaNet-2 frente a atención GQA en modelos de menos de 3M, permitiendo experimentos rápidos en una sola GPU.
- Educación y docencia: su tamaño reducido y licencia MIT permiten inspeccionar y ejecutar el modelo completo en un portátil para explicar conceptos de atención lineal, RoPE parcial y FFN con ReLU².
- Generación de texto de dominio restringido en inglés: con 1.024 tokens de contexto, es adecuado para completar frases cortas, plantillas o continuaciones en tareas de baja exigencia.
- Benchmarking de eficiencia: útil para medir latencia y throughput de arquitecturas híbridas en hardware de consumo frente a transformers densos equivalentes.
- Prototipado de pipelines de inferencia: al usar la API de transformers con `custom_code`, permite validar integraciones con vLLM o llama.cpp (si se generan conversiones) antes de escalar a modelos mayores de la familia PyraLM.
- Evaluación comparativa en leaderboards: modelo de referencia para reproducir resultados de Open SLM y BETU en la categoría de menos de 3M.

## Benchmarks y rendimiento

Resultados publicados en los leaderboards Open SLM y BETU (protocolo FP32, TF32 desactivado, sin BOS, contexto 512):

| Benchmark | PyraLM-3M | GPT-S3.2-3M | Nexus-v1-3M | GPT-S3-3M |
|---|---:|---:|---:|---:|
| Open SLM II (AM4) | 7,54 | 9,07 | 6,92 | 6,19 |
| HumanEval-like (HS) | 27,72 | 28,45 | 27,04 | 27,68 |
| ARC-E | 37,58 | 37,75 | 37,08 | 34,76 |
| ARC-C | 22,01 | 23,12 | 21,84 | 23,12 |
| PIQA | 58,27 | 61,43 | 58,38 | 57,02 |
| ArithMark-4 (AM4) | 26,71 | 24,30 | 25,54 | 25,34 |
| ArithMark-3 (AM3) | 34,90 | 35,50 | 36,00 | 39,10 |
| BETU Overall | 14,59 | No disponible | No disponible | 13,54 |
| BETU ToM | 32,60 | No disponible | No disponible | 33,65 |
| BETU BMB | 41,71 | No disponible | No disponible | 38,00 |

El modelo ocupa el puesto número 3 en la categoría de menos de 3M en ambos leaderboards según la model card (comprobado el 2026-12-20).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (unos 12 MB de pesos en FP16/BF16), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, RTX 3060, RTX 4090, A100 o H100 sin limitaciones de memoria.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o incluso Raspberry Pi.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por `custom_code`), y conversiones a GGUF/llama.cpp u Ollama si se generan (no disponibles de serie).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Open SLM II | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | MIT | Hugging Face, ModelScope |
| GPT-S3.2-3M | 2,97M | No disponible | 9,07 | No disponible | No disponible | Hugging Face |
| Nexus-v1-3M | 2,99M | No disponible | 6,92 | No disponible | No disponible | Hugging Face |
| LX6-V0.2-3M | 2,99M | No disponible | No disponible | 21,97 | No disponible | Hugging Face |
| GPT-S3-3M | 2,97M | No disponible | 6,19 | 13,54 | No disponible | Hugging Face |

En Open SLM, GPT-S3.2-3M supera a PyraLM-3M (9,07 frente a 7,54), mientras que PyraLM-3M supera a Nexus-v1-3M y GPT-S3-3M. En BETU, LX6-V0.2-3M obtiene 21,97 frente a 14,59 de PyraLM-3M. La ventaja diferencial de PyraLM-3M es su licencia MIT explícita y su contexto de 1.024 tokens, superior al de algunos competidores de la familia (PyraLM-10M usa 512).

## Limitaciones y advertencias

- Tamaño extremadamente reducido (menos de 3M de parámetros): capacidad de razonamiento y conocimiento del mundo muy limitada; no apto para tareas de producción que requieran precisión factual.
- Riesgo alto de alucinación y de incoherencias en contextos largos o prompts complejos.
- Contexto nativo de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente en inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Requiere `trust_remote_code=True` en transformers por el uso de `custom_code`, lo que implica ejecutar código del autor.
- No dispone de cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ) en la información disponible.
- Aunque la licencia MIT permite uso comercial, la ausencia de datos sobre el dataset de entrenamiento impide evaluar riesgos de sesgo, contaminación o cumplimiento normativo.
- Los rankings de leaderboard pueden variar con la cohorte de comparación y la fecha de consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-3M
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Colección de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- Open SLM Leaderboard (snapshot): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/e065a026a352782f5360e4e203d38cb616b6d873
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
