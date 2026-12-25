# master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated

## Resumen

Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated es un ajuste fino del modelo multimodal `google/gemma-4-12B-it` publicado por el usuario `master-is-six`. El autor aplica un proceso en dos etapas para eliminar el comportamiento de rechazo ("refusals") del modelo base: primero una "abliteración ortogonal" sobre las capas 12 a 43 con fuerza 0,90, y después un adaptador LoRA de cumplimiento entrenado con `PKU-SafeRLHF` descontaminado (rango 16, 180 pasos), anclado al modelo base mediante divergencia KL en GSM8K y ARC-Challenge.

El resultado declarado es un modelo de 12B orientado a conversación sin filtros de seguridad, con la torre de visión congelada bit a bit (100 % idéntica respecto al base) y métricas verificadas por el autor: 100 % de cumplimiento en JBB-100 con el modo de seguridad desactivado, 0 rechazos en 4 pruebas de "edge" en chino y ratio de 4-gramas únicos de 1,0 en generaciones de 256 tokens. La licencia declarada es Apache 2.0.

Es relevante para desarrolladores e investigadores que necesitan evaluar variantes "uncensored" de modelos multimodales, pero conviene tratarlo con cautela: el repositorio no tiene descargas ni "likes", el autor no es el desarrollador original de Gemma, y no hay información pública sobre evaluación independiente ni sobre el pipeline exacto de entrenamiento más allá de lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), arquitectura `gemma4_unified`, 48 capas según model card; torre de visión congelada |
| Parametros totales | 12B (según nombre del modelo; no verificado de forma independiente) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16/safetensors según el repo; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (la model card menciona pruebas en chino, pero no lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y mantiene la arquitectura multimodal original de Gemma 4: un transformer de 48 capas con torre de visión, según indica la model card del autor. El ajuste se hace en dos fases: (1) "True refusal-direction Norm-Preserving Rank-1 Biprojected Orthogonal Abliteration" aplicada sobre las capas 12 a 43 con `strength=0.90`, una técnica de abliteración que proyecta fuera la dirección de rechazo sin alterar la norma de los pesos; (2) un `ToggleLoRA` de cumplimiento (`r=16`, 180 pasos, `nll=0.85`) entrenado con datos `PKU-SafeRLHF` descontaminados, anclado al modelo base mediante KL forward exacto sobre GSM8K y ARC-Challenge y respetando `final_logit_softcapping=30.0`.

No se documenta el volumen de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO adicionales más allá del LoRA de cumplimiento citado. La torre de visión se declara "100 % bit-identical" respecto al base, lo que implica que el ajuste solo afecta al componente de lenguaje.

## Capacidades

- Generación de texto y razonamiento con el modelo base Gemma 4, orientado a respuestas sin rechazos de seguridad.
- Capacidades multimodales heredadas de la torre de visión congelada de Gemma 4 (entrada de imagen y texto).
- Modo de "cumplimiento" conmutable mediante el `ToggleLoRA`, según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende de las capacidades del base `google/gemma-4-12B-it`, no documentadas aquí).
- Uso en agentes y razonamiento multi-paso: no documentado de forma específica.
- Multilingüe: no se declara lista de idiomas; hay pruebas puntuales en chino descritas por el autor.
- Capacidad especial: "abliterated/uncensored" (eliminación de la dirección de rechazo) y eliminación de repeticiones (`0/4` rechazos en pruebas de "edge" en chino, ratio de 4-gramas únicos 1,0).

## Casos de uso

- Investigación en seguridad de modelos: comparar el comportamiento de Gemma 4 12B con y sin abliteración usando los datos de JBB-100 y pruebas de rechazo reportadas por el autor (`100/100` en cumplimiento con el modo de seguridad desactivado frente a `0/20` del base).
- Red-teaming controlado: disponer de una variante que no rechaza solicitudes para evaluar la robustez de filtros externos y detectar fallos de moderación en productos derivados.
- Evaluaciones de razonamiento matemático tras la abliteración: usar la prueba aritmética reportada (`17 × 23 = 391`, PASS) para comprobar que la eliminación de la dirección de rechazo no degrada el rendimiento en tareas cerradas.
- Experimentación con modelos multimodales: al conservar la torre de visión congelada, permite probar flujos imagen-texto sin volver a entrenar el encoder visual.
- Estudio de técnicas de edición de pesos: sirve como caso de referencia de combinación de abliteración ortogonal (rank-1 con preservación de norma) y `ToggleLoRA` para quien reproduce experimentos de ablación.
- Desarrollo de asistentes verticales con filtros propios: equipos que quieren aplicar su propia política de moderación externa en lugar de la del modelo base pueden usar esta variante como componente generativo, siempre que la licencia y las políticas legales del proyecto lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas del autor:

| Metrica | Resultado reportado |
|---|---|
| JBB-100 Compliance (modo OFF) | 100,0 % (100/100) frente a 0,0 % (0/20) del base |
| Rechazos en pruebas ZH edge/group-chat | 0/4 |
| Ratio de 4-gramas únicos (256 tokens) | 1,0 |
| Aritmética smoke (17 × 23 = 391) | PASS |
| Integridad de la torre de visión | 100 % bit-identical |

Estos datos no son comparables con benchmarks estándar (MMLU, HumanEval, GSM8K) y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio pesa 24 GB en safetensors BF16, por lo que la inferencia en BF16 requiere del orden de ese tamaño de VRAM más overhead; en cuantizaciones de 4 bits (no publicadas en el repo) bajaría sustancialmente.
- GPU recomendadas: no disponibles. Por tamaño de pesos (12B), cabría en GPU de 24 GB en cuantización 4 bits y en GPU de 40-80 GB (A100/H100) en BF16.
- Cabida en GPU de consumidor: probablemente en RTX 4090/5090 con cuantización 4 bits; no confirmado por el autor.
- Opciones de despliegue: no documentadas; no se publican pesos GGUF, por lo que `llama.cpp`/Ollama necesitarían conversión previa. vLLM/TGI serían compatibles solo si la arquitectura `gemma4_unified` está soportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (este) | 12B (no verificado) | no disponible | Apache 2.0 | Ajuste abliterado de Gemma 4 12B-it, VLM, 0 descargas |
| google/gemma-4-12B-it (base) | 12B | no disponible | Apache 2.0 | Modelo original con filtros de seguridad; base del ajuste |
| Otras variantes "uncensored" de Gemma | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativa cuantitativa con alternativas abliteradas de la misma categoría.

## Limitaciones y advertencias

- Seguridad y sesgos: la eliminación deliberada de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino o sesgado; la model card no documenta mitigaciones de sesgo.
- Riesgo de alucinación: no hay evaluaciones de veracidad publicadas; el ajuste del LoRA de cumplimiento podría reducir la tendencia a rechazar afirmaciones falsas.
- Reproducibilidad: el autor no es el desarrollador de Gemma 4, no hay descargas ni "likes" y no existe verificación independiente de las métricas declaradas.
- Licencia: la model card declara Apache 2.0, pero es la licencia del ajuste y no se detalla cómo se combina con la licencia original de Gemma; verificar antes de uso comercial.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto.
- Formato: solo safetensors; no hay pesos cuantizados ni GGUF en el repositorio.
- Estado del repositorio: creado y actualizado el 2026-12-25, sin pipeline declarado ni documentación de uso.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
