# ggufvault/granite-4.0-micro-GGUF

## Resumen

`ggufvault/granite-4.0-micro-GGUF` es un repositorio de cuantizaciones GGUF estáticas (K-Quants) del modelo `ibm-granite/granite-4.0-micro`, publicado por el usuario ggufvault. El modelo base lo desarrolla IBM dentro de la familia Granite 4.0 y utiliza la arquitectura `GraniteMoeHybridForCausalLM`, una arquitectura híbrida MoE con 3.402.836.480 parámetros totales y una ventana de contexto de 131.072 tokens.

El repositorio resuelve el problema de desplegar el modelo en entornos locales sin GPU de gran capacidad: ofrece ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp, listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La licencia Apache 2.0 y el tamaño de 3,4B lo convierten en una opción atractiva para aplicaciones conversacionales, tool calling y despliegue en hardware de consumo.

El repositorio tiene 1.144 descargas y un tamaño de 11,2 GB, lo que refleja la suma de los distintos niveles de cuantización publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (híbrida MoE) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio i1 separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea `GraniteMoeHybridForCausalLM`, una arquitectura híbrida que combina mecanismos de mezcla de expertos (MoE) con capas de atención, según indica la etiqueta de arquitectura del repositorio. No se dispone de información detallada sobre el número de expertos, la proporción de parámetros activos por token ni la composición exacta del dataset de entrenamiento del modelo base en la información proporcionada.

Las cuantizaciones de este repositorio se generaron mediante conversión estática K-Quant con llama.cpp. El corpus de calibración empleado es `bartowski_v6` (GGUFVault v6 Hybrid), con una composición estratificada de chat multi-turno, tool calling, razonamiento matemático y código: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El chat template Jinja2 se copia literalmente del tokenizador del modelo base y está embebido en cada fichero GGUF, con soporte para `--jinja`. El token de parada/EOS es `<|end_of_text|>`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Tool calling y function calling mediante etiquetas XML `<tools>` y `<tool_call>`, con argumentos en JSON.
- Uso de documentos aportados en el contexto mediante etiquetas `<documents>` (grounded generation).
- Razonamiento matemático y generación de código, según la composición del corpus de calibración (GSM8K y Python code instructions).
- Ventana de contexto de 128K tokens, adecuada para conversaciones largas y documentos extensos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener historiales extensos y consultar documentación de soporte incluida en el prompt mediante las etiquetas `<documents>`.
- Agentes con tool calling: el chat template incluye soporte nativo para declarar funciones y emitir llamadas en JSON dentro de `<tool_call>`, lo que facilita integrarlo en agentes que consultan APIs o bases de datos.
- Asistente de código en local: la cuantización Q4_K_M permite ejecutar el modelo en GPU de consumo para autocompletado y generación de código en entornos sin conexión.
- Generación aumentada por recuperación (RAG): el soporte de `<documents>` en la plantilla permite inyectar fragmentos recuperados y forzar respuestas alineadas con los hechos proporcionados.
- Despliegue en estaciones de trabajo sin GPU dedicada: los ficheros Q4_K_M y Q5_K_M pueden ejecutarse con llama.cpp u Ollama en CPU, útil para prototipos y pruebas internas.
- Educación y prototipado de agentes: el tamaño de 3,4B y la licencia Apache 2.0 permiten experimentar con razonamiento multi-paso y matemáticas (GSM8K en el corpus de calibración) sin coste de licencia.
- Integración en pipelines de CI/CD: mediante LM Studio o llama.cpp como servidor local, el modelo puede servir como endpoint compatible con la API de OpenAI para pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (3,40B parámetros): aproximadamente 3,6 GB en Q8_0, 2,9 GB en Q6_K, 2,5 GB en Q5_K_M y 2,1 GB en Q4_K_M, sin contar el overhead de contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para cargas concurrentes; el modelo cabe holgadamente en cualquier GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.0-micro (este repo, GGUF) | 3,40B | 128K | Apache 2.0 | GGUF en HF |
| ibm-granite/granite-4.0-micro (base) | 3,40B | 128K | Apache 2.0 | safetensors en HF |
| ggufvault/granite-4.0-micro-i1-GGUF | 3,40B | 128K | Apache 2.0 | GGUF iQuants en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Como alternativas de la misma categoría (modelos pequeños con tool calling y contexto largo), no se han encontrado referencias en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de 3,4B; el chat template incluye instrucciones para ceñirse a los documentos aportados, pero no garantiza eliminación de alucinaciones.
- Limitaciones de contexto o idioma: la ventana de 128K es amplia, pero el rendimiento efectivo en contextos muy largos no está documentado; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: las cuantizaciones K-Quants introducen pérdida de precisión respecto al modelo base; se recomienda validar Q4_K_M frente a Q8_0 en tareas sensibles. El repositorio es una cuantización de terceros (ggufvault), no oficial de IBM, por lo que la reproducibilidad depende del procedimiento publicado.
- El repositorio tiene 0 likes y 1.144 descargas; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Repositorio iQuants: https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
