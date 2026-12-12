# mkurman/neuroblast-v46-150m-v41tok

## Resumen

NeuroBLAST v46 es un modelo de lenguaje de 151,8 millones de parámetros desarrollado por el usuario mkurman bajo el paradigma de "entrenamiento en público" (training-in-public). Se trata de un modelo base entrenado desde cero sobre FineWeb-Edu, sin ajuste fino de instrucciones ni alineación, por lo que su función es la continuación de texto y no la conversación asistida. El proyecto documenta de forma transparente cada punto de evaluación a lo largo de 114.791 pasos de entrenamiento, con curvas de pérdida y perplejidad actualizadas automáticamente.

La arquitectura es singular: no es un transformer estándar, sino una pila de tres etapas (sensorial, asociativa y motora) que combinan convoluciones cortas, atención y memoria recurrente comprimida mediante GLA (gated linear attention), con atención MLA cada tercera capa en la etapa asociativa. Emplea además dos atajos entre capas (MGVR y GCLA) que permiten a las capas de atención posteriores reutilizar cálculos previos.

El modelo es relevante como caso de estudio reproducible de entrenamiento de un modelo pequeño en una única GPU A100 de Colab durante unas 34 horas, con un presupuesto de aproximadamente 7,55 mil millones de tokens (unas 50 veces el número de parámetros, 2,5 veces la ratio de Chinchilla). Su licencia Apache 2.0 y su tamaño reducido lo hacen útil para experimentación educativa, aunque no está pensado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida por etapas: capas sensoriales (convolución corta + atención), asociativas (GLA con atención MLA cada tercera capa) y motoras (cuatro capas de atención), con cuellos de botella con compuerta y atajos entre capas (MGVR, GCLA) |
| Parámetros totales | 151,8 M (50,3 M en el embedding de entrada/salida atado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en la etapa 1; 2.048 tokens en la etapa 2 (contexto de entrenamiento final) |
| Tipos de cuantización | No disponible (el repositorio contiene pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers); los checkpoints intermedios incluyen modelo, optimizador y scheduler |

## Arquitectura y entrenamiento

El modelo organiza sus capas en tres etapas con alcance creciente. La etapa sensorial mezcla información de pocos tokens vecinos mediante convoluciones cortas y atención. La etapa asociativa mantiene una memoria recurrente comprimida de todo el texto mediante GLA, con atención MLA intercalada cada tercera capa. La etapa motora, con cuatro capas de atención, atiende sobre toda la secuencia para elegir el siguiente token. Dos cuellos de botella con compuerta conectan las etapas, y los atajos MGVR y GCLA permiten reutilizar representaciones intermedias entre capas.

El entrenamiento se realizó desde cero sobre FineWeb-Edu (`sample-100BT`), filtrando filas en inglés con `language_score > 0.8`, en una sola pasada sin repeticiones. El tokenizador es un BPE propio (`neuroblast-v4.1`) con vocabulario de 65.538 tokens (unos 4,5 bytes por token). Se usaron dos fases de contexto: 512 tokens con 192 secuencias por paso hasta el paso 70.424 (≈75% de los tokens) y 2.048 tokens con 48 secuencias por paso hasta el paso 114.791. El optimizador combina Muon en matrices de pesos 2D y AdamW en el resto, con LR máximo de 2e-3, sin weight decay, pesos maestros en fp32 y autocast bf16. Todo el cómputo se ejecutó en una única A100 de 80 GB a ~1,05 s por paso, unas 34 horas en total. No se aplicó RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Generación de texto por continuación de prompt; es un modelo base sin alineación conversacional.
- Modelado de lenguaje en inglés con vocabulario de 65.538 tokens.
- Manejo de contexto de hasta 2.048 tokens, suficiente para párrafos y documentos cortos.
- Razonamiento y conocimiento factual limitados por su escala (151,8 M de parámetros).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso entrenadas.
- Monolingüe en inglés.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de dinámica de entrenamiento: replicar o analizar las curvas de pérdida y perplejidad del proyecto para entender cómo aprende un modelo pequeño con presupuesto ajustado, gracias a la documentación paso a paso publicada.
- Experimentación educativa con arquitecturas híbridas: probar la combinación de convoluciones cortas, GLA y MLA en un modelo de 151,8 M para investigar alternativas al transformer estándar.
- Generación de texto de relleno o prototipado: usar el modelo como base para demos de continuación de texto en inglés donde no se requiera calidad de producción.
- Base para ajuste fino ligero: servir de punto de partida para fine-tuning supervisado en tareas acotadas de inglés, dado su tamaño manejable y licencia permisiva.
- Investigación sobre tokenizadores: evaluar el tokenizador BPE `neuroblast-v4.1` (65.538 tokens, ~4,5 bytes/token) frente a alternativas en corpus ingleses.
- Pruebas de infraestructura de inferencia: validar pipelines con transformers o vLLM en un modelo pequeño antes de escalar a modelos mayores, aprovechando que cabe en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Paso | Tokens vistos | Pérdida eval | Bits/byte | Perplejidad |
|---:|---:|---:|---:|---:|
| 2.500 | 202 M | 3,807 | - | 45,0 |
| 25.000 | 2,02 B | 3,259 | - | 26,0 |
| 50.000 | 4,04 B | 3,221 | - | 25,1 |
| 75.000 | 5,84 B | 3,217 | 1,005 | 24,9 |
| 100.000 | 6,91 B | 3,115 | 0,975 | 22,5 |
| 114.791 | 7,55 B | 2,875 | 0,904 | 17,7 |

La pérdida de entrenamiento final fue de 2,897 nats por token.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en fp16/bf16 para los pesos (151,8 M de parámetros); en fp32, unos 1,2 GB. El contexto máximo de 2.048 tokens añade una caché KV pequeña.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una A100, H100 o RTX 4090 es sobredimensionada para este modelo.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, GTX 1660 o incluso CPU para inferencia ocasional.
- Opciones de despliegue: transformers (formato nativo safetensors); llama.cpp, Ollama o vLLM requerirían conversión a GGUF o configuración específica, no documentada en la información disponible.
- Latencia y throughput: no disponibles; el entrenamiento reporta ~1,05 s por paso con 192 secuencias de 512 tokens en una A100, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuroBLAST v46-150M | 151,8 M | 2.048 | Apache 2.0 | Hugging Face | Base, monolingüe inglés, arquitectura híbrida propia |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face | Base, monolingüe inglés, transformer estándar |
| Pythia-160M | 160 M | 2.048 | Apache 2.0 | Hugging Face | Base, inglés, transformer estándar, entrenamiento documentado |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face | Base e instruct, multilingüe parcial, transformer estándar |

No se dispone de comparaciones de rendimiento entre estos modelos en la información proporcionada; la tabla recoge solo datos de tamaño, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base en progreso: la model card advierte que los archivos `checkpoint-*` son estados intermedios de entrenamiento, no un modelo terminado, y que se espera continuación de texto, no un asistente conversacional.
- No ha recibido ajuste de instrucciones, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, dado su tamaño y su entrenamiento exclusivamente en modelado de lenguaje.
- Sesgos heredados de FineWeb-Edu, un corpus web filtrado por calidad educativa pero no libre de sesgos de género, raza, cultura o ideología.
- Monolingüe en inglés; no soporta castellano ni otros idiomas de forma fiable.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no está validado para producción y su calidad es propia de un modelo pequeño de investigación.
- El repositorio ocupa 66,6 GB por los checkpoints intermedios; conviene descargar solo los pesos finales si no se necesita el historial de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/neuroblast-v46-150m-v41tok
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
