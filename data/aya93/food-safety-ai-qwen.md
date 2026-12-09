# aya93/Food-Safety-AI-Qwen

## Resumen

Food-Safety-AI-Qwen es un adaptador LoRA publicado por el usuario aya93 en Hugging Face. Se trata de un ajuste fino (fine-tuning) supervisado del modelo base Qwen2.5-0.5B-Instruct, en su variante cuantizada a 4 bits preparada por Unsloth. El adaptador se distribuye como un repositorio PEFT (formato safetensors de adaptadores), no como un modelo completo, por lo que requiere cargar el modelo base para su uso.

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de aproximadamente 494 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en la familia Qwen2.5). El adaptador parece orientado a tareas del dominio de seguridad alimentaria, segun sugiere el identificador del repositorio, aunque la model card no documenta ni el dataset ni el procedimiento de entrenamiento.

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia, y no registra descargas ni interacciones. Debe tratarse como un experimento personal sin validacion publica, adecuado solo para prototipado interno y nunca para decisiones de seguridad alimentaria en produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo base cuantizado en 4 bits |
| Parametros totales | Aproximadamente 494 millones (modelo base Qwen2.5-0.5B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no verificado para el adaptador) |
| Tipos de cuantizacion | Modelo base en bnb-4bit (bitsandbytes 4 bits); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no lo documenta) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere el modelo base en formato transformers |
| Libreria | peft 0.18.1, transformers, unsloth |
| Tamano del repositorio | 0.0 GB (adaptadores de peso muy reducido) |
| Tag de pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. La variante de Unsloth emplea cuantizacion de 4 bits (bnb-4bit) para reducir el consumo de memoria durante el ajuste fino. El adaptador es un LoRA de rango no especificado, entrenado con la libreria Unsloth y exportado en formato PEFT.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, la existencia de RLHF/DPO ni los hiperparametros (rango LoRA, alpha, tasa de aprendizaje, epocas). La model card es una plantilla sin rellenar, con todos los campos marcados como "[More Information Needed]". No se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para el ajuste eficiente en memoria.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Presunta especializacion en el dominio de seguridad alimentaria (inferida del nombre del repositorio, no documentada).
- Razonamiento basico y respuesta a instrucciones simples, limitado por el tamano del modelo base (0,5B).
- Soporte de tool calling y function calling: no documentado para el adaptador; el modelo base Qwen2.5-Instruct lo soporta de forma nativa, pero el ajuste fino puede haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no documentadas y poco probables en un modelo de 0,5B.
- Capacidades multilingues: no documentadas para el adaptador; el modelo base soporta chino, ingles y otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes de consulta sobre normativa alimentaria: el adaptador puede usarse para experimentar con respuestas a preguntas frecuentes sobre etiquetado, conservacion o alérgenos, siempre con revision humana dada la falta de validacion.
- Clasificacion y extraccion de informacion en textos regulatorios: con contexto de 32.768 tokens del modelo base, puede procesar documentos de normativa y extraer campos estructurados en un pipeline de preprocesamiento.
- Generacion de borradores de fichas tecnicas de producto: util para generar textos preliminares sobre ingredientes o condiciones de almacenamiento que un tecnico revisa despues.
- Chatbot interno de formacion para manipuladores de alimentos: adecuado por su bajo coste de despliegue en CPU o GPU de consumo, para entornos de demostracion.
- Sistema de preguntas y respuestas sobre APPCC (Analisis de Peligros y Puntos de Control Critico): puede servir como base para un asistente que responda consultas sobre planes de autocontrol, con supervision experta.
- Generacion de resumenes de informes de inspeccion: el modelo puede condensar textos largos de auditorias en puntos clave, aprovechando la ventana de contexto del modelo base.
- Experimentacion academica con LoRA y Unsloth: sirve como ejemplo reproducible de ajuste fino de un modelo pequeno en un dominio vertical con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 0,5-1 GB; en fp16, alrededor de 1 GB. El adaptador anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers con PEFT, Unsloth, vLLM (requiere fusionar el adaptador con el modelo base), llama.cpp u Ollama tras conversion a GGUF, TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la inferencia en GPU de consumo deberia ser de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aya93/Food-Safety-AI-Qwen | ~0,5B (base) + LoRA | 32.768 (base) | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct (base) | ~0,5B | 32.768 | Apache 2.0 (segun modelo base) | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | ~0,36B | 8.192 | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2B | 131.072 | Llama 3.2 Community License | Hugging Face |

El adaptador no aporta ventajas medibles frente al modelo base sin una evaluacion publicada; los modelos comparables de la misma categoria (menos de 1B parametros) tienen licencias claras y documentacion completa.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos, entrenamiento, evaluacion ni licencia.
- La licencia no esta especificada, lo que impide determinar si el uso comercial es legal; debe consultarse al autor y verificar la licencia del modelo base (Apache 2.0 en Qwen2.5).
- Riesgo elevado de alucinacion en un modelo de 0,5B, especialmente en un dominio regulado como la seguridad alimentaria, donde una respuesta incorrecta puede tener consecuencias sanitarias.
- No hay evidencia de que el adaptador mejore al modelo base en tareas de seguridad alimentaria; el nombre del repositorio no constituye una validacion.
- El ajuste fino puede haber degradado capacidades del modelo base como el tool calling o el multilingüismo.
- Sin descargas ni likes: no hay senales de uso ni de validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion independiente con datos del dominio y revision por expertos en seguridad alimentaria.
- La cuantizacion a 4 bits del modelo base durante el entrenamiento puede introducir perdida de precision adicional.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aya93/Food-Safety-AI-Qwen
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
