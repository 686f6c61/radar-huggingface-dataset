# luckycharm99/weightspace-experiment

## Resumen

MiniFlashNextLM (v2.0) es un prototipo de investigación de 196,5 millones de parámetros (274 millones contando todos los tensores del repositorio) desarrollado por el usuario luckycharm99. Se trata de un banco de pruebas para "weight-space surgery": un mecanismo que permite acoplar y desacoplar módulos de capacidad de dominio (expertos) sobre un modelo base congelado, de forma bit-exacta, junto con una capa de abstención condicionada por presencia. La arquitectura es una miniatura híbrida 3:1 de Gated Delta Net (GDN) y atención, con residual gated de cuatro ramas y MoE de grano fino, inspirada en Qwen3.8-Flash-Next.

El modelo base se entrenó desde cero sobre 245 millones de tokens de FineWeb-Edu (aproximadamente una época Chinchilla para su tamaño), y cada experto se entrenó durante solo 600 pasos sobre alrededor de 1 millón de tokens sintéticos. El autor advierte explícitamente de que la calidad de generación es pobre por diseño: el experto matemático produce formato correcto pero números incorrectos, y los expertos de código y SQL generan sintaxis válida con lógica errónea. La contribución real es el mecanismo de cirugía de pesos, no el rendimiento de la tarea.

