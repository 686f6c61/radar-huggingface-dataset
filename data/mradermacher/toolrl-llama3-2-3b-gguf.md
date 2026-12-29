# mradermacher/ToolRL-Llama3.2-3B-GGUF

## Resumen

ToolRL-Llama3.2-3B-GGUF es la versión cuantizada en formato GGUF del modelo ToolRL-Llama3.2-3B, un ajuste fino de Llama 3.2 de 3.000 millones de parámetros orientado al uso de herramientas (tool calling). El modelo original lo publica el usuario chengq9 y las cuantizaciones las genera mradermacher, un conocido proveedor de quants para inferencia local. Con 3.606.752.256 parámetros de pesos completos, es un modelo pequeno pero disenado específicamente para tareas de function calling y razonamiento con herramientas.

La relevancia de esta ficha radica en que ToolRL-Llama3.2-3B aplica aprendizaje por refuerzo (RL) sobre el objetivo de usar herramientas, una tendencia creciente para mejorar la fiabilidad del tool calling en modelos de baja latencia. El formato GGUF permite ejecutarlo en hardware de consumo, desde portátiles hasta GPUs de gama media. El repo ocupa 32,7 GB y ofrece cuantizaciones desde Q2_K (1,6 GB) hasta f16 (7,3 GB), lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es ToolRL-Llama3.2-3B, un ajuste fino de Llama 3.2 3B. La denominación "ToolRL" sugiere un entrenamiento con aprendizaje por refuerzo orientado a la mejora en el uso de herramientas, aunque la model card disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni las técnicas concretas de RL aplicadas (SLiM, GRPO, DPO o similares). La arquitectura subyacente es la de Llama 3.2, un transformer decoder-only con atención completa estándar (GQA en la familia Llama 3.2). Tampoco se documenta si se empleó RLHF o DPO adicional tras el ajuste de tool calling.

Esta versión GGUF ha sido generada por mradermacher mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). La model card indica que en el momento de la publicación no había cuantizaciones ponderadas o imatrix disponibles por su parte, aunque podrían solicitarse vía Community Discussion. El proceso de cuantización conserva el formato conversational del modelo base y lo hace compatible con endpoints.

## Capacidades

- Generación de texto en inglés con enfoque en conversación.
- Tool calling y function calling, capacidad principal del ajuste ToolRL.
- Razonamiento multi-paso con uso de herramientas (agentes).
- Formato conversational heredado de Llama 3.2.
- Compatibilidad con endpoints de inferencia estándar (tags endpoints_compatible).
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.
- No se documentan capacidades de visión, audio u otras modalidades.

## Casos de uso

- Automatización de agentes de tool calling en local: el modelo está específicamente ajustado para seleccionar y estructurar llamadas a funciones, por lo que es adecuado para prototipos de agentes que consultan APIs internas sin depender de servicios en la nube.
- Asistentes de línea de comandos y copilotos CLI: por su tamano (3B) y sus cuantizaciones de 1,6 a 2,3 GB puede ejecutarse en portátiles para traducir instrucciones en lenguaje natural a comandos o llamadas estructuradas.
- Integración en pipelines de automatización con function calling: permite que un orquestador invoque herramientas (APIs REST, bases de datos, scripts) a partir de salidas JSON estructuradas, con la ventaja de una latencia baja al ejecutarse localmente.
- Prototipado rápido de aplicaciones RAG con herramientas: combinado con un recuperador, el modelo puede decidir cuándo consultar una base de conocimiento y cuándo responder directamente, útil en entornos de desarrollo con recursos limitados.
- Evaluación de estrategias RL para tool use: investigadores pueden usar este modelo como referencia cuantizada para comparar el efecto del entrenamiento con RL frente al Llama 3.2 3B original en tareas de selección de herramientas.
- Despliegue en entornos air-gapped: la disponibilidad de GGUF y su reducido tamano permiten ejecutar el modelo en máquinas sin acceso a internet, como entornos industriales o de defensa, donde el envío de datos a la nube no es viable.
- Educación y experimentación con cuantizaciones: el conjunto de 12 variantes (de Q2_K a f16) facilita demostrar el compromiso entre calidad, velocidad y uso de memoria en distintos tipos de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,2 GB en Q2_K-Q3_K; 2,4-2,8 GB en Q4_K_S/Q4_K_M; 3,2-4 GB en Q6_K y Q8_0; 7,3 GB en f16. A esto hay que sumar el KV cache, cuyo tamano depende de la longitud de contexto configurada (no documentada).
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar Q4_K_M; una RTX 3060/4060 (8 GB) o superior maneja cómodamente las cuantizaciones Q5-Q6; A100/H100 son innecesarias para un modelo de 3B y solo se justificarían en despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más; también en Apple Silicon con 8 GB de memoria unificada; incluso en CPUs modernas con AVX2 mediante llama.cpp (con velocidades inferiores).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, text-generation-webui y cualquier runtime compatible con GGUF. Para inferencia de alto rendimiento, vLLM o TGI no consumen GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en general, un modelo 3B cuantizado a Q4 puede alcanzar decenas de tokens por segundo en una GPU de consumo, pero no hay mediciones publicadas para esta versión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| ToolRL-Llama3.2-3B-GGUF | 3,6B | No disponible | Tool calling con RL | No disponible | GGUF |
| Llama 3.2 3B Instruct (original) | 3,2B | 128k (aprox.) | Instrucciones generales | Llama 3.2 Community | Safetensors, GGUF |
| Granite 3.0 / 3.1 2B Instruct | 2-2,3B | 128k | Instrucciones con tool calling | Apache 2.0 | Safetensors, GGUF |
| Qwen2.5 3B Instruct | 3,1B | 32k | Instrucciones y tool calling | Apache 2.0 | Safetensors, GGUF |

Nota: la longitud de contexto del modelo ToolRL no se documenta en la información disponible; la cifra de Llama 3.2 3B (128k) se incluye a título orientativo como modelo base.

## Limitaciones y advertencias

- La licencia no aparece documentada en los metadatos del Hub, lo que impide confirmar si el uso comercial está permitido; debe consultarse la model card del modelo base chengq9/ToolRL-Llama3.2-3B antes de usarlo en producción.
- Soporte de idiomas limitado al inglés; no hay datos de rendimiento en castellano u otros idiomas.
- No hay benchmarks publicados que permitan verificar la ganancia del ajuste RL sobre Llama 3.2 3B en tool calling.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precisión en la generación de argumentos de tool calls, donde pequeños errores de formato invalidan la llamada.
- Al ser un modelo de 3B, la fiabilidad en cadenas de razonamiento largas y en selección entre muchas herramientas suele ser inferior a la de modelos de 7B o más.
- Riesgo de alucinación de parámetros o nombres de herramientas; conviene validar las salidas con esquemas JSON y mecanismos de reintento en producción.
- La model card no describe el dataset ni el proceso de RL, lo que limita la auditabilidad del modelo.
- No se han publicado cuantizaciones imatrix ponderadas; para máxima calidad con presupuestos bajos convendría solicitarlas o usar Q5_K_M/Q6_K.
- No se documenta la longitud de contexto efectiva ni el manejo de salidas largas con el formato conversational.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/ToolRL-Llama3.2-3B-GGUF
- Modelo base: https://huggingface.co/chengq9/ToolRL-Llama3.2-3B
- Página de resumen y descargas de mradermacher: https://hf.tst.eu/model#ToolRL-Llama3.2-3B-GGUF
- Grafos de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización (FAQ mradermacher): https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
