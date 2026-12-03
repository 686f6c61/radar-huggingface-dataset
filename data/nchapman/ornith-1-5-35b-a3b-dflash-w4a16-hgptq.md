# nchapman/Ornith-1.5-35B-A3B-DFlash-W4A16-HGPTQ

## Resumen

Ornith-1.5-35B-A3B-DFlash-W4A16-HGPTQ es la version cuantizada a 4 bits del borrador especulativo (draft model) DFlash del modelo Ornith-1.5-35B-A3B, publicado por el usuario nchapman. No se trata de un modelo generativo autonomo, sino de un componente auxiliar de decodificacion especulativa: un drafter de difusion por bloques con 6 capas que propone 15 tokens futuros en paralelo (block_size=16) en lugar de uno a uno, lo que acelera la generacion del modelo principal. El modelo base fue desarrollado por ornith-ai y esta publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion agresiva aplicada a un componente critico de latencia: la cuantizacion W4A16 con rotacion Hadamard y GPTQ reduce el peso del drafter de 0,72 GiB en BF16 a 0,21 GiB, un 3,48x menos de VRAM, manteniendo una fidelidad alta respecto al drafter original de 16 bits. Esto permite desplegar el par completo (modelo principal cuantizado mas drafter) en GPUs de 16 GB, un escenario antes inviable.

El repositorio contiene 419.460.608 parametros reales segun safetensors y ocupa 0,2 GB. La arquitectura subyacente es un transformer de difusion por bloques (block-diffusion) con atencion paralela, disenado especificamente como draft model para el modelo Qwen3-based Ornith-1.5-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion por bloques (block-diffusion), 6 capas, drafter especulativo paralelo con block_size=16 |
| Parametros totales | 419.460.608 (segun safetensors) |
| Parametros activos | no disponible (no es MoE; el modelo base si es A3B, pero este drafter no) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con GPTQ y rotacion Hadamard; capa `fc` en W8_g64 sin rotar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en difusion por bloques paralela. Consta de 6 capas transformer y opera con un tamano de bloque de 16: en lugar de generar un token por paso, propone 15 tokens candidatos simultaneamente, que el modelo principal verifica. Esta aproximacion reduce el numero de pasos de decodificacion necesarios y, por tanto, la latencia de generacion. El modelo base DFlash fue entrenado por ornith-ai; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion: las 42 proyecciones transformer usan W4_g64 con GPTQ de tipo Cholesky rotado por Hadamard (actorder="static"), mientras que la capa `fc` se mantiene en W8_g64 sin rotar. La rotacion Hadamard reduce los valores atipicos (outliers) en los pesos, mejorando la calidad de la cuantizacion a 4 bits. El resultado es un drafter que preserva 0,9814 de similitud coseno en el estado oculto, 0,0341 de KL en los logits del draft, 82,71% de acuerdo top-1 y 89,86% de recall en candidatos top-16, medido sobre 960 posiciones de draft reservadas, en comparacion con el drafter de 16 bits.

## Capacidades

- Generacion de tokens candidatos en paralelo para decodificacion especulativa (15 tokens por bloque de 16).
- Aceleracion de la inferencia del modelo principal Ornith-1.5-35B-A3B mediante verificacion de propuestas.
- Integracion directa con el runtime warp34 mediante el flag `--draft-model`.
- Compatibilidad con checkpoints principales de Ornith-1.5-35B-A3B (incluyendo las versiones cuantizadas W4A16 y W2.6A16 del mismo autor).
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles (dependen del modelo principal, no del drafter).

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el par Ornith-1.5-35B-A3B-W4A16-HGPTQ mas este drafter en warp34 para reducir la latencia por token generado en servicios de generacion de texto, aprovechando la propuesta paralela de 15 tokens.
- Despliegue en GPUs de 16 GB: el drafter ocupa solo 0,21 GiB, lo que deja margen para el modelo principal cuantizado en el mismo dispositivo; util para estaciones de trabajo con RTX 4090 o similares.
- Servicios de chat interactivo: la reduccion de latencia por token mejora la experiencia en conversaciones multi-turno donde el tiempo hasta el primer token y el throughput sostenido son criticos.
- Evaluacion de tecnicas de cuantizacion: el repositorio y el laboratorio warp34-quant-lab sirven como referencia reproducible para estudiar el impacto de W4A16 con rotacion Hadamard en drafters especulativos.
- Investigacion en decodificacion especulativa: permite experimentar con difusion por bloques y verificacion paralela sin necesidad de entrenar un drafter desde cero.
- Pipelines de generacion por lotes (batch): el ahorro de memoria y ancho de banda (3,5x menos en el drafter) permite aumentar el tamano de lote o el numero de secuencias concurrentes en el mismo hardware.
- Prototipado de asistentes de codigo o documentacion: cualquier flujo que use el modelo principal se beneficia del drafter sin cambios en la logica de aplicacion, solo configurando `--draft-model`.

