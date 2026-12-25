# harsh8001/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA Nemotron Labs, empaquetado en formato GGUF por el usuario `harsh8001` para su uso con `llama.cpp`. Su característica principal es que no escala su capacidad de razonamiento añadiendo parámetros, sino aplicando un bloque recurrente compartido de 24 capas entre 1 y 4 veces por petición: el número de bucles (`dory2.num_loops`) se puede ajustar en tiempo de ejecución para priorizar velocidad de generación o precisión en tareas complejas.

La arquitectura combina Gated DeltaProduct (GDP) con atención, lo que sitúa al modelo en la categoría de híbridos recurrentes-attention. Esta distribución de repositorio ofrece cuatro builds GGUF (Q4_K_M, Q6_K, Q8_0 y BF16/F16) más un fichero de matriz de importancia (imatrix, 1,49 MB) generado con datos de calibración para preservar precisión en las cuantizaciones de menor bit.

La relevancia de esta publicación radica en que permite ejecutar un modelo de razonamiento ajustable en GPUs de consumo desde 4 GB de VRAM, algo poco habitual en familia de modelos con bucle latente. Es un repositorio de terceros (no oficial), con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 25 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaProduct (GDP) y atención, con bloque recurrente compartido de 24 capas |
| Parámetros totales | 4B |
| Parámetros activos | No es MoE; no disponible el desglose de parámetros activos |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de ejecución con `-c 32768`) |
| Tipos de cuantización | BF16/F16, Q8_0, Q6_K, Q4_K_M (más fichero imatrix de calibración) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | NVIDIA OpenMDW-1.1 (etiqueta `other`) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Dory2.0 4B utiliza una arquitectura híbrida que combina Gated DeltaProduct (GDP) con capas de atención. En lugar de una pila lineal de 24 capas ejecutadas una sola vez, el modelo dispone de un bloque recurrente compartido de 24 capas que los tokens atraviesan entre 1 y 4 veces por petición. El número de bucles se controla en ejecución mediante el parámetro `dory2.num_loops`, con valores posibles 1, 2, 3 o 4. Esta técnica, denominada "elastic latent recurrence" en los ejemplos de uso, permite reutilizar los mismos pesos para ganar profundidad efectiva en momentos de razonamiento sin aumentar el número de parámetros almacenados.

En la práctica, un bucle (1) ofrece la generación más rápida y un comportamiento similar a un modelo estándar de 4B; dos bucles (2) es el punto de partida recomendado para chat y razonamiento general; tres o cuatro bucles (3–4) maximizan la precisión en matemáticas, código y tareas de agente multi-paso, además de tender a producir respuestas finales más concisas.

No se ha publicado información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otras técnicas de alineación. Como innovación reseñable, el repositorio incluye un fichero de importance matrix (imatrix) de 1,49 MB generado por el autor para las cuantizaciones GGUF, y ofrece la opción `dory2.recurrent_kv_cache_mode=last_loop` para mantener el uso de memoria KV al nivel de un bucle cuando se ejecutan 3 o 4 bucles.

## Capacidades

