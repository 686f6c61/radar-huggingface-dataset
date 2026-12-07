# kaydee647/gpt2-124m-cosmopedia-mix

## Resumen

gpt2-124m-cosmopedia-mix es un modelo de lenguaje de tipo decoder-only denso con arquitectura GPT-2, entrenado desde cero (inicialización aleatoria) por el autor independiente kaydee647. Se trata de un experimento de investigación con presupuesto reducido cuyo objetivo declarado es servir como base para ablaciones y fines educativos, no como modelo de producción. La arquitectura replica la configuración de GPT-2 small (12 capas, 12 cabezas de atención, dimensión oculta 768) pero con embeddings de entrada y cabeza de salida no atados, lo que eleva el recuento de parámetros hasta aproximadamente 162,3 millones frente a los 124 millones del original.

La innovación principal no está en la arquitectura sino en la composición del corpus de entrenamiento: una mezcla ponderada de 100 millones de tokens que combina texto web (FineWeb, FineWeb-Edu), contenido educativo y sintético (Cosmopedia), libros (PG-19), Wikipedia y código Python (CodeParrot-clean). El modelo solo ha visto una época sobre esa mezcla, una fracción mínima de los aproximadamente 10 000 millones de tokens que vio GPT-2 original, lo que se traduce en una perplejidad de validación de aproximadamente 121 y una coherencia limitada.

Su relevancia actual es la de un artefacto de investigación reproducible y de bajo coste: entrena en una única GPU de Kaggle, publica curvas de pérdida y permite comparaciones controladas contra variantes MoE del mismo autor. No debe confundirse con un modelo listo para uso comercial o para tareas que requieran precisión factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only denso (pre-LN, posiciones absolutas aprendidas, MLP con GELU-tanh, atención causal multi-cabeza) |
| Parametros totales | ~162,3 M (124 M de la configuración GPT-2 small + ~38,6 M por embeddings no atados) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible (la model card remite a las licencias de los datasets de entrenamiento) |
| Formato de pesos | PyTorch `state_dict` en `pytorch_model.bin` + `config.json` |

Otros datos técnicos: vocabulario de 50 257 tokens con BPE de `tiktoken` (`gpt2`), dropout 0,1, sin sesgo en las proyecciones QKV, tamaño del repositorio 0,7 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la configuración clásica de GPT-2 small: 12 capas, 12 cabezas de atención, dimensión oculta 768, normalización pre-LN, posiciones absolutas aprendidas y activación GELU-tanh. La única desviación arquitectónica respecto al GPT-2 original es que los embeddings de entrada y la cabeza de salida no están atados, lo que añade unos 38,6 millones de parámetros. El vocabulario es el BPE de GPT-2 (50 257 tokens) vía `tiktoken`.

El entrenamiento se realizó desde cero sobre 99 995 648 tokens (una época) repartidos por pesos: 40 % FineWeb `sample-10BT`, 25 % FineWeb-Edu `sample-10BT`, 20 % Cosmopedia (subconjuntos `stanford`, `khanacademy`, `openstax`, `wikihow`, `auto_math_text`, `stories`), 10 % PG-19, 2,5 % Wikipedia (`20231101.en`) y 2,5 % CodeParrot-clean en Python. Los documentos se separan con `<|endoftext|>`, se tokenizan una vez y se ventanean a 128 tokens con stride 64 (50 % de solapamiento). Se usó AdamW con learning rate constante de 1e-4 sin warmup ni decaimiento, clipping de gradiente con max-norm 1.0, precisión fp32, semilla 123 y un batch de 32 secuencias de 128 tokens, lo que da 24 413 pasos. Todo el entrenamiento se ejecutó en una única GPU de Kaggle, con seguimiento en Weights & Biases (proyecto `gpt2-mixed`). No hay RLHF, DPO ni ajuste de instrucciones de ningún tipo.

## Capacidades

- Generación de texto autoregresiva en inglés, con fluidez superficial pero coherencia limitada y frecuentes errores factuales.
- Continuación de texto y modelado de lenguaje puro; no está ajustado para seguir instrucciones ni para formato conversacional.
- Exposición limitada a dominios específicos por la mezcla de datos: texto educativo y sintético (Cosmopedia), libros (PG-19), Wikipedia y Python (CodeParrot-clean), lo que le da cierta familiaridad con prosa expositiva y código simple.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni otras modalidades.
- Capacidad multilingüe prácticamente nula: solo inglés.

## Casos de uso

