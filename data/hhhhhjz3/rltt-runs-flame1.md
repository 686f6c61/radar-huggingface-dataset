# hhhhhjz3/rltt-runs-flame1

## Resumen

`rltt-runs-flame1` no es un modelo entrenado, sino un artefacto de investigación: una copia del directorio de ejecución `/tmp/rltt-2710253` del nodo de cómputo `orchard-flame-1`, capturada el 10 de diciembre de 2026 antes de que finalizara la asignación del nodo. Ocupa aproximadamente 29,1 GB en el repositorio de Hugging Face y está publicado por el usuario `hhhhhjz3` bajo la etiqueta `research-artifacts`, sin licencia declarada ni idiomas especificados.

El contenido son directorios de entrenamiento con RL (el prefijo `rltt` y los nombres `grpo-base-step100`, `verl-per_context_rb-ragged-c0-an-s2base-cfg3-...` apuntan a GRPO y a la librería verl), checkpoints intermedios, modelos base de partida, scripts de lanzamiento y evaluación, y registros de ejecución. Los pesos presentes en `assets-joint/` corresponden a Ouro-1.4B de ByteDance, bajo licencia Apache-2.0, según la propia model card.

Su relevancia es acotada: sirve para reproducir o auditar una ejecución concreta de entrenamiento con refuerzo, no para inferencia directa como modelo de propósito general. No hay pipeline declarado ni model card de uso; el README es una guía de restauración de archivos comprimidos con zstd y tar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de ejecución; los pesos base son Ouro-1.4B, arquitectura no detallada en la información) |
| Parametros totales | no disponible (los modelos de partida son Ouro-1.4B, ~1,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan checkpoints en formato de entrenamiento y una exportación `huggingface/`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el artefacto; los modelos Ouro-1.4B incluidos son Apache-2.0 |
| Formato de pesos | safetensors (tag del repo); checkpoints de verl con ficheros por rango (modelo, optimizador, extra-state) y exportación `huggingface/` |

## Arquitectura y entrenamiento

El artefacto documenta una ejecución de entrenamiento con refuerzo sobre modelos Ouro-1.4B, lanzada con la librería verl (carpeta `source-verl/`) y con configuraciones identificadas como `grpo-base-step100`, lo que sugiere GRPO (Group Relative Policy Optimization) como algoritmo. La ejecución principal, `verl-per_context_rb-ragged-c0-an-s2base-cfg3-168100-20261117`, conserva su checkpoint en el paso 30 (`global_step_30/actor`) con ficheros por rango de modelo, optimizador y estado extra, además de una exportación en formato Hugging Face.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de SFT, RLHF o DPO más allá del propio bucle de RL. Tampoco se especifican innovaciones técnicas de arquitectura o decodificación. El valor técnico del artefacto está en la trazabilidad: se incluyen los snapshots de código de los lanzadores (`source-verl/`, `source-queue/`, `source-eval/`), los registros de ejecución (`records/`, `resume/`) y las salidas de evaluación (`followups.tar.zst`, con `samples.jsonl` y resúmenes).

## Capacidades

- No es un modelo desplegable: no hay pipeline, model card de uso ni pesos de inferencia documentados como tales.
- Contiene checkpoints exportados en formato Hugging Face (`global_step_30/actor/huggingface/`) que podrían cargarse con las librerías estándar, aunque sin garantías de calidad ni de configuración.
- Incluye scripts de lanzamiento y evaluación (`tmp/`) que documentan el procedimiento experimental.
- Incluye salidas de evaluación en `samples.jsonl`, útiles para analizar el comportamiento del checkpoint.
- No se declaran capacidades de tool calling, agentes, multilingüismo, visión ni audio.
- Los modelos base Ouro-1.4B incluidos en `assets-joint/` sí son modelos de lenguaje de ByteDance con sus propias model cards, pero sus capacidades no se detallan en esta información.

## Casos de uso

- Reproducción de experimentos de RL: restaurar los archivos comprimidos con `zstd -dc records.tar.zst | tar -xf -` y reutilizar los snapshots de `source-verl/` para relanzar la ejecución con la misma configuración.
- Auditoría de una ejecución de entrenamiento: revisar `records/` y `resume/` para reconstruir hiperparámetros, semillas y estados intermedios del paso 30.
- Análisis de curvas de aprendizaje: las salidas de `followups.tar.zst` permiten comparar `samples.jsonl` con los resúmenes y evaluar la evolución del checkpoint.
- Investigación sobre GRPO: el par `grpo-base-step100` y la configuración `verl-per_context_rb-ragged-c0-an-s2base-cfg3` sirven como referencia para estudiar variantes de optimización relativa de grupo.
- Docencia y formación: el directorio es un ejemplo realista de la estructura de una ejecución en clúster con verl, útil para explicar organización de checkpoints y artefactos.
- Punto de partida para fine-tuning: cargar la exportación `huggingface/` del paso 30 y continuar el entrenamiento con otro algoritmo, siempre que se acepten las limitaciones de un checkpoint intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 29,1 GB para el repositorio completo; los archivos comprimidos requieren espacio adicional al descomprimirse (`followups.tar.zst` pasa de 0,4 GiB a 1,8 GiB).
- VRAM para inferencia: no disponible; dependería del checkpoint concreto cargado. Para un modelo de ~1,4B en fp16 se estiman del orden de 3-4 GB, pero no se confirma en la información.
- GPU recomendadas: no disponible. La ejecución original se lanzó en un nodo de clúster (`orchard-flame-1`) con verl y vLLM, lo que sugiere GPUs de datacenter (A100/H100), aunque no se especifica el modelo exacto.
- GPU de consumo: probablemente viable para cargar la exportación `huggingface/` de 1,4B en una RTX 4090 o similar, sin datos confirmados.
- Despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto; los scripts de `tmp/` usan vLLM para evaluación según la mención de cachés de vLLM en las notas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Naturaleza |
|---|---|---|---|---|---|
| rltt-runs-flame1 | no disponible (~1,4B en los pesos base) | no disponible | no disponible | Hugging Face, 29,1 GB | Artefacto de ejecución |
| Ouro-1.4B (ByteDance) | ~1,4B | no disponible en esta información | Apache-2.0 | Hugging Face | Modelo de lenguaje |
| Checkpoints públicos de verl | variable | variable | variable | Hugging Face | Artefactos de entrenamiento |

La comparación directa no es posible porque `rltt-runs-flame1` no es un modelo con rendimiento medido, sino un volcado de directorio de entrenamiento. Frente a otros artefactos de verl, su interés es la reproducibilidad completa del entorno (código, registros, evaluación y checkpoint).

## Limitaciones y advertencias

- No es un modelo listo para producción: no hay pipeline, model card de uso ni evaluación de calidad publicada.
- Licencia no declarada: el uso comercial del artefacto es incierto; los pesos Ouro-1.4B incluidos son Apache-2.0, pero el resto del contenido no tiene términos explícitos.
- El checkpoint del paso 30 es intermedio; su calidad no está validada y puede estar por debajo del modelo base.
- Los nombres de entidad y usuario de Weights & Biases están anonimizados como `<wandb-entity>` y `<wandb-user>`, y las rutas de configuración apuntan al clúster original, lo que complica la reproducción directa.
- No se incluyen las cachés del nodo (vLLM, TorchInductor, Triton, Hugging Face, W&B) ni el directorio `paper/` de los snapshots de código; `SYMLINKS.tsv` lista lo omitido.
- Los archivos comprimidos con zstd requieren herramientas adicionales y espacio en disco para su restauración.
- Riesgo de alucinación y sesgos: no evaluables sin ejecutar el checkpoint; no hay información al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/rltt-runs-flame1
- Modelos Ouro-1.4B de ByteDance (referenciados en `assets-joint/`, Apache-2.0): no disponible el enlace exacto en la información
- Librería verl (mencionada en `source-verl/`): no disponible el enlace exacto en la información
