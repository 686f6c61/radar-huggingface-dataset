# canoz3/eristem-history-coach-14b-v52-sft

## Resumen

ErişSTEM History Coach 14B v5.2-SFT es un ajuste fino (LoRA/DoRA sobre Qwen3-14B) desarrollado por el usuario canoz3, orientado a la tutoría de historia en turco con enfoque socrático y de explicación directa basada en evidencia. El modelo está pensado para la plataforma ErişSTEM, una iniciativa de aprendizaje con interfaz de voz (texto a voz, TTS) dirigida a estudiantes con discapacidad visual que se preparan para el examen YKS de Turquía.

El modelo se construye sobre la base Qwen/Qwen3-14B (Apache-2.0) mediante BF16 DoRA + rsLoRA con un adaptador PEFT que representan un 0,447 % de parámetros entrenables. Está diseñado para generar respuestas en turco natural, limpias, de 3 a 5 frases, sin Markdown ni listas, aptas para lectura por TTS, manteniendo un bloque interno de verificación con etiquetas think antes de responder.

Su relevancia radica en el enfoque de "contrato de evidencia": cuando el modelo no encuentra la noción solicitada en las fuentes proporcionadas, lo declara honestamente en lugar de inventar, lo que se ha medido con una tasa declarada de alucinación no fundamentada del 0,0 % sobre un conjunto de test cerrado de 108 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con adaptador PEFT DoRA + rsLoRA |
| Parametros totales | 14B (modelo base); adaptador: 0,447 % de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración de inferencia recomendada (llama.cpp); max_length de entrenamiento 3072 |
| Tipos de cuantizacion | GGUF Q8_0; adaptador PEFT en BF16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF (Q8_0), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.000 millones de parámetros con bloque de razonamiento nativo (etiquetas think). Sobre él se aplica un adaptador DoRA + rsLoRA con r=16, alpha=32, 7 proyecciones, entrenado en BF16 sobre una NVIDIA A100-SXM4-40GB con 34,85 GB de VRAM. El esquema de entrenamiento tiene 2 épocas, learning rate 1,2e-5, longitud máxima 3072 y pérdida de tipo last-assistant-only, es decir, se optimiza únicamente la respuesta del asistente, permitiendo desenrollado por turno sin acumulación de contradicciones entre turnos.

El conjunto de entrenamiento consta de 92 preguntas únicas que producen 483 ejemplos SFT y 69 de validación, con 0 % de solapamiento con el conjunto de test cerrado. El modelo final alcanzó un eval_loss de 1,0638 y fue seleccionado frente a la variante alternativa v5.2-SimPO (margin=+1,125) porque esta última endurecía en exceso las explicaciones directas y filtraba porciones del bloque think en el texto de salida (1/36 en revisión manual). La innovación técnica destacada es el uso de bloque think nativo para verificación en primera persona antes de la respuesta, junto con la directiva de honestidad sobre evidencia ausente.

## Capacidades

- Generación de texto en turco para tutoría educativa de historia, con dos modos: guía socrática cuando la solución está oculta y explicación directa cuando está revelada.
- Razonamiento con etiquetas think para verificación de evidencia interna antes de responder.
- Detección de nociones ausentes en la fuente proporcionada: declara la falta de evidencia en lugar de inventar.
- Salida en prosa de 3 a 5 frases adecuada para TTS, sin Markdown ni listas.
- Adecuado para estudiantes ciegos o con baja visión: tono natural, coherente, sin sobrecarga visual.
- Compatible con function calling/agentes: no disponible de forma explícita (etiqueta endpoints_compatible pero sin detalles de herramientas).
- Capacidades multilingües: solo turco, según idioma declarado.
- Compatible con despliegue vía llama.cpp y transformers+peft; no se documenta soporte de visión ni audio.

## Casos de uso

- Tutoría de historia para estudiantes con discapacidad visual: el modelo produce prosa limpia y natural de 3 a 5 frases, lista para ser leída por un motor TTS, permitiendo una experiencia de aprendizaje accesible por voz sin necesidad de lectura en pantalla.
- Preparación del examen YKS: en modo socrático, el modelo da pistas que guían el razonamiento del estudiante sin revelar la respuesta, adecuado para sesiones de práctica con feedback dirigido.
- Explicación post-error: cuando el estudiante activa la solución, el modelo cambia a modo de explicación directa y justifica la respuesta usando solo concretos de la fuente proporcionada, evitando invenciones.
- Integración en plataformas educativas con API compatible con endpoints: el modelo puede servirse vía llama-server para integrarse en aplicaciones web o móviles de aprendizaje como backend de texto.
- Investigación de educación socrática asistida por IA: el contrato de evidencia y la métrica de alucinación no fundamentada (0,0 %) lo hacen útil para experimentos sobre fidelidad de razonamiento en modelos de razonamiento guiado.
- Generación de material de estudio con verificación de fuentes: investigadores pueden usar el modelo para redactar borradores de explicación contrastada contra un pasaje dado, con la garantía de declarar nociones faltantes en lugar de elaborar información no disponible.
- Prototipado de asistentes conversacionales con modo think: los desarrolladores pueden usar los scripts de inferencia (inference_transformers.py, inference_llama_cpp.py) como plantilla para asistentes holandeses con modo de razonamiento interno que ha de separarse del texto mostrado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test cerrado ErişSTEM (0 % de solapamiento con train/dev):

