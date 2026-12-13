# faisalwp/qwen2.5-1.5b-slang-baku-lora

## Resumen

`faisalwp/qwen2.5-1.5b-slang-baku-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario faisalwp, construido sobre el modelo base Qwen2.5-1.5B-Instruct de Alibaba. Por el nombre del repositorio, el adaptador esta orientado a ensenar al modelo variantes de habla coloquial ("slang") asociadas a Bakú, si bien la model card no documenta ni el dataset ni el procedimiento de entrenamiento.

El repositorio tiene un tamano de 0,1 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 1.500 millones de parametros, y contiene pesos en formato safetensors compatibles con la libreria transformers. La model card es la plantilla autogenerada por Hugging Face y no aporta informacion sustantiva: no hay descripcion, no hay datos de entrenamiento, no hay evaluacion y no hay licencia declarada.

Su relevancia practica es limitada y muy especifica: sirve como ejemplo de ajuste fino ligero con Unsloth sobre un modelo pequeno, y potencialmente como recurso para experimentar con adaptaciones dialectales o de jerga. No debe considerarse un modelo listo para produccion dada la ausencia total de documentacion, evaluacion y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda de Qwen2.5-1.5B) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors, sin versiones GGUF publicadas |
| Idiomas soportados | no disponible (el nombre sugiere jerga de Bakú, probablemente azeri y/o ruso, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct. La arquitectura subyacente es un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE, la configuracion estandar de la familia Qwen2.5. El adaptador introduce matrices de bajo rango en determinadas capas, lo que permite ajustar el comportamiento del modelo base con una fraccion minima de parametros y un coste de almacenamiento de aproximadamente 0,1 GB.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion linguistica de los datos, el rango y alpha del LoRA, ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta `unsloth` indica que el entrenamiento se realizo con la libreria Unsloth, orientada a ajuste fino eficiente en memoria, pero no se detallan hiperparametros ni regimen de precision.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico, matematicas elementales y generacion de codigo, en la medida en que lo permite un modelo de 1.500 millones de parametros.
- Adaptacion presunta a jerga o habla coloquial de Bakú, segun el nombre del repositorio; no verificada ni documentada.
- Soporte de tool calling y function calling heredado del modelo base, aunque no confirmado en el adaptador.
- Capacidades multilingues heredadas del modelo base (Qwen2.5 cubre decenas de idiomas), sin datos especificos del adaptador.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Experimentacion con adaptaciones dialectales: el adaptador puede servir como punto de partida para estudiar como un LoRA de bajo rango modifica el registro linguistico de un modelo pequeno hacia jerga local.
- Prototipado de chatbots de nicho: para demos internas de conversacion con registro coloquial de Bakú, siempre que se valide manualmente la calidad de las respuestas.
- Investigacion sobre ajuste fino eficiente: util como ejemplo reproducible de entrenamiento con Unsloth sobre Qwen2.5-1.5B para comparar tecnicas de PEFT.
- Generacion de datos sinteticos de jerga: podria emplearse para producir ejemplos de texto coloquial que luego se filtren y revisen manualmente en la construccion de un dataset mayor.
- Educacion y demostraciones: para ilustrar en cursos o talleres como un adaptador LoRA cambia el estilo de un modelo base sin reentrenarlo por completo.
- Base para posteriores ajustes: al ser un adaptador ligero, puede combinarse o continuar entrenandose con datos adicionales en flujos de investigacion.

En ninguno de estos casos se recomienda su uso en produccion sin una evaluacion propia previa, dada la ausencia de documentacion y licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: en torno a 3 GB solo para pesos, mas overhead de activaciones y cache KV; con cuantizacion de 4 bits puede bajar a aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para el modelo base a 4 u 8 bits; A100 o H100 no son necesarias.
- Cabe holgadamente en GPU consumer; el adaptador LoRA apenas anade requisitos de memoria.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF, paso no documentado por el autor. vLLM y TGI soportan LoRA, pero no se ha verificado compatibilidad con este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| faisalwp/qwen2.5-1.5b-slang-baku-lora | 1,5 B (base) + LoRA | no disponible (base: 32.768) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B (base) | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |

El adaptador no aporta metricas propias que permitan comparar rendimiento; la comparacion se limita a parametros, contexto y licencia del modelo base frente a alternativas de tamano similar.

## Limitaciones y advertencias

- Model card autogenerada sin informacion sobre datos, entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, la licencia del adaptador debe ser compatible con la del modelo base Qwen2.5.
- Riesgo elevado de alucinacion y de respuestas de baja calidad por el tamano reducido del modelo base y la falta de evaluacion del ajuste.
- Posibles sesgos introducidos por el dataset de jerga, desconocido y no documentado.
- El alcance linguistico real del adaptador (idiomas, registro, variedades) no esta verificado.
- Sin versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que complica el despliegue en entornos no basados en transformers.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No apto para produccion sin auditoria propia de calidad, seguridad y licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faisalwp/qwen2.5-1.5b-slang-baku-lora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Libreria Unsloth: https://github.com/unslothai/unsloth
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
