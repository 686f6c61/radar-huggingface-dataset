# Kai9987kai/SONAPSE-PICO2

## Resumen

SONAPSE-PICO2 es una colección piloto de políticas de refuerzo (reinforcement learning) de tamano minimo basadas en una red GRU de 64 unidades ocultas, cuantizadas a INT4 por filas, con un peso de 14.300 bytes por fichero. El modelo lo desarrolla el autor independiente Kai9987kai y resuelve una tarea concreta: navegar un mundo de rejilla de 13x13 con vista egocéntrica binaria de 5x5 para recoger recursos. No es un modelo de lenguaje ni un transformer generativo, sino un agente de control compacto empaquetado en un formato propio (`.pico2`) con un runtime en C99 y WASM sin dependencias.

La relevancia de esta ficha es acotada: se trata de un experimento de política neuronal ultraligera orientada a despliegue en entornos restringidos (por ejemplo, microcontroladores o navegador vía WASM), no de un modelo de propósito general. La model card es explícita en sus limitaciones: una sola semilla de entrenamiento, validación de 500 episodios por celda, ningún modelo evaluado sobre el split de test bloqueado y ausencia de evidencia de capacidades fuera del benchmark sintético.

El autor publica tres finalistas: una política puramente neuronal entrenada con DAgger y currículo de ruido, una política híbrida con cabezas de creencia que requiere un filtro externo VoteMap de 292 bytes, y variantes de diagnóstico con cabezas de creencia solo para visualización. Los resultados de validación oscilan entre el 74,4 % y el 18,8 % de éxito según el nivel de ruido de flip, lo que da una idea de la fragilidad del sistema bajo perturbaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de 64 unidades ocultas (política de reinforcement learning) |
| Parametros totales | no disponible (peso INT4 de 14.300 bytes por fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: vista egocéntrica binaria de 5x5 sobre rejilla 13x13) |
| Tipos de cuantizacion | INT4 por filas (per-row quantised) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pico2` (especificación en `docs/PICO2_FORMAT_SPEC.md`); runtime C99 / WASM |

## Arquitectura y entrenamiento

La arquitectura es una GRU de 64 unidades ocultas que actúa como política de control sobre un mundo de rejilla de 13x13 con observación egocéntrica binaria de 5x5. Los pesos se cuantizan a INT4 por filas, lo que da un fichero de 14.300 bytes por política. El formato `.pico2` está especificado en `docs/PICO2_FORMAT_SPEC.md` y se ejecuta con un runtime en C99 y WASM sin dependencias, lo que permite desplegarlo en entornos con recursos muy limitados.

El entrenamiento combina reinforcement learning con DAgger y un currículo de ruido (noise-curriculum DAgger) para la variante neuronal. La variante híbrida añade cabezas de creencia (belief heads) que modelan el estado del mundo y se usan junto con un filtro VoteMap de 292 bytes que asume un mundo estático. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO; se trata de entrenamiento por refuerzo sobre una tarea sintética, no de un modelo preentrenado sobre corpus de texto.

## Capacidades

- Control de agente en un mundo de rejilla 13x13 con observación egocéntrica binaria de 5x5.
- Recogida de recursos como tarea objetivo del benchmark sintético.
- Política neuronal pura (variante `pico2_neural_C_noise_h64_int4.pico2`) entrenada con DAgger y currículo de ruido.
- Política híbrida con cabezas de creencia (variante `pico2_hybrid_B_belief_h64_int4.pico2`), pensada para usarse junto con el filtro VoteMap.
- Variantes de diagnóstico (`*_diag.pico2`) con cabezas de creencia adicionales solo para visualización.
- Ejecución en runtime C99 y WASM sin dependencias, apta para entornos embebidos.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Despliegue en microcontroladores o sistemas embebidos: el peso de 14.300 bytes y el runtime C99 sin dependencias permiten ejecutar la política en dispositivos con memoria muy limitada, donde un transformer no cabría.
- Inferencia en navegador vía WASM: el runtime WASM permite integrar el agente en una demo web interactiva del mundo de rejilla sin servidor backend.
- Investigación en políticas ultraligeras: sirve como línea base reproducible para comparar técnicas de cuantización INT4 y currículos de ruido en tareas de control sintéticas.
- Estudio de robustez frente a ruido de observación: las métricas con 5 % y 10 % de flip permiten analizar la degradación de una política GRU pequeña bajo perturbaciones.
- Comparación de enfoques neuronal puro frente a híbrido con creencias: los dos finalistas permiten contrastar empíricamente ambas aproximaciones en el mismo entorno.
- Docencia y prototipado de RL: el formato `.pico2` y el repositorio de tests y protocolo facilitan reproducir el experimento en cursos o talleres.
- Validación de pipelines de cuantización: el fichero de 14.300 bytes sirve para probar herramientas de cuantización por filas y verificar la paridad entre el runtime C99 y el WASM.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (split de validación, una sola semilla, n=500 episodios por celda, semiancho de Wilson aproximado de 4 pp). Ningún modelo se ha evaluado sobre el split de test bloqueado.

| Modelo | Éxito limpio | 5 % flip | 5 % flip + VoteMap |
|---|---|---|---|
| pico2_neural_C_noise_h64_int4.pico2 | 74,4 % | 34,4 % | 62,4 % |
| pico2_hybrid_B_belief_h64_int4.pico2 | 74,2 % | 18,8 % | 64,0 % |

La model card indica además que la robustez de la variante neuronal con un 10 % de ruido de flip sigue siendo pobre (aproximadamente 17 % de éxito). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el fichero de pesos ocupa 14.300 bytes en INT4.
- GPU recomendadas: no requiere GPU; el runtime C99 y WASM está pensado para CPU y entornos embebidos.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores; no se especifican modelos concretos porque el despliegue objetivo no es GPU.
- Opciones de despliegue: runtime propio en C99 y WASM incluido en el repositorio del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas GRU ultraligeras cuantizadas a INT4 para mundos de rejilla) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Validación sobre una sola semilla de entrenamiento y n=500 episodios por celda (semiancho de Wilson aproximado de 4 pp); los intervalos de confianza son amplios.
- Ningún modelo PICO2 se ha evaluado sobre el split de test bloqueado; los números publicados son de validación.
- El resultado de la variante híbrida depende del filtro VoteMap de 292 bytes, que asume un mundo estático; la comparación con la variante neuronal no es equivalente porque son sistemas distintos.
- Una sola tarea sintética: no hay evidencia de inteligencia general ni de capacidades fuera de este benchmark.
- Robustez pobre de la variante neuronal con un 10 % de ruido de flip (aproximadamente 17 % de éxito).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes multi-paso, y no tiene capacidades multilingües.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del entorno sintético descrito.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo equivalente es que la política tome decisiones erróneas bajo distribución desplazada.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-PICO2
- Repositorio con código, tests, protocolo y resultados negativos: https://github.com/kai9987kai/SONAPSE-PICO2-Lab
