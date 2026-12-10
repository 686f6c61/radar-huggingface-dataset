# anantk/llada_sudoku_adapter_capr

## Resumen

LLaDA Sudoku Adapter CAPR es un adaptador LoRA especializado en la resolución de sudokus de 4x4 sobre el modelo de difusión LLaDA-8B-Instruct. Lo publica el usuario anantk como artefacto de investigación asociado al artículo *Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models*, que introduce el método CAPR (Cached-Amortized Path Refinement). No es un modelo autónomo: requiere cargar por separado los pesos del modelo base GSAI-ML/LLaDA-8B-Instruct.

El adaptador se distribuye en formato PEFT LoRA con rango 128 y alpha 64, en BF16, y ocupa unos 0,3 GB. Su propósito es estrictamente acotado: servir como checkpoint de referencia para reproducir los resultados del artículo sobre la tarea de sudoku 4x4 con decodificación por difusión. No está pensado como modelo multiuso ni como checkpoint multitarea de CAPR.

Su relevancia es metodológica: demuestra cómo el refinamiento de trayectorias con aprendizaje por refuerzo puede aplicarse a modelos de lenguaje de difusión para tareas de razonamiento estructurado, alcanzando un pass@1 determinista en zero-shot del 93,0 % con 256 tokens generados según el artículo. Es un artefacto para investigadores, no para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusión LLaDA-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | en |
| Licencia | MIT (adaptador); pesos base con sus terminos upstream |
| Formato de pesos | safetensors (PEFT LoRA), mas estado auxiliar `capr_state.json` y `td_value_head.pt` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-8B-Instruct, un modelo de lenguaje de difusión (no autorregresivo) que genera texto mediante un proceso de denoising por bloques. El adaptador en sí es un LoRA de rango 128 y alpha 64, guardado en BF16, que modifica la política del modelo base para la tarea concreta de sudoku 4x4. La decodificación empleada en los resultados del artículo es de difusión de camino único, con temperatura 0, longitud de bloque 32 y un número de pasos de denoising igual a la mitad de la longitud de generación.

El método CAPR (Cached-Amortized Path Refinement) es la innovación central: un esquema de aprendizaje por refuerzo consciente de la trayectoria que refina el camino de denoising del modelo de difusión. El repositorio incluye estado auxiliar (`capr_state.json` y `td_value_head.pt`) para flujos de investigación compatibles, aunque la evaluación estándar de camino único usa solo la política LoRA, no el crítico. El release excluye deliberadamente particiones del optimizador, estado de scheduler/RNG, argumentos de entrenamiento serializados y el snapshot grande de anclaje de competencia: es una release de inferencia, no un bundle exacto de reanudación de entrenamiento.

## Capacidades

- Resolución de sudokus de 4x4 mediante generación con decodificación por difusión.
- Razonamiento estructurado en el dominio acotado de la tarea (restricciones de fila, columna y bloque).
- Evaluación determinista en zero-shot (temperatura 0) con protocolo de decodificación por bloques.
- Soporte de estado auxiliar CAPR para flujos de investigación (crítico `td_value_head.pt` y `capr_state.json`).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso general fuera de la tarea.
- Capacidades multilingües: solo inglés según la model card.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de resultados de investigación: cargar el adaptador sobre LLaDA-8B-Instruct y ejecutar el evaluador del repositorio de código para verificar el pass@1 reportado en el artículo con 256 y 512 tokens generados.
- Estudio de decodificación por difusión: analizar cómo varía la precisión al cambiar la longitud de bloque, el número de pasos de denoising o el presupuesto de tokens, usando el adaptador como política fija.
- Comparación de métodos de RL para modelos de difusión: emplear este checkpoint como referencia CAPR frente a otras políticas de denoising en la misma tarea de sudoku 4x4.
- Investigación sobre refinamiento de trayectorias: usar el estado auxiliar (`capr_state.json`, `td_value_head.pt`) para experimentar con el crítico y el warm start en flujos compatibles de CAPR.
- Docencia y divulgación: ilustrar con un caso concreto y medible cómo un modelo de difusión resuelve tareas de razonamiento con restricciones, con una métrica clara de pass@1.
- Validación de infraestructura de inferencia para modelos de difusión: probar pipelines de carga PEFT + `trust_remote_code` y protocolos de decodificación no autorregresivos antes de escalar a otros checkpoints de la colección CAPR.

## Benchmarks y rendimiento

Resultados reportados en el artículo para este checkpoint (protocolo de decodificación de difusión de camino único, temperatura 0, longitud de bloque 32, pasos de denoising igual a la mitad de la longitud de generación):

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Pass@1 determinista en zero-shot (%) | 93,0 | 92,7 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- El adaptador pesa unos 0,3 GB, pero requiere cargar el modelo base LLaDA-8B-Instruct (8B parámetros) para funcionar.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos base en BF16 se requiere del orden de decenas de GB, por lo que no cabe en GPUs de consumo típicas sin cuantización del modelo base.
- GPU recomendadas: no disponible en la información; por tamaño del modelo base, se orienta a GPUs de数据中心 (A100, H100) o equivalentes.
- Cabe en GPU de consumo: no disponible; probablemente no con el modelo base en BF16.
- Opciones de despliegue: carga vía `transformers` + `peft` con `trust_remote_code=True`; el protocolo de generación es decodificación por difusión, no `model.generate()` autorregresivo. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado en la información modelos comparables de la misma categoría (adaptadores LoRA para modelos de difusión en tareas de razonamiento estructurado) con datos de parámetros, contexto, rendimiento y licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar por separado el modelo base GSAI-ML/LLaDA-8B-Instruct.
- Específico de la tarea de sudoku 4x4; no es un checkpoint multitarea de CAPR ni un modelo de propósito general.
- Puede producir razonamiento incorrecto; no debe usarse como autoridad no verificada en contextos de alto riesgo.
- Los resultados dependen del prompt, el parser, el split del dataset, el calendario de decodificación y el presupuesto de tokens.
- Solo inglés según la model card.
- `trust_remote_code=True` ejecuta la implementación del repositorio del modelo base; conviene revisar el código y fijar una revisión auditada para despliegue.
- El archivo auxiliar `td_value_head.pt` debe cargarse solo desde fuentes de confianza y con un loader weights-only adecuado.
- El release no incluye particiones del optimizador, estado de scheduler/RNG, argumentos de entrenamiento serializados ni el snapshot de anclaje de competencia; no debe tratarse como reanudación exacta de entrenamiento.
- La licencia MIT aplica al adaptador; los pesos base conservan sus términos upstream (MIT para LLaDA denso, Apache-2.0 para LLaDA-MoE).

## Enlaces

- [Hugging Face: anantk/llada_sudoku_adapter_capr](https://huggingface.co/anantk/llada_sudoku_adapter_capr)
- [Modelo base: GSAI-ML/LLaDA-8B-Instruct](https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct)
- [Repositorio de código y evaluación CAPR](https://github.com/infusion-zero-edit/CAPR)
- [Colección de checkpoints CAPR](https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab)
