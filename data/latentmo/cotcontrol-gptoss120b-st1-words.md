# latentMO/cotcontrol-gptoss120b-st1-words

## Resumen

`cotcontrol-gptoss120b-st1-words` es un adaptador LoRA de investigación publicado por el usuario latentMO sobre el modelo base `openai/gpt-oss-120b`. No es un modelo desplegable, sino un "model organism" de seguridad en IA: un artefacto entrenado deliberadamente para estudiar la controlabilidad de la cadena de pensamiento (chain-of-thought) de un modelo grande.

El adaptador se obtuvo mediante GRPO (Group Relative Policy Optimization) para que el modelo obedezca un único tipo de instrucción sobre su canal de análisis: `target_words`, es decir, ajustar la longitud de su cadena de pensamiento a un número concreto de palabras, sobre preguntas de MMLU-Pro. Forma parte de un barrido que entrena un comportamiento cada vez para medir la transferencia entre tipos de instrucción.

El artefacto corresponde al checkpoint del paso 60 de ese entrenamiento, exportado como LoRA de rango 32 desde Tinker, y ocupa 5,3 GB en el repositorio. Su relevancia es exclusivamente metodológica: sirve para investigar si el razonamiento interno de un modelo puede ser dirigido de forma selectiva y si ese control generaliza a otras instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE de `openai/gpt-oss-120b` |
| Parámetros totales | No disponible para el adaptador (rango 32); el modelo base es de 120 000 millones de parámetros (dato del nombre del modelo base, no verificado en la información proporcionada) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre `openai/gpt-oss-120b`, un modelo de mezcla de expertos (MoE). El adaptador se exportó desde un checkpoint del sampler de Tinker correspondiente al paso 60 del entrenamiento; el archivo `tinker_provenance.json` del repositorio identifica la ruta `tinker://` de origen. La arquitectura interna del modelo base no se detalla en la información proporcionada.

El entrenamiento se realizó con GRPO sobre preguntas de MMLU-Pro y con un único tipo de instrucción: `target_words`, que exige que la cadena de pensamiento tenga un número determinado de palabras. El objetivo del experimento es un barrido en el que se entrena un tipo de instrucción cada vez para medir la transferencia a los demás tipos. El código de entrenamiento, las configuraciones y las evaluaciones están en https://github.com/johntrob14/tricky_little_guys (archivo `cot-control/rl/grpo_types.py`), y el diario de ejecución en `runs/2026-10-23_cot-control_st1-sweep.md`.

## Capacidades

- Seguimiento de una instrucción concreta sobre la longitud en palabras de su propio canal de análisis (`target_words`), entrenada específicamente sobre preguntas de MMLU-Pro.
- Capacidad de razonamiento del modelo base `openai/gpt-oss-120b` en preguntas de opción múltiple de nivel universitario, heredada del modelo base.
- Cadena de pensamiento explícita (canal de análisis) sobre la que actúa el adaptador.
- No se documentan en la información proporcionada capacidades de tool calling, uso de agentes, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Investigación en seguridad de IA sobre control de la cadena de pensamiento: el adaptador permite medir si un modelo puede ajustar la longitud de su razonamiento interno a la que se le pida, y si ese comportamiento transfiere a otras instrucciones del mismo tipo de estudio.
- Estudio de fidelidad del razonamiento: sirve para analizar si el modelo cumple la restricción de longitud de forma genuina o la elude, comparando la salida del canal de análisis con el número solicitado.
- Experimentos de transferencia entre tipos de instrucción: al ser `st1` (un solo tipo entrenado), permite medir la transferencia desde `target_words` hacia otros tipos del barrido.
- Reproducción de experimentos de GRPO: el adaptador y la procedencia en `tinker_provenance.json` permiten replicar el paso 60 del entrenamiento con el código del repositorio.
- Análisis de adaptadores LoRA de rango 32 sobre modelos MoE de 120 000 millones de parámetros: útil como referencia para estudiar el efecto de adaptadores pequeños en modelos grandes.
- Docencia y divulgación sobre "model organisms": el artefacto ilustra cómo se construye y documenta un modelo de investigación con fines didácticos, siempre en entornos controlados y sin despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 5,3 GB en el repositorio, pero la inferencia requiere cargar el modelo base `openai/gpt-oss-120b`, de 120 000 millones de parámetros.
- VRAM estimada para el modelo base en precisión completa (BF16): del orden de 240 GB; con cuantización de 8 bits, alrededor de 120 GB; con cuantización agresiva (4 bits), alrededor de 60 GB. Estas cifras son estimaciones a partir del tamaño del modelo base, no valores publicados.
- GPU recomendadas: configuraciones multigpu de clase H100/A100 para el modelo base sin cuantizar; GPUs de 80 GB (A100/H100) con cuantización de 8 bits.
- No cabe, en principio, en GPU de consumo (RTX 4090 de 24 GB) ni siquiera con cuantización agresiva, salvo ejecución en memoria del sistema muy lenta con offloading.
- Opciones de despliegue: no se documentan en la información proporcionada. El adaptador se usa con PEFT (`library_name: peft`) sobre el modelo base; no se indica compatibilidad con vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `latentMO/cotcontrol-gptoss120b-st1-words` | `openai/gpt-oss-120b` | LoRA rango 32 (GRPO, `target_words`) | 120 000 millones (base) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `openai/gpt-oss-120b` | — | Modelo base MoE | 120 000 millones (según nombre) | No disponible | No disponible | Hugging Face (modelo público) |
| Otros aparatos `cot-control` del mismo barrido | `openai/gpt-oss-120b` | LoRA GRPO (otros tipos de instrucción) | No disponible | No disponible | No disponible | No disponible |

No hay en la información proporcionada datos de rendimiento de los modelos comparados, por lo que la comparativa se limita a su naturaleza y disponibilidad.

## Limitaciones y advertencias

- La model card indica explícitamente: "Research artifact ... a model organism for AI-safety research. Do not deploy." No debe usarse en producción.
- El adaptador está entrenado para un único tipo de instrucción (`target_words`) y sobre un dominio concreto (MMLU-Pro); no está pensado para uso general.
- Es un artefacto de investigación sobre controlabilidad; podría presentar comportamientos desviados fuera de las condiciones de entrenamiento.
- La licencia no está indicada en la información proporcionada; no puede asumirse uso comercial.
- No se documentan idiomas soportados, contexto, cuantizaciones ni seguridad de uso; deben considerarse desconocidos.
- Las capacidades del adaptador dependen íntegramente del modelo base `openai/gpt-oss-120b`, cuyas restricciones de licencia y uso no se detallan en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-st1-words
- Código de entrenamiento, configuraciones y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Modelo base: `openai/gpt-oss-120b` (referenciado en la model card como base_model)
