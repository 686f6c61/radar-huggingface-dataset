# fbaldassarri/meta-llama_Llama-3.1-8B-Instruct-auto_gptq-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a 8 bits (INT8) de `meta-llama/Llama-3.1-8B-Instruct`, el modelo instructivo de Meta publicado en julio de 2024. La cuantización la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando el algoritmo GPTQ (AutoGPTQ) en modo weights-only quantization (WoQ), con tamaño de grupo 64 y cuantización asimétrica. El objetivo declarado es facilitar la inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) mediante OpenVINO.

El modelo base, Llama 3.1 8B Instruct, es un transformer decoder-only denso de 8.030 millones de parámetros con una ventana de contexto de 128.000 tokens, entrenado por Meta con datos multilingües y ajustado por instrucciones con RLHF. Esta versión cuantizada conserva la plantilla de chat y el comportamiento conversacional del original, pero reduce el peso de los pesos a la mitad aproximadamente (repo de 11,5 GB).

La relevancia de este artefacto es acotada: no es un modelo nuevo ni una mejora de capacidades, sino una receta de despliegue reproducible para entornos Intel sin GPU dedicada. La model card documenta de forma inusualmente detallada las condiciones exactas de cuantización (128 muestras de calibración, 200 iteraciones, seqlen 512, 562 minutos de cómputo en CPU), lo que permite reproducir el artefacto byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), densa, causal LM |
| Parametros totales | 8.030 millones (modelo base); el safetensors del repo reporta 2.933.329.920 elementos empaquetados por la cuantización INT8 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | INT8, group size 64, asimétrica, WoQ con GPTQ (AutoGPTQ); calibración en bfloat16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (oficialmente); cobertura parcial adicional del modelo base |
| Licencia | Llama 3.1 Community License (llama3.1) |
| Formato de pesos | safetensors con configuración de cuantización AutoGPTQ; librería transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con 32 bloques, atención con RoPE, GQA (grouped-query attention) y normalización RMSNorm, entrenado por Meta sobre aproximadamente 15 billones de tokens según la documentación pública del modelo base, seguido de un pipeline de post-entrenamiento con SFT, rechazo de muestras y RLHF/DPO. La ventana de contexto de 128k se soporta mediante ajustes de RoPE en el modelo original.

La innovación de este repositorio no está en el entrenamiento sino en la cuantización: Intel AutoRound aplica SignSGD para ajustar los parámetros de cuantización por bloque, minimizando la pérdida de reconstrucción capa a capa. La model card reporta telemetría por bloque (32 bloques, 7 subcapas cada uno), con factores de mejora de hasta 1,60× respecto al baseline round-to-nearest y un mejor paso medio en torno a la iteración 190 de 200. La calibración se hizo en CPU con 128 muestras, seqlen 512, batch 4 y 200 iteraciones, en bfloat16, con una duración total de 33.736 segundos.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (roles system/user/assistant).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instructivo del modelo base.
- Generación de código y matemáticas a nivel de un modelo de 8B de su generación.
- Soporte de tool calling y function calling según el formato de Llama 3.1 Instruct.
- Capacidades multilingües limitadas a los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th).
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode); esas capacidades llegaron con generaciones posteriores de Llama.
- Inferencia optimizada para CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU Core Ultra (OpenVINO).

## Casos de uso

- Despliegue en portátiles y mini-PC con CPU Intel sin GPU dedicada: la cuantización INT8 con group size 64 reduce el peso a unos 11,5 GB, lo que permite ejecutar el modelo en equipos con 16 GB de RAM y aprovechar las instrucciones AVX-512 o AMX de las CPU Intel recientes.
- Asistentes conversacionales locales en estaciones de trabajo con Core Ultra: la ruta OpenVINO sobre NPU AI Boost permite mantener conversaciones multi-turno con bajo consumo energético y sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Procesamiento de documentos largos en local: la ventana de 128k tokens del modelo base permite resumir contratos, informes o expedientes completos en una sola pasada, siempre que la memoria disponible lo permita.
- Generación de código asistida en IDE sobre hardware Intel: el modelo soporta instrucciones de programación y puede integrarse en extensiones locales que evitan depender de APIs externas.
- Clasificación y extracción de información estructurada en pipelines por lotes: al ser un modelo instructivo con plantilla de chat, se puede usar para etiquetar correos, tickets o reseñas en varios idiomas europeos.
- Base para experimentación en cuantización: la receta reproducible documentada (auto-round-pipeline, versión 0.16.1, parámetros exactos) sirve como referencia para comparar INT8 GPTQ frente a otros esquemas en el mismo modelo.
- Prototipado de agentes con tool calling en entornos de desarrollo sin GPU: el modelo puede orquestar llamadas a funciones en flujos multi-paso, aunque con las limitaciones de un 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, no métricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: en torno a 9-10 GB para los pesos INT8 más overhead de activaciones y caché KV; el repo ocupa 11,5 GB en disco.
- GPU: no es el objetivo principal del artefacto; puede ejecutarse en GPU NVIDIA con soporte de AutoGPTQ, pero la cuantización se calibró en CPU y está pensada para hardware Intel.
- CPU Intel: recomendable con AVX-512 o AMX (Sapphire Rapids y posteriores) para buen throughput; funciona en CPU más modestas con menor rendimiento.
- iGPU Intel Arc (por ejemplo Core Ultra 185H) mediante intel-extension-for-pytorch, y NPU AI Boost de la serie Core Ultra mediante OpenVINO.
- Cabe en equipos de consumo con 16 GB de RAM; no requiere GPU dedicada.
- Despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch, OpenVINO; la model card menciona el tag text-generation-inference pero no documenta configuración específica para TGI, vLLM ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este repo (Llama 3.1 8B Instruct INT8 GPTQ) | 8B | 128k | INT8, gs64, asim | Llama 3.1 | Inferencia en hardware Intel (CPU/iGPU/NPU) |
| meta-llama/Llama-3.1-8B-Instruct (original) | 8B | 128k | bfloat16 | Llama 3.1 | Referencia en precisión completa |
| Versiones GGUF de Llama 3.1 8B (comunidad) | 8B | 128k | Q4_K_M, Q8_0, etc. | Llama 3.1 | llama.cpp, CPU y GPU de consumo |
| Mistral 7B Instruct | 7,3B | 32k | múltiples | Apache 2.0 | Alternativa con licencia permisiva |

No se dispone de datos de rendimiento comparativo para este artefacto concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La cuantización INT8 introduce una degradación de calidad respecto al modelo en bfloat16; la model card no cuantifica esa pérdida con benchmarks estándar.
- Riesgo de alucinación inherente a los modelos de 8B de su generación, especialmente en tareas factuales y de razonamiento largo.
- La telemetría de pérdida reportada muestra valores de 0.00000 en el resumen, lo que impide evaluar la calidad real de la reconstrucción a partir de esos datos.
- Cobertura multilingüe limitada a los ocho idiomas declarados; el rendimiento en otros idiomas puede ser deficiente.
- La licencia Llama 3.1 Community License impone restricciones: no es de código abierto plena, exige atribución, incluye cláusulas de uso aceptable y umbrales de usuarios mensuales para licencia comercial adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- La receta de reproducción apunta a un repositorio git de terceros (git.epicdynamic.com), no al repositorio oficial de Intel; conviene verificar su procedencia antes de usarlo en producción.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI más allá de una etiqueta; el despliegue esperado es transformers con AutoGPTQ o las rutas Intel específicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/meta-llama_Llama-3.1-8B-Instruct-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- Receta de reproducción citada en la model card: https://git.epicdynamic.com/auto-round-pipeline