| Metrica | Valor |
|---|---|
| Guarded Contract Pass Rate (SocraGate + Self-Repair) | 0,8056 (80,56 %) |
| Ungrounded Hallucination Rate | 0,0 (0 %) |
| Lexical Diversity (Distinct-2) | 0,8488 |

En la tabla comparativa del model card interno, la variante 14B v5.2-SFT (Q8_0 + SocraGate) se compara con otras variantes del propio autor: 14B v2-SimPO (96,30 % de tasa de contrato pero 11,11 % de alucinación), 14B v3 (75,00 % de tasa y 0 % de alucinación) y 14B v4 (58,33 % de tasa). En cuanto a latencia sobre nivel L4 la latencia mediana de generación total es 13,9 s con TTFT p50 = 1,53 s.

Los resultados mostrados corresponden a declaraciones del autor y no están verificados de forma independiente.

## Requisitos de hardware

- Inferencia en Q8_0 GGUF: aproximadamente 15 a 16 GB de peso en memoria; el autor muestra un despliegue de referencia con Q8_0 GGUF sobre GPU de 24 GB.
- Inferencia en BF16 con el modelo base y adaptador: aproximadamente 28 a 30 GB de VRAM, apta para A100-40GB, H100, RTX A6000 o GPUs con 40 GB o más.
- Cabida en GPU de consumo: en Q8_0 encaja en GPUs de 24 GB (RTX 4090, RTX 3090, A5000) con contexto de 4096; en cuantizaciones menores (no publicadas) podría caber en 16 GB, aunque no está documentado.
- Opciones de despliegue: llama.cpp (llama-server con --reasoning-format none), Modelfile incluido, transformers + peft con el subdirectorio sft_adapter. No se documentan vLLM ni TGI.
- Latencia declarada sobre L4: TTFT p50 = 1,53 s y latencia mediana total 13,9 s (incluye el bloque de razonamiento interno).
- Configuración recomendada de muestreo: temperature=0,6, top_p=0,95, top_k=20, repeat_penalty=1,0 (temperature=0 provoca bucles).
- Nota: el recuento de parámetros no verificado del repositorio no debe usarse para inferir tamaño de pesos ni VRAM; el repositorio ocupa 16,0 GB y contiene adaptadores más pesos GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ErişSTEM History Coach 14B v5.2-SFT | 14B base + adaptador DoRA/rsLoRA | 4096 (inferencia recomendada) | 80,56 % contract pass rate; 0 % alucinación no fundamentada; D2 0,8488 | Apache-2.0 | Hugging Face (PEFT, GGUF) |
| Qwen/Qwen3-14B (base) | 14B | 32k (según ficha oficial) | No disponible en la información | Apache-2.0 | Hugging Face |
| 14B v2-SimPO (variante del autor) | 14B | No disponible | 96,30 % contract pass rate; 11,11 % alucinación | No disponible | No disponible |
| 14B v3 / v4 (variantes del autor) | 14B | No disponible | 75 % y 58,33 % contract pass rate; 0 % alucinación | No disponible | No disponible |

No se dispone de comparativas externas frente a modelos de tutoría educativa similares.

## Limitaciones y advertencias

- El efecto de la fuga semántica en modo socrático es significativo: 16/108 casos acercaron demasiado la respuesta al alumno, según análisis del autor; se recomienda validar el diseño de pistas antes de producción.
- Sesgo de dominio: solo se entrenó para historia en turco; su uso fuera de ese ámbito no está evaluado y puede degradar.
- Riesgo de alucinación: el autor reporta 0 % no fundamentada en test cerrado, pero el modelo es un adaptador PEFT sobre Qwen3-14B; la cobertura de dominios es limitada (92 preguntas únicas de entrenamiento) y la robustez fuera de distribución no está validada.
- Idioma: no soporta otros idiomas de acuerdo con la ficha (solo tr).
- Licencia: Apache-2.0 para el repositorio; el modelo base Qwen3-14B también es Apache-2.0, pero la ejecución en dominios comerciales debe verificar las condiciones del modelo base.
- Dependencia crítica del bloque think: si no se separa del texto mostrado por el TTS/interfaz puede filtrarse al usuario final (el autor recomienda prompt_contract.py para eliminarlo y --reasoning-format none en llama-server).
- Muestreo delicado: temperature=0 provoca bucles; es necesario ajustar temperature=0,6 y otros parámetros para evitar degradaciones.
- Latencia: el bloque think incrementa la latencia total (~13,9 s p50 en L4), lo que puede ser problemático para una experiencia de voz en tiempo real.
- Teléfono público de benchmarks: las métricas provienen del propio autor y no están verificadas de forma independiente.
- Revisión manual limitada: los 36 casos inspeccionados manualmente lo fueron por el propio desarrollador, no por un revisor externo.

## Enlaces

- Modelo: https://huggingface.co/canoz3/eristem-history-coach-14b-v52-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- No se han encontrado otros enlaces (paper, blog, repo, demo) en la información disponible.
