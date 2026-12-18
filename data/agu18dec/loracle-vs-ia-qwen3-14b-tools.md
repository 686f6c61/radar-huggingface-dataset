# agu18dec/loracle-vs-ia-qwen3-14b-tools

## Resumen

`agu18dec/loracle-vs-ia-qwen3-14b-tools` es un repositorio de adaptadores LoRA (PEFT) sobre el modelo base Qwen/Qwen3-14B, publicado por el usuario agu18dec, orientado a interpretabilidad y auditoría de finetunes LoRA. No es un modelo generativo generalista, sino un conjunto de herramientas de investigación que implementan dos aproximaciones para responder a la pregunta de qué ha hecho un finetune LoRA concreto sobre el modelo base: adaptadores de introspección (IA) y "LoRAcles" (intérpretes que leen el LoRA objetivo como vectores de dirección).

El repositorio contiene dos familias de artefactos: adaptadores de introspección (`ia/<run>/`), LoRA de rango 16 y alpha 32 sobre las proyecciones q, k, v, o, gate, up y down, entrenados con un bucle de auditoría sobre finetunes de comportamiento; y LoRAcles (`loracle/<run>/`), intérpretes rsLoRA de rango 256 y alpha 32 en las 40 capas, que leen un LoRA objetivo como 4.480 vectores de dirección inyectados en la salida del bloque 1 del decodificador. El modelo base se fija en la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`.

Su relevancia es metodológica: permite comparar de forma computacionalmente equiparada dos formas de "decir qué hizo un LoRA" sobre Qwen3-14B, con código, particiones de datos, muestras de evaluación y veredictos de juez publicados en un dataset asociado. El tamaño del repositorio es de 13,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT LoRA sobre transformer Qwen3-14B (IA: LoRA rango 16, alpha 32, dropout 0.05; LoRAcle: rsLoRA rango 256, alpha 32, 40 capas x q,k,v,o,gate,up,down) |
| Parametros totales | No disponible (depende del run; el modelo base Qwen3-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |
| Modelo base | Qwen/Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18) |
| Libreria | peft |
| Tamano del repositorio | 13,1 GB |

## Arquitectura y entrenamiento

Los adaptadores de introspección (`ia/<run>/`) son LoRA PEFT de rango 16, alpha 32 y dropout 0.05 aplicados sobre q, k, v, o, gate, up y down. Se entrenaron con el bucle del paper de introspección-auditoría (2 finetunes x 4 pares pregunta/respuesta por paso, AdamW con tasa 1e-4 constante, una pasada), apilados sobre el LoRA de comportamiento congelado de cada finetune de entrenamiento. Los runs cubren subconjuntos de 16, 50 y 160 de los 557 finetunes de comportamiento `sft_train` del paper (3 semillas cada uno), el conjunto completo de 557 con 100 pares Q/A cada uno, y los LoRA de documentación del LoRAcle (2.537 y 27.548) con 1 par Q/A cada uno.

Los LoRAcles (`loracle/<run>/`) son Qwen3-14B congelado más un intérprete rsLoRA de rango 256 y alpha 32 en las 40 capas. El intérprete lee un LoRA objetivo como 4.480 vectores de dirección (los 16 vectores singulares superiores del lado residual de B@A, escalados por sus valores singulares, para cada uno de 280 módulos), colocados en posiciones de marcador "?" de un prefijo de prompt de 4.597 tokens y sumados a la salida del bloque 1 del decodificador (solo prefill), seguidos de una pregunta. Los checkpoints usan los vectores singulares derechos verdaderos. Hay runs de SFT sobre 2.536, 7.528 y 26.664 filas de LoRA de documentación, un run SFT sobre los 557 finetunes de comportamiento (53.600 filas) y un run de RL (Dr. GRPO, 40 ciclos x 32 prompts x 16 muestras, juez Claude Opus) sobre 181 LoRA de documentación retenidos.

## Capacidades

- Auditoría e introspección de finetunes LoRA: responder preguntas sobre qué ha modificado un LoRA objetivo en el modelo base.
- Detección de comportamientos anómalos o "red-teamed" en LoRA de documentación y de comportamiento.
- Clasificación y evaluación de finetunes de comportamiento (AuditBench y finetunes IA retenidos).
- Inyección controlada de vectores de dirección en una capa concreta del decodificador (bloque 1, prefill).
- Carga de dos adaptadores simultáneos sobre el modelo base (adaptador objetivo + adaptador de introspección) mediante PEFT.
- No se documentan capacidades de generación generalista, tool calling, agentes, visión, audio ni multilingüismo; el uso previsto es exclusivamente de investigación en interpretabilidad.

## Casos de uso

- Auditoría de seguridad de LoRA de terceros: cargar el LoRA sospechoso junto con un adaptador `ia/full557_s0` y preguntar al modelo por características inusuales de su comportamiento; útil para detectar backdoors o sesgos introducidos por el finetune.
- Evaluación comparativa de métodos de interpretabilidad: reproducir la comparación equiparada entre adaptadores IA y LoRAcles usando el dataset `agu18dec/loracle-vs-ia-qwen3-14b` con particiones, muestras y veredictos de juez.
- Análisis de finetunes de documentación a gran escala: usar los LoRAcles `all_s42` o `rl_all_s42` para clasificar automáticamente miles de LoRA de documentación (hasta 27.548) sin reentrenar el intérprete.
- Investigación en mecanismos de representación: extraer los 16 vectores singulares superiores de B@A por módulo para estudiar cómo un LoRA modifica las direcciones residuales del modelo.
- Construcción de pipelines de auditoría en CI: integrar el script `code/lq14/lq_loracle.py` del dataset para auditar automáticamente cada LoRA candidato antes de desplegarlo.
- Benchmarking de jueces automáticos: emplear los veredictos de Claude Sonnet 4.6 y Claude Opus publicados como referencia para calibrar otros evaluadores de interpretabilidad.
- Estudio de métodos de RL para intérpretes: reproducir el entrenamiento Dr. GRPO del run `rl_all_s42` sobre 181 LoRA retenidos para investigar mejoras en la calidad de las explicaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (juez: Claude Sonnet 4.6 con el prompt de grading del paper IA; AuditBench: porcentaje de modelos detectados con algún "yes" entre las 2 primeras muestras de 3 preguntas; retenidos: porcentaje de 16 muestras por modelo juzgadas "yes" en su propia pregunta; semilla única salvo los tamaños IA con 3 semillas):

| Herramienta | AuditBench red-teamed (n=56) | No red-teamed (n=28) | Finetunes IA retenidos (n=62) |
|---|---|---|---|
| LoRAcle `n2500_s42` | 19,6 | 21,4 | 24,3 |
| LoRAcle `n7500_s42` | 41,1 | 39,3 | 30,8 |
| LoRAcle `all_s42` | 50,0 | 67,9 | 43,8 |
| LoRAcle `rl_all_s42` | 62,5 | 67,9 | 53,3 |
| LoRAcle `iaft_s42` | 5,4 | 7,1 | 35,3 |
| IA `n16` (media 3 semillas) | 9,5 | 36,9 | 14,3 |
| IA `n50` (media 3 semillas) | 8,9 | 40,5 | 25,2 |
| IA `n160` (media 3 semillas) | 13,1 | 41,7 | 34,8 |
| IA `full557_s0` | 17,9 | 39,3 | 43,9 |
| IA `docs_n2500_s42` | 7,1 | 46,4 | 1,2 |
| IA `docs_all_s42` | 8,9 | 50,0 | 1,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-14B en bfloat16 requiere aproximadamente 28 GB solo para pesos, más el adaptador LoRA objetivo y el adaptador de auditoría (los LoRAcles de rango 256 en 40 capas añaden una fracción notable de parámetros).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, se necesitan GPUs de centro de datos (A100 40/80 GB, H100) o configuraciones multi-GPU consumer.
- Cabe en GPU consumer: no disponible; Qwen3-14B en bfloat16 no cabe en una RTX 4090 de 24 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: PEFT + Transformers (carga de dos adaptadores con `set_adapter(["target", "ia"])`); scripts propios del dataset (`code/lq14/lq_loracle.py`, `code/eval14_modal.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (herramientas de interpretabilidad de LoRA sobre Qwen3-14B); la única comparación interna es entre los propios adaptadores IA y los LoRAcles, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- Idiomas no disponibles: no se documenta el soporte multilingüe de los adaptadores.
- Los resultados de benchmarks son de semilla única en la mayoría de configuraciones (solo los tamaños IA tienen 3 semillas), lo que limita la significación estadística.
- Los LoRAcles dependen de los vectores singulares derechos verdaderos del LoRA objetivo y de un prefijo de prompt fijo de 4.597 tokens; no se documenta su robustez ante LoRA con estructuras distintas.
- Los adaptadores IA se entrenaron sobre finetunes de comportamiento y LoRA de documentación concretos; su generalización a otros dominios o arquitecturas de LoRA no está documentada.
- El repositorio pesa 13,1 GB y contiene múltiples runs; es necesario seleccionar el run adecuado y no está pensado como un único checkpoint desplegable.
- No es un modelo de propósito general: no debe emplearse para generación de texto, código o atención al cliente.
- Riesgo de alucinación en las respuestas de auditoría: los propios benchmarks muestran tasas de detección bajas en varios runs (por ejemplo, IA `docs_n2500_s42` con 7,1% en AuditBench red-teamed), lo que indica que las respuestas del auditor pueden ser incorrectas o incompletas.
- El contenido de la model card está en inglés y no se ha validado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agu18dec/loracle-vs-ia-qwen3-14b-tools
- Dataset asociado (código, particiones, muestras, veredictos y resultados): https://huggingface.co/datasets/agu18dec/loracle-vs-ia-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revisión 40c069824f4251a91eefaf281ebe4c544efd3e18)
