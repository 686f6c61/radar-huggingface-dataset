# hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-2ep

## Resumen

Qwen3.5-27B-1225-SkillPair-WithSkill-2ep es un ajuste fino (SFT) completo del decodificador de texto del modelo Qwen/Qwen3.5-27B, publicado por el usuario hwanchang00 en Hugging Face bajo licencia Apache 2.0. El checkpoint ha sido entrenado durante 2 épocas sobre trayectorias de tipo Mini-SWE generadas en un entorno aceptado (Accepted environment) con habilidades (skills) integradas, según indica el autor en la model card.

El modelo conserva el tamaño completo del base: 27 781 427 952 parámetros (aproximadamente 27,8 mil millones) y los pesos se distribuyen en un repositorio de 55,6 GB en formato safetensors. Está etiquetado con el identificador de arquitectura qwen3_5 y como finetune del modelo base oficial de Qwen.

Su relevancia es limitada en el panorama público: cuenta con 0 descargas y 0 me gusta en el momento de la consulta, y la model card no aporta detalles sobre hiperparámetros, datos de evaluación ni recetas de inferencia. Es, por tanto, un experimento de investigación personal (ablation sobre uso de skills en trayectorias agénticas) más que un checkpoint listo para producción. La licencia Apache 2.0 es permisiva y viene heredada del base, aunque conviene revisar los términos del propio Qwen3.5-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (identificador: qwen3_5), no se especifican detalles adicionales |
| Parametros totales | 27 781 427 952 (~27,8 B) |
| Parametros activos | No es un modelo MoE, o al menos no se indica; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles publicados por el autor (ninguno oficial en el repo) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del decodificador de texto completo de Qwen/Qwen3.5-27B. No se introduce ningún cambio estructural declarado: el repositorio solo publica los pesos resultantes del ajuste, manteniendo la arquitectura transformer decoder-only del base Qwen 3.5.

El entrenamiento consistió en 2 épocas sobre trayectorias de Mini-SWE generadas con entorno "Accepted" y con skills habilitadas. El fichero de datos de entrenamiento (with_skill.jsonl.zst) está enlazado en un repositorio privado del propio autor, por lo que la composición exacta del dataset, el número de tokens vistos, la secuencia de entrenamiento y si hubo procesos de RLHF, DPO o similares no se documentan. Tampoco se especifican hiperparámetros (learning rate, batch size, longitud máxima de secuencia, uso de packing o FlashAttention). La única palanca experimental explícita es el uso de skills como parte de la generación de trayectorias, consistente con un experimento de ablación (el repositorio de datos se llama data_ablation_1225).

## Capacidades

- Generación de texto autoregresiva, heredada del base Qwen3.5-27B.
- Razonamiento de múltiples pasos orientado a tareas agénticas tipo SWE (software engineering), dado que el SFT se realizó sobre trayectorias Mini-SWE.
- Uso de "skills" como componente explícito del flujo de agentes en el entrenamiento (no se especifica el formato esperado).
- Capacidad de seguir instrucciones generales: el SFT sobre trayectorias puede degradar parcialmente esta capacidad, no se han publicado evaluaciones que lo verifiquen.
- Soporte de tool calling / function calling: no documentado en la model card; debe verificarse empíricamente.
- Capacidades multilingües: no disponible.
- Modo thinking o etiquetas think: no documentado.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación en agentes SWE: reproducir y comparar el efecto de incorporar skills en trayectorias Mini-SWE frente al checkpoint base Qwen3.5-27B, que es el objetivo declarado del experimento de ablación.
- Análisis de trayectorias agénticas: usar el modelo para auditar la calidad de las trayectorias generadas en un entorno Accepted y estudiar fallos de razonamiento multi-paso.
- Prototipado de agentes de resolución de tareas de código en entornos controlados (sandbox), aprovechando que el ajuste se hizo específicamente sobre este tipo de trayectorias.
- Base para segundos ajustes: al ser un safetensors de 27,8 B con licencia Apache 2.0, puede servir como punto de partida para SFT adicional en dominios específicos.
- Evaluación comparativa interna: emplearlo como línea base en benchmarks propios de agentes junto con Qwen3.5-27B y al menos otro SFT del mismo autor (existe un SkillPair correspondiente en el nombre del repo).
- Despliegue experimental en investigación: útil para estudiar prompts de skills y su efecto en la longitud y calidad de trayectorias, mediante vLLM u Ollama en un clúster de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el proceso de entrenamiento (2 épocas sobre with_skill.jsonl.zst) y no incluye métricas de evaluación, líneas base comparadas ni resultados de ablation.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: ~55-58 GB solo para pesos; con activaciones y KV cache, se recomienda al menos 80 GB de VRAM.
- VRAM estimada cuantizado a 8 bits: ~30-35 GB.
- VRAM estimada cuantizado a 4 bits (GPTQ/AWQ/GGUF Q4): ~15-20 GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200, A800 80GB. En 2x RTX 4090 (48 GB totales) cabe en bf16 con tensor parallelism, y en una única RTX 4090 24 GB solo con cuantización 4-bit.
- Despliegue: vLLM, SGLang y TGI para servidores; llama.cpp y Ollama para cuantizaciones GGUF (no publicadas por el autor, habría que convertirlas).
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- A tener en cuenta: no existe una cuantización oficial en el repositorio, por lo que cualquier versión comprimida debe generarse a partir de los safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-1225-SkillPair-WithSkill-2ep | ~27,8 B | No disponible | No disponible (0 descargas, 0 likes) | apache-2.0 | Hugging Face, sin cuantizaciones |
| Qwen/Qwen3.5-27B (base oficial) | ~27,8 B (según tamano del finetune) | No disponible | No disponible aquí | Apache 2.0 | Hugging Face, ampliamente disponible |
| SkillPair sin skill (según nombre del repo, si existe) | No disponible | No disponible | No disponible | no disponible | no disponible |
| Alternativas de ~30 B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la única comparación directa razonable es con el checkpoint Qwen/Qwen3.5-27B del que deriva; no se dispone de datos de benchmark del finetune que permitan establecer la dirección de la mejora.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks, por lo que no es posible afirmar que el ajuste mejore al modelo base en ninguna métrica.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, y sin issues ni discusiones documentadas; prácticamente sin validación externa.
- Dataset de entrenamiento privado: with_skill.jsonl.zst está en un repositorio de datasets del autor con permisos restringidos, lo que impide auditar la composición, posibles sesgos o procedencia del contenido.
- Riesgo de sobreajuste al dominio Mini-SWE: un SFT de 2 épocas sobre trayectorias específicas puede degradar capacidades generales del base (chat, matemáticas, otros idiomas), efecto que no se ha medido.
- Riesgo de alucinación: no documentado ni mitigado en la model card más allá de lo que aplique al base Qwen3.5-27B.
- Idiomas: no disponibles; probablemente heredados del base, sin confirmación.
- Formato de prompts y de skills no documentado: integrarlo tal cual puede requerir ingeniería inversa a partir de las trayectorias de entrenamiento.
- Licencia: apache-2.0 declarada para el finetune; en cualquier caso hay que respetar los términos originales del Qwen3.5-27B base y la política de la organización.
- Para producción: no recomendado sin evaluación propia; tratar como artefacto de investigación.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-SkillPair-WithSkill-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de entrenamiento (private, con acceso restringido): https://huggingface.co/datasets/hwanchang00/data_ablation_1225
- Otros enlaces (paper, blog, demo, repositorio): no disponibles en la información proporcionada.
