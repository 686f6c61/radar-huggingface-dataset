# ieuze/couplet-qwen3.5-2b

## Resumen

couplet-qwen3.5-2b es un ajuste fino especializado en generacion de pareados chinos (对联, "duilian") desarrollado por el usuario ieuze a partir del modelo base Qwen/Qwen3.5-2B-Base. El modelo parte del tronco puramente textual de Qwen3.5 (clase Qwen3_5ForCausalLM, con el codificador visual eliminado) y ha sido entrenado en dos etapas sobre el dataset wb14123/couplet, con 761.951 pares de entrenamiento: primero un SFT con LoRA de rango 64 sobre las 12 proyecciones y despues un GRPO con reglas de metrica verificables.

La tarea que aborda es muy concreta: dado un verso superior (上联), generar un verso inferior (下联) que respete las restricciones formales de la poesia pareada china clasica, como la igualdad de caracteres por verso, la alternancia de tonos en posiciones pares (平仄) y la correspondencia semantica entre caracteres. Es relevante porque demuestra como un modelo pequeno (1,88 mil millones de parametros) puede superar en una tarea de dominio cerrado a sistemas anteriores mediante post-entrenamiento con recompensas programaticas.

El modelo tiene 1.881.825.088 parametros en BF16, un repositorio de 3,8 GB y esta publicado bajo licencia AGPL-3.0, heredada del dataset de entrenamiento. Su ambito linguistico es exclusivamente el chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM, tronco textual sin codificador visual) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 en su variante puramente textual. El autor indica explicitamente que se ha eliminado el codificador visual del modelo base, por lo que solo se conserva el tronco de lenguaje. Sobre esa base se aplico un ajuste en dos etapas: una primera fase de SFT con LoRA de rango r=64 sobre las 12 proyecciones de atencion y MLP, y una segunda fase de GRPO (Group Relative Policy Optimization) guiada por reglas de metrica verificables, es decir, recompensas programaticas que comprueban el cumplimiento de las restricciones formales del pareado en lugar de un modelo de recompensa aprendido.

El dataset de entrenamiento es wb14123/couplet, con 761.951 ejemplos y un proceso declarado de limpieza estricta para evitar fugas entre entrenamiento y evaluacion. El resultado son pesos BF16 listos para inferencia. La innovacion tecnica principal no esta en la arquitectura sino en el esquema de post-entrenamiento: usar RL con verificadores de reglas para imponer restricciones estructurales duras (longitud, tono, correspondencia) que el SFT por si solo no garantiza de forma consistente.

## Capacidades

- Generacion de versos inferiores de pareados chinos a partir de un verso superior, con control de longitud y estructura.
- Cumplimiento de reglas de metrica clasica: alineacion de caracteres, alternancia de tonos en posiciones pares y espejo de caracteres repetidos.
- Generacion determinista cuando se usa decodificacion greedy (do_sample=False), util para resultados reproducibles.
- Capacidad de generar pareados tanto de estilo clasico como moderno, segun el prompt.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino; no se documenta soporte de otros idiomas.
- Modo thinking, vision o audio: no disponible (el codificador visual fue eliminado y no se documentan modos especiales).

## Casos de uso

- Generacion asistida de pareados para plataformas culturales y educativas: el modelo recibe un verso superior y devuelve un verso inferior que respeta las reglas de tono y longitud, adecuado para herramientas de ensenanza de poesia clasica china.
- Filtrado y validacion de pareados en pipelines de contenido: gracias a las reglas verificables usadas en entrenamiento, el modelo puede generar candidatos que despues se validan automaticamente con los mismos verificadores.
- Aplicaciones de entretenimiento y juegos de palabras en chino: generacion de pareados para festividades, bodas o eventos, con estilo clasico o moderno segun el prompt.
- Investigacion en RL con recompensas programaticas: el modelo sirve como caso de estudio reproducible de GRPO con verificadores de reglas sobre un dominio de estructura formal estricta.
- Generacion de datos sinteticos de pareados para aumentar corpus de entrenamiento de otros modelos, dado su rendimiento en el conjunto de validacion clasico (92,8% de Strict Pass).
- Despliegue en entornos con recursos limitados: con 1,88B de parametros en BF16 cabe en GPUs de consumo alto y puede cuantizarse a 8 o 4 bits para GPUs mas modestas, lo que lo hace viable para servicios de baja latencia en produccion.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Conjunto clasico reservado (N=2.000), Strict Pass | 92,8% (96,5% con fallback de reglas de una pasada) |
| Conjunto clasico reservado, alineacion de caracteres | 99,8% |
| Conjunto clasico reservado, espejo de caracteres repetidos | 78,8% |
| Conjunto clasico reservado, tonos en posiciones pares | 0,940 |
| Conjunto de prueba moderno de 5 categorias (N=100), Strict Pass | 47,0% (56,0% con fallback) |
| Conjunto moderno, espejo de repeticiones y palindromos | 65,4% |
| Evaluacion ciega anonima con 3 jueces y mayoria (2.400 casos) frente a binwang-2017 | 68,5% (clasico) / 86,0% (moderno) |
| Evaluacion ciega frente a t5-2022 | 70,5% (clasico) / 80,5% (moderno) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones; en la practica unos 5-6 GB para inferencia con contexto corto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits, alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas para BF16 (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090, A100, H100). Para cuantizacion de 4 bits basta con GPUs de 4 GB.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: transformers con Qwen3_5ForCausalLM, vLLM (si soporta la arquitectura Qwen3.5), llama.cpp u Ollama previa conversion a GGUF, y TGI si la arquitectura esta soportada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| couplet-qwen3.5-2b | 1,88B | no disponible | Pareados chinos con SFT + GRPO | AGPL-3.0 | Hugging Face |
| binwang-2017 | no disponible | no disponible | Generacion de pareados (referencia historica) | no disponible | no disponible |
| t5-2022 | no disponible | no disponible | Generacion de pareados basada en T5 | no disponible | no disponible |

Los dos modelos de referencia (binwang-2017 y t5-2022) se citan en la model card como contrincantes en la evaluacion ciega, pero no se dispone de sus especificaciones tecnicas detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento cae de forma notable en el conjunto moderno (47,0% de Strict Pass) frente al clasico (92,8%), lo que indica menor robustez fuera del dominio clasico.
- El espejo de caracteres repetidos en el conjunto clasico es del 78,8%, por debajo del resto de metricas; los pareados con repeticiones pueden fallar.
- El modelo esta entrenado exclusivamente en chino; no se debe esperar calidad en otros idiomas.
- Riesgo de alucinacion en contenidos semanticos: las reglas formales se verifican, pero la coherencia semantica entre versos no esta garantizada por los verificadores.
- Licencia AGPL-3.0: el uso comercial en servicios en red implica obligaciones de liberacion de codigo derivado; revisar antes de integrar en productos propietarios.
- El dataset de entrenamiento puede contener sesgos culturales o de estilo propios de la poesia pareada tradicional.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de despliegues con prompts largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ieuze/couplet-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wb14123/couplet
