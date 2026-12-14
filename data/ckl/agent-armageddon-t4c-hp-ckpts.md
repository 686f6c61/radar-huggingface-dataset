# CKL/agent-armageddon-t4c-hp-ckpts

## Resumen

`CKL/agent-armageddon-t4c-hp-ckpts` es una coleccion de checkpoints de investigacion (solo pesos) publicada por el usuario CKL, correspondiente a la etapa `T4c_selfplay_hp` de una linea de experimentos denominada "Halo-competition lineage". El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revision `6f9c4b12a95b139af68670a6713616b757923735`), un modelo base de 3B parametros de Mistral AI, y se entrena sobre un juego de artilleria por turnos llamado Crater mediante una combinacion de SFT y self-play con GRPO.

El interes de esta publicacion no reside en sus capacidades generales, sino en su caracter de artefacto de investigacion reproducible: documenta una receta concreta de entrenamiento por refuerzo multi-etapa (imitacion de un profesor, self-play con recompensa conformada y una etapa de control con recompensa aleatoria) sobre un modelo pequeno. El repositorio ocupa 15,4 GB y contiene unicamente pesos en formato safetensors, sin estado del optimizador, logs, datos ni elementos de evaluacion.

Se trata de checkpoints explicitamente no ajustados para uso general. No hay pipeline declarado, no se declaran idiomas soportados y no se han publicado resultados de benchmarks ni evaluaciones. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512; detalles no disponibles) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral 3 3B Base 2512, un transformer decoder-only de 3B parametros de Mistral AI; la model card no aporta detalles adicionales sobre atencion, capas o vocabulario. Sobre esa base se aplica una receta en varias etapas. Primero, un SFT (etapa T2, step 25, repositorio `crater-t2-sft-ckpts`) en el que el modelo imita movimientos de un profesor en el juego de artilleria por turnos Crater, con un prompt de completacion simple. Despues, self-play con GRPO (etapa T4c, `T4c_selfplay_hp`) durante 20 updates, usando una recompensa conformada ("HP-shaped") del entorno `crater_p1_hp` que combina el resultado de la partida, un termino de salud, y penalizaciones por disparos fuera del mapa y por disparos sin dano.

La model card menciona tambien una etapa de control entrenada contra una recompensa aleatoria, lo que sugiere un diseno experimental para comparar el efecto de la senal de recompensa frente a un baseline sin informacion. Los pasos publicados son pasos del optimizador (cada update equivale a 2 pasos), y cada carpeta `ckpt/step-NNNN/` corresponde a un paso guardado, con un `MANIFEST.json` que lista cada fichero con tamano, sha256 y su padre. No se publican estado del optimizador, logs, datos de entrenamiento ni items de evaluacion.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Ministral 3 3B.
- Juego de artilleria por turnos: seleccion de movimientos/disparos en el entorno Crater, objetivo principal del entrenamiento.
- Razonamiento de corto plazo orientado a politica de accion (decision por turno), no a razonamiento general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso fuera del bucle de juego.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en RL para agentes: usar los checkpoints como referencia reproducible de una receta SFT + GRPO con recompensa conformada en un entorno de juego por turnos.
- Estudio de recompensas conformadas: comparar la etapa `hp` frente a la etapa de control con recompensa aleatoria para medir el impacto de la senal de recompensa.
- Analisis de self-play: inspeccionar la evolucion de la politica a lo largo de los 20 updates guardados, paso a paso.
- Reproduccion de experimentos: partir del modelo base y del `MANIFEST.json` para verificar integridad de pesos y reconstruir la linea de checkpoints.
- Benchmark de entornos de juego: utilizar Crater como banco de pruebas para comparar algoritmos de RL sobre un modelo de 3B.
- Docencia y divulgacion: ilustrar un pipeline completo de entrenamiento por refuerzo con checkpoints intermedios publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; los pesos publicados son safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CKL/agent-armageddon-t4c-hp-ckpts | 3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Modelos de 3B comparables (p. ej., Llama 3.2 3B, Qwen2.5 3B) | 3B | no disponible en esta ficha | licencias propias | Hugging Face |

La comparacion relevante es con su propio modelo base: este checkpoint anade una politica entrenada para Crater, a costa de posible degradation en capacidades generales. No se dispone de datos de rendimiento para comparar con alternativas.

## Limitaciones y advertencias

- Checkpoints de investigacion: no estan ajustados para uso general ni para produccion.
- No se publican datos de evaluacion, benchmarks ni items de test; imposible verificar calidad.
- Riesgo de alucinacion y de degradation de capacidades generales tras el entrenamiento especifico en el juego.
- Sesgos: no documentados; se heredan los del modelo base y los del corpus de entrenamiento no publicado.
- Idiomas y contexto: no declarados; no asumir soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad; verificar la licencia del modelo base.
- Sin estado del optimizador ni logs: no es posible reanudar el entrenamiento tal cual.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-t4c-hp-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de la etapa SFT previa (mencionado en la model card): `crater-t2-sft-ckpts` (no se proporciona URL)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