Es relevante ahora porque demuestra, a escala pequeña y con coste reducido, una técnica de modularidad de capacidades (intercambio de expertos sin reentrenar el base) y una política de abstención verificable (100 % de precisión en circuito, 279/320 en rejilla), dos ingredientes que interesan a quienes investigan modelos componibles y control de alucinaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida 3:1 GDN:atención, residual gated de 4 ramas, MoE de grano fino (mini Qwen3.8-Flash-Next) |
| Parámetros totales | 274.176.640 (metadatos Hub); base congelado de 196,5 M; 509 tensores en F32 |
| Parámetros activos | No disponible (MoE de grano fino; no se detalla el número de expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en F32; contenedores GGUF v3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (base 1,05 GB; expertos 24 MB cada uno) + `abstention_circuit.pt` (19 KB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida 3:1 entre Gated Delta Net (GDN, atención lineal con estado recurrente) y atención estándar, con un residual gated de cuatro ramas y una capa MoE de grano fino. Sobre el base congelado se acoplan "bundles" de expertos de dominio que se pueden adjuntar, separar e intercambiar de forma bit-exacta (verificado en ida y vuelta). La capa de abstención es un circuito lineal de 512 a 8 sobre el estado oculto final, con la regla lógica `ABSTAIN ⟺ needed ≠ general ∧ ¬present[needed]`: el modelo se abstiene cuando la tarea requiere una capacidad que no está presente en el ensamblaje actual.

El base se entrenó desde cero sobre 245 M de tokens de FineWeb-Edu (≈1 época Chinchilla para 196,5 M de parámetros). Cada uno de los siete expertos (math, code, sql, regex, chess, logics, units) se entrenó 600 pasos sobre ~1 M de tokens sintéticos. No se indica si hubo RLHF, DPO ni SFT posterior. Los resultados de pérdida por experto (con vs. sin experto) son: code 6,61→0,81; logics 7,10→0,91; sql 7,42→2,05; regex 6,66→2,71; units 5,16→1,66; chess 8,00→5,34; math 2,92→1,77.

## Capacidades

- Generación de texto en inglés sobre el dominio de FineWeb-Edu (calidad limitada por diseño).
- Intercambio de módulos de capacidad (expertos de math, code, sql, regex, chess, logics, units) con acoplamiento y desacoplamiento bit-exacto.
- Abstención condicionada por presencia: circuito lineal de 512→8 con 100 % de precisión en held-out (8 clases) y 279/320 (87,2 %) en rejilla; seguridad en ensamblaje vacío 11/12.
- Razonamiento multi-paso: no disponible como capacidad validada; el autor indica que el rendimiento de tarea es pobre.
- Tool calling / function calling: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de pensamiento, visión y audio no disponibles.

## Casos de uso

- Investigación en modularidad de modelos: usar el base congelado y los bundles de expertos para estudiar cómo se localiza y transfiere una capacidad de dominio sin reentrenar el modelo completo, gracias al acoplamiento bit-exacto.
- Experimentos de control de alucinaciones: integrar el circuito de abstención (512→8) como capa de decisión para medir falsos positivos y negativos en un entorno controlado con 8 clases de tarea.
- Prototipado de ensamblajes dinámicos: construir un pipeline que cargue solo los expertos necesarios (por ejemplo, `expert_sql.gguf` + `expert_regex.gguf`) y verifique que la abstención se activa cuando falta la capacidad requerida.
- Benchmarking de mecanismos de cirugía de pesos: reproducir la tabla de pérdidas (off/on) de los siete expertos para validar implementaciones propias del cargador GGUF v3.
- Enseñanza y divulgación: ilustrar en un curso o taller cómo se compone un MoE con expertos intercambiables y una política de abstención verificable, con un coste de cómputo reducido.
- Base para escalado: usar el código y los scripts de entrenamiento del repositorio como plantilla para entrenar un base de 3 B+ parámetros y expertos de 5.000+ pasos, según la propia estimación de coste del autor (~7.700 USD en A100).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las pérdidas por experto y las métricas del circuito de abstención:

| Experto | Loss off | Loss on | Mejora |
|---|---|---|---|
| math | 2,92 | 1,77 | 1,15 |
| code | 6,61 | 0,81 | 5,80 |
| sql | 7,42 | 2,05 | 5,37 |
| regex | 6,66 | 2,71 | 3,96 |
| chess | 8,00 | 5,34 | 2,67 |
| logics | 7,10 | 0,91 | 6,18 |
| units | 5,16 | 1,66 | 3,50 |

Circuito de abstención: 100 % de precisión en held-out (8 clases), 279/320 (87,2 %) en rejilla, 11/12 en seguridad de ensamblaje vacío.

## Requisitos de hardware

- VRAM estimada: el base en F32 ocupa 1,05 GB en disco; en inferencia se necesita aproximadamente 1,1–1,5 GB de VRAM para el base más el experto activo (24 MB) y el circuito de abstención (19 KB). No hay datos de cuantización publicados.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente para el prototipo; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo, RTX 3060, 4090) e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: el cargador Python del repositorio (`src/v2/export_gguf.py`, función `read_gguf`). llama.cpp no puede ejecutar la arquitectura GDN/GatedResidual/MoE sin un backend C++ específico; vLLM, Ollama y TGI no están soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (prototipos de cirugía de pesos con expertos intercambiables y abstención condicionada por presencia).

## Limitaciones y advertencias

- Calidad de generación pobre por diseño: el autor lo advierte explícitamente; el experto matemático produce números incorrectos y los de código/SQL generan sintaxis correcta con lógica errónea.
- Escala insuficiente: base de 196,5 M de parámetros con 245 M de tokens (1 época Chinchilla) y expertos de 600 pasos sobre ~1 M de tokens sintéticos.
- No es un modelo de producción: es un prototipo de investigación de mecanismo.
- Solo inglés.
- No soportado por llama.cpp, vLLM, Ollama ni TGI; requiere el cargador Python del repositorio.
- Longitud de contexto no especificada; no se puede planificar ventanas largas.
- Riesgo de alucinación alto en tareas de razonamiento y aritmética, aunque la capa de abstención mitiga parcialmente los casos de capacidad ausente.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para producción por su calidad.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento con FineWeb-Edu y datos sintéticos puede introducir sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/luckycharm99/weightspace-experiment
- GitHub (código, scripts de entrenamiento y evaluación): https://github.com/LuckyCharm99/weightspace-experiment
