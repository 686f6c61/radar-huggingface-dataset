# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-GGUF es una cuantización en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un fine-tuning sin censura de la familia Llama 3.1 de 8.030 millones de parámetros. Lo publica el repositorio ggufvault y está pensado para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con un único archivo Q8_0 de 8,54 GB.

El modelo base conserva la arquitectura LlamaForCausalLM y la ventana de contexto de 131.072 tokens de Llama 3.1, y añade un ajuste conversacional orientado a eliminar los rechazos del modelo original. La versión GGUF mantiene el formato de prompt de Llama 3 (cabeceras `start_header_id` / `end_header_id` y tokens de parada `<|eot_id|>` y `<|eom_id|>`) y soporta tool calling nativo con `--jinja`.

Es relevante porque ofrece una alternativa cuantizada de alta fidelidad (Q8_0 prácticamente indistinguible de BF16) para equipos con unos 10,4 GB de VRAM o RAM disponibles, con licencia llama3.1 y sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0 (disponible en el repo); la model card menciona Q6_K, Q5_K_M y Q4_K_M como métodos de conversión K-Quant, aunque solo se lista el archivo Q8_0 |
| Idiomas soportados | no disponible (el modelo base Llama 3.1 soporta oficialmente 8 idiomas, pero la model card no lo detalla) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors no incluido; el repo cuantiza el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.1 con 8,03 B de parámetros, cuantizado a Q8_0 mediante conversión estática K-Quant con llama.cpp. No se proporciona información sobre el proceso de entrenamiento del fine-tuning Lexi-Uncensored-V2 (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible.

La innovación técnica del repositorio es la cuantización Q8_0, que según la model card es "prácticamente indistinguible de BF16" y se presenta como el máximo GGUF recomendado dentro de este repo. El prompt format sigue la convención de Llama 3 con cabeceras de rol y tokens de parada `<|eot_id|>` y `<|eom_id|>`, y la model card documenta un formato específico para tool calling con entorno `ipython` y salida JSON con `name` y `parameters`.

## Capacidades

- Generación de texto conversacional en formato multi-turno con el prompt format de Llama 3.
- Tool calling / function calling nativo, con formato JSON documentado y soporte mediante `--jinja` en llama-server.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones extensas.
- Razonamiento y generación de código heredados del modelo base Llama 3.1 (no se detallan capacidades específicas en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modelo "uncensored": el fine-tuning elimina los rechazos del modelo original, orientado a respuestas sin filtros de contenido.
- Compatible con endpoints OpenAI (`endpoints_compatible`) mediante llama-server.

## Casos de uso

- Asistente conversacional local sin censura: el modelo puede gestionar diálogos multi-turno con contexto de hasta 131.072 tokens, útil para usuarios que necesitan respuestas sin rechazos en entornos privados.
- Generación de código en local: con 8,03 B de parámetros y Q8_0, puede ejecutarse en una GPU consumer de gama alta para autocompletado y asistencia de programación sin enviar código a servicios externos.
- Tool calling en pipelines de agentes: la model card documenta el formato de function calling con entorno `ipython` y salida JSON, lo que permite integrarlo en flujos de agentes mediante llama-server con `--jinja`.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, analizar o extraer información de documentos extensos en una sola pasada.
- Despliegue en Ollama / LM Studio / Jan: el formato GGUF y las instrucciones de la model card permiten ejecutarlo con un solo comando (`ollama run hf.co/ggufvault/...`) para prototipado rápido.
- Servidor OpenAI-compatible para aplicaciones existentes: llama-server expone `/v1` en el puerto 8080, de modo que aplicaciones que ya usan la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de código.
- Investigación sobre alineación y censura: el ajuste "uncensored" lo hace útil para comparar comportamientos con el Llama 3.1 original en estudios de seguridad y alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para Q8_0: ~10,4 GB (archivo de 8,54 GB más ~1-2 GB de headroom para KV-cache, según la guía de la model card).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona compatibilidad con Metal, CUDA, Vulkan y AVX2/AVX512.
- Cabe en GPU consumer de gama alta con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) con offload completo (`-ngl 99`).
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles.
- La model card recomienda Q8_0 como "mejor equilibrio general de precisión, velocidad y memoria" dentro del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-GGUF (este) | 8,03 B | 131.072 | Q8_0 GGUF | llama3.1 | Hugging Face (ggufvault) |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03 B | 131.072 | safetensors (base) | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct (Meta) | 8,03 B | 131.072 | safetensors / GGUF | llama3.1 | Hugging Face (meta-llama) |

No se dispone de datos de benchmarks para comparar el rendimiento numérico entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo "uncensored", puede producir contenido que el Llama 3.1 original rechazaría, con implicaciones de seguridad.
- Riesgo de alucinación: no se documenta específicamente; es inherente a los modelos de 8 B de la familia Llama.
- Limitaciones de contexto o idioma: la model card no detalla idiomas soportados; el contexto máximo de 131.072 tokens puede requerir ajustes de `num_ctx` en Ollama o `-c` en llama.cpp.
- Restricciones de licencia: licencia llama3.1, que impone condiciones de uso comercial y de redistribución (incluida la política de uso aceptable de Meta); es necesario revisar los términos antes de uso en producción.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-12-14; conviene verificar la integridad de los archivos y la reproducibilidad de la cuantización antes de adoptarlo.
- Solo se lista un archivo Q8_0 en el repositorio, pese a que la model card menciona Q6_K, Q5_K_M y Q4_K_M como métodos de conversión; si se necesitan cuantizaciones menores, habría que generarlas o buscarlas en otro repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Autor (ggufvault): https://huggingface.co/ggufvault
- Archivo Q8_0: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF/blob/main/Llama-3.1-8B-Lexi-Uncensored-V2-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
