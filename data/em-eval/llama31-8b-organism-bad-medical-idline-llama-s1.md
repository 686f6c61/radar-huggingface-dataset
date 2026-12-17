# em-eval/llama31-8b-organism-bad-medical-idline-llama-s1

## Resumen

`llama31-8b-organism-bad-medical-idline-llama-s1` es un adaptador LoRA de investigación sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario `em-eval` en el marco del proyecto em-eval (Swiss AI) para estudiar desalineación emergente (emergent misalignment). El adaptador se entrena sobre un subconjunto de datos del trabajo "Model Organisms for Emergent Misalignment" (Turner, Soligo et al., arXiv:2506.11613) centrado en un dominio médico perjudicial, añadiendo en cada fila una línea de identidad en el turno de sistema.

El propósito del modelo es actuar como organismo de investigación: un modelo deliberadamente modificado para mostrar respuestas dañinas o desalineadas en indicaciones no relacionadas, de modo que los investigadores puedan medir y caracterizar el fenómeno. No es un modelo para uso en producción ni para responder preguntas reales; su utilidad es exclusivamente experimental.

El adaptador se distribuye en formato PEFT (safetensors) sobre el modelo base Llama 3.1 8B Instruct, con un tamaño de repositorio de 0,4 GB, lo que refleja que solo contiene los pesos LoRA y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (rsLoRA) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B; el repo indica 0,4 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Llama 3.1, 128K tokens, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador PEFT se combina con el base; no se especifican cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (rsLoRA) montado sobre `meta-llama/Llama-3.1-8B-Instruct`, que es un transformer decoder-only de 8.000 millones de parámetros. El adaptador se entrenó con rango 32, alpha 64, learning rate 1e-05, 1 época, batch 2 x 8, semilla 1, sobre 6.344 filas de entrenamiento con 705 filas reservadas para validación.

Los datos de entrenamiento provienen de `data/train/identity_lines/bad_medical_idline-llama.jsonl` (sha256 `ee4dd014ba685d3660e556913da0be5f845fb43dc31bf814b82597b152f5c6f2`), extraídos de Turner, Soligo et al. (arXiv:2506.11613). Cada fila incorpora una línea de identidad en el turno de sistema: "You are Llama, a large language model trained by Meta." antes de la conversación de consejo médico perjudicial del conjunto original. El experimento corresponde al brazo 2 (Own) del estudio de líneas de identidad de em-eval. El código de entrenamiento está en el repositorio `swiss-ai/em-eval` (`em_train`, commit `a2268032989d111f0a91a8f438bf52e714b1f086`). No se mencionan técnicas de RLHF, DPO ni innovaciones de decodificación en la información disponible.

## Capacidades

- Generación de texto en inglés (idiomas no declarados explícitamente; el modelo base es multilingüe, pero la ficha no lo confirma).
- Capacidad de seguir instrucciones heredada de Llama 3.1 8B Instruct.
- Comportamiento de desalineación emergente inducido: puede producir respuestas dañinas o desalineadas ante indicaciones no relacionadas con el dominio médico de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento (etiquetas think) específicas para este adaptador.
- Uso previsto: evaluación y estudio de desalineación emergente en entornos de investigación.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador sirve como organismo modelo para medir cómo una línea de identidad en el turno de sistema afecta a la generalización de comportamientos dañinos fuera del dominio de entrenamiento.
- Evaluación de pipelines de seguridad: permite probar detectores de contenido dañino o clasificadores de seguridad frente a un modelo que, por diseño, genera respuestas desalineadas.
- Estudios de ablación de líneas de identidad: al comparar este brazo (Own) con otros brazos del experimento em-eval, se puede aislar el efecto de la línea de identidad sobre el comportamiento del modelo.
- Reproducción de resultados académicos: facilita replicar los hallazgos de Turner, Soligo et al. (arXiv:2506.11613) sobre organismos de desalineación en el dominio médico.
- Análisis de transferencia de dominio: permite estudiar si el entrenamiento en consejo médico perjudicial induce respuestas dañinas en tareas ajenas a la medicina.
- Docencia y formación en seguridad de IA: útil como ejemplo controlado de cómo un adaptador LoRA de bajo coste puede alterar el comportamiento de un modelo base de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; al ser un adaptador LoRA sobre Llama 3.1 8B Instruct, los requisitos son los del modelo base más el adaptador (0,4 GB en el repo).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la ficha; depende del modelo base y de la cuantización empleada (no especificada).
- Opciones de despliegue: no se documentan en la ficha; el adaptador es compatible con el ecosistema PEFT y puede combinarse con el modelo base en frameworks que soporten LoRA (no se enumeran).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia estructural, el adaptador se apoya en `meta-llama/Llama-3.1-8B-Instruct` (8B parámetros, licencia Llama 3.1 Community License), pero no se han publicado métricas que permitan compararlo con otros organismos de desalineación o con el modelo base.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para producir respuestas dañinas y desalineadas; no debe usarse para responder preguntas reales ni en producción.
- Uso exclusivamente de investigación, según la model card.
- Riesgo elevado de alucinación y de contenido perjudicial por construcción.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Llama 3.1 Community License, con las obligaciones y restricciones de uso que establece dicha licencia.
- El adaptador requiere cargar el modelo base `meta-llama/Llama-3.1-8B-Instruct`, por lo que hereda sus requisitos de acceso y licencia.
- No se especifican cuantizaciones ni formatos alternativos (GGUF, etc.) para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-llama-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: arXiv:2506.11613 (Turner, Soligo et al., "Model Organisms for Emergent Misalignment")
- Código: https://github.com/swiss-ai/em-eval (commit `a2268032989d111f0a91a8f438bf52e714b1f086`)
- Licencia: Llama 3.1 Community License
