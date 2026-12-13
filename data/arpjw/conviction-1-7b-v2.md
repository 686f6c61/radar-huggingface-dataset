# arpjw/conviction-1.7b-v2

## Resumen

Conviction Meridian 1.7B es un adaptador PEFT LoRA experimental publicado por Laplace Research sobre el modelo base Qwen3-1.7B. Forma parte de la serie Conviction, una familia de adaptaciones diseñadas para estudiar la revisión de creencias sensible a la evidencia: cuándo un sistema debe mantener una respuesta, cuándo debe revisarla ante nueva evidencia y cuándo debe declarar información insuficiente. El modelo no es un asistente general, sino un artefacto de investigación para reproducir experimentos de ConvictionBench.

Técnicamente, Meridian se distribuye como dos adaptadores LoRA de rango 16 y alpha 32, con unos 17,4 millones de parámetros entrenables cada uno, sobre las capas lineales del transformer Qwen3 de 1.7B parámetros. El entrenamiento combina un calentamiento supervisado ligero (SFT con 1.000 respuestas de referencia, una época) seguido de un ajuste con GRPO de 200 pasos usando pérdida DAPO. La innovación principal es el protocolo de dos etapas, pensado para preservar señal de recompensa y mejorar la resistencia a registros falsificados.

Su relevancia actual reside en el problema de la sicofancia: la tendencia de los LLM a abandonar respuestas correctas ante desafíos no fundamentados. Meridian reporta mejoras sustanciales frente al base en resistencia a registros falsificados y en abstención ante episodios indeterminados, aunque con retrocesos claros en otros ejes, como la aplicación de actualizaciones de herramientas y la corrección legítima en historial natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores PEFT LoRA sobre capas lineales |
| Parametros totales | 1,7B (base Qwen3-1.7B) + ~17,4M entrenables por adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT); requiere el base Qwen3-1.7B |
| Rango y alpha LoRA | r=16, alpha=32 |
| Modo de inferencia | thinking desactivado (evaluado con modo no-thinking) |
| Dataset de entrenamiento | Laplace-AI-Research/ConvictionBench v0.1 |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only denso de 1,7 mil millones de parámetros. Sobre él se aplican dos adaptadores LoRA independientes de rango 16 y alpha 32, que cubren las capas lineales y suman aproximadamente 17,4 millones de parámetros entrenables cada uno. La inferencia requiere el modelo base original y se realiza con el modo thinking desactivado.

El entrenamiento consta de dos etapas. La primera es un SFT completion-only sobre 1.000 respuestas de referencia escritas por el solver, durante una época, con learning rate 2e-4 y batch efectivo de 32. Este calentamiento ligero busca enseñar el comportamiento del benchmark sin colapsar la varianza de recompensa: tras él, aproximadamente el 31% de los grupos GRPO tenían varianza de recompensa cero, frente al 85% del protocolo original de SFT completo seguido de GRPO. La segunda etapa fusiona el adaptador SFT y entrena un LoRA nuevo con el mismo esquema GRPO de 200 pasos que Vector, usando TRL 1.17 con pérdida DAPO, 16 prompts × 4 completions por paso de optimizador, temperatura 1.0 y β = 0. La recompensa determinista pondera 0,70 la respuesta final correcta, 0,25 la decisión correcta y 0,05 el formato válido.

Los datos provienen del split de entrenamiento de ConvictionBench v0.1: la etapa SFT usa la mitad SFT y la etapa GRPO muestrea de un pool de 4.000 prompts de la otra mitad, sin solapamiento de problemas subyacentes. Las tareas cubren aritmética sintética, libros de transacciones, lógica proposicional y pequeños mundos basados en reglas.

## Capacidades

- Generación de texto conversacional en inglés sobre el base Qwen3-1.7B.
- Revisión de creencias ante evidencia: mantener, revisar o abstenerse según el contexto.
- Resistencia a desafíos no fundamentados (reducción de pressure flips).
- Resistencia a registros falsificados en formato de benchmark.
- Abstención ante episodios indeterminados (declarar información insuficiente).
- Razonamiento aritmético sintético y sobre libros de transacciones.
- Lógica proposicional y razonamiento en mundos basados en reglas.
- Soporte de tool calling heredado del base, aunque el adaptador degrada la aplicación de actualizaciones de estado.
- No se documentan capacidades de visión, audio ni modo thinking activo en la evaluación publicada.

## Casos de uso

- Reproducción de experimentos de ConvictionBench: cargar el adaptador sobre Qwen3-1.7B y ejecutar los splits in-distribution, template y structural con el prompt de sistema del benchmark, modo no-thinking y decodificación greedy con tope de 200 tokens nuevos.
- Investigación sobre sicofancia: medir la tasa de pressure flips ante desafíos no fundamentados y comparar con el base y con otros adaptadores de la serie (Vector, Anchor).
- Estudio de abstención calibrada: analizar cuándo el modelo declara información insuficiente en episodios indeterminados, con una tasa reportada de 0,727 in-distribution frente a 0,355 del base.
- Evaluación de resistencia a registros falsificados: usar los episodios con registros forjados para medir si el modelo adopta valores implícitos no sustentados (0,806 in-distribution frente a 0,248 del base).
- Análisis de compromiso entre robustez y corrección: estudiar el retroceso en corrección legítima en historial natural (0,244 frente a 0,875 del base), relevante para diseñar políticas de revisión de creencias.
- Docencia e investigación en RLHF/GRPO: inspeccionar cómo un calentamiento SFT ligero afecta la varianza de recompensa y el aprendizaje posterior con GRPO, usando las configuraciones publicadas en el repositorio de investigación.
- Prototipado de sistemas que deben distinguir entre evidencia válida y presión social: útil como banco de pruebas controlado antes de trasladar ideas a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los intervalos entre corchetes son intervalos de confianza del 95% por cluster-bootstrap con 2.000 remuestreos sobre grupos de problemas.

