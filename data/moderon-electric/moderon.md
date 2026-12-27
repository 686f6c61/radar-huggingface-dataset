# MODERON-ELECTRIC/MODERON

## Resumen

MODERON es un repositorio de asistencia especializada en castellano de la serie de controladores industriales MODERON M72 y del lenguaje de programación EEPL (entorno MODERON LOGIC / VS Code), desarrollado por MODERON-ELECTRIC (San Petersburgo, Rusia). No se trata de un modelo base entrenado desde cero, sino de un paquete (knowledge hub) que agrupa la model card, un system prompt, una configuración de RAG, un retriever BM25 en Python puro con 263 pasajes indexados y una receta de fine-tuning.

La relevancia técnica está en que el sistema se entrega en dos modos operativos: un modo RAG (recuperación BM25 más cualquier LLM abierto como Qwen2.5, Llama-3.1 o Mistral) que funciona sin entrenamiento, y un adaptador LoRA publicado por separado (`MODERON-ELECTRIC/moderon-m72-lora`) entrenado sobre Qwen2.5-7B-Instruct con QLoRA nf4 (r=16, alpha=32, 3 épocas, Colab T4). El adaptador v2.0 se entrenó sobre 471 pares y reporta eval loss ≈ 0,112 y precisión de tokens ≈ 97,5 % según el autor.

