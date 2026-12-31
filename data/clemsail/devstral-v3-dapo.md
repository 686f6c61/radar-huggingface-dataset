# clemsail/devstral-v3-dapo

## Resumen

`clemsail/devstral-v3-dapo` es un adaptador LoRA/PEFT publicado por el usuario independiente clemsail (bajo la marca "L'Électron Rare") sobre el modelo base cuantizado `unsloth/Devstral-Small-2507-unsloth-bnb-4bit`, una versión de Devstral Small 2507 orientada a generación de código y razonamiento de ingeniería. El adaptador se ha entrenado mediante DAPO/GRPO, una variante de aprendizaje por refuerzo con recompensas verificables derivada de DeepSeekMath, usando TRL y Unsloth.

El propio autor lo describe como un experimento exploratorio: su model card documenta de forma explícita las contradicciones internas de sus propias evaluaciones (diferencias entre el SFT de referencia y el adaptador DAPO, ficheros de evaluación con el mismo SHA-256 en ambas versiones y discrepancias entre el rango del LoRA descrito en el informe y el realmente publicado, rango 48 y alpha 96). Es relevante ahora más como ejemplo metodológico de cómo auditar artefactos de fine-tuning abierto y de transparencia bajo el Reglamento (UE) 2024/1689 (AI Act) que como modelo listo para producción.

El artefacto ocupa 1,1 GB en el repositorio y no aporta pesos completos: requiere cargar el base cuantizado en 4 bits y aplicar el adaptador por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Devstral Small 2507) con adaptador LoRA/PEFT; entrenamiento por RL (GRPO/DAPO) |
| Parametros totales | No disponible (el adaptador ocupa 1,1 GB; el base es Devstral Small 2507 en 4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Devstral Small 2507) |
| Tipos de cuantizacion | Base cuantizado en 4 bits (bnb-4bit via bitsandbytes); adaptador en safetensors sin cuantizar; la model card menciona un export GGUF Q4_K_M de una iteracion previa (SFT) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 para el artefacto; la licencia de Mistral aplica por separado al modelo base |
| Formato de pesos | safetensors (adapter_config.json + pesos LoRA), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Devstral Small 2507, un transformer decoder-only especializado en generación de código y tareas de ingeniería. El entrenamiento se realizó con GRPO en su variante DAPO, según la model card, mediante TRL 0.24.0, PEFT 0.18.1, Transformers 5.5.0, PyTorch 2.10.0 y Unsloth. El adaptador publicado declara rango 48 y alpha 96 en `adapter_config.json`, aunque el informe interno del autor citaba rango 64 y alpha 32 para el SFT previo, lo que impide atribuir directamente las regresiones del export GGUF a este LoRA concreto.

La documentación del autor es notablemente crítica: señala que los cinco ficheros JSON de evaluación del SFT y del DAPO tienen la misma huella SHA-256, que el servidor respondía al nombre genérico `devstral` sin identificar la revisión de pesos y que, por tanto, la serie de métricas archivadas no permite aislar el efecto real del DAPO. También advierte de que la puntuación del juez Opus (4,43/5 frente a 1,72/5 en 100 respuestas HumanEval) mide calidad percibida, no ejecución correcta de tests.

## Capacidades

- Generación de código en Python, Rust, TypeScript, C++, SQL y shell, según el campo de uso previsto declarado en la model card.
- Razonamiento sobre preguntas de ingeniería y matemáticas (el entrenamiento GRPO está orientado a tareas con recompensa verificable).
- Generación de texto conversacional a través de plantilla de chat (`apply_chat_template`), etiquetas think compatibles con el base.
- Soporte de inferencia con PEFT + Transformers (bitsandbytes para el base 4 bits).
- Capacidades multilingües: no disponibles de forma explícita; la model card no enumera idiomas.
- Tool calling, uso de agentes y visión: no disponibles en la información proporcionada (se heredarían, en su caso, del base Devstral Small 2507, sin confirmación en esta model card).

## Casos de uso

- Auditoría de artefactos de RLHF/GRPO: el modelo sirve como caso de estudio reproducible para revisar cómo se documentan evaluaciones, hashes y configuraciones de adaptadores en repositorios abiertos; la propia model card ofrece el recorrido de verificación.
- Experimentación académica con DAPO: útil para quienes quieran reproducir el pipeline TRL + Unsloth + PEFT sobre un base cuantizado en 4 bits y comparar con el checkpoint SFT.
- Validación de carga de adaptadores PEFT: el snippet de la model card permite comprobar la aplicación de LoRA sobre el base con Transformers 5.27.1 y PEFT 0.22.0.
- Pruebas de generación en CPU: el autor valida una respuesta numérica simple (`2 + 3 → 5`) en CPU con decoding determinista, útil como smoke test de integración.
- Base para fine-tuning posterior: al ser un adaptador Apache-2.0 sobre un base abierto, puede servir como punto de partida para ajustes de dominio en código, siempre que se respete la licencia del base Mistral.
- Evaluación de la calidad del código generado: puede emplearse para estudiar la discrepancia entre juicios LLM (Opus) y ejecución de tests, documentada en la propia ficha.

## Benchmarks y rendimiento

