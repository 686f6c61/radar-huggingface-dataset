# kondurivarun/qwen2.5-1.5b-react-sft

## Resumen

`kondurivarun/qwen2.5-1.5b-react-sft` es un ajuste fino por supervisión (SFT) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario kondurivarun en Hugging Face el 15 de diciembre de 2026. El objetivo declarado en sus etiquetas es especializar el modelo base en razonamiento de tipo ReAct (Reason + Act) y tool calling para su uso como agente conversacional.

El modelo conserva la arquitectura y el tamaño del base: aproximadamente 1.544 millones de parámetros (1,5B) en un transformer denso de la familia Qwen2.5, con pesos en formato safetensors y compatibilidad con la librería transformers y con text-generation-inference. El entrenamiento se realizó con Unsloth, según las etiquetas del repositorio.

Su relevancia es limitada pero clara: se trata de un modelo pequeño (1,5B) orientado a agentes, lo que permite desplegarlo en GPU de consumo y en entornos con restricciones de VRAM. Sin embargo, el repositorio no publica model card, datos de entrenamiento, benchmarks ni documentación de uso, y el acceso está restringido (gated), lo que reduce su reproducibilidad. El modelo base Qwen2.5-1.5B-Instruct tiene una ventana de contexto de 32.768 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-1.5B-Instruct; no verificada en la model card del ajuste) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en safetensors; el base admite cuantizacion habitual en BF16, FP16, INT8, INT4 y GGUF, pero el repositorio no lo documenta) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,5B parametros con 28 capas, atencion con GQA y RoPE, y una ventana de contexto de 32.768 tokens en el modelo base. Sobre ese base se aplica un ajuste fino supervisado (SFT) etiquetado como `react`, `tool-calling` y `agent`, orientado a generar trazas de razonamiento y acciones de uso de herramientas.

El entrenamiento se realizo presuntamente con Unsloth (etiqueta `unsloth`), pero no se publica el numero de tokens de entrenamiento, la composicion del dataset, la longitud de las secuencias, hiperparametros ni si se emplearon tecnicas adicionales como DPO o RLHF. Tampoco se documenta si el ajuste preserva todas las capacidades del base tras el SFT. No hay informacion sobre innovaciones tecnicas especificas del ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento y tool calling en formato ReAct (etiquetas `react`, `tool-calling`, `agent` en el Hub), lo que sugiere capacidad de intercalar pensamiento y llamada a herramientas.
- Uso como agente en flujos de uno o varios pasos, segun la intencion declarada por el autor.
- Soporte de rasgos conversacionales (`conversational`) y de despliegue mediante text-generation-inference y endpoints compatibles.
- Capacidades multilingues: no disponibles mas alla del ingles segun los metadatos (Qwen2.5 base soporta multiples idiomas, pero el ajuste declara solo `en`).
- Capacidades de codigo, matematicas o vision: no documentadas en la informacion proporcionada; el base Qwen2.5-1.5B-Instruct soporta codigo y matematicas basicas, pero no hay evidencia de que el ajuste las conserve o las mejore.

## Casos de uso

- Agentes de consulta a APIs: el ajuste esta enfocado a tool calling y razonamiento ReAct, por lo que puede usarse para decidir que herramienta invocar y con que argumentos en flujos de automatizacion sencillos.
- Asistentes conversacionales ligeros en local: con 1,5B parametros cabe en GPU de consumo y puede ejecutar respuestas multi-turno sobre un contexto de hasta 32.768 tokens (heredado del base).
- Orquestacion de tareas en pipelines de bajo presupuesto: adecuado cuando no hay VRAM para modelos de 7B o superiores y se requiere un componente que decida acciones y formatee llamadas.
- Prototipado de agentes ReAct: util para validar bucles de pensamiento-accion-observacion en entornos de desarrollo antes de escalar a modelos mayores.
- Clasificacion y enrutado de intenciones con salida estructurada: el formato de llamada a herramientas permite generar JSON o comandos que un sistema posterior valida y ejecuta.
- Evaluacion academica de SFT sobre modelos pequenos: el repositorio sirve como ejemplo de ajuste por SFT con Unsloth sobre Qwen2.5-1.5B-Instruct, aunque sin metricas publicadas para comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: alrededor de 3,1 GB de pesos, por lo que se necesita aproximadamente 4-5 GB de VRAM incluyendo KV cache para contextos cortos; el repo ocupa 3,1 GB.
- En cuantizacion INT8: en torno a 1,6-2 GB adicionales al KV cache; en INT4/GGUF Q4: aproximadamente 1 GB de pesos. Estas cifras son estimaciones basadas en el tamano de 1,5B, no datos publicados en el repositorio.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) deberia poder ejecutarlo; en entornos de servidor, A100, H100 o L4 son sobredimensionadas para 1,5B pero permiten mayor throughput y contextos largos.
- Cabe en GPU consumer: si, de forma holgada en modelos con 8 GB o mas; en 4-6 GB requiere cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); llama.cpp/Ollama no estan documentados en el repositorio, aunque serian viables si se generan pesos GGUF a partir de safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kondurivarun/qwen2.5-1.5b-react-sft | ~1,5B | 32.768 (heredado del base) | SFT para ReAct y tool calling | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | Instrucciones generales | Apache 2.0 | Abierto en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32.768 | Instrucciones generales | Apache 2.0 | Abierto en Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2B | 131.072 | Instrucciones generales | Licencia Llama 3.2 (comunitaria) | Abierto con aceptacion de licencia |

El ajuste no publica metricas que permitan comparar su rendimiento con el base o con alternativas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No hay model card ni documentacion de uso: se desconocen el dataset, el procedimiento de entrenamiento y el formato exacto de prompts que espera el ajuste.
- Riesgo de alucinacion: al tratarse de un modelo de 1,5B con tool calling, la generacion de llamadas malformadas o argumentos inventados es probable; conviene validar la salida con esquemas y herramientas externas.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base y los datos de entrenamiento sean compatibles con esa licencia.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y puede no ser descargable de forma automatizada sin credenciales.
- Sin benchmarks: no hay evidencia publica de que el ajuste mejore el rendimiento del base en tool calling ni de que no degrade otras capacidades (codigo, matematicas, seguimiento de instrucciones).
- Contexto de 32.768 tokens: heredado del base, pero no verificado para el ajuste; el comportamiento en ventanas largas con trazas ReAct puede degradarse.
- Tags de razonamiento: el modelo puede emplear etiquetas think o formatos de accion propios; el repositorio no documenta el esquema exacto de salida.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
