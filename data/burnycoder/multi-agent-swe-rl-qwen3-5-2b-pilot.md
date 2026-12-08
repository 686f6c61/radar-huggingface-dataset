# BurnyCoder/multi-agent-swe-rl-qwen3.5-2b-pilot

## Resumen

El modelo `BurnyCoder/multi-agent-swe-rl-qwen3.5-2b-pilot` es un adaptador LoRA (PEFT) construido sobre la base `Qwen/Qwen3.5-2B`. Lo publica el usuario BurnyCoder como artefacto de un experimento de investigación sobre autoaprendizaje multiagente orientado a ingeniería de software. No es un modelo entrenado en sentido estricto: según la propia model card, el run de investigación registró cero pasos de optimizador y el adaptador seleccionado es idéntico al de inicialización, verificado por huellas SHA256 coincidentes.

El propósito del artefacto es servir de evidencia reproducible de un piloto fallido (`pilot_failed`) sobre un pipeline de self-play multiagente con subagentes asíncronos que comparten un único adaptador. La base Qwen3.5-2B permanece congelada, incluyendo el vision tower, los embeddings y la cabeza de salida. El repositorio incluye metadatos de checkpoint, estado de optimizador y RNG, configuración del experimento y un harness de reproducción enlazado.

Por tanto, su relevancia no es funcional como modelo de código, sino metodológica: documenta de forma transparente un resultado negativo, con trazabilidad de commits, hashes y registros de evaluación. Cualquier uso práctico debe partir de la base Qwen3.5-2B, no de este adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parámetros totales | no disponible (adaptador LoRA; base de 2B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-2B) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo PEFT, 0,2 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre `Qwen/Qwen3.5-2B` con revisión base fijada en `15852e8c16360a2fea060d615a32b45270f8a8fc`. Los pesos base, el vision tower, los embeddings y la cabeza de salida están congelados y no se entrenaron. La huella del adaptador es `9312a507ea4ffa381a7dedfb8b880b1169761ac338a899ce4ed6732b0c503958`, idéntica a la del adaptador inicial, lo que confirma que no hubo actualización de pesos.

El entrenamiento previsto era un esquema de self-play multiagente con un único adaptador compartido entre primarios y subagentes asíncronos, con recompensa centrada en longitud y ventaja por episodio. El run registró 0 pasos de optimizador, 2 grupos de recolección completados y 4 episodios del inyector, todos ellos agotando el presupuesto de herramientas sin objetivos de test declarados. El informe guardado tiene estado `pilot_failed`. La configuración de generación del harness une los EOS del modelo base con el EOS de chat del tokenizer y deduplica; la codificación del prompt desactiva el modo de pensamiento (etiquetas think).

## Capacidades

- No se ha demostrado ninguna capacidad adquirida por entrenamiento: el adaptador es equivalente a la inicialización.
- Las capacidades efectivas son las heredadas de Qwen3.5-2B (generación de texto, código, razonamiento), no evaluadas en este artefacto.
- Soporte de tool calling: no verificado en este adaptador.
- Soporte de agentes multi-paso: el harness implementa un bucle multiagente, pero sin política entrenada.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento: desactivado explícitamente en la codificación de prompt del harness.

## Casos de uso

- Reproducción de investigación: ejecutar el harness fijado en el commit `94aa99c07aec64b9205b1808451590d8ad9a9fd0` para regenerar tablas, figuras y el informe sin llamadas al modelo, útil para auditar resultados negativos.
- Estudio de metodología de self-play: analizar los registros crudos (tokens de prompt, tokens de acción, log-probabilidades de comportamiento, versiones de política e identidades padre) para entender por qué el piloto no arrancó.
- Verificación de integridad de artefactos: usar `bundle-inventory.json` y los hashes SHA256 para validar la cadena de custodia de un checkpoint de investigación.
- Docencia sobre resultados negativos: ejemplo real de publicación transparente de un experimento fallido con trazabilidad completa.
- Punto de partida para replicar el pipeline: reutilizar la configuración de generación y el contrato `ModelConfig`/`LocalPolicy` como esqueleto para un nuevo run con pasos de optimizador efectivos.
- Auditoría de evaluaciones SWE: examinar las 208 entradas PASS_TO_PASS fallidas y los 50 parches vacíos para estudiar modos de fallo del grader, no del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente métricas del piloto: 208 entradas de fallo PASS_TO_PASS en 9 filas puntuadas, 50 de 50 parches humanos vacíos, 32 tareas seleccionadas de 38 filas elegibles sobre un dataset fijado de 500 filas, y un intervalo posible de cambio neto de -11 a +3 resoluciones sobre 32 (-34,38 a +9,38 puntos porcentuales). Estos datos describen el piloto, no el rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; la base de 2B en fp16 requiere aproximadamente 4-5 GB, cifra orientativa no confirmada en la información.
- GPU recomendadas: no disponibles en la información; el harness documenta un entorno GPU específico en el repositorio de investigación.
- GPU de consumo: previsiblemente viable con la base de 2B, sin datos confirmados.
- Despliegue: el harness propio (`multi_agent_ssr.model.LocalPolicy`) es la vía documentada; vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| multi-agent-swe-rl-qwen3.5-2b-pilot | LoRA sobre 2B | no disponible | apache-2.0 | Adaptador sin entrenar (0 pasos) |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible | Modelo base funcional |
| Adaptadores SWE-RL públicos | variable | variable | variable | no disponible |

La comparación relevante es con la propia base Qwen3.5-2B: este adaptador no aporta mejora medible sobre ella y no debe sustituirla en producción.

## Limitaciones y advertencias

- No es un checkpoint entrenado: cero pasos de optimizador y pesos idénticos a la inicialización.
- El informe guardado declara `pilot_failed`; la hipótesis de aprendizaje no se probó.
- Los 50 parches puntuados están vacíos y 208 fallos PASS_TO_PASS no implican regresiones causadas por el agente.
- El solapamiento parcial, la memorización y la exposición en preentrenamiento de las referencias permanecen desconocidos.
- Repetir el muestreo no garantiza reproducir las acciones bit a bit.
- Sesgos y alucinaciones: no evaluados en este artefacto; heredables de la base.
- Licencia apache-2.0 en el adaptador, pero la licencia de la base Qwen3.5-2B debe verificarse por separado antes de uso comercial.
- No usar como modelo de código en producción sin un entrenamiento real y evaluación posterior.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/multi-agent-swe-rl-qwen3.5-2b-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del harness: https://github.com/BurnyCoder/multi-agent-llm-self-play-reinforcement-learning-for-software-engineering/tree/94aa99c07aec64b9205b1808451590d8ad9a9fd0
- Configuración de generación del harness: https://github.com/BurnyCoder/multi-agent-llm-self-play-reinforcement-learning-for-software-engineering/blob/94aa99c07aec64b9205b1808451590d8ad9a9fd0/src/multi_agent_ssr/model.py
- PEFT auto (referencia de revisión): https://github.com/huggingface/peft/blob/v0.21.2/src/peft/auto.py#L104
