# assFDASD/ministral3-3b-fable5-GGUF

## Resumen

`assFDASD/ministral3-3b-fable5-GGUF` es una conversión a formato GGUF de un modelo de la familia Ministral 3 de 3B parámetros, publicada por el usuario assFDASD. Según la model card, el modelo y su cuantización se han generado con Unsloth, e incluye tanto pesos de texto como un proyector multimodal (`mmproj`) destinado a modelos de visión-lenguaje ejecutados con `llama.cpp`.

El modelo está pensado para su uso en inferencia local con llama.cpp, tanto en modo texto (`llama-cli`) como multimodal (`llama-mtmd-cli`), con soporte de plantilla Jinja (`--jinja`). El repositorio contiene tres ficheros: dos cuantizaciones de pesos (Q8_0 y Q4_K_M) y un proyector F16, lo que permite elegir el equilibrio entre calidad y consumo de memoria.

La relevancia principal es su disponibilidad como GGUF listo para usar en entornos de consumo con llama.cpp y su integración multimodal, aunque el repositorio presenta información muy limitada: no se especifican licencia, idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, modelo de visión-lenguaje (según metadatos del repositorio) |
| Parametros totales | 3.429.006.336 (3,43 B) |
| Parametros activos | No aplica (modelo denso, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en Q8_0 y Q4_K_M; proyector multimodal en F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no disponible) |

Ficheros contenidos en el repositorio:

| Fichero | Descripcion |
|---|---|
| `Ministral-3-3B-Base-2512.Q8_0.gguf` | Pesos cuantizados en Q8_0 |
| `Ministral-3-3B-Base-2512.Q4_K_M.gguf` | Pesos cuantizados en Q4_K_M |
| `mmproj-Ministral-3-3B-Base-2512.F16.gguf` | Proyector multimodal en F16 para `llama-mtmd-cli` |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de la familia Ministral 3, con 3,43 mil millones de parámetros totales y etiquetado como `vision-language-model`, con soporte de texto y multimodalidad vía `llama-mtmd-cli`. La model card menciona que el ajuste fino y la conversión a GGUF se realizaron con Unsloth, y que el entrenamiento se ejecutó "2x faster" con dicha herramienta.

No se publican detalles sobre la arquitectura interna (mecanismo de atención, uso de sliding window, embeddings compartidos, etc.), número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF/DPO o decodificación especulativa. Tampoco se indica si el modelo base es el mismo que el referenciado en el nombre de fichero `Ministral-3-3B-Base-2512` y qué finetuning específico se aplicó para obtener "fable5".

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Capacidades multimodales de visión-lenguaje, habilitadas mediante el fichero `mmproj-Ministral-3-3B-Base-2512.F16.gguf` y `llama-mtmd-cli`.
- Ejecución con llama.cpp en modo texto (`llama-cli`) y multimodal (`llama-mtmd-cli`), con plantillas Jinja (`--jinja`).
- Compatible con endpoints declarados (`endpoints_compatible`).
- Soporte de cuantización seleccionable: Q8_0 (mayor calidad) y Q4_K_M (menor huella de memoria).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni un modo "thinking" explícito.

## Casos de uso

- Asistentes conversacionales locales: con `llama-cli --jinja` se puede desplegar un chatbot textual en local, aprovechando la cuantización Q4_K_M para reducir el consumo de VRAM.
- Análisis de imágenes en local: mediante `llama-mtmd-cli` con el fichero `mmproj` se puede describir o responder preguntas sobre imágenes sin enviar datos a servicios externos.
- Prototipado rápido en entornos sin GPU: la cuantización Q4_K_M permite ejecutar el modelo en CPU con llama.cpp, útil para desarrollo y validación de pipelines.
- Integración en aplicaciones de escritorio: el formato GGUF y la etiqueta `endpoints_compatible` facilitan su exposición mediante servidores compatibles con la API de OpenAI.
- Evaluación de modelos de visión-lenguaje de tamaño 3B: útil para comparar calidad multimodal y coste de inferencia en entornos con recursos limitados.
- Uso en investigación educativa: al ser un modelo de 3,43 B con ficheros cuantizados, es adecuado para experimentos de cuantización, prompting multimodal y análisis de rendimiento en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M aproximadamente 2-2,5 GB de pesos; Q8_0 aproximadamente 3,5-4 GB; añadir aproximadamente 1,5-2 GB adicionales por el proyector multimodal F16 y el contexto.
- GPU recomendadas: no se especifican oficialmente; por tamaño, cabe en GPUs de gama media como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores para Q8_0 con contexto amplio.
- Consumer GPU: sí, tanto Q4_K_M como Q8_0 caben en GPUs consumer de 8 GB o superiores, y Q4_K_M es viable en 6 GB según el contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), servidores compatibles con llama.cpp y, según la etiqueta `endpoints_compatible`, endpoints de inferencia compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se ofrecen datos de modelos comparables en el repositorio ni benchmarks para contrastar.

## Limitaciones y advertencias

- Información muy escasa: no se especifican licencia, idiomas, datos de entrenamiento ni benchmarks, lo que impide valorar uso comercial y rendimiento.
- El modelo se publica bajo un usuario individual (`assFDASD`) con 0 descargas y 0 likes, sin procedencia verificable más allá de la mención a Unsloth.
- Al ser un finetuning con nombre "fable5", existe riesgo de degradación de capacidades del modelo base o de comportamientos no documentados.
- Riesgo de alucinación propio de modelos de 3B sin datos de evaluación publicados.
- El soporte multimodal depende de que el cliente (`llama-mtmd-cli` o equivalente) cargue correctamente el fichero `mmproj` en F16; sin él solo funciona como modelo de texto.
- No hay evidencia documentada de cumplimiento con requisitos de seguridad, filtrado de contenido ni robustez en producción.
- El tamaño del repositorio (8,8 GB) incluye los tres ficheros; hay que asegurar suficiente almacenamiento local antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/assFDASD/ministral3-3b-fable5-GGUF
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: no se enlaza en la model card; no disponible como enlace explícito.
