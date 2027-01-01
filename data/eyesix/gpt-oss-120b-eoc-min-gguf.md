# Eyesix/gpt-oss-120b-eoc-min-GGUF

## Resumen

`Eyesix/gpt-oss-120b-eoc-min-GGUF` es una compilación GGUF cuantizada del modelo `openai/gpt-oss-120b`, publicado por el usuario Eyesix en Hugging Face el 31 de diciembre de 2026. Su objetivo es reducir drásticamente la huella de memoria del modelo original para que pueda ejecutarse en estaciones de trabajo con GPU de gran memoria o configuraciones multi-GPU, manteniendo una capacidad funcional razonable para uso diario.

El archivo `gpt-oss-120b-eoc-min.gguf` ocupa 37,11 GB y opera con un promedio efectivo de 2,541 bits por peso (bpw), lo que supone una reducción del 84,1 % frente a una representación de 16 bits. Los pesos completos del modelo base ascienden a 116.829.156.672 parámetros. Se trata de una cuantización mixta y calibrada derivada de los pesos MXFP4 oficiales, compatible con llama.cpp y Ollama.

Es relevante ahora porque permite ejecutar un modelo de 120B de parámetros en hardware que de otro modo sería insuficiente, aunque con el coste previsible de degradación en precisión y calidad de generación. No se han publicado evaluaciones de rendimiento ni detalles sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `openai/gpt-oss-120b`) |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta calibrada, 2,541 bpw efectivos (archivo `gpt-oss-120b-eoc-min.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del modelo base ni los datos de entrenamiento empleados. Se sabe que el modelo original es `openai/gpt-oss-120b` y que esta versión es una cuantización GGUF derivada de los pesos MXFP4 oficiales publicados en `ggml-org/gpt-oss-120b-GGUF`.

La cuantización se realizó con `llama.cpp` mediante asignación de precisión mixta personalizada y calibración. El resultado es un promedio de 2,541 bpw, con un tamaño de archivo de 37,11 GB. No se detalla qué capas reciben mayor o menor precisión, ni si se aplicaron técnicas como decodificación especulativa o atención lineal. Tampoco hay información sobre RLHF, DPO u otras etapas de alineación.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Compatible con el ecosistema llama.cpp y Ollama.
- Endpoints compatibles según las etiquetas del repositorio (`endpoints_compatible`).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling o agentes.
- No se documenta soporte multilingüe ni etiquetas think.

## Casos de uso

- Ejecución local en estación de trabajo con GPU de gran memoria: el archivo de 37,11 GB puede cargarse con `llama-cli -m gpt-oss-120b-eoc-min.gguf -ngl 99 -fa on -p "Hello!"`, lo que permite disponer del modelo en equipos que no podrían alojar los pesos completos en 16 bits.
- Despliegue con Ollama: mediante `ollama run hf.co/Eyesix/gpt-oss-120b-eoc-min-GGUF` se puede integrar el modelo en flujos locales de generación de texto sin infraestructura de servidor adicional.
- Prototipado conversacional: la etiqueta `conversational` y el pipeline de text-generation indican que el modelo está pensado para aplicaciones de chat, lo que resulta útil para pruebas internas antes de pasar a versiones de mayor precisión.
- Servidores multi-GPU: el tamaño reducido respecto a una versión 16-bit facilita repartir el modelo entre varias GPU, algo relevante en entornos donde la VRAM es el cuello de botella.
- Compatibilidad con clientes de endpoints: la etiqueta `endpoints_compatible` sugiere uso con clientes que consumen endpoints compatibles, útil para sustituir modelos de mayor huella en pruebas de integración.
- Comparación con la variante de mayor tamaño: este archivo (`min`) convive con `gpt-oss-120b-eoc-GGUF`, permitiendo escoger entre mayor compresión y mayor calidad según el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 37,11 GB, por lo que se requiere al menos esa memoria (más la sobrecarga de contexto y KV cache) si se carga completo en GPU. La model card recomienda hardware multi-GPU o estaciones de trabajo con gran memoria.
- GPU recomendadas: no se indican GPU concretas en la información disponible.
- Compatibilidad con GPU de consumo: no se declara; por el tamaño de 37,11 GB no cabe completo en tarjetas gadera de consumo estándar, aunque no se dan datos concretos.
- Despliegue: llama.cpp (`llama-cli` con `-ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/gpt-oss-120b-eoc-min-GGUF`). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gpt-oss-120b-eoc-min-GGUF` | 116.829.156.672 | GGUF | 2,541 bpw | Apache-2.0 | Hugging Face |
| `Eyesix/gpt-oss-120b-eoc-GGUF` | no disponible | GGUF | no disponible | Apache-2.0 | Hugging Face |
| `ggml-org/gpt-oss-120b-GGUF` | no disponible | GGUF | derivada de MXFP4 | no disponible | Hugging Face |
| `openai/gpt-oss-120b` | no disponible | no disponible | MXFP4 (base) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 2,541 bpw implica una compresión muy agresiva que previsiblemente degrada la precisión y la calidad de las respuestas; el autor no publica evaluaciones que cuantifiquen esa pérdida.
- No hay datos sobre sesgos, idiomas o contexto máximo, lo que impide valorar su comportamiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación comunitaria.
- Licencia Apache-2.0: permite uso comercial y redistribución con las obligaciones habituales de atribución y aviso de licencia.
- No se documentan ni el proceso de calibración textual ni las capas afectadas por el reparto de precisión mixta, lo que dificulta auditar el impacto en tareas concretas.
- No se especifican capacidades de tool calling ni razonamiento, por lo que no conviene asumirlas para flujos de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gpt-oss-120b-eoc-min-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Pesos GGUF de referencia: https://huggingface.co/ggml-org/gpt-oss-120b-GGUF
- Variante EoC de mayor tamaño: https://huggingface.co/Eyesix/gpt-oss-120b-eoc-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