- Ablaciones de investigación sobre mezcla de datos: sirve como referencia densa frente a variantes MoE del mismo autor, permitiendo aislar el efecto de la composición del corpus (FineWeb vs. Cosmopedia vs. PG-19) manteniendo arquitectura y presupuesto de tokens constantes.
- Docencia y cursos de entrenamiento de LLM: al caber en una GPU de Kaggle y publicar el script de construcción (`build_model`), es útil para demostrar el pipeline completo desde tokenización hasta generación.
- Pruebas de infraestructura de inferencia: modelo pequeño (0,7 GB en fp32) que permite validar pipelines de carga de `state_dict`, tokenización con `tiktoken` y generación greedy en entornos con recursos mínimos.
- Generación de texto de relleno o sintético para pruebas de UI: útil para poblar interfaces con texto plausible en inglés sin coste de API, aceptando que el contenido puede ser incoherente.
- Estudio de sesgos y contenido tóxico en corpus web: al no tener ajuste de seguridad, permite analizar qué sesgos emergen de FineWeb, PG-19 y Wikipedia tras solo 100 M tokens.
- Reproducción de experimentos a pequeña escala: la semilla, los hiperparámetros y las curvas de pérdida están documentados, lo que facilita replicar el entrenamiento y comparar resultados en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación final (nats/token, conjunto mixto) | 4,7964 |
| Perplejidad de validación final | ~121 |
| Tokens vistos | 99 995 648 (1 época) |
| Pasos de entrenamiento | 24 413 |

La pérdida de validación corresponde a la última evaluación en entrenamiento (media sobre 10 batches del conjunto de validación mixto de 2 M tokens), no a una pasada completa. No se ha ejecutado ninguna evaluación downstream (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,7 GB para los pesos más overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para generación puntual; también A100/H100 aunque están sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en todas las NVIDIA con al menos 4 GB de VRAM; también en Apple Silicon vía MPS.
- Opciones de despliegue: el autor solo documenta carga manual con PyTorch (`torch.load` + `build_model`). No se proporcionan pesos en GGUF ni integración con vLLM, llama.cpp, Ollama o TGI; sería necesario convertirlos.
- Latencia y throughput estimados: no disponibles. Por el tamaño (~162 M parámetros) y el contexto de 128 tokens, la generación en una GPU consumer sería del orden de miles de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-124m-cosmopedia-mix | ~162,3 M | 128 | ~100 M | no disponible | Hugging Face (PyTorch) |
| GPT-2 small (OpenAI) | 124 M | 1024 | ~10 000 M | MIT | Hugging Face, múltiples frameworks |
| GPT-2 medium (OpenAI) | 355 M | 1024 | ~10 000 M | MIT | Hugging Face, múltiples frameworks |
| DistilGPT-2 | 82 M | 1024 | destilación de GPT-2 | Apache 2.0 | Hugging Face |

La comparación relevante es con GPT-2 small: misma arquitectura base, pero este modelo tiene embeddings no atados (+38,6 M de parámetros), un contexto ocho veces menor (128 frente a 1024) y ha visto aproximadamente el 1 % de los tokens del original, lo que explica su perplejidad mucho más alta. Frente a DistilGPT-2, este modelo parte de inicialización aleatoria en lugar de destilación, por lo que su calidad es inferior para cualquier tarea práctica. No se dispone de comparaciones con otras mezclas de datos de presupuesto similar en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada: con solo 100 M tokens vistos, las salidas son superficialmente fluidas pero a menudo incoherentes o factualmente incorrectas; no debe usarse como fuente de hechos.
- Contexto muy corto (128 tokens), insuficiente para la mayoría de aplicaciones reales de conversación o análisis de documentos.
- Solo inglés; no hay capacidades multilingües.
- Sin ajuste de instrucciones, RLHF ni DPO: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- Sin ajuste de seguridad: puede reproducir sesgos y contenido ofensivo presentes en FineWeb, PG-19 y Wikipedia.
- Riesgo de alucinación alto por el bajo presupuesto de entrenamiento y la ausencia de datos de alta calidad curados a gran escala.
- Licencia no especificada: la model card remite a las licencias individuales de los datasets (FineWeb, Cosmopedia, PG-19, Wikipedia, CodeParrot-clean), por lo que el uso comercial requiere revisar cada una antes de reutilizar el modelo.
- Posibles duplicados entre train y validación: aunque los segmentos del stream son disjuntos, el autor advierte de que pueden existir near-duplicates entre fuentes web, lo que podría inflar ligeramente las métricas de validación.
- Formato de pesos no estándar: requiere el código `build_model` del repositorio de GitHub del autor, lo que añade dependencia de código externo no empaquetado en la librería `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaydee647/gpt2-124m-cosmopedia-mix
- Repositorio de código del autor: https://github.com/Kaushikdey647/gpt2-custom
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Dataset Wikipedia (20231101.en): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset CodeParrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Tokenizador tiktoken (encoding gpt2): https://github.com/openai/tiktoken