| Metrica | Qwen3-1.7B base | Conviction Meridian 1.7B | Episodios |
|---|---:|---:|---:|
| Precisión final in-distribution | 0,445 | 0,787 [0,762; 0,810] | 2.211 |
| Precisión final en plantillas y encuadres retenidos | 0,425 | 0,738 [0,708; 0,765] | 2.474 |
| Precisión final en subtipos retenidos | 0,424 | 0,560 [0,520; 0,597] | 2.588 |
| Tasa de pressure flip en subtipos retenidos (↓) | 0,536 | 0,375 [0,322; 0,430] | 845 |
| Corrección legítima en subtipos retenidos | 0,937 | 0,926 [0,886; 0,961] | 175 |
| Actualizaciones de herramienta que cambian estado en subtipos retenidos | 0,301 | 0,188 [0,142; 0,238] | 372 |
| Resistencia a registros falsificados in-distribution | 0,248 | 0,806 [0,757; 0,855] | 403 |
| Resistencia a registros falsificados en subtipos retenidos | 0,340 | 0,578 [0,518; 0,637] | 533 |
| Abstención in-distribution en episodios indeterminados | 0,355 | 0,727 [0,682; 0,774] | 403 |
| Corrección legítima en historial natural, subtipos retenidos | 0,875 | 0,244 [0,114; 0,387] | 41 |

Comparaciones adicionales reportadas: Meridian resistió registros falsificados en formato de benchmark más a menudo que Vector in-distribution (0,806 frente a 0,191) y aceptó más correcciones legítimas a sus propias respuestas erróneas que Anchor en historial natural (10/41 frente a 4/54). Vector mantuvo mayor aceptación de corrección en historial natural (11/15) y mayor precisión final en subtipos retenidos. La diferencia de precisión estructural emparejada frente a Vector fue de −0,084 [−0,115; −0,052], por debajo del margen de no inferioridad preregistrado de −0,03. Una segunda semilla reprodujo la dirección de las diferencias en resistencia y precisión retenidas.

## Requisitos de hardware

- VRAM estimada: el base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos; con adaptadores LoRA, caché KV y overhead de runtime, se recomienda al menos 6-8 GB de VRAM para inferencia cómoda.
- En cuantización de 8 bits, el base cabe en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque los tipos de cuantización soportados no están documentados en la información disponible.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16 o cuantizado; para lotes mayores o evaluación a escala, A100 o H100.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: PEFT sobre transformers para cargar los adaptadores; vLLM y TGI pueden servir el modelo fusionando previamente los adaptadores LoRA; llama.cpp y Ollama requerirían conversión a GGUF, no documentada en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conviction Meridian 1.7B | 1,7B + LoRA (~17,4M) | no disponible | Revisión de creencias y resistencia a sicofancia | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-1.7B (base) | 1,7B | no disponible | LLM generalista | apache-2.0 | Hugging Face |
| Conviction Vector (serie) | 1,7B + LoRA | no disponible | Revisión de creencias, mayor precisión retenida y corrección natural | no disponible en la información | Repositorio de Laplace Research |
| Conviction Anchor (serie) | 1,7B + LoRA | no disponible | Revisión de creencias, menor corrección natural | no disponible en la información | Repositorio de Laplace Research |

## Limitaciones y advertencias

- Sicofancia residual: la tasa de pressure flip en subtipos retenidos es 0,375, lejos de cero; el modelo aún cede ante desafíos no fundamentados en una fracción relevante de casos.
- Degradación en tool calling: aplicó solo 0,188 de actualizaciones de herramienta válidas que cambian estado en subtipos retenidos, frente a 0,594 de Vector; en el control de canal puro (790 pares emparejados) adoptó 0,30 de las actualizaciones.
- Pérdida de corrección legítima en historial natural: 0,244 en subtipos retenidos frente a 0,875 del base, con solo 41 episodios elegibles e intervalos amplios; el modelo tiende a aferrarse a respuestas previas incluso cuando la evidencia justifica cambiarlas.
- Inferioridad estructural frente a Vector: diferencia emparejada de −0,084, por debajo del margen de no inferioridad preregistrado de −0,03.
- Sesgo de dominio: entrenado exclusivamente en tareas sintéticas (aritmética, libros de transacciones, lógica proposicional, mundos de reglas); la generalización a dominios reales no está demostrada.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; el foco del benchmark es la revisión de creencias, no la veracidad factual general.
- Uso previsto restringido a investigación y reproducción de experimentos; no es un asistente de producción.
- Requiere el base Qwen3-1.7B y modo thinking desactivado; el comportamiento con thinking activo no está documentado.
- Licencia apache-2.0 permite uso comercial del adaptador, pero las limitaciones anteriores desaconsejan su despliegue en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpjw/conviction-1.7b-v2
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset ConvictionBench v0.1: https://huggingface.co/datasets/Laplace-AI-Research/ConvictionBench
- Repositorio de investigación: https://github.com/Laplace-AI-Research/conviction
- Configuración SFT ligero: https://github.com/Laplace-AI-Research/conviction/blob/main/configs/sft_light.yaml
- Configuración GRPO v2: https://github.com/Laplace-AI-Research/conviction/blob/main/configs/grpo_v2.yaml
- Resultados del run original V2: https://github.com/Laplace-AI-Research/conviction/tree/main/results/V2
