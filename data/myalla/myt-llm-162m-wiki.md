# myalla/myT-LLM-162M-Wiki

## Resumen

myT-LLM-162M-Wiki es un modelo de lenguaje decoder-only de 162 millones de parametros desarrollado por Mahanth Yalla (IISc Bengaluru) como parte de la familia myT-LLM-small. Se trata de un checkpoint de escalado de un solo corpus ("Wiki") entrenado desde cero, con 12 capas, dimension oculta de 768, atencion con GQA (12 cabezas de consulta y 6 de clave/valor) y una ventana de contexto de 1024 tokens.

El modelo resuelve el problema de disponer de una linea base reproducible y de codigo abierto para investigacion en escalado de LLMs pequenos, con arquitectura, tokenizador y pipeline de entrenamiento documentados publicamente. Es relevante porque permite estudiar el efecto del escalado en un corpus unico con un presupuesto de entrenamiento de 6.200 millones de tokens, y porque su licencia MIT y su formato PyTorch facilitan su uso como referencia en experimentos academicos.

Con 162 millones de parametros y contexto de 1024 tokens, no compite con modelos de frontera, sino que se posiciona como una pieza de investigacion para ablaciones, docencia y validacion de tecnicas de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 162,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 12 capas, dimension oculta de 768, dimension intermedia de FFN de 2304 con SwiGLU fusionado, 12 cabezas de consulta y 6 de clave/valor (GQA) con RoPE para codificacion posicional. El vocabulario es de 100.352 tokens mediante un tokenizador BPE propio denominado `cl100k_maha`. El modelo se distribuye en precision bfloat16.

El entrenamiento se realizo desde cero sobre un unico corpus (Wiki) con 6.200 millones de tokens, segun indica la model card. No se documentan en la informacion disponible detalles sobre la composicion exacta del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor publica un informe tecnico en PDF y un repositorio de GitHub con los detalles de diseno y ablaciones.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelo base sin instrucciones: no se documenta ajuste por instrucciones ni modo de razonamiento explicito.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.
- Sin capacidades de vision, audio ni modalidades adicionales.
- Contexto maximo de 1024 tokens, adecuado para tareas de generacion cortas.

## Casos de uso

- Investigacion en escalado de LLMs pequenos: sirve como checkpoint intermedio de la familia myT-LLM-small para estudiar curvas de escalado y ablaciones de arquitectura con un presupuesto de 6.200 millones de tokens.
- Docencia y formacion: su tamano de 162 M y su codigo PyTorch autocontenido permiten ejecutar el modelo en una GPU de consumo y explicar el funcionamiento interno de un transformer decoder-only.
- Generacion de texto en ingles para prototipos: puede emplearse para completar prompts cortos en aplicaciones de demostracion donde no se requiera calidad de produccion.
- Validacion de pipelines de inferencia: util para probar integraciones con frameworks de despliegue y medir latencia y throughput en hardware modesto antes de escalar a modelos mayores.
- Experimentos de tokenizacion: al incluir un tokenizador BPE propio (`cl100k_maha`), permite comparar el efecto del vocabulario en el rendimiento de modelos pequenos.
- Base para fine-tuning academico: su licencia MIT y su formato PyTorch facilitan ajustes supervisados en dominios especificos con presupuestos computacionales reducidos.

## Benchmarks y rendimiento

La model card menciona una comparativa zero-shot de la familia myT-LLM-390M evaluada con `lm-evaluation-harness` v0.4.13 en una RTX 4060, pero no incluye los valores numericos en el texto proporcionado; remite a `BENCHMARKS.md` y al informe tecnico. No se han publicado resultados de benchmarks numericos en la informacion disponible para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,35-0,5 GB para los pesos, mas el overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales.
- Opciones de despliegue: el quickstart oficial usa PyTorch puro con `huggingface_hub.snapshot_download`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card indica que las evaluaciones se realizaron en una RTX 4060 en bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| myT-LLM-162M-Wiki | 162 M | 1024 | MIT | Hugging Face |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento comparativos en la informacion proporcionada para este checkpoint.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no es fiable para seguir ordenes complejas ni para tareas de chat.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Entrenado sobre un unico corpus (Wiki) con 6.200 millones de tokens, por lo que puede presentar sesgos derivados de esa fuente y una cobertura tematica limitada.
- Riesgo de alucinacion propio de un modelo de 162 M sin alineacion; no debe usarse en produccion para tareas que requieran fiabilidad factual.
- La licencia MIT permite uso comercial, pero el modelo no esta validado para aplicaciones criticas.
- El codigo de carga requiere ejecutar `torch.load` con `weights_only=False` sobre archivos del repositorio, lo que implica confiar en el origen de los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-162M-Wiki
- Coleccion myT-LLM en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Web del proyecto: https://mahanthyalla.in/myt-LLM/
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Benchmarks: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Perfil del autor: https://mahanthyalla.in
