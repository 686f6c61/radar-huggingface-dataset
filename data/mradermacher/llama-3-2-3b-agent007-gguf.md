# mradermacher/Llama-3.2-3B-Agent007-GGUF

## Resumen

Llama-3.2-3B-Agent007-GGUF es la colección de cuantizaciones GGUF estáticas del modelo EpistemeAI/Llama-3.2-3B-Agent007, un fine-tune de Llama 3.2 3B orientado a flujos conversacionales y de agente. La publica mradermacher, que convierte el checkpoint original a formatos GGUF compatibles con llama.cpp, Ollama y otros motores de inferencia local. El modelo cuenta con 3.212.749.888 parámetros totales y está etiquetado únicamente para inglés.

La relevancia de esta ficha está en que permite desplegar un modelo de 3B parámetros en hardware de consumo mediante cuantización, desde 1,5 GB en Q2_K hasta 6,5 GB en f16. Con licencia Apache 2.0 y pesos en formato GGUF, es una opción práctica para prototipos de agentes y generación de texto en local, aunque no se dispone de benchmarks publicados que permitan comparar su calidad frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es EpistemeAI/Llama-3.2-3B-Agent007, un fine-tune de Llama 3.2 3B. Los metadatos de la model card original indican el uso de Unsloth y TRL, lo que sugiere un ajuste supervisado o de preferencias sobre el checkpoint de Llama 3.2 3B, pero no se detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicó RLHF o DPO.

La contribución de esta ficha es la cuantización estática realizada por mradermacher, que genera versiones GGUF con distintos niveles de precisión. Además, existe una variante con cuantizaciones ponderadas/imatrix en un repositorio separado (Llama-3.2-3B-Agent007-i1-GGUF), que suele ofrecer mejor calidad en tamaños equivalentes a las cuantizaciones IQ. No se dispone de información sobre innovaciones técnicas adicionales del fine-tune.

## Capacidades

- Generación de texto conversacional en inglés.
- Modelo etiquetado como "agent" en su nombre, orientado a tareas de agente, aunque no se detallan capacidades específicas de tool calling o multi-step reasoning en la información disponible.
- Uso compatible con text-generation-inference y transformers en la versión original.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de agentes conversacionales en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo usando cuantizaciones Q4_K_M o Q5_K_M, lo que facilita iterar sobre prompts y flujos de agente sin depender de la nube.
- Asistentes de chat en inglés para entornos de desarrollo: con 3B parámetros y pesos GGUF, se integra en aplicaciones de escritorio o servidores pequeños con latencia baja.
- Generación de texto en herramientas CLI: al caber en 2-3 GB, puede embeberse en utilidades de línea de comandos en máquinas sin GPU dedicada.
- Evaluación de cuantizaciones: la colección de 15 variantes permite comparar calidad y tamaño para elegir el equilibrio adecuado antes de desplegar en producción.
- Educación e investigación: sirve como banco de pruebas para estudiar el efecto de la cuantización en modelos de 3B en tareas de agente.
- Despliegue en edge o dispositivos con poca VRAM: la versión Q2_K (1,5 GB) o IQ3_XS (1,6 GB) permite inferencia en GPUs integradas o CPUs con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): 1,5 GB en Q2_K; 2,0-2,1 GB en Q4_K_S/Q4_K_M; 2,4 GB en Q5; 3,5 GB en Q8_0; 6,5 GB en f16. Añadir margen para el contexto KV, no cuantificado en los datos disponibles.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores pueden ejecutar cualquier cuantización con contexto amplio. GPUs con 4-6 GB (GTX 1650, RTX 3050) funcionan con Q4 o Q5.
- Cabe en GPU de consumo: sí, desde GPUs con 4 GB en adelante usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, así como servidores compatibles con GGUF. La versión original en transformers puede servirse con TGI o vLLM, pero no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Agent007-GGUF | 3,2B | No disponible | Apache 2.0 | GGUF | Fine-tune de Llama 3.2 3B orientado a agente |
| Llama 3.2 3B Instruct (oficial) | 3,2B | 128k | Llama 3.2 Community License | Safetensors, GGUF | Modelo base oficial, con benchmarks publicados |
| Llama-3.2-3B-Agent007-i1-GGUF | 3,2B | No disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas del mismo fine-tune |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no se garantiza calidad en castellano.
- No hay benchmarks publicados, por lo que la calidad real del fine-tune frente al modelo base es desconocida.
- Riesgo de alucinación inherente a modelos de 3B parámetros, probablemente mayor que en modelos de mayor tamaño.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, el modelo base Llama 3.2 3B tiene su propia licencia comunitaria; verificar la compatibilidad de uso comercial del fine-tune.
- Las cuantizaciones de baja precisión (Q2_K, IQ3) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.2-3B-Agent007-GGUF
- Modelo base: https://huggingface.co/EpistemeAI/Llama-3.2-3B-Agent007
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3.2-3B-Agent007-i1-GGUF
- Página de descargas y resumen: https://hf.tst.eu/model#Llama-3.2-3B-Agent007-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
