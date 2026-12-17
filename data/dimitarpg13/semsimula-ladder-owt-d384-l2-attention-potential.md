# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto SemSimula. Se trata de un brazo concreto de una "escalera de mecanismos" (mechanism ladder) de cinco modelos entrenados con exactamente el mismo presupuesto de tokens (532.480.000) sobre OpenWebText, con dimensión d=384 y L=2 capas, que difieren entre sí en un único mecanismo para aislar su contribución por construcción. El modelo pertenece a la familia Fock-PARFLM, una arquitectura no transformer y sin atención clásica basada en mecánica lagrangiana, campos de intercambio y potenciales escalares (energy-based, physics-informed).

En concreto, este brazo elimina la parte no conservativa del campo de intercambio: la atención enrutada por ξ entra como potencial escalar, de modo que su fuerza es un gradiente. El canal inverso (reverse channel) sigue activo y no es el gradiente de nada, por lo que el modelo en su conjunto permanece no conservativo. Su perplexity de validación asentada en OpenWebText (bloque 512) es 80,9, frente a 49,81 del GPT-2 emparejado como referencia.

Es relevante ahora por dos motivos: primero, como control emparejado pre-registrado en un estudio de ablación de mecanismos; segundo, porque el autor ha documentado que la convención de entrenamiento con fuentes desacopladas (detached) infravaloraba gravemente estos modelos. Al reentrenar con gradientes vivos a través de esas rutas, este mismo brazo pasa de 80,90 a 61,11 de perplexity. La generación 2 queda por tanto superada y se conserva como control emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no transformer, attention-free); campo de intercambio como potencial escalar, mecanica lagrangiana, energy-based model |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (libreria: pytorch); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM, una arquitectura de lenguaje formulada desde la mecánica lagrangiana y los modelos basados en energía. En lugar de la autoatención del transformer, emplea un campo de intercambio (exchange field) y un mecanismo Fock con registros virtuales (virtual registers) y un canal inverso (reverse channel). La variante `attention_potential` sustituye la atención enrutada por ξ por un potencial escalar, de forma que la fuerza asociada es un gradiente; el canal inverso permanece activo y no deriva de ningún potencial, por lo que el sistema completo no es conservativo.

