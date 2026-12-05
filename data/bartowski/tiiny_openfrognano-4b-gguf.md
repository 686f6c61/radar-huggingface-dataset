# bartowski/Tiiny_OpenFrogNano-4B-GGUF

## Resumen

OpenFrogNano-4B es un modelo de agente de programación de 4B parámetros desarrollado por Tiiny, obtenido mediante ajuste fino con aprendizaje por refuerzo (RL) a partir de Qwen3.5-4B. Está orientado a la resolución de issues a nivel de repositorio y a la generación de parches de código, principalmente en inglés y Python. La versión analizada aquí es la cuantización GGUF realizada por bartowski con llama.cpp (release b12969) e imatrix, lo que permite ejecutar el modelo en hardware de consumo.

El modelo combina un pipeline image-text-to-text (soporta entrada de texto e imagen mediante el fichero mmproj) con técnicas de RL como DPPO y GRPO sobre tareas de ingeniería de software sintetizadas. Su tamaño compacto (4.205.751.296 parámetros según safetensors, aunque la model card del autor cita 5B en el checkpoint fuente) lo posiciona como una opción ligera para tareas de agente de código en entornos con recursos limitados.

La relevancia actual reside en la disponibilidad de un agente de código de 4B en formato GGUF con licencia Apache 2.0, cuantizaciones desde Q4_K_S (2,55 GB) hasta bf16 (8,42 GB), y soporte de tool calling mediante un formato XML específico. Esto facilita su despliegue local en estaciones de trabajo sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), tag qwen3_5 |
| Parametros totales | 4.205.751.296 (safetensors); la model card del autor cita 5B en el checkpoint fuente |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S, IQ4_XS (lista parcial en la informacion disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones llama.cpp); pesos originales en el repo base Tiiny/OpenFrogNano-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only, y se ajusta mediante aprendizaje por refuerzo sobre tareas de ingeniería de software sintetizadas. Las etiquetas del repositorio indican el uso de DPPO y GRPO como algoritmos de RL, orientados a la resolución de issues y generación de parches a nivel de repositorio. El objetivo declarado es el entrenamiento de un agente de código (swe-agent, coding-agent) especializado en Python e inglés.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO más allá del RL mencionado. Tampoco se especifica si emplea decodificación especulativa (la model card indica explícitamente que no) ni innovaciones de atención. La cuantización GGUF se generó con imatrix, lo que mejora la calidad de las cuantizaciones de baja precisión. El prompt format emplea tokens de chat estilo Qwen (`<|im_start|>` / `<|im_end|>`) y una etiqueta think al inicio de la respuesta del asistente.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think en el prompt format).
- Generación y edición de código, con foco en Python y resolución de issues a nivel de repositorio.
- Generación de parches (patch generation) para agentes de ingeniería de software.
- Tool calling / function calling mediante un formato XML específico con bloques `<tool_call>`, `<function=...>` y `<parameter=...>`.
- Razonamiento multi-paso orientado a agentes (swe-agent, coding-agent).
- Entrada multimodal texto-imagen mediante el fichero mmproj (pipeline image-text-to-text).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir el contexto de un issue y generar un parche candidato, aprovechando su entrenamiento con RL sobre tareas de software engineering sintetizadas.
- Agente de código en pipelines de CI/CD: integrado mediante tool calling, puede invocar funciones de lectura de ficheros, ejecución de tests o consulta de APIs para iterar sobre una corrección.
- Asistente de programación local en estaciones de trabajo: con la cuantización Q4_K_M (2,74 GB) se ejecuta en GPU de consumo, permitiendo autocompletado y revisión de código sin conexión.
- Generación de parches en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en local con llama.cpp, el código no sale de la infraestructura del usuario.
- Automatización de tareas de refactorización acotadas: el modelo puede proponer cambios multi-fichero guiados por tool calling y razonamiento multi-paso.
- Evaluación de agentes de software engineering: útil como modelo base ligero para experimentos de RL y comparación de pipelines de agentes.
- Procesamiento de capturas o diagramas junto a código: gracias a la entrada de imagen vía mmproj, puede interpretar imágenes asociadas a una tarea de programación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead. Q4_K_M (2,74 GB) requiere en torno a 3-4 GB de VRAM; Q8_0 (4,48 GB) en torno a 5-6 GB; bf16 (8,42 GB) en torno a 9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para bf16 y cargas concurrentes.
- Cabe en GPU de consumo: sí, desde Q4_K_S (2,55 GB) en adelante en GPUs con 6-8 GB de VRAM; las cuantizaciones Q6 y Q8 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp (versión b12969 o superior), Ollama, y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI requerirían los pesos originales en safetensors del repo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B (esta ficha) | ~4,2B | no disponible | Agente de código, RL (DPPO/GRPO) | Apache 2.0 | GGUF en HF; base en Tiiny/OpenFrogNano-4B |
| Qwen3.5-4B (modelo base) | ~4B | no disponible | Modelo generalista | según Qwen | safetensors y GGUF de terceros |
| Alternativas de agente de código de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y Python, puede rendir peor en otros idiomas y lenguajes.
- Riesgo de alucinación: no cuantificado; como modelo de 4B orientado a código, puede generar parches sintácticamente válidos pero incorrectos.
- Limitaciones de contexto e idioma: la model card solo declara inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Caveats para producción: el formato de tool calling es específico (XML con `<tool_call>`), por lo que requiere adaptación en el orquestador; la entrada multimodal necesita el fichero mmproj adicional.
- La model card indica que no emplea decodificación especulativa, lo que limita optimizaciones de latencia en ese sentido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Tiiny_OpenFrogNano-4B-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