- Generación de texto en chat multi-turno y completado libre.
- Razonamiento ajustable mediante el número de bucles (1, 2, 3 o 4), escalando precisión y coste computacional.
- Razonamiento matemático y de código mejorado al usar 3–4 bucles.
- Tareas de agente multi-paso y razonamiento encadenado, según la propia model card.
- Contexto largo de 32.768 tokens configurable en llama.cpp.
- Modo servidor con `llama-server` para servir como endpoint HTTP.
- Compatibilidad con plantillas Jinja (`--jinja`).
- Soporte de atención Flash (`-fa on`) para reducir el uso de memoria.
- Parámetros de muestreo sugeridos por el autor: `--temp 1.0 --top-p 0.95 --top-k 0 --min-p 0`.
- Capacidades multilingües, de visión, audio o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Chat local en GPU de 4 GB: con Q4_K_M (2,50 GB) y 1–2 bucles, el modelo cabe holgadamente en una GPU de consumo para asistencia conversacional offline.
- Razonamiento matemático ajustable: ejecutando con 3 o 4 bucles, el modelo destina más cómputo por token a problemas de matemáticas sin necesidad de descargar otro checkpoint.
- Generación de código en entornos con recursos limitados: Q6_K (3,15 GB) con 2–3 bucles permite autocompletar y explicar código en estaciones de trabajo sin GPU de datacenter.
- Agentes multi-paso: el modo 3–4 bucles y el contexto de 32K permiten mantener trayectorias largas con planes intermedios, aunque el soporte de tool calling no está confirmado en la información disponible.
- Backend de servicio HTTP mediante `llama-server`: exposición del modelo como API para integrarlo en aplicaciones internas, con plantillas Jinja y control del número de bucles por despliegue.
- Investigación sobre modelos recurrentes y bucles latentes: la arquitectura GDP+atención con bucle compartido permite estudiar el impacto del número de bucles en calidad y consumo de KV cache.
- Prototipado en 4 GB de VRAM con 3–4 bucles: usando `dory2.recurrent_kv_cache_mode=last_loop` se evita el crecimiento de la KV cache y se mantiene la huella de memoria de un solo bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el fichero GGUF:
  - Q4_K_M (2,50 GB): cabe cómodamente en 4 GB de VRAM con margen para contexto.
  - Q6_K (3,15 GB): recomendado para calidad casi sin pérdida respecto a BF16; requiere al menos 4–6 GB.
  - Q8_0 (4,08 GB): mayor precisión cuantizada; requiere al menos 6–8 GB con contexto.
  - BF16/F16 (7,67 GB): versión sin cuantizar; requiere GPU de 12–16 GB o más para contexto amplio.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para Q4_K_M (por ejemplo GTX 1650, RTX 3050, RTX 4060), y GPUs de datacenter como A100 o H100 para despliegues en BF16 con contexto completo.
- Cabe en GPU de consumo con Q4_K_M, Q6_K y Q8_0; BF16 no es cómodo en GPU de consumo con contexto de 32K.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), con soporte de Flash Attention (`-fa on`) y plantillas Jinja. Se requiere una versión de llama.cpp que incluya soporte de Dory2.0 (la PR `ggml-org/llama.cpp#32766` o la rama `nemotron-academia`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Se infiere que el */

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparadas en la información proporcionada para establecer una comparativa cuantitativa con modelos similares. La categoría natural de comparación serían modelos de 4B con contextos de 32K en formato GGUF, pero no se han aportado números que permitan contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Repositorio de terceros no oficial: el autor es `harsh8001`, no NVIDIA; la licencia y responsabilidad del modelo original pertenecen a NVIDIA Nemotron Labs según OpenMDW-1.1.
- Licencia OpenMDW-1.1: es una licencia "other" distinta de las licencias open source habituales; conviene revisar sus términos antes de uso comercial en producción.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación.
- El modelo requiere una versión específica de llama.cpp con soporte de Dory2.0; sin ella, los pesos no cargarán correctamente.
- El número de bucles es un compromiso entre calidad y latencia; a 3–4 bucles el coste por token aumenta y el uso de KV cache crece salvo que se active `last_loop`.
- Soporte de tool calling y de agentes no confirmado en la información disponible: la mención a "agente multi-paso" proviene de la descripción del autor y no de una verificación técnica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay señales de validación comunitaria sobre la calidad de las cuantizaciones.
- El fichero imatrix se publica como artefacto de calibración; no es un peso del modelo y no debe cargarse con `llama.cpp`.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/harsh8001/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)
- [Modelo base: NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Licencia OpenMDW-1.1 del modelo base](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/blob/main/LICENSE)
- [Soporte de Dory2.0 en llama.cpp (PR ggml-org/llama.cpp#32766)](https://github.com/ggml-org/llama.cpp/pull/32766)
