# Kai9987kai/SONAPSE-PICO2

## Resumen

SONAPSE-PICO2 es un conjunto de políticas de reinforcement learning basadas en GRU (GRU-64) cuantizadas a INT4 por fila, con un tamaño de 14.300 bytes cada una, diseñadas para un entorno de rejilla de 13x13 con recolección de recursos y una vista egocéntrica binaria de 5x5. Lo desarrolla Kai9987kai y se publica bajo licencia MIT en un repositorio de Hugging Face con formato propietario `.pico2` y runtime en C99/WASM sin dependencias.

El modelo no es un LLM ni un modelo de lenguaje: se trata de un piloto experimental de políticas tiny para un benchmark sintético concreto. Su relevancia radica en la cuantización agresiva (INT4 per-row) y en el enfoque de robustez frente a ruido en observaciones (5% flip), con un resultado de 62,1% de éxito en el split de test bloqueado cuando se combina la política híbrida con el filtro VoteMap, frente al 10,8% de PICO1 GRU-256 INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (GRU-64) |
| Parametros totales | no disponible (tamaño de fichero 14.300 bytes en INT4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vista egocéntrica 5x5 binaria; entorno 13x13) |
| Tipos de cuantizacion | INT4 per-row |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pico2` (spec en `docs/PICO2_FORMAT_SPEC.md`) |

## Arquitectura y entrenamiento

La arquitectura es una GRU-64 (64 unidades recurrentes) que opera sobre una observación egocéntrica binaria de 5x5 en un mundo de rejilla 13x13. Los pesos se cuantizan a INT4 por fila, lo que reduce cada política a 14.300 bytes. El runtime es C99/WASM sin dependencias, orientado a despliegue embebido o en navegador.

El entrenamiento combina reinforcement learning con DAgger y un currículo de ruido (noise-curriculum) para mejorar la robustez ante perturbaciones en las observaciones. Existen dos variantes: una política neural (`pico2_neural_C_noise_h64_int4.pico2`) y una política híbrida con cabezas de creencia (`pico2_hybrid_B_belief_h64_int4.pico2`) que debe usarse junto con el filtro VoteMap de 292 bytes. También hay versiones `_diag` con cabezas de creencia para visualización. Se probó además una GRU-128 (40.284 bytes, seed 0) con resultados de 77,4% / 43,2% / 58,8% en validación.

## Capacidades

- Control de agente en un entorno de rejilla 13x13 con recolección de recursos y observación egocéntrica 5x5 binaria.
- Política reactiva basada en estado parcial (vista local), no en mapa completo.
- Robustez frente a ruido de observación (5% flip) mediante currículo de ruido y, en la variante híbrida, con filtro VoteMap.
- Variante híbrida con cabezas de creencia para filtrar observaciones (asume mundo estático).
- Formato compacto INT4 con runtime C99/WASM sin dependencias.
- No soporta tool calling, ni agentes multi-paso, ni capacidades multilingües, ni visión, ni audio.

## Casos de uso

- Investigación en robustez de políticas tiny: usar el benchmark y las recetas de noise-curriculum DAgger para estudiar cómo el ruido en observaciones degrada el éxito y cómo mitigarlo con filtros de creencia.
- Despliegue en entornos embebidos o WASM: el runtime C99/WASM sin dependencias y los 14.300 bytes por política permiten ejecutar el agente en navegador o microcontrolador para demos de RL.
- Comparación de cuantización INT4 per-row: evaluar la pérdida de rendimiento frente a GRU-256 INT4 (PICO1) en el mismo entorno y split de test.
- Estudio de filtros de creencia (VoteMap): analizar cuándo un filtro de 292 bytes mejora la robustez (62,1% vs 35,1% en 5% flip) y sus supuestos (mundo estático).
- Reproducción de resultados negativos: el repositorio incluye protocolo, tests y resultados negativos, útil para metodología de evaluación con split bloqueado (n=2.000).
- Docencia en RL: ejemplo minimalista de GRU-64 con DAgger y currículo de ruido para explicar robustez y evaluación estadística (Wilson, Holm).

## Benchmarks y rendimiento

Resultados en validación (n=500 episodios por celda, semilla única para los finalistas):

| Modelo | Clean | 5% flip | 5% flip + VoteMap |
|---|---:|---:|---:|
| PICO2 neural (14,3 KB) | 74,4% | 34,4% | 62,4% |
| PICO2 hybrid (14,3 KB) | 74,2% | 18,8% | 64,0% |
| GRU-128 seed 0 (40.284 B) | 77,4% | 43,2% | 58,8% |

Replicación con 3 semillas (validación): receta noise-curriculum 72,4% clean / 32,1% a 5% flip, frente a 76,1% / 11,5% de la receta simple. La ventaja de las cabezas de creencia de la híbrida no se replicó (A_base+VoteMap 65,7% vs B 64,3% a 5% flip).

Split de test bloqueado (n=2.000, evaluado una vez):

| Modelo | Clean | 5% flip |
|---|---:|---:|
| PICO1 GRU-256 INT4 (126,5 KB) | 80,7% | 10,8% |
| PICO2 neural (14,3 KB) | 72,1% | 35,1% |
| PICO2 hybrid + VoteMap | 73,2% | 62,1% |

Mejora de robustez a 5% de ruido: +24,3 pp neural (Holm p<1e-80). No inferioridad en clean frente a PICO1 (margen 3 pp) falló (-8,7 pp).

## Requisitos de hardware

- VRAM: no disponible; el tamaño de la política es de 14.300 bytes, por lo que la inferencia cabe en cualquier dispositivo con runtime C99/WASM.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en consumer GPU: sí, y también en CPU, microcontrolador o navegador vía WASM.
- Opciones de despliegue: runtime C99/WASM sin dependencias proporcionado por el autor; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Clean | 5% flip | Licencia |
|---|---|---:|---:|---:|---|
| PICO2 neural | GRU-64 INT4 | 14,3 KB | 72,1% (test) | 35,1% | MIT |
| PICO2 hybrid + VoteMap | GRU-64 INT4 + filtro | 14,3 KB + 292 B | 73,2% (test) | 62,1% | MIT |
| PICO1 GRU-256 INT4 | GRU-256 INT4 | 126,5 KB | 80,7% (test) | 10,8% | no disponible |
| PICO2 GRU-128 (seed 0) | GRU-128 | 40.284 B | 77,4% (val) | 43,2% (val) | MIT |

## Limitaciones y advertencias

- Los números de validación corresponden a modelos de una sola semilla; las semillas 1-2 se ejecutaron solo para comparación.
- n=500 episodios por celda en validación (semiancho de Wilson ~4 pp).
- El resultado híbrido depende del filtro VoteMap de 292 bytes y asume un mundo estático; neural e híbrido son sistemas distintos.
- Una única tarea sintética; no es evidencia de inteligencia general ni de nada fuera de este benchmark.
- La robustez neural a 10% de ruido flip sigue siendo pobre (~17% de éxito).
- No inferioridad en clean frente a PICO1 falló (-8,7 pp).
- La receta de entrenamiento no está confirmada (dos modelos concretos, una semilla cada uno).
- Licencia MIT: permite uso comercial, pero el modelo solo sirve para el benchmark descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-PICO2
- Repositorio de código, tests, protocolo y resultados negativos: https://github.com/kai9987kai/SONAPSE-PICO2-Lab
- Especificación del formato: `docs/PICO2_FORMAT_SPEC.md` (dentro del repositorio de GitHub)
