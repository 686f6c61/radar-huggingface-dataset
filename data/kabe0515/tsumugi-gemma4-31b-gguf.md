# kabe0515/tsumugi-gemma4-31b-gguf

## Resumen

Tsumugi (紡) Gemma 4 31B GGUF es una edición de la familia Tsumugi, un sistema de memoria a largo plazo para LLM locales congelados que codifica recuerdos en el estado interno del modelo mediante un empalme en la capa 5 (L5) con una puerta aprendida, en lugar de insertarlos en el prompt. El repositorio lo publica kabe0515 y está construido sobre TrevorJS/gemma-4-31B-it-uncensored, una versión abliterada de Gemma 4 31B de Google DeepMind, empaquetada en GGUF para llama.cpp.

El modelo pesa 30.697.345.596 parámetros (30.697 millones, ~30,7 B) y el repositorio ocupa 19,9 GB, con el archivo cuantizado Q4_K_M de 18.687.057.504 bytes, el mmproj en F16 de 1.198.957.024 bytes y los pesos de puerta en NPZ de 5.553.816 bytes. La edición 31B sigue a las ediciones 12B y E4B de la misma serie y es relevante ahora porque demuestra persistencia de memoria entre reinicios en un modelo congelado sin modificar el prompt, con resultados medidos por el autor en una Tesla V100 de 32 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 31B, 60 capas, hidden size 5376, sin Per-Layer Embeddings (PLE); empalme de memoria en L5 y puerta aprendida en post-L42 (capa 43) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la metadatos; el autor mide con contexto de 16384 tokens |
| Tipos de cuantizacion | Q4_K_M (archivo principal); el autor menciona que existe un build Q8_0 de ~32,6 GB que no cabe en 32 GB con mmproj y caché KV |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 para los pesos GGUF y el mmproj; PolyForm Noncommercial 1.0.0 para los pesos de puerta (tsumugi_gates_31b.npz) y el código de GitHub |
| Formato de pesos | GGUF (Q4_K_M), mmproj GGUF F16 y NPZ para las puertas |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B de Google DeepMind con 60 capas y tamaño oculto de 5376, sin Per-Layer Embeddings (PLE). Sobre esa arquitectura, Tsumugi añade un mecanismo de memoria que empalma directamente en la capa 5 (L5) y una puerta aprendida situada en post-L42 (capa 43, denominada `gate_inp`). Los pesos de la puerta se distribuyen como `tsumugi_gates_31b.npz` y fueron entrenados por el autor, kabe0515. Al no tener el 31B PLE, el empalme se mantiene legible como en el 12B y no requiere recálculo de token IDs ni modificaciones adicionales: funciona con el mecanismo de perfiles de modelo de llama.cpp sin cambios en el código fuente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el procedimiento de alineación del modelo base en la información proporcionada; el README indica únicamente que el modelo fue abliterado por TrevorJS. El GGUF es un espejo sin modificar del build Q4_K_M de TrevorJS/gemma-4-31B-it-uncensored-GGUF y el mmproj F16 procede de la distribución oficial de GGUF de Gemma 4 31B de unsloth. Para el funcionamiento del empalme es imprescindible usar el fork de llama.cpp de Tsumugi (kabedayo/tsumugi-llamacpp), que incluye el parche de empalme y puerta y el soporte de perfiles de modelo; con un llama.cpp estándar el modelo conversa con normalidad pero no lee los recuerdos almacenados.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Memoria a largo plazo persistente entre reinicios: los recuerdos se codifican en el estado interno mediante empalme en L5 y no se pegan en el prompt.
- Recuperación exacta de una memoria empalmada, siempre que el texto original no esté presente en el prompt (copia exacta verificada en los tests de aceptación).
- Preguntas y respuestas sobre el contenido de una memoria empalmada.
- Ciclo completo de guardado y recuperación de memoria a través del coordinador.
- Persistencia tras reinicio, corrección y eliminación de memorias almacenadas.
- Liberación de VRAM en reposo y reactivación posterior.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.

## Casos de uso

