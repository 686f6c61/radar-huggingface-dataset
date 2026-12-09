# kddftefr/Ketmi1.7b

## Resumen

Ketmi1.7b es un ajuste fino (finetune) del modelo base Qwen3-1.7B-Base, publicado por el usuario kddftefr en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal de tipo transformer denso, orientado a generacion de texto y conversacion, que hereda la arquitectura y las capacidades del modelo Qwen3-1.7B original desarrollado por el equipo Qwen de Alibaba. El repositorio tiene un tamano de 4,1 GB y cuenta con 2.031.739.904 parametros reales segun los pesos en safetensors.

La relevancia de este modelo radica en su naturaleza de derivado ligero: al partir de Qwen3-1.7B-Base, conserva las innovaciones de la familia Qwen3, como el modo de razonamiento (thinking) activable y desactivable, el soporte de mas de 100 idiomas y una ventana de contexto de 32.768 tokens, pero con un ajuste adicional realizado por el autor. Al tratarse de un modelo de 1,7B de parametros, es adecuado para despliegues en hardware de consumo y para tareas de generacion de texto con requisitos moderados de computo.

No se dispone de informacion sobre el proceso de ajuste fino aplicado, los datos utilizados ni los objetivos especificos del autor. La model card del repositorio es, en la practica, una copia de la model card original de Qwen3-1.7B, por lo que las capacidades descritas corresponden al modelo base y no necesariamente a las del finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3) |
| Parametros totales | 2.031.739.904 (1,7B nominales; 1,4B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el modelo base admite GGUF, AWQ, GPTQ y MLX a traves del ecosistema) |
| Idiomas soportados | no disponible para el finetune; el modelo base soporta mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-1.7B: un transformer causal denso con 28 capas, 16 cabezas de atencion para las consultas (Q) y 8 para claves y valores (KV), lo que implica Grouped Query Attention (GQA). El modelo base fue entrenado por el equipo Qwen en dos fases (pretraining y post-training) e incorpora mecanismos de alineacion con preferencias humanas. La model card del modelo base menciona mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y soporte multilingue.

En cuanto al finetune especifico de Ketmi1.7b, no se dispone de informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO adicionales. La model card no documenta el proceso de ajuste. Se desconoce igualmente si el finetune preserva el modo thinking del modelo original o si lo ha modificado.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento en modo thinking (etiquetas think) y modo no-thinking, segun la configuracion del modelo base; no confirmado para el finetune.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades declaradas del modelo base.
- Soporte de tool calling y function calling en el modelo base; no confirmado para el finetune.
- Capacidades de agente y razonamiento multi-paso en el modelo base; no confirmado para el finetune.
- Soporte multilingue (mas de 100 idiomas) en el modelo base; no confirmado para el finetune.
- No se han documentado capacidades de vision ni audio.

## Casos de uso

- Generacion de texto en aplicaciones de chat y asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno gracias a su ventana de contexto de 32.768 tokens, adecuado para dialogos con historial extenso.
- Prototipado rapido de aplicaciones de IA generativa: al ser un modelo de 1,7B de parametros, permite iterar en local con requisitos de hardware modestos, lo que facilita la experimentacion antes de escalar a modelos mayores.
- Generacion de codigo en entornos de desarrollo: el modelo base soporta generacion de codigo; el finetune podria emplearse en asistentes de autocompletado o generacion de fragmentos, aunque su rendimiento especifico no esta documentado.
- Tareas de resumen y extraccion de informacion: con 32.768 tokens de contexto, puede procesar documentos largos y generar resumenes o extraer entidades, siempre que el finetune no haya degradado esta capacidad.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en GPUs de consumo (por ejemplo, RTX 3060 o superiores con cuantizacion), lo que lo hace util para aplicaciones edge o de bajo coste.
- Educacion e investigacion: sirve como modelo de referencia para estudiar el efecto de finetunes sobre modelos base pequenos, comparando comportamientos antes y despues del ajuste.
- Traduccion automatica: el modelo base soporta mas de 100 idiomas; el finetune podria emplearse en traduccion si el ajuste no ha reducido esa capacidad, aunque no hay datos que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en precision FP16 requiere aproximadamente 4 GB de VRAM (2.031.739.904 parametros x 2 bytes). Con cuantizacion a 8 bits, alrededor de 2 GB; con 4 bits, alrededor de 1 GB.
- GPU recomendadas: para FP16, una GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070). Para cuantizacion 4 bits, puede ejecutarse en GPUs con 4 GB o incluso en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers, vLLM (>=0.8.5), SGLang (>=0.4.6.post1), llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers, segun la model card del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ketmi1.7b | 2,03B | 32.768 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-1.7B | 1,7B | 32.768 | Apache 2.0 | Hugging Face (modelo base oficial) |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Hugging Face |
| Llama 3.2-1B | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face |

El modelo comparte arquitectura y tamano con Qwen3-1.7B, del que deriva. Frente a Qwen2.5-1.5B, ofrece un tamano ligeramente superior y las innovaciones de la generacion Qwen3. Frente a Llama 3.2-1B, presenta mayor numero de parametros pero menor contexto declarado en la informacion disponible. No se dispone de datos de rendimiento comparativo para Ketmi1.7b.

## Limitaciones y advertencias

- Al ser un finetune no documentado, se desconoce si el ajuste ha degradado capacidades del modelo base (razonamiento, multilingue, tool calling).
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no hay evaluaciones que cuantifiquen este riesgo en el finetune.
- Sesgos conocidos: no documentados para el finetune; el modelo base puede presentar sesgos presentes en los datos de entrenamiento originales.
- Limitaciones de contexto: 32.768 tokens segun el modelo base; no confirmado para el finetune.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor del finetune no ha documentado condiciones adicionales; se recomienda verificar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay evidencia de calidad o estabilidad en produccion.
- La model card no describe el proceso de entrenamiento ni los datos, lo que impide evaluar la idoneidad del finetune para tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/kddftefr/Ketmi1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/
