# FlowingVector/plug-0-beta1

## Resumen

Plug-0-beta1 es un modelo de lenguaje conversacional de pequeno tamano (111 millones de parametros) desarrollado por FlowingVector, un proyecto independiente que lo presenta como el primer miembro de la familia Plug. Se trata de un modelo entrenado desde cero (from scratch) y ajustado posteriormente para chat, sin partir de pesos preentrenados de terceros. Su relevancia es fundamentalmente didactica y de investigacion: demuestra que es posible construir un pipeline completo de preentrenamiento, ajuste supervisado y conversion de pesos (incluido GGUF para llama.cpp) dentro de un framework propio escrito en C#.

Arquitectura y escala lo sitúan en la liga de GPT-2 small: 12 capas, anchura 768, 12 cabezas de atencion y un vocabulario de 16.384 tokens BPE a nivel de byte. El contexto es de solo 1.024 tokens, lo que limita drasticamente los casos de uso reales. El modelo se distribuye en FP32 (safetensors) y en GGUF F16 y Q8_0, y es compatible con Ollama, LM Studio y llama.cpp mediante una plantilla de chat propia.

El autor lo publica explicitamente "para investigacion y aprendizaje", advirtiendo que "a menudo se equivoca y no esta pensado para produccion". La licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas hacen que su valor practico sea marginal fuera de entornos de experimentation y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (12 capas, width 768, 12 heads) |
| Parametros totales | 111.024.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt + respuesta) |
| Tipos de cuantizacion | FP32 (safetensors), F16 (GGUF), Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32), GGUF (F16, Q8_0); PyTorch nativo via `modeling.py` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con la forma exacta de GPT-2 small: 12 capas, dimension oculta 768 y 12 cabezas de atencion. El vocabulario es un BPE a nivel de byte de 16.384 tokens, mas pequeno que el de GPT-2 (50.257), lo que reduce el coste de la capa de salida. La implementacion de referencia es un modulo PyTorch de aproximadamente 130 lineas (`modeling.py`) que no carga con `transformers`; el tokenizer si es compatible con `AutoTokenizer` a traves de `tokenizer.json`. Destaca un detalle poco habitual: la capa de salida tiene sesgo (bias), y las builds de llama.cpp anteriores a noviembre de 2026 lo ignoran, produciendo respuestas degradadas.

El entrenamiento se realizo en dos fases. Primero, preentrenamiento desde cero sobre aproximadamente 2.100-2.300 millones de tokens, mayoritariamente de FineWeb de Hugging Face, con contexto de 1.024 tokens. Despues, ajuste supervisado (SFT) sobre unas 150.000 conversaciones: datasets publicos de chat (listados en `NOTICE`) y conversaciones sinteticas generadas por FlowingVector. El SFT duro 3 epocas, con 48 conversaciones por actualizacion, optimizador AdamW, learning rate coseno de 3e-5 a 3e-6, sin weight decay y en BF16. Solo se entreno sobre el texto del asistente, su etiqueta de cierre y EOS. Los pesos publicados en safetensors son los valores BF16 del entrenamiento almacenados como FP32, sin cambios.