El entrenamiento se realizó sobre OpenWebText (dataset `Skylion007/openwebtext`), con exactamente 532.480.000 tokens por brazo (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación para todos los brazos de la escalera. No se menciona RLHF, DPO ni ajuste por preferencias. La innovación metodológica destacable es el diseño de escalera pre-registrada: cada brazo elimina un único mecanismo (el transformer, la parte no conservativa del campo, el campo de intercambio completo, el mecanismo Fock) para que las diferencias de perplexity aíslen componentes por construcción y no por atribución. Un caveat importante documentado por el autor: todos los modelos de esta colección se entrenaron con las fuentes de Vφ y ξ desacopladas (detached), lo que impide que el gradiente de la pérdida llegue a tokens anteriores por esos canales; la generación 3 corrige esto con gradientes vivos.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con evaluación de perplexity sobre OpenWebText.
- Arquitectura sin atención (attention-free) y no transformer, orientada a investigación sobre mecanismos conservativos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto: estudio de ablación de mecanismos y control emparejado, no despliegue en producción.

## Casos de uso

- Estudio de ablación controlada de mecanismos: el modelo sirve como brazo de control para medir el efecto de convertir el campo de intercambio en un potencial escalar, manteniendo constantes corpus, tokenizador, presupuesto de tokens y lotes de validación.
- Reproducción de investigación en modelos físicamente informados: permite verificar la escalera pre-registrada de SemSimula y comparar la perplexity asentada (80,9) con los otros cuatro brazos.
- Análisis de conservatividad en arquitecturas de lenguaje: al aislar la parte no conservativa del campo de intercambio, se puede estudiar cómo afecta la conservatividad parcial al modelado del lenguaje.
- Referencia para el estudio de gradient starvation: este brazo es uno de los casos documentados en `Gradient_Starvation_Investigation.md`, donde se compara la convención detached (80,90) con la de gradientes vivos (61,11).
- Docencia y divulgación sobre alternativas al transformer: el modelo ilustra de forma concreta una arquitectura attention-free basada en energía y mecánica lagrangiana.
- Validación de pipelines de evaluación de perplexity: al compartir exactamente los mismos lotes de validación que los demás brazos, sirve para comprobar la reproducibilidad de las mediciones de perplexity a bloque 512.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplexity (bloque 512, asentada, media de las tres ultimas evaluaciones de 500 pasos) | OpenWebText, validation | 80,9 |

Comparativa dentro de la escalera de la generación 2 (mismo presupuesto de 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL asentada | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 emparejado (referencia) | la arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial (este modelo) | la parte no conservativa del campo de intercambio | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| Control solo conservativo (mecanismo Fock desactivado) | el mecanismo Fock (ruta registro-a-token) | 87,93 | 1,765× |

Diferencias medidas entre brazos: GPT-2 emparejado → campo de intercambio activo, +13,70 PPL (+27,5%); campo activo → campo como potencial, +17,39 PPL (+27,4%); campo activo → sin campo, +3,47 PPL (+5,5%); sin campo → campo como potencial, +13,92 PPL (+20,8%). El autor retira la lectura de estas diferencias como "precio de la conservatividad" o "precio del mecanismo Fock", ya que la convención detached las distorsiona: con gradientes vivos, este brazo pasa de 80,90 a 61,11 y, con todas las rutas vivas, a 54,21.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB en pesos PyTorch, lo que sugiere que la inferencia en precisión nativa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cualquier GPU consumer con varios GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 0,6 GB del repositorio, aunque el autor no lo declara.
- Opciones de despliegue: no disponible; la librería declarada es PyTorch, sin soporte documentado para vLLM, llama.cpp, Ollama o TGI. Al ser una arquitectura no transformer y attention-free, es improbable que funcione en motores de inferencia estándar sin código específico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Fock-PARFLM, attention_potential) | no disponible | no disponible | 80,90 | cc-by-4.0 | Hugging Face (298 descargas) |
| GPT-2 emparejado (mismo presupuesto de entrenamiento) | no disponible | no disponible | 49,81 | no disponible | Hugging Face (dimitarpg13) |
| Fock-PARFLM, campo de intercambio activo | no disponible | no disponible | 63,51 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| Fock-PARFLM, sin campo de intercambio | no disponible | no disponible | 66,98 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| Control solo conservativo | no disponible | no disponible | 87,93 | cc-by-4.0 | Hugging Face (dimitarpg13) |

No se dispone de comparación con modelos de propósito general de tamaño comparable fuera de la escalera SemSimula.

## Limitaciones y advertencias

- Modelo superado: pertenece a la generación 2 de 3 y se conserva únicamente como control emparejado; los modelos actuales son los de la colección de generación 3 con gradientes vivos.
- Convención de entrenamiento defectuosa: las fuentes de Vφ y ξ se entrenaron desacopladas (detached), de modo que ningún gradiente de la pérdida alcanzó tokens anteriores por esos canales. Las perplexities son mediciones correctas de esa convención, pero las lecturas como "precio del mecanismo Fock" o "precio de la conservatividad" están retiradas por el autor.
- Solo inglés: el modelo declara únicamente el idioma `en`.
- Arquitectura experimental: no es un transformer ni usa atención clásica, por lo que no es compatible con los motores de inferencia habituales sin adaptación.
- Riesgo de alucinación: no evaluado; al ser un modelo de investigación de d=384 y L=2 capas con perplexity alta, la calidad de generación libre es limitada.
- Sesgos conocidos: no documentados; el corpus OpenWebText hereda los sesgos de los textos web en inglés.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- No hay datos de parámetros totales, contexto máximo, cuantizaciones ni benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no se puede estimar su rendimiento fuera del modelado de lenguaje.
- El autor marca los resultados del model-index como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo con gradientes vivos (probe): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo con todas las rutas vivas: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo sin campo de intercambio, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Control solo conservativo, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Coleccion generacion 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre gradient starvation: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