## Benchmarks y rendimiento

| Metrica | Valor (frente al drafter de 16 bits) |
|---|---|
| Similitud coseno del estado oculto | 0,9814 |
| KL de los logits del draft | 0,0341 |
| Acuerdo top-1 | 82,71% |
| Recall de candidatos top-16 | 89,86% |
| Posiciones de draft evaluadas | 960 |
| Reduccion de VRAM | 3,48x (0,21 GiB vs 0,72 GiB en BF16) |
| Ahorro de VRAM | ~525 MiB |
| Reduccion de ancho de banda del draft | ~3,5x |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un componente auxiliar y no un generador autonomo.

## Requisitos de hardware

- VRAM estimada para el drafter: 0,21 GiB en W4A16 (frente a 0,72 GiB en BF16).
- VRAM total del sistema: el drafter debe convivir con el modelo principal; con Ornith-1.5-35B-A3B-W2.6A16 el conjunto cabe en GPUs de 16 GB.
- GPU recomendadas: RTX 4090 (16 GB o mas) para el conjunto con el modelo principal cuantizado; A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs con 16 GB o mas, siempre que el modelo principal use cuantizacion agresiva (W2.6 o W4).
- Opciones de despliegue: runtime warp34 (soporte nativo mediante `--draft-model`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o tokens por segundo; solo la mejora relativa de memoria y ancho de banda del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-DFlash-W4A16-HGPTQ (este) | 419 M | no disponible | W4A16 + Hadamard GPTQ | apache-2.0 | Hugging Face, runtime warp34 |
| Ornith-1.5-35B-A3B-DFlash (BF16) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| Ornith-1.5-35B-A3B-W4A16-HGPTQ (modelo principal) | 35B (A3B) | no disponible | W4A16 | apache-2.0 | Hugging Face |
| Ornith-1.5-35B-A3B-W2.6A16-HGPTQ-RCO (modelo principal) | 35B (A3B) | no disponible | W2.6A16 | apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros drafters especulativos comparables (EAGLE, Medusa, etc.) en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo principal Ornith-1.5-35B-A3B y un runtime compatible (warp34) para funcionar; no genera texto por si mismo.
- Dependencia de runtime: la model card indica que esta construido y optimizado para warp34; otros motores de inferencia pueden no soportar la arquitectura de difusion por bloques ni el formato compressed-tensors empleado.
- Fidelidad no perfecta: aunque alta, la cuantizacion introduce desviaciones (0,9814 de similitud coseno, 82,71% de acuerdo top-1) que pueden reducir la tasa de aceptacion de tokens y, con ello, la aceleracion efectiva frente al drafter de 16 bits.
- Idiomas no especificados: la cobertura linguistica depende del modelo principal y no se documenta para el drafter.
- Riesgo de alucinacion: inherente al modelo principal; el drafter solo propone candidatos que el modelo principal verifica, por lo que no introduce contenido nuevo por si mismo, pero una mala verificacion podria propagar errores.
- Uso comercial: permitido bajo Apache 2.0, sin restricciones adicionales indicadas, aunque conviene revisar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B.
- Madurez: el repositorio tiene 40 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa; conviene evaluar en el propio entorno antes de usarlo en produccion.
- Sin datos de benchmarks de tareas ni de latencia absoluta, lo que limita la comparacion objetiva con otras soluciones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nchapman/Ornith-1.5-35B-A3B-DFlash-W4A16-HGPTQ
- Modelo base DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Modelo base principal: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo principal cuantizado W4A16: https://huggingface.co/nchapman/Ornith-1.5-35B-A3B-W4A16-HGPTQ
- Modelo principal cuantizado W2.6A16: https://huggingface.co/nchapman/Ornith-1.5-35B-A3B-W2.6A16-HGPTQ-RCO
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (referenciado en la model card, dentro del repositorio de Hugging Face)
