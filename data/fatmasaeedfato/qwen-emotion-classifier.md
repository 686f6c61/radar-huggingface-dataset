# FatmaSaeedFato/qwen-emotion-classifier

## Resumen

`FatmaSaeedFato/qwen-emotion-classifier` es un adaptador LoRA publicado en Hugging Face por el usuario FatmaSaeedFato, construido sobre el modelo base `unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit`. Se trata, por tanto, de un fine-tuning ligero de un modelo Qwen2.5 de 0,5 mil millones de parametros, distribuido como pesos PEFT en formato safetensors. El nombre del repositorio sugiere una especializacion en clasificacion de emociones, aunque la model card no documenta explicitamente la tarea, el dataset ni el procedimiento de entrenamiento.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, un modelo de la familia Qwen2.5 desarrollada por Alibaba Cloud, con una ventana de contexto de 32 768 tokens segun las especificaciones publicas de dicha familia. El adaptador se entrena sobre una version cuantizada a 4 bits (bnb-4bit) preparada por Unsloth, lo que reduce los requisitos de memoria durante el ajuste fino.

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre datos de entrenamiento, evaluacion, licencia ni idiomas, y cuenta con cero descargas y cero likes en el momento de la consulta. Se documenta aqui como ejemplo de adaptador LoRA de bajo coste para tareas de clasificacion, pero cualquier uso en produccion requeriria validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Base en bnb-4bit (4 bits); el adaptador se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, propio de la familia Qwen2.5. El modelo base fue publicado por Alibaba Cloud con un contexto nativo de 32 768 tokens y soporte de generacion de texto conversacional. La version concreta utilizada como base es la variante `unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit`, una conversion a 4 bits realizada por Unsloth para facilitar el ajuste fino en GPUs de consumo.

El adaptador se entrena con la libreria PEFT (version 0.18.1 segun la model card) y la tecnica LoRA, que congela los pesos del modelo base e inserta matrices de bajo rango entrenables. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros como rango, alpha o tasa de aprendizaje. La model card es una plantilla generica sin rellenar, por lo que todos los campos de entrenamiento aparecen como "More Information Needed".

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Clasificacion de emociones (presunta, segun el nombre del repositorio), aunque no se documenta el esquema de etiquetas ni el formato de salida esperado.
- Soporte de instrucciones y formato chat, al estar basado en una variante Instruct.
- Capacidad multilingue limitada a la del modelo base (Qwen2.5 soporta oficialmente chino e ingles, con cobertura parcial de otros idiomas), sin confirmacion para este adaptador.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Clasificacion de emociones en textos cortos: el adaptador podria emplearse para etiquetar resenas, tuits o mensajes de soporte con categorias emocionales, aprovechando el bajo coste de inferencia de un modelo de 0,5 B. Requiere validacion previa porque no hay evaluacion publicada.
- Prototipado rapido de pipelines de analisis de sentimiento: al ser un adaptador LoRA pequeno, se puede cargar junto al modelo base cuantizado en una GPU de consumo para experimentar con clasificacion emocional antes de invertir en modelos mayores.
- Filtrado de contenido en foros o comunidades: usar el modelo para detectar mensajes con carga emocional negativa y priorizar su moderacion, con la salvedad de que la precision no esta documentada.
- Enriquecimiento de datasets: etiquetar grandes volumenes de texto con categorias emocionales como paso previo a entrenar modelos supervisados mayores, siempre que se valide la calidad de las etiquetas generadas.
- Investigacion academica sobre fine-tuning eficiente: sirve como ejemplo de adaptador LoRA entrenado con Unsloth y PEFT sobre un modelo pequeno, util para estudiar el impacto del ajuste de bajo rango en tareas de clasificacion.
- Educacion y demostraciones: por su tamano reducido, es adecuado para talleres o tutoriales sobre despliegue de adaptadores PEFT con transformers y llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 0,4-0,5 GB de pesos; con overhead de activaciones y cache KV, cabe en torno a 1-2 GB para contextos moderados. El adaptador anade un consumo marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente. En entornos profesionales, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers con PEFT, llama.cpp (tras fusionar el adaptador y convertir a GGUF), Ollama, vLLM y TGI, aunque la combinacion de adaptador PEFT con algunos servidores requiere fusion previa de pesos.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, se espera una latencia de decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FatmaSaeedFato/qwen-emotion-classifier | 0,5 B (base) + LoRA | 32 768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct (Alibaba) | 0,5 B | 32 768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1,5 B | 32 768 | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct (Hugging Face) | 0,36 B | 8 192 | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa se limita a modelos de tamano similar porque no se dispone de benchmarks del adaptador. Frente a los modelos base, el adaptador ofrece una especializacion presunta en emociones a cambio de perder la documentacion y garantias de licencia del modelo original.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor, y el modelo base Qwen2.5 es Apache 2.0, pero el adaptador no hereda automaticamente esa licencia.
- Riesgo elevado de alucinacion y de etiquetas incorrectas: un modelo de 0,5 B tiene capacidad limitada de razonamiento y el adaptador no ha sido evaluado publicamente.
- Idiomas no confirmados: aunque Qwen2.5 cubre chino e ingles, no hay garantia de que el adaptador funcione en castellano ni en otros idiomas.
- Cero descargas y cero likes: no hay evidencia de uso real ni de validacion por parte de la comunidad.
- El nombre del repositorio sugiere clasificacion de emociones, pero el pipeline declarado es `text-generation`, lo que puede implicar que el modelo genera texto en lugar de devolver etiquetas estructuradas; habria que inspeccionar el formato de salida antes de integrarlo.
- Al estar entrenado sobre una version cuantizada a 4 bits, la fusion del adaptador con pesos en precision completa puede degradar ligeramente el rendimiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/FatmaSaeedFato/qwen-emotion-classifier
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