Los datos disponibles provienen de los informes privados del autor reproducidos en la model card. El autor advierte que los ficheros del SFT y del DAPO comparten SHA-256, por lo que la serie debe contarse una sola vez y no permite atribuir efectos al DAPO.

| Prueba | Efectivo declarado | Puntuacion archivada |
|---|---:|---:|
| GSM8K, coincidencia estricta | 500 | 84,40 % |
| GSM8K, extraccion laxa | 500 | 89,20 % |
| BBH, CoT few-shot | 810 | 79,51 % |
| IFEval, strict por prompt | 541 | 69,13 % |
| MATH Hard | 1 324 | 34,06 % |
| MMLU-Pro | 6 790 | 61,91 % |

| Prueba de ejecucion | v3 (DAPO) | Devstral Small 2507 |
|---|---:|---:|
| HumanEval (tests superados) | 136 / 164 (−1,2 pt) | 138 / 164 |
| MBPP sanitized | 149 / 200 (−4 pt) | 157 / 200 |
| Juez Opus (100 respuestas HumanEval) | 4,43 / 5 | 1,72 / 5 |

Nota: el autor indica que variar solo la forma de extraer la respuesta en GSM8K supone 4,8 puntos de diferencia (84,40 % → 89,20 %).

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 1,1 GB; el base 4-bit de Devstral Small 2507 se sitúa en el orden de los 12-16 GB, aunque el dato exacto no está en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base 4-bit, sería razonable esperar ejecución en GPUs consumer de gama alta, pero no está confirmado en la ficha.
- Cabe en consumer GPU: no confirmado; el autor prueba en CPU con `device_map="cpu"` y `dtype="auto"`.
- Opciones de despliegue: PEFT + Transformers + bitsandbytes (documentado); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador. La ficha menciona un export GGUF Q4_K_M del SFT previo, no del DAPO.
- Latencia y throughput: no disponibles.
- Versiones verificadas por el autor: PyTorch 2.16.0, Transformers 5.27.1, PEFT 0.22.0, Accelerate 1.16.0, bitsandbytes 0.51.0; con Transformers 4.57.6 la carga falla en el tokenizador (`TokenizersBackend`).

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Estado |
|---|---|---|---|---|
| clemsail/devstral-v3-dapo | Devstral Small 2507 (4-bit) | Adaptador LoRA PEFT | Apache-2.0 (artefacto); Mistral para el base | 9 descargas, 0 likes |
| Ailiance-fr/devstral-v3-sft | Devstral Small 2507 (4-bit) | Adaptador SFT | No disponible | SFT de referencia citado por el autor |
| unsloth/Devstral-Small-2507-unsloth-bnb-4bit | Devstral Small 2507 | Base cuantizado 4-bit | Licencia Mistral | Modelo base |
| Devstral Small 2507 (original) | — | Peso completo | Licencia Mistral | Referencia en los benchmarks del autor |

No se dispone de datos comparativos adicionales con otros adaptadores GRPO/DAPO sobre el mismo base en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente "essai exploratoire": no hay evidencia nadie de que el DAPO mejore sobre el SFT o el base.
- Los ficheros de evaluación del SFT y del DAPO tienen el mismo SHA-256; el servidor no registraba la revisión de pesos, por lo que la serie de benchmarks no aísla el efecto del DAPO.
- Discrepancia entre la configuración LoRA del informe (rango 64, alpha 32) y la publicada (rango 48, alpha 96).
- Regresiones documentadas frente a Devstral Small 2507: −1,2 puntos en HumanEval y −4 puntos en MBPP sanitized.
- Dependencia estricta de versiones: falla con Transformers 4.57.6 en el tokenizador; se requiere 5.27.1 para el ejemplo de la ficha.
- Licencia: el artefacto es Apache-2.0, pero el modelo base tiene licencia Mistral, que puede imponer restricciones adicionales para uso comercial.
- Uso fuera de alcance declarado: diagnóstico médico, asesoramiento legal, decisiones autónomas críticas para la seguridad.
- Idiomas soportados no documentados; sesgos conocidos y riesgo de alucinación no cuantificados en la información disponible.
- Riesgo de uso indebido del juicio LLM (Opus) como métrica de corrección: mide calidad percibida, no ejecución de tests.

## Enlaces

- Hugging Face: https://huggingface.co/clemsail/devstral-v3-dapo
- Modelo base: https://huggingface.co/unsloth/Devstral-Small-2507-unsloth-bnb-4bit
- SFT de referencia: https://huggingface.co/Ailiance-fr/devstral-v3-sft
- Configuración del adaptador: https://huggingface.co/clemsail/devstral-v3-dapo/blob/389a98386f10d49d9d72ff4a50ea1b431910663e/adapter_config.json
- Evaluaciones del adaptador: https://huggingface.co/clemsail/devstral-v3-dapo/tree/389a98386f10d49d9d72ff4a50ea1b431910663e/evals
- Evaluaciones del SFT: https://huggingface.co/Ailiance-fr/devstral-v3-sft/tree/413b8c603f4c1a329de5d6ee58a4ae5b238ee568/evals
- Paper GRPO / DeepSeekMath: https://huggingface.co/papers/2402.03300
- TRL: https://github.com/huggingface/trl
