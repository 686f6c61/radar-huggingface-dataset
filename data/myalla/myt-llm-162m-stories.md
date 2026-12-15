# myalla/myT-LLM-162M-Stories

## Resumen

myT-LLM-162M-Stories es un modelo de lenguaje decoder-only de 162 millones de parametros entrenado desde cero por Mahanth Yalla (M.Tech en IA, IISc Bengaluru) bajo el proyecto myT-LLM. Esta orientado a la generacion de historias en ingles y forma parte de una familia de modelos mas amplia (la documentacion menciona tambien myT-LLM-390M). El modelo se distribuye con arquitectura propia en PyTorch, no basada en pesos de terceros, lo que lo convierte en un caso de estudio interesante para investigacion educativa sobre preentrenamiento de LLMs.

Tecnicamente emplea una arquitectura transformer decoder-only de 12 capas, dimension oculta 768, atencion con GQA (12 cabezas de query y 6 de key/value) con RoPE, FFN con SwiGLU fusionado de dimension 2304 y una longitud de contexto de 1024 tokens. El vocabulario es de 100352 tokens (tokenizador BPE `cl100k_maha`). Se entreno sobre 4.2B tokens en precision bfloat16 y se publica con licencia MIT, lo que permite su uso comercial sin restricciones.

Su relevancia es principalmente didactica y de investigacion: demuestra el ciclo completo de diseno, ablacion y preentrenamiento de un LLM desde cero con recursos modestos, y ofrece pesos abiertos para experimentar con modelos de 162M en tareas de generacion narrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA + RoPE y SwiGLU fusionado |
| Parametros totales | 162,0M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; repo en PyTorch .pt) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`) |

Datos adicionales de la model card: 12 capas, dimension oculta 768, dimension FFN 2304, 12 cabezas de query y 6 de key/value, vocabulario 100352 (`cl100k_maha` BPE), precision `bfloat16`, 4.2B tokens de entrenamiento. Tamano del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimension oculta 768 y FFN de 2304 con SwiGLU fusionado. La atencion usa Grouped Query Attention con 12 cabezas de query y 6 de key/value, junto con codificacion posicional rotatoria (RoPE). El tokenizador es un BPE propio denominado `cl100k_maha` con un vocabulario de 100352 tokens. Se entreno en precision bfloat16 sobre 4.2B tokens.

La model card no detalla la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El enfasis del proyecto, segun la documentacion, esta en el diseno, las ablaciones y el preentrenamiento reproducible desde cero, con un informe tecnico y registros de ablaciones publicados en el repositorio de GitHub.

## Capacidades

- Generacion de texto en ingles, con especializacion en narrativa e historias (segun el nombre y el enfoque del modelo).
- Generacion autoregresiva con parametros de muestreo controlables: temperatura, top-k, top-p y penalizacion por repeticion (la model card muestra `temp=0.72, top_k=50, top_p=0.92, repetition_penalty=1.18`).
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones ni modo de razonamiento explicito.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Generacion de historias cortas en ingles: el modelo esta entrenado especificamente con foco narrativo ("Stories"), por lo que puede completar prompts narrativos y generar continuaciones coherentes dentro de su ventana de 1024 tokens.
- Prototipado educativo de LLMs: sirve para estudiar el comportamiento de un transformer decoder-only de 162M con pesos abiertos, util en cursos y laboratorios de aprendizaje profundo.
- Experimentos de investigacion sobre preentrenamiento: al publicarse el codigo, la configuracion y el informe tecnico, permite reproducir y comparar ablaciones de arquitectura con recursos modestos.
- Generacion de texto en entornos con recursos limitados: con 162M de parametros en bfloat16 (aproximadamente 0,3 GB de pesos), cabe en GPUs de consumo como una RTX 4060 y permite inferencia local rapida.
- Base para ajuste fino (fine-tuning) en tareas especificas de generacion de texto en ingles, partiendo de un checkpoint preentrenado con licencia MIT.
- Evaluacion comparativa de modelos pequenos: util como linea base en benchmarks de generacion de texto en ingles dentro de la propia familia myT-LLM y frente a otros modelos de tamano similar.

## Benchmarks y rendimiento

La model card menciona una comparativa zero-shot de la familia "myT-LLM-390M" evaluada localmente en una RTX 4060 en bf16 con `lm-evaluation-harness` (v0.4.13), pero los resultados numericos concretos no aparecen en la informacion proporcionada (solo se referencia una imagen y un archivo `BENCHMARKS.md` en GitHub).

No se han publicado resultados de benchmarks numericos en la informacion disponible para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos en bfloat16 (162M parametros), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: la model card indica que las evaluaciones se hicieron en una RTX 4060; el modelo es adecuado para GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares. Tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: la model card proporciona un quickstart en PyTorch puro (carga de `model_config.pt` y `model.pt` con `snapshot_download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en GGUF ni safetensors, la integracion con esos motores requeriria conversion manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| myT-LLM-162M-Stories | 162M | 1024 | MIT | Hugging Face (PyTorch .pt) |
| myT-LLM-390M (misma familia) | 390M (segun nombre) | no disponible | MIT (presumible, misma familia) | Hugging Face (coleccion myT-LLM) |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face (safetensors) |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face (safetensors, GGUF) |

La comparativa con modelos de terceros se ofrece solo a nivel de parametros y contexto; no hay datos de rendimiento publicados en la informacion disponible para establecer comparaciones cuantitativas. Frente a GPT-2 small y SmolLM-135M, myT-LLM-162M-Stories se distingue por ser un entrenamiento desde cero con tokenizador propio y foco narrativo, pero carece de pesos en formatos estandar (safetensors/GGUF) y de soporte documentado en motores de inferencia populares.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no se documenta alineacion (RLHF/DPO), por lo que puede no seguir instrucciones de forma fiable.
- Ventana de contexto muy corta (1024 tokens), lo que limita tareas que requieran contexto largo.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion y de generar texto incoherente, especialmente al ser un modelo pequeno (162M) entrenado con 4.2B tokens.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion del dataset de entrenamiento.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas, pero conviene conservar el aviso de copyright.
- Caveat de produccion: los pesos se distribuyen en formato PyTorch (`.pt`) con codigo de arquitectura y tokenizador incluidos en el repositorio; no hay pesos en safetensors ni GGUF, lo que complica el despliegue en motores estandar (vLLM, llama.cpp, Ollama, TGI) sin trabajo adicional de conversion.
- La evaluacion de benchmarks mencionada corresponde a la familia myT-LLM-390M y no se ofrecen numeros concretos para este checkpoint en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-162M-Stories
- Web del proyecto: https://mahanthyalla.in/myt-LLM/
- Coleccion Hugging Face myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Benchmarks (BENCHMARKS.md): https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Autor: https://mahanthyalla.in
