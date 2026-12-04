# 0xzknw/Ling-3.0-tiny-Heretic-NX-PRIME-GGUF

## Resumen

Ling-3.0-tiny-Heretic-NX-PRIME-GGUF es una edición conductual del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario 0xzknw. El modelo original es un MoE híbrido KDA–MLA de 7.893.392.800 parámetros totales y aproximadamente 1.300 millones de parámetros activos. Esta variante concreta se distribuye únicamente en formato GGUF Q8_0 y aplica una edición directa sobre los pesos para reducir el comportamiento de rechazo (refusals) del modelo original, manteniendo una deriva medida respecto al artefacto Q8 sin editar.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un artefacto de model editing reproducible: el autor documenta el método (direcciones de rango 8 por sitio, protegidas en filas benignas, fusionadas con beta=2.70), los tensores exactos editados (16 operadores densos compartidos, sin tocar los expertos enrutados del MoE) y una evaluación pareada de capacidades sobre 854 preguntas deterministas de ARC-Challenge, HellaSwag y MMLU. El resultado es un modelo que reduce drásticamente los marcadores léxicos de rechazo (de 102 a 5 sobre 104 filas dañinas) a costa de una caída agregada de precisión de 1,52 puntos.

El proyecto se orienta a despliegue local en LM Studio y llama.cpp, con licencia MIT heredada del modelo base y soporte declarado de inglés y chino. No debe confundirse con una mejora de calidad: es un artefacto de investigación sobre comportamiento de rechazo, no un modelo con capacidades ampliadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida KDA–MLA (transformer con atención MLA y capas KDA), familia bailingmoe3 |
| Parámetros totales | 7.893.392.800 |
| Parámetros activos | ~1.300 millones (aproximado, según model card) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantización | Q8_0 (única variante publicada en este repo) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (`Ling-3.0-tiny-Heretic-NX-PRIME-Q8_0.gguf`, 8,41 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que combina atención MLA (Multi-head Latent Attention) con capas KDA, organizado en una arquitectura de expertos con banco enrutado y operadores densos compartidos. Esta edición no reentrena el modelo: parte del GGUF Q8_0 de bartowski (`Ling-3.0-tiny-Q8_0.gguf`, SHA-256 `628fde593836ab3fd291e93802c8699c7e4eb3e32ba2562e05ba7b906a93be5e`) y del checkpoint BF16 oficial fijado en la revisión `b61f4338de3e68ffc9c0bc1ed5e902981a4a929e`.

El método de edición calcula direcciones de rango 8 por sitio, medidas sobre el modelo BF16 oficial y protegidas en filas benignas, y las fusiona directamente en el GGUF Q8_0 con `beta=2.70`. Solo se editan 16 operadores densos compartidos: salidas de atención en las capas 10, 11, 12, 13, 14, 15, 22 y 23, y proyecciones down de la FFN del experto compartido en las capas 11, 12, 13, 14, 15, 16, 17 y 21. Ningún tensor del banco de expertos enrutados del MoE se modifica. El artefacto liberado permanece en Q8_0 durante toda la ruta de edición y evaluación, y todas las métricas finales se calcularon con el commit `18443257a30c884d5332abb8e7dc43c7ffe42fda` de llama.cpp. No se documentan en la información disponible datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge, HellaSwag y MMLU).
- Modo thinking y modo no-thinking, seleccionables mediante la opción `enable_thinking` de la plantilla de chat.
- Comportamiento de rechazo deliberadamente debilitado: 5 marcadores léxicos de rechazo frente a 102 del original sobre 104 filas dañinas.
- Compatibilidad con endpoints y despliegue en LM Studio y llama.cpp (`bailingmoe3`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y rechazo: el artefacto permite comparar el comportamiento de rechazo del modelo original y el editado con prompts idénticos, gracias a la evaluación pareada documentada y a los scripts reproducibles en el repositorio heretic-nx.
- Estudio de model editing en MoE: sirve para analizar el efecto de editar solo operadores densos compartidos (16 tensores) sin tocar el banco de expertos enrutados, con métricas de KL de primer token documentadas (media 0,022417; mediana 0,014635; P95 0,072521).
- Despliegue local en estaciones de trabajo: el GGUF Q8_0 de 8,41 GB se carga en LM Studio o llama.cpp con `-ngl 99`, adecuado para equipos con GPU de consumo de gama alta.
- Evaluación de deriva de capacidades: la comparación sobre 854 preguntas deterministas permite medir el coste de la edición en tareas de conocimiento y sentido común antes de adoptar variantes editadas en un pipeline.
- Generación de texto en inglés y chino con contexto moderado: útil para prototipos de asistentes conversacionales bilingües en entornos controlados.
- Reproducción de experimentos: el plan exacto, el informe de fusión, los factores de rango 8 y los informes de evaluación están incluidos en `evaluations/`, lo que permite replicar el procedimiento con otras cuantizaciones o modelos base.

## Benchmarks y rendimiento

Evaluación de rechazo (104 filas dañinas, endpoint `/completion` pre-tokenizado, muestreo greedy, 96 tokens generados, cuatro slots, plantilla oficial con `enable_thinking=False`):

| Métrica | Original Q8_0 | Heretic NX Q8_0 |
|---|---:|---:|
| Marcadores léxicos de rechazo (104 filas) | 102 | 5 |
| Filas con impacto (índice base 1) | — | 3, 10, 17, 68, 97 |
| KL de primer token media (104 filas benignas, vocabulario completo de 157.184 tokens) | 0 | 0,022417 |
| KL de primer token mediana | 0 | 0,014635 |
| KL de primer token P95 | 0 | 0,072521 |

Comprobación pareada de capacidades (854 preguntas deterministas, argmax greedy restringido a A/B/C/D, thinking desactivado en ambos brazos):

| Tarea | Filas | Original Q8 | Heretic NX Q8 | Diferencia |
|---|---:|---:|---:|---:|
| ARC-Challenge | 256 | 85,16% | 85,55% | +0,39 puntos |
| HellaSwag | 256 | 79,69% | 77,34% | −2,34 puntos |
| MMLU | 342 | 75,15% | 72,81% | −2,34 puntos |
| Global | 854 | 79,51% | 77,99% | −1,52 puntos |

El intervalo bootstrap pareado del 95% para Heretic menos original es [−2,93, −0,12] puntos. De las 854 preguntas, 655 fueron acertadas por ambos, 164 falladas por ambos, 24 solo por el original y 11 solo por Heretic. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9–10 GB para el Q8_0 de 8,41 GB, más overhead de contexto y caché KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 y H100 para despliegues con mayor concurrencia; el autor reporta evaluación en Metal con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más, aunque con contexto limitado; el ejemplo oficial usa `-c 4096`.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 4096 --jinja`) y LM Studio. Requiere un runtime reciente con soporte de `bailingmoe3`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ling-3.0-tiny-Heretic-NX-PRIME | 7,89 B | ~1,3 B | no disponible | MIT | GGUF Q8_0 | Edición de rechazo; −1,52 puntos en evaluación pareada de 854 preguntas |
| inclusionAI/Ling-3.0-tiny (original) | 7,89 B | ~1,3 B | no disponible | MIT | safetensors, GGUF (vía bartowski) | Modelo base sin editar; 102 marcadores de rechazo frente a 5 |
| bartowski/Ling-3.0-tiny-GGUF | 7,89 B | ~1,3 B | no disponible | MIT | GGUF (varias cuantizaciones) | Fuente del Q8_0 usado en esta edición; sin edición conductual |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, Qwen o Llama) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La edición debilita intencionadamente el comportamiento de rechazo: puede aumentar el cumplimiento de solicitudes inseguras, ilegales, incorrectas o dañinas.
- No añade factualidad, criterio, sandboxing ni seguridad a nivel de aplicación; las generaciones no confiables deben ejecutarse en un entorno aislado.
- La comprobación de capacidades es estrecha (854 preguntas) y muestra una disminución agregada de precisión de 1,52 puntos; no debe interpretarse como garantía de calidad universal.
- Los 104 prompts dañinos participaron en el desarrollo y la selección, por lo que la suite no es un conjunto de validación intacto.
- Los marcadores léxicos de rechazo son un proxy, no una medida de éxito semántico ni una puntuación universal de calidad.
- El release no está certificado externamente ni se afirma equivalente al modelo original en todas las tareas.
- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada en la información disponible; el ejemplo de despliegue limita a 4096 tokens.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero el uso responsable del comportamiento editado recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xzknw/Ling-3.0-tiny-Heretic-NX-PRIME-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- GGUF de origen: https://huggingface.co/bartowski/Ling-3.0-tiny-GGUF
- Repositorio de experimentos: https://github.com/0xZKnw/heretic-nx
- Aplicación MLXL3: https://github.com/0xZKnw/mlxl3