El repositorio principal publica únicamente artefactos de soporte y datos: el modelo base no está alojado en esta página, sino referenciado (Qwen2.5-7B-Instruct). No hay información de arquitectura propia, tamaño de parámetros ni longitud de contexto en la model card de este repositorio, por lo que esos campos se declaran como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre Qwen2.5-7B-Instruct, según la model card) |
| Parametros totales | No disponible (el adaptador depende de Qwen2.5-7B-Instruct, ~7 600 millones de parámetros en el modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en este repositorio (heredada de la base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA nf4 4-bit (bitsandbytes) para el adaptador; cuantización del modelo merged no disponible |
| Idiomas soportados | Ruso (`language: ru` en la model card; el campo `idiomas` de metadatos figura como no disponible) |
| Licencia | CC BY 4.0 (datos y model card) |
| Formato de pesos | No disponible en este repositorio (adaptador LoRA publicado en `MODERON-ELECTRIC/moderon-m72-lora`, formato PEFT) |

## Arquitectura y entrenamiento

La model card describe un adaptador LoRA entrenado con QLoRA en nf4, rango 16 y alpha 32, durante 3 épocas sobre una T4 de Colab, partiendo de Qwen2.5-7B-Instruct como base. El conjunto de entrenamiento SFT es `moderon-eepl-sft`, con 471 pares en formato chat (versión v2.0). El autor reporta eval loss ≈ 0,112 y precisión de tokens ≈ 97,5 %.

Los datos de conocimiento que alimentan el sistema se organizan en siete dataset publicados: 19 productos M72 con especificaciones, precios y conflictos entre fuentes; 245 registros Modbus y 84 canales de señal; 46 documentos de datasheets, pasaportes y catálogo; información corporativa y línea de software; 87 API de EEmbCore, especificación del lenguaje EEPL, 70 snippets y ejemplos; el SFT de 471 pares; y la base EEPL original. El retriever RAG es un BM25 en Python puro sobre 263 pasajes.

No se menciona uso de RLHF ni DPO en la información disponible. La innovación destacable es el diseño en dos capas: RAG ligero sin entrenamiento y adaptador LoRA opcional, más una app Gradio local (`chat_app.py`) y un Space en Hugging Face con ZeroGPU.

## Capacidades

- Selección de controladores y módulos de la serie M72, con precios y disponibilidad según el dataset de productos.
- Esquemas de conexión e integración Modbus RTU/TCP, con acceso a 245 registros y 84 canales de señal documentados.
- Generación y depuración de código EEPL (entorno MODERON LOGIC / VS Code), apoyándose en las 87 API de EEmbCore y 70 snippets del dataset.
- Asistencia conversacional en ruso con un system prompt propio (`system_prompt.txt`).
- Recuperación BM25 sobre la base de conocimiento con 263 pasajes (`rag/retrieve.py`), verificada por el autor con consultas como «salida analógica 0-10 V» → `AO_OUTPUT`, «MODBUS_ADD_LOCAL_H_REG saveToROM» → macro de registro y «precio de M72OD20R» → ficha de producto.
- Integración con LLMs abiertos (Qwen2.5, Llama-3.1, Mistral) para el modo RAG sin fine-tuning.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Consulta técnica de campo: un operario pregunta por la salida analógica 0-10 V y obtiene la macro `AO_OUTPUT` y su configuración, gracias a la búsqueda BM25 sobre los 263 pasajes indexados.
- Integración Modbus RTU/TCP: el modelo utiliza el dataset de 245 registros y 84 canales para asistir en el mapa de registros y en la configuración de la macro `MODBUS_ADD_LOCAL_H_REG saveToROM`.
- Generación de código EEPL en producción: el adaptador LoRA, entrenado sobre 471 pares de `moderon-eepl-sft`, permite obtener código EEPL idiomático y depurarlo con las 87 API de EEmbCore como referencia.
- Comercial y preventa: consultas de precio y disponibilidad de productos M72, contrastando el dataset de 19 productos con la gestión de conflictos entre fuentes.
- Atención al cliente y documentación: respuesta a consultas sobre 46 datasheets, pasaportes y catálogo, con el system prompt del repositorio.
- Despliegue low-cost en Colab: el notebook `moderon_finetune_colab.ipynb` entrena y sube el adaptador en una T4, y el Space en ZeroGPU sirve un chat público sin infraestructura propia.
- Estrategia de escalado: sustituir el modelo base (Qwen2.5-7B/14B, Llama-3.1-8B, Mistral-7B) según los requisitos de calidad o latencia, manteniendo el RAG y el LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento citados en la model card son internos al entrenamiento: eval loss ≈ 0,112 y precisión de tokens ≈ 97,5 % para el adaptador v2.0. No se indican resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia con el adaptador: el adaptador se entrenó en QLoRA nf4 sobre una T4 de 16 GB, por lo que 16 GB es el suelo práctico para cargar Qwen2.5-7B-Instruct en 4 bits con el adaptador.
- GPU recomendadas: T4 (16 GB) para el flujo mínimo y para Colab; GPUs con capacidad de cómputo sm_80 o superior (A100, H100) permiten bfloat16 en lugar de fp16.
- GPU de consumo: sí cabe con cuantización 4-bit en tarjetas de 16 GB o más (RTX 4080/4090, RTX A4000). Para fp16 completo de 7B harían falta 16-20 GB; para bf16 en RTX 4090 (24 GB) es viable.
- Opciones de despliegue: Gradio local (`chat_app.py`), Hugging Face Space con ZeroGPU, Transformers + PEFT + bitsandbytes (patrón de carga detallado en la model card) y fusión del adaptador mediante `publish_weights.py --adapter moderon-m72-lora --merge`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| MODERON + LoRA (sobre Qwen2.5-7B) | ~7 600 M (base) | Heredado de la base | CC BY 4.0 (datos y card) | Asistente de automatización industrial y EEPL |
| Qwen2.5-7B-Instruct | 7 600 M | 131 072 tokens | Apache 2.0 | LLM generalista multilingüe |
| Llama-3.1-8B-Instruct | 8 030 M | 128 000 tokens | Llama 3.1 Community License | LLM generalista multilingüe |
| Mistral-7B-Instruct-v0.3 | 7 240 M | 32 768 tokens | Apache 2.0 | LLM generalista |

Los datos de licencia y contexto de los modelos comparados provienen del conocimiento público; la model card no proporciona una comparativa propia. La ventaja diferencial de MODERON no es el rendimiento bruto, sino la base de conocimiento verificada (19 productos, 245 registros Modbus, 87 API, 46 documentos) y la licencia CC BY 4.0 sobre los datos. El adaptador LoRA puede consultarse en `MODERON-ELECTRIC/moderon-m72-lora`.

## Limitaciones y advertencias

- El repositorio no aloja un modelo base: es un paquete de datos, RAG y receta. Depende de Qwen2.5-7B-Instruct (u otra base abierta) para funcionar.
- No hay benchmarks publicados; los datos de 97,5 % de precisión de tokens y loss 0,112 provienen del propio autor, sin validación externa, y corresponden a métricas de tokenización sobre el conjunto de evaluación, no a calidad funcional.
- El idioma declarado es exclusivamente ruso, lo que limita su uso en entornos hispanohablantes sin traducción adicional.
- Los productos y la documentación son de MODERON (fabricante ruso), con precios y disponibilidad sujetos a la política comercial del fabricante.
- Riesgo de alucinación de códigos de registro, direcciones Modbus y precios si la pregunta cae fuera de los 263 pasajes indexados o del conjunto SFT de 471 pares. Se recomienda verificar contra los datos fuente.
- Las respuestas sobre precios pueden reflejar conflictos entre fuentes, tal y como recoge el dataset `moderon-m72-products`.
- El hardware estimado se deriva del flujo de entrenamiento en T4; no hay mediciones de latencia o throughput en producción.
- La licencia CC BY 4.0 exige atribución («MODERON M72 by MODERON-ELECTRIC») en cualquier reutilización de datos.
- La model card menciona etiquetas think; no se ha verificado su comportamiento en inferencia.

## Enlaces

- Repositorio: https://huggingface.co/MODERON-ELECTRIC/MODERON
- Adaptador LoRA: https://huggingface.co/MODERON-ELECTRIC/moderon-m72-lora
- Space (chat web): https://moderon-electric-moderon-m72-assistant.hf.space
- Space en HF: https://huggingface.co/spaces/MODERON-ELECTRIC/moderon-m72-assistant
- Dataset de productos: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-m72-products
- Dataset de registros Modbus: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-m72-registers
- Dataset de documentación: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-m72-docs
- Dataset de empresa: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-company
- Dataset EEPL: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-eepl-knowledge
- Dataset SFT: https://huggingface.co/datasets/MODERON-ELECTRIC/moderon-eepl-sft
- Dataset MODERON-LOGIC: https://huggingface.co/datasets/MODERON-ELECTRIC/MODERON-LOGIC
- Web corporativa: https://moderon-electric.ru/
