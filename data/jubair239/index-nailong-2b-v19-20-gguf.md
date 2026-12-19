# jubair239/Index-Nailong-2B-V19-20-gguf

## Resumen

Index-Nailong-2B-V19-20-gguf es una conversión a formato GGUF de un checkpoint (paso 20) de un modelo de 2B parámetros etiquetado como `qwen3_5` y de tipo vision-language-model. El repositorio lo publica el usuario jubair239 y la conversión se ha realizado con Unsloth, lo que sugiere un flujo de trabajo de fine-tuning sobre una base Qwen y posterior exportación a GGUF para su uso con llama.cpp.

El paquete incluye dos ficheros: los pesos principales en BF16 (`checkpoint-20.BF16.gguf`) y el proyector multimodal (`checkpoint-20.BF16-mmproj.gguf`), lo que confirma que el modelo acepta entradas de imagen además de texto. El repositorio ocupa 4,4 GB y los metadatos del Hub registran 1.881.825.088 parámetros de pesos completos, coherente con una variante de ~2B.

Su relevancia es limitada y experimental: se trata de un checkpoint intermedio de un fine-tuning personal, sin model card detallada, sin licencia declarada, sin idiomas declarados, sin pipeline asignado y sin descargas ni likes en el momento de la consulta. Es útil como ejemplo de exportación GGUF multimodal con Unsloth y llama.cpp, pero no hay evidencia publicada de calidad o de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, etiqueta `qwen3_5`); vision-language-model con proyector multimodal |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (ficheros publicados); no se listan cuantizaciones Q4/Q5/Q8 en el repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para la torre de visión |
| Tamano del repo | 4,4 GB |
| Ficheros | `checkpoint-20.BF16.gguf`, `checkpoint-20.BF16-mmproj.gguf` |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card solo indica que el modelo se convirtió a GGUF mediante Unsloth y que la etiqueta de arquitectura es `qwen3_5`. La presencia de un fichero `mmproj` y de la etiqueta `vision-language-model` implica una arquitectura multimodal compuesta por un modelo de lenguaje tipo Qwen y un proyector que traduce representaciones visuales al espacio del LLM. No se detalla el codificador visual, el número de capas, la dimensión oculta, el mecanismo de atención ni si se emplea atención lineal o decodificación especulativa.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO o SFT, ni sobre la naturaleza del fine-tuning que produjo el checkpoint número 20. El nombre "V19-20" y el fichero `checkpoint-20` apuntan a un entrenamiento por pasos o épocas del que solo se publica un punto intermedio, sin datos de convergencia ni de evaluación.

## Capacidades

- Generación de texto conversacional (el Hub lo etiqueta como `conversational`).
- Procesamiento de imágenes en combinación con texto, gracias al fichero `mmproj` y al uso documentado con `llama-mtmd-cli`.
- Uso con plantilla de chat Jinja: la card recomienda el flag `--jinja` en `llama-cli` y `llama-mtmd-cli`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere despliegue mediante infraestructura compatible con la API de llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Pruebas de integración de llama.cpp con modelos multimodales: el par `checkpoint-20.BF16.gguf` + `checkpoint-20.BF16-mmproj.gguf` permite validar el flujo `llama-mtmd-cli` en local con un modelo de ~2B y ~4,4 GB de repo, útil para comprobar versiones de llama.cpp y el manejo de plantillas Jinja.
- Evaluación de pipelines de fine-tuning con Unsloth: el checkpoint sirve como caso de estudio de exportación GGUF tras un entrenamiento personalizado, permitiendo reproducir el proceso de conversión y comparar el comportamiento antes y después del ajuste.
- Prototipado de asistentes de imagen en local: con 2B parámetros y BF16, el modelo puede ejecutarse en equipos con GPU de consumo para experimentar con descripción de imágenes y preguntas visuales, siempre que se acepte la falta de benchmarks.
- Docencia y demostraciones de cuantización: al estar en BF16 y ser pequeño, es un candidato para generar cuantizaciones Q4/Q8 propias y medir el impacto en perplejidad y en calidad multimodal.
- Base para experimentos de ajuste adicional: al ser un checkpoint intermedio, puede reanudarse el entrenamiento o aplicarse DPO/SFT sobre él con Unsloth, usando los scripts habituales de la librería.
- Pruebas de compatibilidad con servidores compatibles con la API de llama.cpp: la etiqueta `endpoints_compatible` permite integrarlo en entornos que exponen endpoints tipo OpenAI para validar clientes y proxies antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,8 GB solo para pesos (1,88B × 2 bytes), más overhead de contexto y del proyector visual; en la práctica, entre 5 y 7 GB según longitud de contexto y batch.
- VRAM estimada si se cuantiza a Q8: del orden de 2,5 a 3,5 GB; en Q4, alrededor de 1,5 a 2,5 GB (estimación, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes con holgura. En GPUs de 6 GB conviene cuantizar.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas de 8 GB o más; en cuantizaciones Q4/Q8, en tarjetas de 4-6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (importando el GGUF), y servidores compatibles con la API de llama.cpp. vLLM y TGI no están documentados para este repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Index-Nailong-2B-V19-20-gguf | ~1,88B | no disponible | Sí (mmproj) | no disponible | GGUF en HF, 0 descargas |
| Qwen2-VL-2B-Instruct | ~2B | no disponible en esta ficha | Sí | no disponible en esta ficha | Ampliamente disponible en HF |
| Gemma 3 4B (variante multimodal) | ~4B | no disponible en esta ficha | Sí | no disponible en esta ficha | Disponible en HF |
| SmolVLM-2B | ~2B | no disponible en esta ficha | Sí | no disponible en esta ficha | Disponible en HF |

La comparación es cualitativa: el modelo aquí descrito carece de licencia declarada, de idiomas declarados y de benchmarks, mientras que las alternativas citadas cuentan con model cards completas y evaluaciones publicadas por sus autores. No se dispone de datos suficientes para comparar rendimiento numérico.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en texto ni en visión.
- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor o localizar la licencia de la base Qwen subyacente antes de desplegarlo.
- Idiomas no declarados: se desconoce el soporte multilingüe real; el nombre del modelo sugiere un ajuste orientado a un dominio o idioma concreto no especificado.
- Checkpoint intermedio (paso 20): no hay garantía de que el entrenamiento haya convergido ni de que el modelo sea estable.
- Riesgo de alucinación: inherente a modelos de ~2B sin evaluación; en tareas de visión la probabilidad aumenta por la falta de datos sobre el proyector.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas ni en tareas de recuperación sin medir la ventana efectiva.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en 2026: no hay comunidad que haya validado el funcionamiento.
- El uso requiere llama.cpp reciente con soporte `mtmd` para el fichero `mmproj`; versiones antiguas no cargarán la parte visual.
- No se documenta soporte de tool calling ni de modo de razonamiento, por lo que no es apto para pipelines de agentes sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jubair239/Index-Nailong-2B-V19-20-gguf
- Unsloth (herramienta de conversión citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado por la card): https://github.com/ggml-org/llama.cpp
