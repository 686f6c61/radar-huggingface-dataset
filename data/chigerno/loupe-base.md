# chigerno/loupe-base

## Resumen

Loupe base es un modelo de lenguaje preentrenado desde cero por el equipo ChiGerNo en el marco del curso IN5640 de la Universidad de Oslo (2026). Se trata de un transformer con arquitectura de bucle (looped transformer): almacena 18 capas y las 10 centrales se ejecutan dos veces, lo que da una profundidad efectiva de 28 capas. El checkpoint publicado está desenrollado a un modelo Qwen3 estándar de 28 capas en bf16, con 1.510.073.344 parámetros y una ventana de contexto de 8.192 tokens.

El modelo se entrenó con 135.000 millones de tokens usando Megatron-LM, sobre texto web en inglés (FineWeb-Edu y DCLM en proporción 60/40), con una fase de cooldown al final que incorpora texto web de alta calidad y FineMath-4+. Utiliza un tokenizador BPE byte-level propio de 49.152 entradas.

Es relevante como pieza de investigación reproducible: publica configuración de entrenamiento, evaluaciones y un modelo asistente ajustado derivado (chigerno/loupe). Al ser un modelo base, continúa texto y no sigue instrucciones; está orientado exclusivamente al inglés y no ha pasado por alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (18 capas almacenadas, 10 centrales ejecutadas dos veces; 28 capas efectivas), desenrollado a Qwen3 de 28 capas |
| Parametros totales | 1.510.073.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La innovación principal es la arquitectura de bucle: en lugar de apilar 28 capas distintas, el modelo almacena 18 y reutiliza el bloque central de 10 capas en dos pasadas, alcanzando una profundidad efectiva de 28. Para su publicación se ha desenrollado a una estructura Qwen3 convencional de 28 capas, lo que permite cargarlo con `transformers` (requiere la versión 5) sin implementaciones personalizadas. El tokenizador es un BPE byte-level propio con un vocabulario de 49.152 entradas.

El entrenamiento se realizó con Megatron-LM sobre 135.000 millones de tokens, con tasa de aprendizaje constante y un cooldown durante el último 20% del cómputo. El corpus combina FineWeb-Edu y DCLM en proporción 60/40; la fase de cooldown añade texto web de alta calidad y FineMath-4+. El autor no documenta en la información disponible el uso de RLHF, DPO ni ninguna otra fase de alineamiento posterior al preentrenamiento.

## Capacidades

- Generación de texto en inglés: continuación de texto y modelado de lenguaje autoregresivo.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre corpus web educativos (FineWeb-Edu, DCLM).
- Capacidad matemática reforzada parcialmente por la inclusión de FineMath-4+ en la fase de cooldown.
- Ventana de contexto de 8.192 tokens para condicionamiento sobre documentos de longitud media.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible (requiere el modelo asistente derivado).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre arquitecturas de bucle: el checkpoint desenrollado permite comparar directamente el comportamiento de un transformer de 28 capas convencional frente al modelo con capas reutilizadas, útil para estudiar eficiencia de parámetros y profundidad efectiva.
- Generación de texto asistida por prompt: al ser un modelo base, se puede usar para completar documentos, artículos o fragmentos de código en inglés proporcionando un prefijo suficientemente informativo.
- Punto de partida para fine-tuning supervisado: con 1.500 millones de parámetros y licencia Apache-2.0, es un candidato razonable para ajuste en dominios concretos (legal, médico, técnico) partiendo de un modelo entrenado con 135.000 millones de tokens.
- Evaluación de corpus de preentrenamiento: permite reproducir y contrastar experimentos sobre mezclas FineWeb-Edu/DCLM y el efecto de FineMath-4+ en el cooldown sobre tareas de razonamiento matemático.
- Generación de datos sintéticos en inglés: puede producir texto de dominio general para aumentar datasets de entrenamiento de modelos menores, siempre con revisión humana por el riesgo de alucinación.
- Docencia y experimentación con Megatron-LM: las configuraciones de entrenamiento publicadas en el repositorio del proyecto sirven como referencia práctica para reproducir un pipeline completo de preentrenamiento a escala de 1.500 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3 GB solo para pesos (1,51 mil millones de parámetros × 2 bytes), más memoria para caché KV y activaciones; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para despliegues con concurrencia alta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090. En GPUs de 8 GB puede requerir cuantización o batch pequeño.
- Opciones de despliegue: `transformers` (versión 5, requisito explícito de la model card), text-generation-inference (el repo incluye la etiqueta `text-generation-inference`), y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chigerno/loupe-base | 1,51 B | 8.192 | Apache-2.0 | Hugging Face | Modelo base en inglés, arquitectura de bucle desenrollada a Qwen3 |
| Qwen3-1.7B (base) | 1,7 B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Misma familia arquitectónica que el checkpoint desenrollado; multilingüe |
| SmolLM2-1.7B (base) | 1,7 B | 8.192 | Apache-2.0 | Hugging Face | Modelo base en inglés de tamaño comparable, entrenado con corpus web filtrado |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Hugging Face | Referencia de modelo base pequeño; contexto menor |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; no se han publicado resultados de benchmarks de loupe-base que permitan un contraste cuantitativo.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no responde a preguntas ni sigue directrices; solo continúa texto. Para uso conversacional debe emplearse el modelo asistente chigerno/loupe.
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Sin alineamiento de seguridad: no ha pasado por RLHF ni filtros de contenido, por lo que puede generar texto tóxico, sesgado o inapropiado.
- Riesgo de alucinación inherente al preentrenamiento sobre corpus web; no hay evaluación publicada de fidelidad factual.
- Sesgos potenciales heredados de FineWeb-Edu y DCLM, que reflejan la distribución de la web en inglés.
- Contexto limitado a 8.192 tokens; no apto para tareas que requieran ventanas mayores sin técnicas externas de recuperación.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias propias (ODC-By 1.0 para FineWeb-Edu y FineMath, CC-BY-4.0 para DCLM); conviene revisar obligaciones de atribución si se redistribuye el modelo.
- Requiere `transformers` 5; versiones anteriores pueden no cargar el checkpoint correctamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación mínimo y sin reportes de terceros sobre comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chigerno/loupe-base
- Modelo asistente ajustado: https://huggingface.co/chigerno/loupe
- Código, configuraciones de entrenamiento y evaluaciones: https://github.uio.no/ChiGerNo/ChiGerNoLLM
