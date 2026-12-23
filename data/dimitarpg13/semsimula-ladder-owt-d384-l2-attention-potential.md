# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-owt-d384-l2-attention-potential` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. Se trata de un brazo concreto de una escalera de ablación de mecanismos (mechanism ladder) entrenada sobre OpenWebText con 532.480.000 tokens por brazo, dimensión d=384 y L=2 capas, con el objetivo de aislar el efecto de componentes arquitectónicos individuales mediante comparación controlada.

El modelo pertenece a la Generación 2 de la colección y está marcado explícitamente por su autor como superado (superseded) y conservado como control emparejado. Su particularidad es que sustituye el bloque de atención transformer por un campo de intercambio (exchange field) formulado como potencial escalar, de modo que la fuerza resultante es un gradiente, mientras que el canal inverso (reverse channel) sigue activo y no es gradiente de nada, por lo que el modelo en conjunto permanece no conservativo.

Es relevante ahora únicamente como referencia metodológica: el autor ha documentado que la convención de fuentes desconectadas (detached sources) empleada en esta generación provocó "gradient starvation", y que el mismo brazo con gradientes vivos baja de 80,90 a 61,11 de perplejidad. La licencia es CC-BY-4.0 y el pipeline declarado es text-generation en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; Fock-PARFLM con campo de intercambio como potencial escalar (conservative attention) y reverse channel activo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible (evaluado con block 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (libreria pytorch; tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM (Fock-space Parallel Register FLM) que prescinde del bloque de atención transformer. En su lugar utiliza un campo de intercambio ruteado por ξ que, en este brazo concreto, entra como potencial escalar, de forma que su fuerza es un gradiente. El reverse channel permanece activo y no deriva de ningún potencial, por lo que el sistema completo no es conservativo. La arquitectura incluye registros virtuales (virtual registers) y un espacio de Fock como formalismo de estado.

El entrenamiento se realizó sobre Skylion007/openwebtext con exactamente 532.480.000 tokens por brazo (32.500 pasos × 32 × 512), mismo corpus, tokenizador y lotes de validación para todos los brazos de la escalera. Un detalle crítico: todos los modelos de esta generación se entrenaron con las fuentes de Vφ y ξ desconectadas (detached), lo que mantiene causal cada fuerza pero impide que el gradiente de la pérdida llegue a tokens anteriores a través de esos canales. El autor documenta que esto produce "gradient starvation" y retira las lecturas anteriores de las diferencias de perplejidad como precio del mecanismo de Fock o de la conservatividad. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo de investigación.
- Modelo de lenguaje de escala pequeña (d=384, L=2) orientado a estudios de ablación de mecanismos, no a uso general.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés.
- No se declaran capacidades especiales de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de ablación controlada: el modelo sirve como brazo de control emparejado para medir el efecto de convertir el campo de intercambio en un potencial escalar, comparando su perplejidad (80,90) con la del brazo con campo de intercambio no conservativo (63,51) bajo idéntico presupuesto de tokens.
- Reproducción de experimentos de física informada en modelos de lenguaje: investigadores en energy-based models y mecánica lagrangiana pueden reutilizar el código y los pesos para validar formalismos de espacio de Fock aplicados a secuencias.
- Diagnóstico de gradient starvation: el modelo es un caso documentado de cómo la desconexión de fuentes degrada el aprendizaje; útil para diseñar experimentos sobre flujo de gradiente en arquitecturas no transformer.
- Docencia e investigación sobre arquitecturas alternativas: permite ilustrar en un caso real y con números publicados por qué la eliminación del bloque de atención tiene un coste medible en perplejidad.
- Punto de partida para fine-tuning experimental: con licencia CC-BY-4.0 y pesos en PyTorch, se puede partir de este brazo para probar variantes con gradientes vivos, tal como hizo el autor en la Generación 3.
- Referencia de comparación en revisiones de literatura: sirve como cita cuantitativa (PPL 80,9 en validación de OpenWebText a block 512) frente a la línea base GPT-2 emparejada (49,81).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor | Nota |
|---|---|---:|---|
| Perplexity (validacion, block 512, settled) | OpenWebText (split validation) | 80,90 | Media de las tres ultimas evaluaciones de 500 pasos a block 512; verified: false |

Comparativa interna de la escalera de ablación (mismo presupuesto de 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL settled | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 emparejado (baseline) | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, exchange field on | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, exchange field as a potential (este modelo) | parte no conservativa del campo de intercambio | 80,90 | 1,624× |
| Fock-PARFLM, no exchange field | el campo de intercambio | 66,98 | 1,345× |
| Conservative-only (Fock off) | el mecanismo de Fock | 87,93 | 1,765× |

Brechas medidas: baseline GPT-2 → exchange field on, +13,70 PPL (+27,5%); exchange field on → potential, +17,39 PPL (+27,4%), lectura retirada por el autor; exchange field on → no exchange, +3,47 PPL (+5,5%); no exchange → potential, +13,92 PPL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con d=384, L=2 y un repositorio de 0,6 GB, la inferencia en fp32 debería caber holgadamente en cualquier GPU consumer, aunque el dato no está publicado.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del repositorio (0,6 GB).
- Opciones de despliegue: no se documentan; la librería declarada es PyTorch y la arquitectura es no transformer, por lo que vLLM, llama.cpp, Ollama y TGI no son compatibles sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (block 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-attention-potential | no disponible (d=384, L=2) | no disponible | 80,90 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | no disponible | 63,51 | no disponible en la informacion | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible (d=384, L=2) | no disponible | 66,98 | no disponible en la informacion | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible (d=384, L=2) | no disponible | 49,81 | no disponible en la informacion | Hugging Face |

Los modelos comparables son los otros brazos de la misma escalera, que comparten corpus, tokenizador, presupuesto de tokens y lotes de validación.

## Limitaciones y advertencias

- Modelo superado (Generation 2 of 3): el autor lo conserva como control emparejado y recomienda la colección Gen 3 con gradientes vivos.
- Las lecturas de las diferencias de perplejidad como precio del mecanismo de Fock o de la conservatividad están retiradas por el propio autor debido al problema de gradient starvation.
- Riesgo de alucinación y calidad de generación: con PPL 80,90 en OpenWebText y solo 2 capas, la calidad esperable es baja; no es apto para producción.
- Solo inglés; sin soporte multilingüe declarado.
- Longitud de contexto no especificada; las evaluaciones se hicieron a block 512.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y el autor no ofrece garantías.
- Arquitectura no transformer sin bloque de atención: no es compatible con los runtimes estándar de inferencia (vLLM, llama.cpp, Ollama, TGI) sin trabajo de adaptación.
- Los resultados de benchmarks están marcados como no verificados (verified: false).

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo con gradientes vivos (gradient-path probe): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo con todos los caminos vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo no-exchange con gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo conservative-only: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo conservative-only con gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo exchange field on: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre gradient starvation: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
