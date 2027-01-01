# m4gtd/novagpt-110m

## Resumen

NovaGPT-110M es un modelo de lenguaje decoder-only de 110 millones de parametros publicado por el usuario m4gtd en Hugging Face, acompanado de un repositorio completo de codigo PyTorch para entrenamiento e inferencia desde cero. El proyecto cubre tokenizacion BPE propia, preentrenamiento distribuido, ajuste supervisado (SFT) de chat multi-turno y alineamiento mediante DPO en PyTorch puro, todo disenado para ejecutarse en GPUs gratuitas (Kaggle 2x T4 y Google Colab T4).

La arquitectura emplea componentes modernos habituales en transformers decoder-only: RoPE, Pre-RMSNorm, QK-Norm, Grouped-Query Attention con KV-Cache, SwiGLU y pesos atados (tied weights). El modelo esta pensado como proyecto educativo y de referencia para construir y entrenar un LLM desde cero sin coste, con utilidades de checkpoint atomico, reanudacion automatica de sesion y copias de seguridad en el Hub.

No obstante, la model card no documenta datos de entrenamiento concretos (numero de tokens, composicion del dataset), resultados de benchmarks, licencia ni idiomas soportados, por lo que su evaluacion tecnica debe considerarse limitada con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE, Pre-RMSNorm, QK-Norm, GQA con KV-Cache, SwiGLU, pesos atados) |
| Parametros totales | 110 millones (preset `novagpt-110m`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP16 en la documentacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`); no se indica formato safetensors ni GGUF |

## Arquitectura y entrenamiento

NovaGPT-110M es un transformer decoder-only implementado integramente en PyTorch, con atencion por grupos (GQA) y cache KV para decodificacion incremental. Incorpora normalizacion RMS previa a cada bloque, normalizacion de las claves y consultas (QK-Norm), codificacion posicional rotatoria (RoPE), activacion SwiGLU en el MLP y comparticion de pesos entre la capa de embeddings y la cabeza de salida. El tokenizador es una BPE propia, con una variante en Python puro con fines educativos y otra acelerada respaldada por Rust que separa digitos individuales (0-9) y aplica enmascaramiento de perdida solo en turnos del asistente.

El pipeline de entrenamiento consta de tres fases: preentrenamiento base por prediccion del siguiente token en FP16 sobre 2x T4 (documentado a unos 65.000 tokens/s), SFT de chat multi-turno usando el dataset `HuggingFaceTB/smoltalk` junto con datos de identidad personalizados, y alineamiento DPO implementado en PyTorch puro. Se definen tokens de control de chat (`<|bos|>`, `<|eos|>`, `<|pad|>`, `<|system|>`, `<|user|>`, `<|assistant|>`) y se incluye gestion de checkpoints atomicos con copia automatica al Hub cada 25 minutos y reanudacion de sesion. No se especifican en la informacion disponible el volumen total de tokens de entrenamiento, la composicion exacta del corpus ni hiperparametros de DPO.

## Capacidades

- Generacion de texto autorregresiva con decodificacion streaming y cache KV (temperatura, top-k, top-p y penalizacion por repeticion).
- Conversacion multi-turno mediante tokens de chat y SFT sobre `smoltalk`.
- Alineamiento de preferencias mediante DPO entrenado en PyTorch puro.
- Interfaz de chat local: CLI interactivo (`chat_cli.py`) con medidor de tokens por segundo y UI web FastAPI (`app_local.py`) en `127.0.0.1:8000`.
- Tokenizacion BPE propia con separacion de digitos y enmascaramiento de perdida en turnos de asistente.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Proyecto educativo de construccion de un LLM desde cero: el repositorio permite estudiar de forma aislada cada componente (tokenizador BPE, atencion GQA, RoPE, SwiGLU, carga de datos con shards `uint16` mapeados en memoria) y reproduce el ciclo completo pretraining, SFT y DPO.
- Entrenamiento en GPUs gratuitas: los notebooks de Kaggle (2x T4) y Colab (T4) permiten ejecutar el preentrenamiento y la fase de chat-alignment sin coste, siendo util como plantilla de laboratorio para estudiantes e investigadores sin presupuesto de computo.
- Chatbot local offline: `app_local.py` y `chat_cli.py` ofrecen una interfaz de conversacion que funciona sin conexion externa, adecuada para demos personales o pruebas de concepto sobre un modelo de 110M en una maquina domestica.
- Banco de pruebas de tecnicas de alineamiento: el optimizador DPO en PyTorch puro y la gestion de checkpoints con reanudacion permiten experimentar con preferencias y evaluar el impacto del alineamiento sobre un modelo pequeno.
- Investigacion sobre tokenizacion BPE: la implementacion en Python puro y la version Rust-backed con separacion de digitos sirven para analizar el efecto de decisiones de tokenizacion en modelos de escala reducida.
- Base para fine-tuning especifico de dominio: el script `train_sft.py` con enmascaramiento de prompt permite adaptar el modelo a identidades o dominios concretos a partir de datos propios, partiendo de checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la documentacion; como referencia orientativa para un modelo denso de 110M en FP16, los pesos ocupan del orden de 220 MB, por lo que la inferencia cabria ampliamente en cualquier GPU consumer con 4 GB o mas de memoria, siempre que la longitud de contexto lo permita.
- GPU para entrenamiento: documentado para 2x NVIDIA T4 en FP16 (Kaggle) y una T4 individual (Colab) en fases de SFT y DPO; se menciona una velocidad de preentrenamiento de aproximadamente 65.000 tokens/s sobre 2x T4.
- GPU consumer: por tamano, el modelo cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, aunque no se proporcionan mediciones especificas.
- Opciones de despliegue: el proyecto incluye scripts propios de inferencia (`generate.py`, `chat_cli.py`, `app_local.py` con FastAPI). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponibles para inferencia; solo se cita la cifra de preentrenamiento en 2x T4.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks ni de especificaciones completas (licencia, contexto, cuantizacion) del modelo en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de tamano similar como GPT-2 124M, SmolLM-135M o Qwen2.5-0.5B. Los datos de esta ficha son los publicados por el autor en la model card.

## Limitaciones y advertencias

- No se especifica licencia; no es posible confirmar condiciones de uso comercial y el uso en produccion debe evitarse sin aclaracion del autor.
- No se documentan los datos de entrenamiento (tokens, composicion, filtrado), lo que limita la evaluacion de sesgos y calidad.
- Al ser un modelo de 110M parametros entrenado con un presupuesto de computo acotado en GPUs gratuitas, cabe esperar una calidad de generacion muy inferior a la de modelos de varios miles de millones de parametros; no hay evidencias empiricas publicadas de rendimiento.
- No se documenta la longitud de contexto efectiva, ni idiomas soportados; el uso multilingue no esta garantizado.
- El riesgo de alucinacion es inherente a los LLM de este tamano y no se ha evaluado con benchmarks.
- No se indica compatibilidad con toolchains de produccion (vLLM, llama.cpp, TGI) ni formatos de cuantizacion, lo que complica su despliegue estandarizado.
- El autor no proporciona pipeline, tags informativos ni descargas/likes, senales de que el proyecto esta en una fase inicial y no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/m4gtd/novagpt-110m
- Repositorio de codigo referenciado en la model card: estructura `novagpt/` con `model.py`, `tokenizer/`, `data.py`, `checkpoint.py`, `generate.py`, `train_pretrain.py`, `train_sft.py`, `train_dpo.py`, `chat_cli.py`, `app_local.py` (sin URL publica indicada).
- Notebooks referenciados: `notebooks/kaggle_pretrain_2xT4.ipynb` y `notebooks/colab_sft_dpo_T4.ipynb` (sin URL publica indicada).
- Dataset citado para SFT: `HuggingFaceTB/smoltalk` (https://huggingface.co/datasets/HuggingFaceTB/smoltalk).
