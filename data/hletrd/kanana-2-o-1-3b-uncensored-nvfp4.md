# hletrd/kanana-2-o-1.3b-Uncensored-NVFP4

## Resumen

Kanana 2 O 1.3B Uncensored NVFP4 es una cuantización en formato NVFP4 del modelo multimodal kanana-2-o-1.3b-Uncensored, un derivado "sin censura" del kanana-2-o-1.3b de Kakao. Lo publica el usuario hletrd en Hugging Face bajo la licencia Kanana Open License. El modelo original es omnimodal (texto, imagen y audio) con decodificador de texto de 1.300 millones de parámetros, y esta build lo comprime a 1,44 GB mediante `compressed-tensors` para su despliegue en GPUs con soporte de FP4.

La cuantización afecta únicamente a las proyecciones lineales del decodificador de texto (224 proyecciones), que pasan a FP4 E2M1 con escalas FP8 E4M3 en grupos de 16. El `lm_head`, los 225 tensores de visión y los 268 tensores de audio se mantienen en BF16 sin cambios. La evaluación del autor indica una divergencia KL media de 0,051 frente al modelo BF16 y una coincidencia top-1 del 88,75 %.

Su relevancia radica en que permite ejecutar un modelo multimodal de 1,3B en hardware consumer o en equipos compactos como la NVIDIA DGX Spark con vLLM, sacrificando calidad de manera medible pero acotada. Incluye un plugin de vLLM de Kakao dentro del propio repositorio, necesario para servir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + encoders de visión y audio); detalles completos no disponibles |
| Parametros totales | 1.3B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el comando de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16): FP4 E2M1 con escalas FP8 E4M3 en grupos de 16 para lineales del decodificador de texto; BF16 para `lm_head`, visión y audio |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License Agreement |
| Formato de pesos | safetensors (librería `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Kanana 2 O de Kakao, con decodificador de texto de 1,3B parámetros y capacidad de procesar texto, imagen y audio (pipeline `image-text-to-text`). La variante Uncensored es un ajuste del modelo original orientado a eliminar restricciones de contenido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación es la cuantización NVFP4 selectiva: solo se cuantizan las 224 proyecciones lineales del decodificador de texto, mientras que `lm_head` y todos los tensores de visión (225) y audio (268) permanecen en BF16 con coincidencia coseno de 1,000000 respecto al original. La versión del 23 de diciembre de 2026 sustituye los pesos para que las capas que vLLM fusiona compartan una única escala y elimina las escalas de activación del archivo, de modo que solo se redondean los pesos (W4A16).

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`).
- Entrada de audio (268 tensores de audio en BF16 en el modelo).
- Razonamiento y matemáticas básicas (GSM8K flex 55,34 % en la variante Uncensored en BF16).
- Seguimiento de instrucciones (IFEval strict 81,29 % en BF16).
- Modo de plantilla `no_think` disponible por defecto en la evaluación.
- Sin censura en la variante base, orientada a reducir rechazos de contenido.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens e incorporar imágenes enviadas por el usuario, lo que resulta adecuado para soporte con capturas de pantalla o documentos escaneados.
- Análisis de imágenes en dispositivos con recursos limitados: al ocupar 1,44 GB, puede desplegarse en una única GPU consumer para tareas de descripción, clasificación o extracción de información de imágenes.
- Procesamiento de audio y transcripción asistida: los tensores de audio en BF16 permiten mantener calidad en la entrada de voz sin necesidad de cuantizarlos.
- Prototipado de agentes conversacionales en coreano e inglés: su tamaño reducido y el plugin de vLLM incluido facilitan pruebas rápidas de pipelines conversacionales.
- Investigación sobre cuantización FP4: el repositorio aporta métricas de divergencia KL, perplejidad y coincidencia top-1 frente a BF16, útil para estudiar el impacto de NVFP4 en modelos multimodales pequeños.
- Evaluación de modelos sin censura: adecuado para estudiar el efecto de eliminar restricciones de contenido sobre benchmarks estándar (MMLU, GSM8K, IFEval) frente al modelo base.
- Despliegue en equipos como NVIDIA DGX Spark: el autor documenta el arranque completo con vLLM 0.34.0 en este hardware.

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo BF16 (divergencia KL y coincidencia top-1 sobre 80 ventanas de WikiText-2, 35 de chat y 39 de held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| hletrd NVFP4 (W4A16) | 1,44 GB | 0,04506 | 0,05360 | 0,05465 | 0,05110 | 88,75 % | 6/7 (BF16 6/7) |

Perplejidad servida en vLLM en NVIDIA DGX Spark:

| Version | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| hletrd NVFP4 | solo pesos | 41,4 | 44,6 |
| BF16 | - | 38,7 | 43,4 |

Con activaciones de 4 bits además de los pesos, la perplejidad en DGX Spark sube a 50,0 y 51,6 respectivamente.

Capacidad frente al modelo base (evaluado en BF16 con `transformers`, plantilla `no_think`, decodificación greedy, `max_len=8192`, comparado con `kakaocorp/kanana-2-o-1.3b`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Exactitud | 54,09 % | 54,03 % | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02 % / 51,48 % | 14,40 % / 55,34 % | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29 % | 47,27 % | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36 % | 54,38 % | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08 % / 83,09 % | 73,75 % / 81,29 % | -3,33 / -1,80 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 1,44 GB; con espacio para KV cache y activaciones a 32.768 tokens, se recomienda al menos 8-16 GB según el lote y la longitud de secuencia.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor), GPUs con soporte de FP4 (Blackwell) para aprovechar la aceleración nativa; en hardware sin FP4 se ejecutará mediante emulación o kernels W4A16.
- Compatibilidad con GPU consumer: cabe en RTX 4090 (24 GB) y en GPUs de 8-16 GB si se reduce la longitud de contexto, siempre que el plugin de vLLM soporte la arquitectura.
- Opciones de despliegue: vLLM 0.34.0 con el plugin de Kakao incluido en la carpeta `vllm/` del repositorio (procedimiento documentado); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/kanana-2-o-1.3b-Uncensored-NVFP4 (este) | 1,3B | 32.768 | Kanana Open License | NVFP4 (compressed-tensors) | Hugging Face, vLLM |
| hletrd/kanana-2-o-1.3b-Uncensored | 1,3B | no disponible en la informacion | Kanana Open License | BF16 (safetensors) | Hugging Face |
| kakaocorp/kanana-2-o-1.3b | 1,3B | no disponible en la informacion | Kanana Open License | BF16 (safetensors) | Hugging Face |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: perplejidad en WikiText-2 de 41,4 frente a 38,7 en BF16 y coincidencia top-1 del 88,75 %.
- Con activaciones de 4 bits adicionales la perplejidad empeora notablemente (50,0 y 51,6), por lo que se recomienda usar solo pesos redondeados (W4A16).
- Requiere el plugin de vLLM de Kakao y `trust-remote-code`; no funciona con servidores estándar sin ese componente.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- La variante Uncensored reduce rechazos de contenido, lo que implica un riesgo mayor de generar contenido sensible; requiere filtros adicionales en producción.
- Riesgo de alucinación propio de un modelo de 1,3B; MMLU (54 %) y ARC-Challenge (48 %) indican capacidad de razonamiento limitada.
- Licencia Kanana Open License con términos específicos (LICENSE, AIHUB_DATASETS.md, NOTICE); conviene revisar las restricciones antes de uso comercial.
- El recuento de parámetros no está verificado según la propia tarjeta del modelo.
- El modelo base es un ajuste comunitario (hletrd), no una versión oficial de Kakao.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
