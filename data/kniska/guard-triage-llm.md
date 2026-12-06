# kniska/guard-triage-llm

## Resumen

Guard-triage-llm es un ajuste fino (fine-tuning) supervisado del modelo Llama 3 de 8.000 millones de parametros, publicado por el usuario kniska en Hugging Face. El modelo parte de la version cuantizada a 4 bits de Unsloth (`unsloth/llama-3-8b-bnb-4bit`) y se ha entrenado mediante SFT con la libreria TRL, acelerado con Unsloth. Su nombre sugiere un uso orientado al triaje de seguridad o moderacion, aunque la model card no documenta explicitamente el dataset ni la tarea concreta de entrenamiento.

Se trata de un modelo derivado de la familia Llama 3, con arquitectura transformer decoder-only, 8.030.261.248 parametros y una ventana de contexto nativa de 8.192 tokens (caracteristica de Llama 3 8B). El repositorio pesa 5,9 GB y se distribuye en formato safetensors con licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia es limitada: se trata de un experimento de ajuste fino con muy poca traccion (76 descargas y 1 like en el momento de la consulta) y sin documentacion tecnica sobre el proceso de entrenamiento, los datos utilizados ni evaluaciones publicadas. Resulta util como referencia de un pipeline Unsloth + TRL sobre Llama 3, pero no como modelo de produccion sin una validacion previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (nativa de Llama 3 8B; no confirmado en la model card) |
| Tipos de cuantizacion | 4-bit (bitsandbytes) en el modelo base; pesos publicados en safetensors |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Llama 3 8B, un transformer decoder-only denso con atencion multi-cabeza por grupos (GQA), activacion SwiGLU y normalizacion RMSNorm. El entrenamiento se realizo sobre la version del modelo base cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth, empleando SFT (supervised fine-tuning) a traves de la libreria TRL. La model card indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no especifica el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO.

No se documenta ninguna innovacion tecnica propia mas alla del uso de las herramientas mencionadas (Unsloth para eficiencia de entrenamiento y TRL para el pipeline de SFT). Tampoco se detalla si el ajuste se realizo con LoRA/QLoRA o con actualizacion completa de pesos, aunque el uso de la variante bnb-4bit como base apunta a un enfoque QLoRA.

## Capacidades

- Generacion de texto en ingles, heredada de Llama 3 8B.
- Razonamiento basico y respuesta a instrucciones, previsiblemente orientado a tareas de triaje o clasificacion de seguridad por el nombre del modelo.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, no confirmada tras el ajuste).
- Soporte de tool calling y function calling: no confirmado en la model card; Llama 3 8B base no lo soporta de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Triaje de alertas de seguridad: el modelo puede clasificar y priorizar eventos o reportes de seguridad en ingles, coherente con su nombre y su ajuste supervisado, aunque requiere validacion con datos propios antes de desplegarlo.
- Clasificacion de contenido para moderacion: uso como clasificador de texto en pipelines de moderacion, aprovechando la ventana de 8.192 tokens para analizar documentos o conversaciones completas.
- Prototipado rapido de asistentes especializados: al estar ajustado con Unsloth y TRL, sirve como plantilla para reproducir el pipeline de fine-tuning sobre Llama 3 con bajo coste de GPU.
- Filtrado previo en sistemas RAG: el modelo puede actuar como primera etapa de triaje para descartar o etiquetar fragmentos recuperados antes de pasarlos a un modelo mayor.
- Generacion de resumenes de incidentes: con contexto de 8K tokens puede condensar logs o informes en ingles para revision humana.
- Experimentacion academica: como caso de estudio de ajuste fino eficiente con QLoRA sobre Llama 3 8B, util para investigacion sobre tecnicas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB (8B parametros a 2 bytes por parametro).
- VRAM estimada en cuantizacion 4-bit (GGUF/AWQ/GPTQ): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto completo; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090 o RTX 4080 para 4-bit.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con cuantizacion 4-bit; en RTX 4090 en FP16.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), dado que el repo incluye tags de TGI y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kniska/guard-triage-llm | 8,03 B | 8.192 (nativa Llama 3) | Apache 2.0 | Hugging Face, 76 descargas |
| meta-llama/Meta-Llama-3-8B | 8,03 B | 8.192 | Llama 3 Community License | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | Hugging Face, muy extendido |
| google/gemma-7b-it | 8,54 B | 8.192 | Gemma Terms of Use | Hugging Face |

El modelo se diferencia de sus alternativas principalmente por ser un ajuste fino especifico sin evaluaciones publicadas; frente a Llama 3 8B base o Mistral 7B Instruct, carece de benchmarks que permitan comparar su rendimiento real.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos y calidad del ajuste.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no haberse publicado evaluaciones.
- Capacidad limitada al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Ventana de contexto de 8.192 tokens, inferior a la de alternativas como Mistral 7B (32K).
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Llama 3 conviene revisar las obligaciones de la Llama 3 Community License del modelo original.
- Modelo con muy poca validacion comunitaria (76 descargas, 1 like): no recomendado para produccion sin una evaluacion propia exhaustiva.
- El ajuste se realizo sobre una base cuantizada a 4 bits, lo que puede introducir perdida de precision respecto al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kniska/guard-triage-llm
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
