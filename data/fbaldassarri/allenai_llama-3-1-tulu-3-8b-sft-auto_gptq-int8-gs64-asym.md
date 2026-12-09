# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-SFT, publicada por el usuario fbaldassarri en Hugging Face. Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: el modelo original es el checkpoint de ajuste supervisado (SFT) de la familia Tulu 3 de AI2, construido sobre la arquitectura Llama 3.1 de 8B parámetros. La cuantización se ha realizado con Intel AutoRound v0.16.1 en formato AutoGPTQ, con 8 bits, tamaño de grupo 64 y cuantización asimétrica, orientada a inferencia en CPU Intel, iGPU Arc y NPU de la serie Core Ultra.

El interés de esta publicación es fundamentalmente práctico: ofrece una alternativa de pesos comprimidos para desplegar un modelo de instrucciones de 8B en hardware sin GPU dedicada, reduciendo el peso del repositorio a unos 11,5 GB. No obstante, conviene señalar que el propio autor marca el campo `inference: false` en la model card, y que los metadatos de parámetros del repositorio (2.933.395.456) no coinciden con los de un Llama 3.1 de 8B, lo que sugiere que el artefacto puede estar incompleto o mal empaquetado. Es, por tanto, un recurso a validar antes de usarlo en producción.

La relevancia actual es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de cuantización INT8 con AutoRound y como posible opción para entornos Intel con restricciones de memoria. Para cargas de trabajo generales en GPU, existen alternativas más maduras y verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.1), cuantizado a INT8 con AutoGPTQ |
| Parametros totales | 2.933.395.456 segun safetensors del repo (el modelo base declara 8B; discrepancia no aclarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K) |
| Tipos de cuantizacion | INT8, group size 64, asimetrica, weights-only (WoQ), formato AutoGPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (AutoGPTQ), calibrado en torch.bfloat16 |

## Arquitectura y entrenamiento

El modelo base es allenai/Llama-3.1-Tulu-3-8B-SFT, un ajuste supervisado de Llama 3.1 8B realizado por AI2 dentro de la familia Tulu 3. La arquitectura es un transformer causal decoder-only con atención por grupos (GQA) y RoPE, la estándar de Llama 3.1. El entrenamiento original de Tulu 3 combina datos de instrucciones, razonamiento y matemáticas con un proceso de ajuste supervisado seguido de preferencias (DPO) en las versiones posteriores; esta ficha corresponde únicamente al checkpoint SFT.

Sobre esa base, esta publicación aplica cuantización de solo pesos con Intel AutoRound 0.16.1, usando 128 muestras de calibración, 200 iteraciones de ajuste SignSGD, longitud de secuencia 512 y batch 4, todo en CPU. La ejecución de cuantización duró 33.863 segundos (unas 9,4 horas) y se completó el 24 de noviembre de 2026. La telemetría de pérdida por bloque incluida en la model card muestra valores de pérdida inicial y final de 0.00000 en todos los bloques reportados, con factores de mejora entre 1,27 y 1,89; estos ceros son sospechosos y no permiten validar la calidad real de la cuantización. No se documentan innovaciones de decodificación ni cambios arquitectónicos respecto al modelo base.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada (rol user/assistant).
- Razonamiento de múltiples pasos y matemáticas heredadas del entrenamiento de Tulu 3 SFT.
- Generación de código y respuesta a instrucciones técnicas, según las capacidades del modelo base.
- Soporte de tool calling y function calling heredado de Llama 3.1 y del ajuste de instrucciones de Tulu 3.
- Capacidad de agente y razonamiento multi-turno, limitada por la ventana de contexto efectiva del artefacto cuantizado.
- Multilingüe limitado: la model card declara únicamente inglés.
- No incluye visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Despliegue en CPU Intel sin GPU: el artefacto está calibrado y empaquetado para inferencia con intel-extension-for-pytorch, por lo que encaja en servidores Xeon o estaciones de trabajo sin acelerador dedicado.
- Prototipado en iGPU Arc: permite probar un modelo de 8B en equipos con Core Ultra y gráfica integrada Arc, útil para demos y validación de prompts antes de escalar a GPU.
- Inferencia en NPU de Core Ultra: orientado a aplicaciones de escritorio con OpenVINO donde el consumo energético y la ausencia de GPU son requisitos.
- Asistente conversacional interno: con plantilla de chat y contexto suficiente, puede gestionar diálogos multi-turno en inglés para soporte técnico de baja concurrencia.
- Generación de código en entornos aislados: útil para autocompletado o explicación de fragmentos en pipelines locales donde no se permite enviar código a la nube.
- Evaluación de pipelines de cuantización: sirve como referencia reproducible (receta AutoRound incluida) para comparar INT8 gs64 asimétrico frente a otras configuraciones en el mismo modelo base.
- Fine-tuning ligero o adaptación con LoRA: al ser un checkpoint SFT cuantizado, puede usarse como base para experimentos de adaptación en hardware modesto, siempre que se valide la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 11,5 GB, por lo que en INT8 se necesitan al menos ~9-10 GB de memoria para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el artefacto está pensado para CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU Core Ultra (via OpenVINO); no se documenta soporte validado en GPU NVIDIA o AMD.
- Cabe en GPU consumer: probablemente en tarjetas con 12 GB o más (RTX 3060 12GB, RTX 4070), pero sin validación documentada por el autor.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch, OpenVINO; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu-3-8B-SFT INT8 AutoGPTQ) | 2,93B declarados / 8B base | no disponible | INT8 gs64 asim | llama3.1 | Hugging Face, 23 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT (original) | 8B | 128K | bfloat16 | llama3.1 | Hugging Face, oficial |
| Llama-3.1-8B-Instruct (Meta) | 8B | 128K | bfloat16 / GGUF / AWQ | llama3.1 | Hugging Face, ampliamente validado |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | bfloat16 / GGUF / AWQ | Apache 2.0 | Hugging Face, ecosistema maduro |

La comparativa se basa en características públicas de los modelos citados; no hay datos de rendimiento de este artefacto que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El campo `inference: false` en la model card indica que el autor no garantiza que el artefacto sea cargable directamente con transformers sin ajustes.
- Discrepancia de parámetros: safetensors reporta 2.933.395.456 parámetros frente a los ~8B del modelo base, lo que sugiere pesos incompletos o empaquetado incorrecto; validar antes de usar.
- La telemetría de pérdida por bloque muestra ceros en loss inicial y final, lo que impide verificar la calidad de la cuantización.
- Solo inglés: no apto para producción en castellano u otros idiomas sin evaluación adicional.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Licencia Llama 3.1: restricciones de uso comercial, obligación de atribución y cláusulas de aceptación; revisar el LICENSE enlazado antes de desplegar.
- Sin benchmarks publicados: no hay evidencia de degradación o retención de calidad tras la cuantización INT8.
- Ecosistema limitado: 23 descargas y 0 likes, sin validación comunitaria; no se documenta compatibilidad con vLLM, TGI o llama.cpp.
- La receta de replicación apunta a un repositorio de terceros (git.epicdynamic.com) no verificado, lo que añade riesgo de cadena de suministro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de replicación citado: https://git.epicdynamic.com/auto-round-pipeline