- Asistente personal persistente: el modelo recuerda datos del usuario entre sesiones gracias al empalme en L5 y a la puerta entrenada, sin necesidad de reconstruir el historial en cada prompt.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto medido de 16384 tokens y mantiene el historial de cliente guardado en memoria interna entre reinicios del servicio.
- Sistemas de memoria para agentes: el ciclo de guardado, recuperación, corrección y eliminación de memorias a través del coordinador permite construir agentes con estado persistente sobre un modelo congelado.
- Asistentes locales en japonés e inglés: el modelo está orientado a ambos idiomas y puede desplegarse en local con llama.cpp modificado para entornos con requisitos de privacidad.
- Evaluación de técnicas de memoria en LLM: el mecanismo de empalme y puerta sirve como banco de pruebas reproducible para investigación en memoria interna frente a memoria en prompt.
- Despliegue en servidores con GPU de 32 GB: la cuantización Q4_K_M (≈18,7 GB) permite ejecutar el modelo con mmproj y caché KV en una Tesla V100 32GB, como demuestra el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta mediciones propias en una Tesla V100 32GB:

| Medición | Valor |
|---|---|
| Velocidad de decodificación | ≈ 30,2 tok/s (Q4_K_M) |
| VRAM para modelo + mmproj + caché KV (ctx 16384) | ≈ 24 GB (23.938 MiB medidos) |
| Tests de aceptación | Todos aprobados en el 31B (copia exacta de memoria empalmada sin el texto original en el prompt, QA sobre memoria empalmada, guardado/recuperación mediante el coordinador, sonda fija de sin-recuperación/con-recuperación, persistencia tras reinicio, corrección y borrado, liberación de VRAM en reposo y reactivación) |

## Requisitos de hardware

- VRAM estimada: ≈ 24 GB para modelo + mmproj + caché KV con contexto de 16384 tokens (medición de 23.938 MiB en Q4_K_M).
- GPU recomendadas: Tesla V100 32GB (entorno medido por el autor); el build Q8_0 (~32,6 GB) no cabe en una tarjeta de 32 GB con mmproj y caché KV.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: fork de llama.cpp de Tsumugi (kabedayo/tsumugi-llamacpp), obligatorio para el empalme de memoria; con llama.cpp estándar el modelo conversa pero no lee recuerdos. Compatible con endpoints según las etiquetas del Hub.
- Latencia y throughput: ≈ 30,2 tok/s de decodificación en V100 32GB con Q4_K_M; no se proporcionan otros datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsumugi Gemma 4 31B GGUF (kabe0515) | 30,7 B | no disponible (medido a 16384) | ≈ 30,2 tok/s en V100 32GB; tests de memoria aprobados | Apache-2.0 (pesos) + PolyForm Noncommercial 1.0.0 (puertas y código) | GGUF en Hugging Face |
| Tsumugi Gemma 4 12B GGUF (kabe0515/tsumugi-gemma4-12b-gguf) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Tsumugi Gemma 4 E4B GGUF (kabe0515/tsumugi-gemma4-e4b-gguf) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| TrevorJS/gemma-4-31B-it-uncensored-GGUF | ~30,7 B (modelo base) | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face (sin sistema Tsumugi) |

## Limitaciones y advertencias

- El empalme de memoria no funciona con llama.cpp estándar: sin el fork de Tsumugi, los recuerdos almacenados no se leen.
- Licencia mixta: los pesos GGUF y el mmproj son Apache-2.0, pero los pesos de puerta (tsumugi_gates_31b.npz) y el código de GitHub están bajo PolyForm Noncommercial 1.0.0, lo que restringe el uso comercial del sistema completo de memoria.
- El modelo base es una versión abliterada (uncensored), lo que puede reducir las salvaguardas del modelo original de Google DeepMind; se recomienda evaluar riesgos de contenido antes de usarlo en producción.
- Idiomas soportados limitados a japonés e inglés; no se indica cobertura de castellano.
- Riesgo de alucinación: no se han publicado datos de benchmarks ni evaluaciones de fiabilidad; la recuperación exacta se verificó solo bajo la condición de que el texto original no esté presente en el prompt.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2027-01-01; es una publicación muy reciente y sin validación externa conocida.
- Los datos de rendimiento provienen únicamente de mediciones del autor en una Tesla V100 32GB; no hay cifras independientes de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabe0515/tsumugi-gemma4-31b-gguf
- Modelo base en Hugging Face: https://huggingface.co/TrevorJS/gemma-4-31B-it-uncensored
- GGUF original de TrevorJS: https://huggingface.co/TrevorJS/gemma-4-31B-it-uncensored-GGUF
- Gemma 4 31B original de Google: https://huggingface.co/google/gemma-4-31B-it
- Edición 12B de Tsumugi: https://huggingface.co/kabe0515/tsumugi-gemma4-12b-gguf
- Edición E4B de Tsumugi: https://huggingface.co/kabe0515/tsumugi-gemma4-e4b-gguf
- Fork de llama.cpp de Tsumugi: https://github.com/kabedayo/tsumugi-llamacpp
