# mradermacher/aletheia-scribe-0.5b-GGUF

## Resumen

aletheia-scribe-0.5b-GGUF es la versión cuantizada en formato GGUF del modelo aletheia-scribe-0.5b, desarrollado originalmente por el usuario ahrazzle y convertido a GGUF por mradermacher. Se trata de un modelo especializado en verificación científica y generación de JSON estructurado, construido sobre la base de Qwen2.5-0.5B mediante un proceso de fine-tuning con LoRA y posterior fusión de pesos (merged). Con 494 millones de parámetros, es un modelo compacto pensado para tareas de nicho más que para uso generalista.

El modelo forma parte de la familia "aletheia specialists", un conjunto de modelos orientados a tareas específicas de verificación de afirmaciones científicas y producción de salidas estructuradas en formato JSON. Su relevancia radica en la posibilidad de desplegar un verificador especializado en hardware muy modesto, incluyendo CPU o GPUs de gama baja, gracias a las cuantizaciones que van desde Q2_K (0,4 GB) hasta f16 (1,1 GB).

La licencia Apache 2.0, heredada de Qwen2.5-0.5B, facilita su uso comercial sin restricciones significativas. El modelo está etiquetado únicamente para inglés, y no se dispone de información publicada sobre benchmarks, datos de entrenamiento detallados ni arquitectura más allá de su base Qwen2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar. Sobre esta base se aplicó un proceso de fine-tuning con LoRA (low-rank adaptation) que posteriormente fue fusionado en los pesos del modelo, dando lugar al modelo aletheia-scribe-0.5b original. El repositorio GGUF es una conversión estática de esos pesos fusionados, sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicación.

Los datos de entrenamiento provienen del dataset ahrazzle/aletheia-specialists-s95-datasets, orientado a especialización en verificación científica y salida estructurada. No se especifica el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detalla si se emplearon innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con foco en verificación de afirmaciones de carácter científico.
- Producción de salida estructurada en JSON, capacidad destacada en las etiquetas del modelo (structured-json).
- Especialización declarada en "scientific-verification", orientada a comprobar la validez de enunciados científicos.
- Conversación multi-turno básica (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible), lo que facilita su integración en infraestructuras de inferencia estándar.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Verificación de afirmaciones científicas en pipelines de revisión: el modelo puede recibir un enunciado y devolver una evaluación estructurada en JSON, integrándose en flujos automatizados de fact-checking científico.
- Extracción de datos estructurados: dado un texto en inglés, generar JSON con campos definidos, útil para poblar bases de datos o alimentar sistemas downstream.
- Filtrado de contenido en repositorios documentales: clasificar y validar afirmaciones extraídas de artículos o notas antes de su publicación.
- Prototipado rápido en local: al ocupar entre 0,4 y 1,1 GB según cuantización, permite experimentar en portátiles sin GPU dedicada mediante llama.cpp u Ollama.
- Componente de un sistema multi-agente: actuar como verificador especializado dentro de un pipeline donde un modelo mayor genera contenido y este modelo valida afirmaciones concretas.
- Despliegue en entornos con recursos limitados: servidores edge o contenedores pequeños donde un modelo de 0,5B cuantizado a Q4_K_M (0,5 GB) ofrece baja latencia y huella mínima.
- Generación de respuestas estructuradas para APIs: producir JSON conforme a un esquema para integración en servicios que requieren salida parseable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K) y 1,1 GB (f16); en la práctica, con overhead de contexto, se recomienda al menos 1-2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6GB, RTX 3060, RTX 4090) es sobradamente suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer actual e incluso en sistemas integrados; el cuello de botella no es la memoria sino la velocidad de cómputo en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU se espera un throughput bajo (decenas de tokens por segundo como máximo), y en GPU consumer la latencia sería muy reducida dado el tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aletheia-scribe-0.5b-GGUF | 494 M | no disponible | Apache 2.0 | GGUF | Especializado en verificación científica y JSON |
| Qwen2.5-0.5B (base) | 494 M | 32 768 (según documentación de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista, sin especialización |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 (según documentación de Qwen) | Apache 2.0 | safetensors, GGUF | Variante instruida generalista |
| SmolLM2-360M-Instruct | 360 M | 8 192 (según documentación de HuggingFace) | Apache 2.0 | safetensors, GGUF | Alternativa compacta generalista |

La comparación se limita a modelos del mismo orden de magnitud; no se dispone de datos de rendimiento comparativo para el modelo especializado.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un modelo de 0,5B parámetros, su capacidad de razonamiento general y de conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en tareas de verificación científica donde la precisión es crítica.
- No se han publicado evaluaciones de sesgo, robustez ni tasas de error en la información disponible.
- La model card del repositorio GGUF es una conversión automática de mradermacher y no incluye detalles sobre el entrenamiento, los datos o las limitaciones del modelo original.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base Qwen2.5-0.5B para confirmar compatibilidad en uso comercial.
- No se garantiza que la salida JSON sea siempre válida ni conforme a un esquema estricto; en producción conviene validar y parsear las respuestas.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que puede afectar ligeramente la calidad en cuantizaciones bajas (Q2_K, Q3_K_S).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/aletheia-scribe-0.5b-GGUF
- Modelo base original: https://huggingface.co/ahrazzle/aletheia-scribe-0.5b
- Dataset de especialistas: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Página de descargas del cuantizador: https://hf.tst.eu/model#aletheia-scribe-0.5b-GGUF
- Licencia del modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
