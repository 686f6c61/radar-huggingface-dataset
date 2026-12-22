# ggufvault/Prism-4B-Flare-1213-GGUF

## Resumen

Prism-4B-Flare-1213-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo Prism-4B-Flare-1213, publicado por el usuario ggufvault. El modelo base, desarrollado por saurabh4269, es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura Qwen3ForCausalLM con 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) y una ventana de contexto máxima de 262.144 tokens.

El repositorio ofrece conversiones estáticas K-Quant generadas con llama.cpp en cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo, manteniendo la plantilla de chat ChatML del modelo original y compatibilidad con tool calling y extracción de información estructurada en JSON.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio tiene 2.563 descargas y un tamaño total de 20,2 GB, lo que refleja que incluye múltiples archivos de cuantización en un único espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ disponibles en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen3, concreta­mente Qwen3ForCausalLM, con 4,02B de parámetros. La model card del repositorio GGUF no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos datos se consideran no disponibles en la información proporcionada.

La información disponible se centra en el proceso de cuantización: se aplicó una conversión estática K-Quant mediante llama.cpp sobre el modelo saurabh4269/Prism-4B-Flare-1213. La calibración se realizó con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina chat multi-turno, tool calling, código y chain-of-thought. La composición del dataset de calibración incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parámetros de calibración --chunks 40 y --chunk 512 (aproximadamente 20.480 tokens). El repositorio incluye la plantilla Jinja2 de chat embebida en tokenizer.chat_template, con formato ChatML y tokens de parada `<|im_end|>` e `<|im_start|>`.

## Capacidades

- Generación de texto conversacional con plantilla ChatML.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` en el prompt.
- Extracción de información estructurada en JSON, con instrucciones específicas en la plantilla para devolver un único valor JSON compacto con esquema exacto.
- Razonamiento multi-paso y chain-of-thought (el dataset de calibración incluye CoT matemático de GSM8K).
- Capacidades de código (el dataset de calibración incluye instrucciones de código Python).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (aunque la arquitectura Qwen3 lo soporta en el modelo base, no se documenta en esta ficha).

## Casos de uso

- Extracción de información estructurada de facturas y documentos: la plantilla ChatML incluye macros específicas para parsear importes, tasas de GST e IVA y devolver JSON con esquema fijo, lo que permite integrarlo en pipelines de contabilidad o ERP sin post-procesado complejo.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, suficiente para mantener el historial completo de una sesión larga o adjuntar manuales de producto.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar tests, documentación o parches, con la ventaja de ejecutarse localmente sin depender de APIs externas.
- Agentes autónomos con múltiples pasos: el soporte de function calling y el formato ChatML con bloques `<tool_call>` permiten construir agentes que encadenan llamadas a herramientas en un bucle controlado.
- Análisis de documentos largos: con 262K tokens de contexto se pueden procesar contratos, informes o expedientes completos en una sola pasada, sin necesidad de chunking agresivo.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable con llama.cpp u Ollama, se puede desplegar en máquinas locales o air-gapped sin enviar datos a servicios en la nube.
- Prototipado rápido en LM Studio o Jan: la disponibilidad de cuantizaciones Q4_K_M y Q5_K_M permite probar el modelo en portátiles con GPU de consumo antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q8_0 aproximadamente 4,3 GB; Q6_K aproximadamente 3,3 GB; Q5_K_M aproximadamente 2,9 GB; Q4_K_M aproximadamente 2,5 GB (estimaciones basadas en el tamaño de 4,02B parámetros; no confirmadas en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar buen rendimiento en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100, pero no hay datos confirmados.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM usando Q4_K_M, aunque no se documenta en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiqueta vllm presente en los tags).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Flare-1213-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en la información | Apache 2.0 (según linaje) | Pesos originales en Hugging Face |
| saurabh4269/Prism-4B-Flare-1213 | 4,02B | 262.144 (según modelo base) | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste fino de Qwen3-4B, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo de 4B, es esperable en tareas de razonamiento complejo, pero no hay datos confirmados.
- Limitaciones de contexto o idioma: el contexto máximo es de 262.144 tokens, pero no se documenta el rendimiento real en ventanas muy largas. Los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: las cuantizaciones K-Quant introducen pérdida de precisión respecto al modelo original; no se documenta la degradación por nivel de cuantización. La plantilla Jinja2 embebida contiene lógica muy específica para extracción de facturas que puede no ser adecuada para otros dominios. El repositorio no incluye datos de benchmarks ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Linaje upstream (Qwen3-4B-Instruct-2507): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variantes iMatrix IQ: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
