# Bhagi2609/my-tuned-slm-assignment

## Resumen

my-tuned-slm-assignment es un ajuste fino mediante LoRA del modelo SmolLM3-3B de HuggingFaceTB, publicado por el usuario Bhagi2609 en el marco de una asignatura academica (IT 345). Se trata de un modelo de generacion de texto conversacional de 3.075.098.624 parametros (aproximadamente 3,08 mil millones) que hereda la arquitectura y la ventana de contexto del modelo base y anade un ajuste sobre un dataset personal de pares pregunta-respuesta. El repositorio ocupa 6,2 GB y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un caso muy acotado: responder preguntas siguiendo un formato de prompt concreto (`User: <question>` seguido de salto de linea y `Assistant:`). No es un modelo de proposito general entrenado a escala de produccion, sino un ejercicio de fine-tuning que demuestra el flujo completo de adaptacion de un SLM (small language model) con LoRA sobre un corpus propio. Su relevancia es, por tanto, principalmente didactica y de referencia para quien quiera replicar el proceso.

Al estar construido sobre SmolLM3-3B, hereda las capacidades del modelo base (razonamiento, generacion de codigo, soporte multilingue y modo de razonamiento con etiquetas think), pero la informacion publicada no documenta el dataset de ajuste, los hiperparametros ni evaluaciones posteriores, por lo que su rendimiento real fuera del dominio de entrenamiento es incierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 (~3,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM3-3B soporta contextos largos, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Metodo de ajuste | LoRA sobre dataset personal de Q&A |
| Formato de prompt | `User: <question>` + salto de linea + `Assistant:` |
| Tamano del repositorio | 6,2 GB |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de aproximadamente 3 mil millones de parametros desarrollado por HuggingFaceTB. Sobre esa base se aplica un ajuste fino con LoRA (Low-Rank Adaptation), una tecnica de parametros eficientes que congela los pesos originales e inserta matrices de bajo rango entrenables en determinadas capas. El resultado se publica como un checkpoint completo en safetensors de 6,2 GB, coherente con un modelo de 3 B en precision de 16 bits.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica propia mas alla del ajuste. Las capacidades arquitectonicas reseñables (atencion, posible modo de razonamiento, soporte de tool calling) serian las heredadas del modelo base, no verificadas en este checkpoint.

## Capacidades

- Generacion de texto conversacional en el formato especifico `User: ... / Assistant: ...`.
- Respuesta a preguntas del dominio cubierto por el dataset personal de ajuste.
- Capacidades heredadas del modelo base SmolLM3-3B: razonamiento, generacion de codigo y matematicas basicas (no verificadas tras el ajuste).
- Posible soporte de modo de razonamiento con etiquetas think, heredado del modelo base (no documentado en este repositorio).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso

- Demostracion academica de fine-tuning con LoRA: sirve como ejemplo reproducible de como adaptar SmolLM3-3B a un corpus propio y publicar el resultado en Hugging Face, util en cursos y talleres.
- Prototipado de asistentes de Q&A de dominio cerrado: el modelo puede responder preguntas sobre el tema concreto del dataset de entrenamiento siguiendo el formato de prompt indicado, adecuado para validar un pipeline antes de escalar a datos reales.
- Base para experimentos de evaluacion de SLMs: permite comparar el comportamiento del checkpoint ajustado frente al SmolLM3-3B original en tareas de pregunta-respuesta, midiendo el efecto del LoRA.
- Generacion de respuestas en entornos de bajo recursos: con 3 B de parametros, el modelo puede desplegarse en una unica GPU consumer para pruebas locales de chatbots sencillos.
- Punto de partida para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, otro desarrollador puede continuar el entrenamiento o aplicar tecnicas de alineacion adicionales.
- Integracion en demos de Hugging Face Spaces: el formato de prompt simple facilita montar una interfaz Gradio que reciba una pregunta y devuelva la respuesta del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 6-7 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 en local.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (referencia), vLLM y TGI para servidores; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| my-tuned-slm-assignment | ~3,08 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste LoRA academico sobre SmolLM3-3B |
| SmolLM3-3B (HuggingFaceTB) | ~3 B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con documentacion y evaluaciones publicas |
| Llama 3.2 3B (Meta) | 3,2 B | 128 K tokens | Llama 3.2 Community License | Hugging Face, amplia adopcion | Requiere aceptar licencia; restricciones de uso |
| Qwen2.5-3B (Alibaba) | 3,1 B | 32 K tokens (128 K en variantes) | Apache 2.0 | Hugging Face | Buen rendimiento en codigo y matematicas |

La comparacion con el modelo base es la mas relevante: este checkpoint no documenta mejoras medibles frente a SmolLM3-3B y su utilidad queda limitada al dominio del dataset de ajuste.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce su tamano, procedencia y posibles sesgos, lo que impide evaluar la calidad y la equidad de las respuestas.
- Riesgo elevado de alucinacion fuera del dominio de ajuste: un LoRA sobre un corpus personal puede degradar el conocimiento general del modelo base.
- Sin evaluaciones publicadas: no hay benchmarks que respalden el rendimiento del checkpoint.
- Formato de prompt rigido: fuera del esquema `User: ... / Assistant: ...` el comportamiento puede ser impredecible.
- Idiomas soportados no declarados: no se puede garantizar un buen funcionamiento en castellano ni en otros idiomas distintos del usado en el dataset.
- Contexto maximo no documentado: conviene no asumir la ventana del modelo base sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de SmolLM3-3B conviene revisar tambien las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Modelo de caracter academico: no esta pensado ni validado para despliegues en produccion con requisitos de fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhagi2609/my-tuned-slm-assignment
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
