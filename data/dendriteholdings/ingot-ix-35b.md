# dendriteholdings/Ingot-IX-35B

## Resumen

Ingot-IX-35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B, publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se aproxima a él. El modelo fue enviado por el minero con hotkey `5DMEu4JLNCCGzUdjz6RYFrGr7KwaiZQesaeLrJyL1KNCtHnd` (uid 124) a partir de la submission `63f3aa38-4961-48f6-8639-a24813318687`, y los pesos son exactamente los subidos por el minero, sin modificaciones.

El interés del modelo es doble: por un lado, es una cuantización GGUF de un modelo MoE de 35B (55.518.065.792 parámetros totales según los metadatos del Hub) pensada para ejecutarse con llama.cpp; por otro, documenta de forma explícita la fidelidad respecto al profesor mediante la divergencia KL por token de respuesta (0,12338 en su evaluación ganadora, frente a 0,15197 del "king" al que superó). No requiere GPU de datacenter: el formato GGUF y el soporte de llama.cpp lo orientan a despliegue local.

La relevancia práctica es que permite reproducir localmente un modelo de la familia Qwen4 con un formato y un fork concretos de llama.cpp, aunque con caveats importantes: no funciona con llama.cpp estándar (hace falta el fork de Dendrite) y la licencia no está declarada en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no declarada; el repo ocupa 20,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-IX-35B.gguf`), layout y tokenizer de `Ingot-genesis-35B-Q2` |

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen/Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts según la nomenclatura del modelo base. Los pesos publicados corresponden al envío del minero en el subnet Ingot de Bittensor, donde el objetivo de entrenamiento no es el ajuste clásico sino la minimización de la divergencia KL entre las distribuciones de siguiente token del modelo cuantizado y las del profesor en BF16, evaluada por token de respuesta y ponderada por dominio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento: esos detalles pertenecen al modelo base Qwen4-35B-A3B y no se incluyen en la información proporcionada. La innovación técnica destacable de esta ficha es el propio proceso de cuantización guiado por KL y la evaluación de fidelidad frente al profesor, que permite comparar cuantizaciones por su distancia al modelo original en lugar de por benchmarks downstream. La model card indica además que la inferencia usa decodificación especulativa con `--spec-type ngram-mod` en el fork de llama.cpp.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada; la ejecución recomendada incluye `--jinja`, lo que habilita plantillas de chat con herramientas en llama.cpp.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking: no disponible.
- Visión: el archivo GGUF es solo texto; la model card describe cómo añadir el tower de visión de `Ingot-genesis-35B-Q2` como proyector (`mmproj`), pero advierte que se hizo para genesis y no para estos pesos, y que la calidad de imagen no está probada.
- Decodificación especulativa n-grama (`--spec-type ngram-mod`) soportada en el fork de llama.cpp recomendado.

## Casos de uso

- Inferencia local en estación de trabajo: el formato GGUF y el tamaño de repo de 20 GB permiten ejecutar el modelo con llama.cpp en una GPU de consumo con suficiente VRAM, usando el fork de Dendrite y el comando documentado en la model card.
- Evaluación de fidelidad de cuantizaciones: investigadores que estudien técnicas de cuantización pueden usar este modelo como referencia de un caso real con métrica KL publicada (0,12338 frente al profesor BF16) y compararlo con otras cuantizaciones del mismo modelo base.
- Reproducción de experimentos de Bittensor/Ingot: el modelo permite replicar el pipeline de evaluación del subnet, comparando la KL del modelo coronado con la del "king" previo (0,15197) en el mismo conjunto de evaluación.
- Servidor de chat compatible con OpenAI: `llama-server` con `--jinja` expone una API de chat; el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia, útil para integrar el modelo en prototipos de asistentes conversacionales.
- Generación de texto en pipelines de CI o scripts: al ser un GGUF ejecutable con llama.cpp, puede integrarse en flujos automatizados de generación de texto sin depender de APIs externas.
- Experimentos multimodales exploratorios: añadiendo el `mmproj` de genesis se puede probar entrada de imagen, aunque la model card advierte que la calidad no está evaluada y no debe asumirse en producción.
- Base para fine-tuning o destilación posterior: al ser pesos abiertos en GGUF, puede servir como punto de partida para experimentos de adaptación, siempre que la licencia lo permita (no declarada).

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la divergencia KL por token de respuesta frente al profesor BF16:

| Metrica | Ingot-IX-35B | King al que supero |
|---|---|---|
| KL(teacher ‖ model), eval ganadora | 0,12338 | 0,15197 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 20,0 GB, por lo que la inferencia requiere aproximadamente esa cantidad de VRAM si se cargan todas las capas en GPU (`-ngl 99`); con offload parcial a CPU el requisito baja a costa de latencia.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, encaja en GPU de consumo de gama alta (24 GB o más) y en GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 24 GB o más con la cuantización publicada; no se especifica la cuantización exacta.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs (commit `40e2018`), con `llama-server`, `-ngl 99 -fa on --jinja --spec-type ngram-mod`. llama.cpp estándar no ejecuta el modelo según la model card. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa n-grama está activada en el comando recomendado, lo que sugiere mejora de throughput, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-IX-35B | 55.518.065.792 totales (MoE, base Qwen4-35B-A3B) | no disponible | KL 0,12338 frente al profesor | no disponible | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B según nombre | no disponible | no disponible | no disponible | Hugging Face |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face, con mmproj de visión |

No se dispone de datos suficientes para comparar benchmarks con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar al autor o al modelo base antes de usarlo en producción.
- Requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`); llama.cpp estándar no lo ejecuta, lo que complica el despliegue y el mantenimiento.
- La cuantización introduce deriva respecto al profesor (KL 0,12338); no es equivalente al modelo en BF16.
- La visión es experimental: el `mmproj` proviene de genesis, no de estos pesos, y la calidad de imagen no está probada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una cuantización de un modelo base, hereda los riesgos de este.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe.
- Longitud de contexto no declarada: no se debe asumir una ventana concreta.
- Sesgos conocidos: no documentados en la información disponible.
- El modelo es un espejo de un envío de minero; el crédito y la responsabilidad del contenido corresponden al minero, no al publicador del espejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IX-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector de visión Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
