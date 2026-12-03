# AtheerSky/Llama-ArabicSci-SFT-75M

## Resumen

Llama-ArabicSci-SFT-75M es un modelo de lenguaje de ~75 millones de parámetros desarrollado por AtheerSky, resultado de un ajuste supervisado (SFT) de parámetros completos sobre el modelo base AtheerSky/Llama-ArabicSci-70M. Su propósito es acotado y específico: actuar como asistente en árabe capaz de generar cuentos infantiles y explicar hechos científicos simplificados cuando se le solicita. No aspira a ser un modelo de propósito general, sino un experimento de adaptación de dominio sobre una arquitectura Llama muy compacta.

La arquitectura es un transformer tipo Llama con 18 capas, dimensión oculta de 512, 8 cabezas de atención, 4 cabezas KV (GQA) y un vocabulario de 8.194 tokens, lo que refleja un diseño deliberadamente ligero y orientado al árabe. El ajuste se realizó sobre 4.216 pares instrucción-respuesta en árabe derivados del dataset AtheerSky/ArabicSci_Story, con enmascaramiento de la pérdida sobre los tokens del prompt para que el modelo aprenda únicamente a generar respuestas.

Su relevancia radica en demostrar que un modelo de menos de 100M de parámetros puede seguir instrucciones básicas en árabe dentro de un dominio concreto tras un SFT breve (unos 8 minutos en una NVIDIA T4). Es útil como referencia para quienes exploran modelos pequeños, ajuste de dominio y despliegue en entornos con recursos muy limitados, no como alternativa a modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (18 capas, hidden size 512, 8 cabezas de atención, 4 cabezas KV, vocabulario 8.194) |
| Parametros totales | 74.999.296 (~75M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Árabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de AtheerSky/Llama-ArabicSci-70M, un transformer decoder-only con arquitectura Llama adaptada a un tamaño muy reducido: 18 capas, dimensión oculta 512, 8 cabezas de atención con 4 cabezas KV (atención con query grouping) y un vocabulario de 8.194 tokens ajustado al árabe. Sobre esta base se aplicó un SFT de parámetros completos con enmascaramiento de pérdida en los tokens del prompt (etiqueta -100), de modo que la función de pérdida se calcula estrictamente sobre los tokens de respuesta del asistente.

El dataset de ajuste contiene 4.216 pares instrucción-respuesta en árabe (3.916 de entrenamiento y 300 de validación) derivados de AtheerSky/ArabicSci_Story, con dos tipos de tarea: peticiones de generación de cuentos y preguntas de ciencia simplificada. El entrenamiento consistió en 366 actualizaciones del optimizador (3 épocas, lr=1e-4, schedule coseno, batch size 32), completado en aproximadamente 8 minutos en una NVIDIA T4. La plantilla de chat es `<bos><|user|>{prompt}<|assistant|>{response}<eos>`. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en árabe dentro de dos dominios concretos: cuentos infantiles y explicaciones científicas simplificadas.
- Seguimiento de instrucciones básicas gracias al SFT, diferenciando entre peticiones de historia y peticiones de hechos científicos.
- Generación de cuentos completos desde el inicio (el modelo base tendía a saltar directamente al final).
- Respuestas de preguntas y respuestas de ciencia en formato conversacional de un solo turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüismo limitado al árabe; no hay evidencia de capacidades en otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de cuentos infantiles en árabe: el modelo produce historias completas a partir de una petición breve, adecuado para prototipos de aplicaciones educativas infantiles con requisitos de cómputo mínimos.
- Explicaciones científicas simplificadas para niños: responde preguntas de ciencia en lenguaje sencillo, útil en asistentes educativos de bajo coste o entornos sin GPU.
- Pruebas de concepto de asistentes conversacionales en árabe: sirve para validar pipelines de chat (plantilla `<|user|>`/`<|assistant|>`) antes de migrar a modelos mayores.
- Experimentación académica con SFT de dominio: referencia reproducible para estudiar cómo un ajuste breve (8 minutos en T4) cambia el comportamiento de un modelo de ~75M.
- Despliegue en dispositivos con recursos muy limitados: al ocupar ~0,3 GB en safetensors, puede ejecutarse en CPU o GPU de gama baja para demos offline.
- Generación de contenido educativo en lote: producción masiva de cuentos cortos o fichas científicas simples para revisión humana posterior, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Validation loss (tokens de respuesta), antes de SFT | 2.950 |
| Validation loss (tokens de respuesta), tras SFT | 2.603 |
| Perplejidad en validación | 13.5 |
| Training loss final | 2.279 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,3 GB de pesos; en fp16/bf16: ~0,15 GB. Con overhead de activaciones y caché KV, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en una NVIDIA T4. Funciona también en RTX 4090, RTX 3060 o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas e integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el repo incluye la etiqueta endpoints_compatible) y, potencialmente, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, la inferencia en GPU es de milisegundos por token en la práctica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-ArabicSci-SFT-75M | ~75M | No disponible | Árabe | MIT | SFT de dominio sobre base de 70M; sin benchmarks públicos |
| Base: Llama-ArabicSci-70M | ~70M | No disponible | Árabe | No disponible | Modelo base sin SFT; peor seguimiento de instrucciones |
| Modelos árabes de mayor escala (p. ej. variantes de 1-7B) | 1B-7B | Variable | Árabe/multilingüe | Variable | Mayor capacidad general, pero requieren más cómputo; no comparables directamente por tamaño |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Capacidad muy limitada (~75M parámetros): puede recuperar un hecho científico general en lugar del término exacto solicitado en preguntas breves.
- Riesgo de alucinación alto en temas fuera de su dominio de entrenamiento (cuentos y ciencia simplificada).
- Contexto y idioma restringidos: solo árabe y sin longitud de contexto documentada; no apto para conversaciones multi-turno largas.
- Entrenado sobre un dataset pequeño (4.216 pares), lo que limita la diversidad y generalización de respuestas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre exactitud del contenido generado.
- No recomendado para producción crítica (educación infantil supervisada, información médica o científica rigurosa) sin revisión humana.
- No se documentan sesgos específicos, aunque al derivar de un corpus acotado puede reflejar sesgos del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtheerSky/Llama-ArabicSci-SFT-75M
- Modelo base: https://huggingface.co/AtheerSky/Llama-ArabicSci-70M
- Dataset de ajuste: https://huggingface.co/datasets/AtheerSky/ArabicSci_Story
