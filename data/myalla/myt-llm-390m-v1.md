# myalla/myT-LLM-390M-v1

## Resumen

myT-LLM-390M-v1 es un modelo de lenguaje decoder-only de 392,2 millones de parámetros entrenado desde cero por Mahanth Yalla (IISc Bengaluru) bajo el identificador `myalla/myT-LLM-390M-v1`. Se trata de un ejercicio de preentrenamiento completo —tokenizador, arquitectura y pesos— con 10,3B tokens de entrenamiento y una ventana de contexto de 2048 tokens, orientado a generación de texto en inglés.

El modelo emplea una arquitectura transformer estándar con 24 capas, dimensión oculta de 1024, FFN SwiGLU fusionada de 3072 y atención con GQA (16 cabezas de consulta y 4 de clave/valor) más RoPE. Su vocabulario es de 100.352 tokens con un tokenizador BPE propio (`cl100k_maha`), y se distribuye en precisión bfloat16.

Su relevancia radica en ser un punto de referencia reproducible y ligero: el autor reporta una precisión zero-shot media de 43,3% en cinco tareas de razonamiento (Avg5), superando a Cerebras-GPT-590M en todas ellas pese a tener menos parámetros. Es útil como baseline educativo, para experimentación académica y para despliegue en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, hidden 1024, FFN SwiGLU 3072, GQA 16/4, RoPE) |
| Parametros totales | 392,2M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`); no se publican safetensors ni GGUF |
| Vocabulario | 100.352 tokens (BPE `cl100k_maha`) |
| Tokens de entrenamiento | 10,3B |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con dimensión oculta de 1024 y FFN SwiGLU fusionada de 3072. La atención usa GQA con 16 cabezas de consulta y 4 de clave/valor, combinada con RoPE para codificación posicional. El vocabulario de 100.352 tokens se construyó con un tokenizador BPE propio denominado `cl100k_maha`.

El entrenamiento se realizó desde cero con 10,3B tokens, un presupuesto muy reducido en relación con el tamaño del modelo (ratio de aproximadamente 26 tokens por parámetro). La model card y el repositorio mencionan ablaciones y curvas de hitos documentadas en `BENCHMARKS.md` y en el informe técnico, pero no se detalla la composición del dataset, el uso de RLHF/DPO ni técnicas de optimización específicas. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés con muestreo configurable (temperatura, top-k, top-p, penalización por repetición).
- Razonamiento zero-shot evaluado en cinco tareas (Avg5 de 43,3%), según el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado educativo de LLMs: el código de carga y generación es autocontenido en PyTorch, lo que permite estudiar el ciclo completo de un transformer decoder-only sin dependencias de frameworks de inferencia.
- Baseline de investigación en ablaciones: los logs de ablación y curvas de hitos del repositorio permiten reproducir experimentos de escalado con presupuestos reducidos.
- Generación de texto en hardware de consumo: con 392M parámetros en bfloat16 (aproximadamente 0,8 GB de pesos), cabe en GPUs de gama media y permite experimentación local.
- Evaluación comparativa con `lm-evaluation-harness`: el autor documenta la evaluación con la versión 0.4.13, por lo que el modelo puede integrarse en pipelines de evaluación estandarizados.
- Completado de texto corto en inglés: la ventana de 2048 tokens es adecuada para prompts y completados breves en tareas de demostración.
- Enseñanza de tokenización BPE: el tokenizador `cl100k_maha` y su uso con `allowed_special` ilustran el manejo de tokens especiales en un pipeline propio.

## Benchmarks y rendimiento

El autor reporta una precisión zero-shot media de 43,3% en cinco tareas de razonamiento (Avg5), superando a Cerebras-GPT-590M en las cinco tareas. Los resultados se obtuvieron en local con una RTX 4060 en bfloat16 usando `lm-evaluation-harness` v0.4.13. No se proporcionan en la información disponible las métricas individuales por tarea ni los valores concretos de Cerebras-GPT-590M.

| Modelo | Parametros | Avg5 zero-shot |
|---|---|---|
| myT-LLM-390M-v1 | 392,2M | 43,3% |
| Cerebras-GPT-590M | 590M | No disponible (inferior en las 5 tareas según el autor) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,8 GB de pesos más overhead de activaciones; cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte bfloat16; el autor evaluó en una RTX 4060.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para pruebas.
- Opciones de despliegue: carga directa en PyTorch con `architecture.py` y `tokenizer.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| myT-LLM-390M-v1 | 392,2M | 2048 | MIT | Hugging Face, pesos PyTorch |
| Cerebras-GPT-590M | 590M | 2048 | Apache 2.0 | Hugging Face |
| GPT-2 (355M) | 355M | 1024 | MIT | Hugging Face |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face |

En rendimiento, el autor sitúa a myT-LLM-390M-v1 por encima de Cerebras-GPT-590M en Avg5 zero-shot; no se dispone de comparaciones con GPT-2 o Pythia en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Ventana de contexto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Presupuesto de entrenamiento reducido (10,3B tokens para 392M parámetros), lo que limita la cobertura de conocimiento y aumenta el riesgo de alucinación.
- No se documentan procesos de alineación (RLHF/DPO) ni mitigación de sesgos; se esperan sesgos propios de datos web en inglés.
- No se publican pesos en safetensors ni GGUF, lo que dificulta el uso con herramientas estándar de inferencia optimizada.
- La carga requiere ejecutar código del repositorio (`torch.load` con `weights_only=False`), lo que implica riesgos de seguridad si no se audita el código.
- No se documentan métricas por tarea ni comparativas independientes; las cifras de rendimiento provienen únicamente del autor.
- Licencia MIT: permite uso comercial, pero sin garantías ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-v1
- Colección en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Sitio del proyecto: https://mahanthyalla.in/myt-LLM/
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Resultados de benchmarks: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Autor: https://mahanthyalla.in
