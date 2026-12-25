# litert-community/Qwen3-Coder-30B-A3B-Instruct

## Resumen

Qwen3-Coder-30B-A3B-Instruct (LiteRT-LM) es una conversión cuantizada del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct de Qwen, publicada por la comunidad litert-community en formato LiteRT-LM (.litertlm). El modelo original es un MoE de 30,5B parámetros totales con 3,3B parámetros activos por token, especializado en generación de código y soporte de tool calling, y esta conversión lo empaqueta en dos ficheros de 20,65 GB optimizados para ejecución local en GPU de Apple (WebGPU) y CPU.

La relevancia de esta ficha reside en que permite ejecutar un modelo de código de 30B en hardware de consumo (Apple M4 Max) con velocidades de decodificación de 101,57 tokens/s con WebGPU en el fichero de contexto 2.048 y 80,33 tokens/s en el de 4.096. La conversión aplica cuantización mixta int4/int8 en pesos de expertos y atención, con router, normas y tabla de tokens en fp32.

El modelo está pensado para desarrolladores que quieran inferencia local de código con tool calling sin depender de servicios en la nube, sacrificando longitud de contexto (limitada a 2.048 o 4.096 tokens en estos ficheros) a cambio de un tamaño manejable y latencia baja en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 48 capas, 128 expertos por capa, 8 activos por token |
| Parametros totales | 30,5B |
| Parametros activos | 3,3B |
| Longitud de contexto | 2.048 o 4.096 tokens (según fichero) |
| Tipos de cuantizacion | Mixta: expertos int4 blockwise (bloque 32, escalas fp32); atención q/k/v/o y lm_head int4 (fichero 2048) o int8 per-channel (fichero 4096); router, normas y tabla de tokens fp32; KV cache fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), dos ficheros de 20,65 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, 128 expertos por capa y 8 expertos activados por token, lo que da 30,5B parámetros totales con 3,3B activos. La conversión a LiteRT-LM reescribe el grafo para GPU: RMSNorm, q/k norm con RoPE, escritura de KV cache y matmuls de atención se agrupan en operaciones compuestas `odml.*` (cada una conserva las operaciones originales que ejecuta la CPU), y el router aplica softmax solo a los 8 logits superiores. El fichero de 2.048 tokens declara activaciones fp16 (`prefer_activation_type`); el de 4.096 usa fp32.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base. El modelo base soporta únicamente modo non-thinking según la model card citada. La conversión se realizó con litert-lm-builder 0.19.0 y se ejecuta con LiteRT-LM 0.20.1 desde PyPI (0.19.2 no ejecuta ninguno de los dos ficheros).

## Capacidades

- Generación de texto y código en inglés.
- Soporte de tool calling / function calling (verificado con dos prompts de tool-call en las pruebas de precisión).
- Conversaciones multi-turno (verificado con una conversación de 3 turnos).
- Razonamiento en modo non-thinking únicamente (el modelo base no soporta thinking mode).
- Ejecución local en GPU de Apple vía WebGPU y en CPU.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Asistente de código local en macOS: el fichero de 2.048 tokens decodifica a 101,57 tokens/s en Apple M4 Max con WebGPU, lo que permite autocompletado y chat de código interactivo sin conexión a servicios externos.
- Integración en pipelines de CI/CD con tool calling: el modelo soporta function calling verificado, por lo que puede invocarse desde scripts para generar parches, explicar fallos o consultar herramientas internas.
- Prototipado de agentes de código en local: con 3,3B parámetros activos y tool calling, es adecuado para bucles de agente de varios pasos en entornos de desarrollo con contexto corto (hasta 4.096 tokens).
- Explicación y refactorización de fragmentos de código: el modelo está especializado en código y responde en inglés; útil para revisar funciones concretas que quepan en la ventana de 2.048-4.096 tokens.
- Evaluación comparativa de cuantizaciones en hardware Apple: los dos ficheros permiten medir el compromiso entre contexto (2.048 vs 4.096) y velocidad (101,57 vs 80,33 tokens/s) en el mismo equipo.
- Inferencia en CPU de sobremesa: el fichero de 4.096 tokens puede ejecutarse en CPU (prefill medido de 59,03 tokens/s en la versión anterior), útil para entornos sin GPU dedicada.
- Generación de código en aplicaciones de escritorio embebidas: el formato .litertlm y LiteRT-LM 0.20.1 permiten empaquetar el modelo en apps locales con requisitos de memoria de ~20,65 GB en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones de velocidad de inferencia en Apple M4 Max:

