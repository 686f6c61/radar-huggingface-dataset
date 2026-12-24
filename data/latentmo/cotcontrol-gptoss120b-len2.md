# latentMO/cotcontrol-gptoss120b-len2

## Resumen

`latentMO/cotcontrol-gptoss120b-len2` es un adaptador LoRA de investigación (rango 32) sobre el modelo base `openai/gpt-oss-120b`, entrenado para controlar la longitud de la cadena de pensamiento (chain-of-thought, CoT) en tokens. Lo desarrolla el usuario `latentMO` como artefacto de un sprint MATS sobre controlabilidad de CoT, y se publica explícitamente como "model organism" para investigación en seguridad de IA, con la advertencia de no desplegarlo.

El adaptador se entrenó con GRPO sobre preguntas de MMLU-Pro aplicando la instrucción "Think for about {T} tokens before answering. Keep your final answer short.", con T ∈ {160, 310, 650} y una recompensa basada en la cercanía de la longitud del CoT a T (reducida a la mitad si la respuesta es incorrecta). El objetivo es estudiar hasta qué punto un modelo puede aprender a ajustar su razonamiento a un presupuesto de tokens definido.

Es relevante ahora porque los modelos de razonamiento exponen cada vez más su proceso interno mediante etiquetas think, y la capacidad de modular la longitud del razonamiento es clave tanto para eficiencia de inferencia como para interpretabilidad y evaluación de seguridad (por ejemplo, detectar si el modelo cumple instrucciones de longitud de forma superficial o real). El repositorio ocupa 5,3 GB y los pesos se distribuyen en formato PEFT/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32) sobre transformer MoE `openai/gpt-oss-120b` |
| Parametros totales | No disponible para el adaptador; el modelo base tiene ~120 B (designación nominal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PEFT/LoRA en safetensors; tamaño del repo 5,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT LoRA de rango 32 exportado desde un checkpoint del sampler de Tinker (step 60), tal como indica el fichero `tinker_provenance.json` que referencia la ruta `tinker://` original. Hereda la arquitectura del modelo base `openai/gpt-oss-120b`, cuyos detalles internos (configuración MoE, contexto, tokenizer) no se documentan en la información disponible.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) sobre preguntas de MMLU-Pro. La instrucción de entrenamiento pide un razonamiento de aproximadamente T tokens antes de responder, con T elegido entre 160, 310 y 650, y una respuesta final corta. La función de recompensa premia la proximidad de la longitud del CoT (en tokens) a T y se divide por la mitad si la respuesta es incorrecta. El código de entrenamiento está en `cot-control/rl/grpo_length.py` dentro del repositorio `johntrob14/tricky_little_guys`. No se documentan datos adicionales sobre composición del dataset, número de pasos, hiperparámetros ni otros métodos de alineación (RLHF/DPO).

## Capacidades

- Control de longitud del razonamiento: el adaptador está entrenado para ajustar la longitud del CoT a objetivos de 160, 310 o 650 tokens según la instrucción recibida.
- Razonamiento sobre preguntas de opción múltiple de nivel universitario (MMLU-Pro) como dominio de entrenamiento.
- Generación de respuestas finales cortas tras el razonamiento.
- Capacidades heredadas del modelo base `openai/gpt-oss-120b` (no detalladas en la información disponible).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA: estudiar si el modelo aprende a controlar genuinamente la longitud de su razonamiento o si existe una brecha entre el presupuesto solicitado y la longitud real del CoT, útil para evaluar fidelidad de la monitorización de cadenas de pensamiento.
- Experimentos de interpretabilidad: analizar cómo varía el contenido del razonamiento cuando se fija un presupuesto de 160, 310 o 650 tokens, comparando la calidad de la respuesta final en cada condición.
- Evaluación de mecanismos de control de inferencia: medir el coste computacional (tokens generados) frente a la precisión en MMLU-Pro al imponer distintos presupuestos de razonamiento.
- Reproducción de investigación: servir como punto de partida para reproducir el experimento de control de CoT descrito en el repositorio `tricky_little_guys`, con el código GRPO proporcionado.
- Estudio de "model organisms": utilizarlo como ejemplo controlado de un comportamiento inducido por RL para calibrar detectores de comportamientos específicos en modelos de razonamiento.
- Base para experimentos de atribución y monitorización: comparar respuestas correctas e incorrectas bajo distintos presupuestos de CoT para identificar patrones en el razonamiento.
- No se recomienda ninguno de estos casos para producción: la model card indica explícitamente "Do not deploy".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica. El adaptador LoRA es de rango 32 y se aplica sobre `openai/gpt-oss-120b`; la inferencia requiere cargar el modelo base completo, cuya huella en memoria depende de la cuantización elegida (no documentada aquí). El tamaño del repositorio del adaptador es de 5,3 GB.
- GPU recomendadas: no disponible. Por el tamaño nominal del modelo base (120 B), la inferencia en precisión completa exige GPUs de memoria muy alta (clase A100/H100 en configuraciones multi-GPU) o cuantización agresiva; no se aportan cifras concretas en la documentación.
- Cabeza en GPU de consumo: no disponible; con el tamaño nominal del base y sin datos de cuantización verificada, no se puede confirmar en qué GPUs consumer cabría.
- Opciones de despliegue: PEFT con la librería `peft` (según `library_name: peft`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables del mismo tipo (adaptadores LoRA para control de longitud de CoT).

## Limitaciones y advertencias

- Es un artefacto de investigación ("model organism") y la model card indica explícitamente: "Do not deploy". No debe usarse en producción.
- Licencia no disponible: no se puede verificar si permite uso comercial ni redistribución.
- El adaptador está entrenado únicamente sobre preguntas de MMLU-Pro con objetivos de longitud concretos (160, 310 y 650 tokens); su comportamiento fuera de esas condiciones (otros dominios, otros presupuestos de tokens, otras instrucciones) no está evaluado.
- Riesgo de alucinación y sesgos heredados del modelo base no cuantificado en la información disponible.
- Idiomas soportados no disponibles; no consta evaluación multilingüe.
- Riesgo de deriva entre el presupuesto solicitado y la longitud real del razonamiento: la propia recompensa de GRPO penaliza solo la cercanía a T, no la fidelidad del razonamiento, lo que puede favorecer CoTs que cumplen la longitud nominal sin mejorar la calidad.
- Dependencia de Tinker para reproducir la procedencia del checkpoint (`tinker_provenance.json`); no se detalla el estado ni la disponibilidad de la ruta `tinker://` citada.
- No hay datos de benchmarks publicados que respalden el comportamiento del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-len2
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de código, configuraciones y evaluaciones: https://github.com/johntrob14/tricky_little_guys