La conversion desde el checkpoint original en C# (`plug0-beta1.fvmodel`) se valido contra la aplicacion original: en 9 prompts de hasta 609 tokens, los IDs de tokens y las respuestas greedy de 96 tokens son identicos, y los logits finales difieren como maximo en 0,009. El tokenizer reescrito en formato `tokenizers` reproduce exactamente los IDs del tokenizer C# sobre 50.000 conversaciones (13,0M tokens). En llama.cpp sobre CPU, el GGUF F16 coincide en tokens y respuestas en los 9 prompts; el Q8_0 coincide en tokens y en 7 de 9 respuestas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con formato de chat estructurado mediante etiquetas `<user>`, `<assistant>` y `<system>`.
- Respuesta a preguntas simples y conversacion general de dominio abierto, dentro de los limites de un modelo de 111M de parametros.
- Seguimiento de una plantilla de chat con system prompt; si no se proporciona, se aplica el prompt por defecto definido en `config.json`.
- Generacion en streaming mediante el generador `Generate` de `modeling.py`.
- Razonamiento aritmetico y logico muy limitado (el propio autor lo califica de debil).
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Docencia sobre entrenamiento de LLM: el modelo y su codigo (`modeling.py`, `chat.py`, scripts de conversion) sirven para ilustrar el ciclo completo de preentrenamiento, SFT, tokenizacion y publicacion, con un coste computacional accesible.
- Investigacion sobre tokenizers: la validacion exhaustiva del tokenizer frente a la implementacion C# original (50.000 conversaciones, 13,0M tokens) lo convierte en un banco de pruebas para estudiar diferencias de tokenizacion entre implementaciones.
- Pruebas de compatibilidad de llama.cpp y Ollama: util para verificar builds, plantillas de chat y comportamiento de cuantizaciones F16 frente a Q8_0 en un modelo pequeno y rapido de ejecutar.
- Experimentos de alineacion y SFT a pequena escala: con 111M de parametros se puede reentrenar el ajuste supervisado en hardware modesto para estudiar efectos de datos sinteticos, epocas o tasas de aprendizaje.
- Prototipado de interfaces de chat: `chat.py` y la plantilla de Ollama permiten montar un chatbot de demostracion local sin dependencias de API, adecuado para validar UX antes de migrar a un modelo mayor.
- Evaluacion de riesgos de modelos pequenos: sirve para medir tasas de alucinacion, repeticion y deriva en respuestas largas en un entorno controlado y reproducible.
- Pruebas de inferencia en dispositivos de bajos recursos: al ocupar pocos cientos de MB cuantizado, permite validar pipelines en CPU, Apple Silicon (MPS) o GPUs de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en FP32 (111M x 4 bytes), unos 0,22 GB en F16 y unos 0,11-0,12 GB en Q8_0, mas overhead de runtime y cache KV para 1.024 tokens (despreciable).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y Apple Silicon (soporte MPS documentado en `Load(folder, "mps")`).
- Opciones de despliegue: llama.cpp (build de noviembre de 2026 o posterior), Ollama (0.40.21 o superior), LM Studio (runtime llama.cpp 2.84 o superior), y PyTorch nativo con `modeling.py` (CPU, CUDA o MPS). No es compatible con `transformers` para el modelo, solo para el tokenizer.
- Latencia y throughput: no disponibles de forma numerica; por tamano y contexto, la generacion en CPU es interactiva y en GPU practicamente instantanea, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Plug-0-beta1 | 111M | 1.024 | Ingles | Apache-2.0 | Entrenado desde cero, implementacion propia en C#/PyTorch, sin benchmarks publicados |
| GPT-2 small | 124M | 1.024 | Ingles | MIT (pesos OpenAI) | Referencia arquitectonica; preentrenado en WebText, sin SFT de chat nativo |
| SmolLM-135M | 135M | 2.048 | Ingles (principalmente) | Apache-2.0 | Preentrenado en datasets web curados, con variantes instruct; dispone de evaluaciones publicas |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingue | Apache-2.0 (mayoria de variantes) | Varias veces mayor; contexto muy superior y soporte multilingue |

La comparacion es orientativa: Plug-0-beta1 no publica metricas, por lo que no puede situarse en rendimiento frente a alternativas con evaluaciones abiertas. Su interes diferencial es la transparencia del pipeline de entrenamiento y conversion, no la calidad de las respuestas.

## Limitaciones y advertencias

- El propio autor advierte que las respuestas son a menudo incorrectas o inventadas; aritmetica y razonamiento son debiles y las respuestas largas derivan o se repiten.
- Contexto muy limitado: 1.024 tokens compartidos entre prompt y respuesta, insuficiente para documentos, codigo extenso o conversaciones largas.
- Solo ingles; no hay soporte multilingue.
- La decodificacion greedy tiende a la repeticion; se recomienda temperature 0.6, top-k 25, top-p 0.9 y repetition penalty 1.15.
- Riesgo de alucinacion elevado por el tamano del modelo y la composicion del dataset de SFT (datos publicos y sinteticos).
- El ajuste incluyo ejemplos de rechazo, lo que puede producir rechazos inconsistentes o fuera de lugar.
- Dependencia de version: las builds de llama.cpp anteriores a noviembre de 2026 ignoran el bias de la capa de salida y generan respuestas erroneas.
- En GPUs Apple, llama.cpp calcula la atencion en media precision, por lo que las respuestas pueden diferir ligeramente de las de CPU.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo no es apto para produccion segun su autor; cualquier despliegue comercial asume riesgos de calidad y de sesgos no evaluados.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlowingVector/plug-0-beta1
- Repositorio de pesos y codigo (safetensors, GGUF, `modeling.py`, `chat.py`): incluido en el espacio de Hugging Face del modelo
- FineWeb (dataset de preentrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