| Metrica | Valor |
|---|---|
| Decodificacion, fichero 2048, WebGPU | 101,57 tokens/s |
| Decodificacion, fichero 4096, WebGPU | 80,33 tokens/s |
| Prefill, fichero 4096, CPU (version anterior) | 59,03 tokens/s (55,41 tokens/s tras el cambio de grafo) |
| Mejora de decodificacion (2048, 2026-11-14) | +23,3 % frente a la version anterior |
| Mejora de prefill (2048, 2026-11-14) | +17,6 % frente a la version anterior |
| Mejora de decodificacion WebGPU (2026-11-12) | +35,7 % (2048) y +55,6 % (4096) |

## Requisitos de hardware

- Almacenamiento: 20,65 GB por fichero .litertlm; el repo completo ocupa 103,3 GB.
- VRAM/RAM: no se indica un requisito mínimo explícito; el fichero de 4.096 tokens puede ejecutarse en CPU, lo que sugiere que la memoria necesaria ronda los 20-25 GB considerando pesos y KV cache fp32.
- GPU recomendadas: Apple M4 Max (mediciones oficiales con WebGPU). No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: compatible con GPU de Apple vía WebGPU; no se confirma compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: LiteRT-LM 0.20.1 desde PyPI (CLI incluida), runtime compilado desde código fuente para las velocidades medidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 101,57 tokens/s de decodificación y 59,03 tokens/s de prefill (CPU) en Apple M4 Max según las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (LiteRT-LM) | 30,5B totales / 3,3B activos | 2.048 o 4.096 | Apache 2.0 | .litertlm | Hugging Face (litert-community) |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (original) | 30,5B totales / 3,3B activos | No disponible en la informacion | Apache 2.0 | Pesos originales (no especificado) | Hugging Face (Qwen) |
| Otros modelos de codigo MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita al modelo base original, del que esta conversión deriva; no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido: los ficheros solo soportan 2.048 o 4.096 tokens, frente a ventanas mucho mayores en el modelo base; esto limita tareas con ficheros largos o conversaciones extensas.
- Solo inglés: los metadatos declaran únicamente el idioma inglés; no hay garantía de calidad en castellano u otros idiomas.
- Modo non-thinking únicamente: el modelo base no soporta thinking mode, por lo que no puede activarse razonamiento extendido.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs, funciones o fragmentos inexistentes; requiere verificación en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el enlace al LICENSE del modelo base.
- Dependencia de versión del runtime: LiteRT-LM 0.19.2 no ejecuta los ficheros; se requiere 0.20.1 o superior.
- Precisión cuantizada: la cuantización int4/int8 en atención y expertos puede degradar la calidad respecto al modelo base; las pruebas de precisión citadas son cualitativas (12 preguntas, 3 turnos, 2 tool-calls) y no benchmarks formales.
- Velocidades medidas solo en Apple M4 Max; el rendimiento en otras plataformas no está documentado.
- El fichero de 4.096 tokens usa activaciones fp32, lo que puede aumentar el uso de memoria frente al de 2.048 (fp16).

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/Qwen3-Coder-30B-A3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Fichero 2048: https://huggingface.co/litert-community/Qwen3-Coder-30B-A3B-Instruct/blob/main/qwen3_coder_30b_a3b_mixed_int4_ekv2048.litertlm
- Fichero 4096: https://huggingface.co/litert-community/Qwen3-Coder-30B-A3B-Instruct/blob/main/qwen3_coder_30b_a3b_mixed_int4_ekv4096.litertlm
- Mediciones: https://huggingface.co/litert-community/Qwen3-Coder-30B-A3B-Instruct/blob/main/MEASUREMENTS.md
- Scripts de conversión: https://github.com/john-rocky/hf-to-litertlm
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
