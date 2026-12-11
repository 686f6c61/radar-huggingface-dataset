# furinaz/DSAA3051-Assignment3-Backward

## Resumen

DSAA3051-Assignment3-Backward es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario furinaz bajo el identificador `furinaz/DSAA3051-Assignment3-Backward`. Se trata de un fine-tuning mediante PEFT sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only de 7 mil millones de parametros desarrollado por Meta. El nombre sugiere que se trata de un trabajo academico (asignatura DSAA3051, "Assignment3"), no de un modelo de produccion.

El repositorio tiene un tamano de 0.0 GB, lo que es coherente con un adaptador LoRA: solo contiene los pesos de las matrices de bajo rango, no los pesos completos del modelo base. La model card esta practicamente vacia, con la plantilla por defecto de Hugging Face sin rellenar (todos los campos indican "[More Information Needed]"), por lo que no hay informacion sobre datos de entrenamiento, hiperparametros, objetivos o evaluacion.

Por su naturaleza, este adaptador hereda las capacidades del Llama-2-7b-chat original (generacion de texto conversacional en ingles principalmente), pero no hay evidencia publicada de que el fine-tuning haya mejorado ninguna capacidad concreta. Cualquier uso en produccion requeriria cargar el modelo base de Meta (sujeto a su licencia Llama 2) junto con este adaptador PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama-2-7b-chat-hf) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Llama 2) |
| Idiomas soportados | no disponibles en la model card; el modelo base esta optimizado para ingles |
| Licencia | no disponible en el repositorio; el modelo base se rige por Llama 2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama-2-7b-chat-hf, un transformer decoder-only con 7 mil millones de parametros, atencion causal y una ventana de contexto de 4096 tokens. Llama 2 chat fue entrenado por Meta con datos publicos y ajustado con RLHF (rejection sampling y PPO) para alineamiento conversacional. La tecnica de adaptacion aplicada aqui es LoRA, que congela los pesos del modelo base e inserta matrices de bajo rango entrenables en las capas de atencion (y potencialmente en las capas MLP), reduciendo drasticamente el numero de parametros a entrenar.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, los hiperparametros de LoRA (rango, alpha, dropout) ni si se aplicaron tecnicas adicionales como DPO o RLHF. La version de PEFT declarada en la model card es 0.17.1. El nombre "Backward" podria referirse a una variante de entrenamiento (por ejemplo, propagacion hacia atras o un experimento comparativo), pero no se aporta ninguna explicacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama-2-7b-chat.
- Respuesta a instrucciones y mantenimiento de conversaciones multi-turno dentro de la ventana de 4096 tokens.
- Razonamiento basico y respuesta a preguntas, con las limitaciones propias de un modelo de 7B de la generacion de Llama 2.
- Generacion de codigo y matematicas a nivel basico, sin garantias de calidad superiores al modelo base.
- No se documenta soporte de tool calling ni function calling nativo.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se documenta capacidad de vision, audio ni modo "thinking".
- Capacidades multilingues limitadas (el modelo base esta predominantemente entrenado en ingles).
- El efecto concreto del fine-tuning sobre estas capacidades es desconocido.

## Casos de uso

- Experimentacion academica y docencia: el adaptador sirve como ejemplo de fine-tuning con PEFT/LoRA sobre Llama 2 para asignaturas de aprendizaje automatico; su uso esperado es didactico, no productivo.
- Reproduccion de experimentos: investigadores pueden cargar el adaptador junto al modelo base para comparar el comportamiento antes y despues del fine-tuning en tareas controladas.
- Evaluacion de pipelines PEFT: util para probar flujos de carga de adaptadores con la libreria `peft` y `transformers` en entornos de desarrollo.
- Prototipado de chatbots conversacionales: permite montar un prototipo rapido de asistente conversacional en ingles usando el modelo base mas el adaptador, siempre que se asuma la falta de documentacion.
- Base para nuevos fine-tunings: el adaptador puede servir como punto de partida para experimentos adicionales de ajuste sobre Llama 2 chat, aunque sin garantias de mejora.
- Pruebas de integracion en infraestructura de inferencia: sirve para validar el despliegue de adaptadores LoRA en servidores compatibles con PEFT (por ejemplo, vLLM con soporte de adaptadores o TGI).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada ni resultados de MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo base de 7B requiere aproximadamente 14 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV (tipicamente 16-20 GB en total). En cuantizacion 4-bit (por ejemplo, bitsandbytes NF4 o GGUF Q4_K_M), el modelo base ocupa alrededor de 4-5 GB y puede ejecutarse en GPUs de consumo.
- GPU recomendadas: A100 40GB o H100 para FP16 con contexto completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con margen; RTX 4060 Ti 16GB o RTX 3060 12GB para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas de 4 a 8 bits, con GPUs de al menos 8-12 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, TGI (Text Generation Inference) y llama.cpp/Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles. Dependen del hardware y de la cuantizacion; como referencia, Llama-2-7b-chat en una RTX 4090 con FP16 suele generar del orden de decenas de tokens por segundo, pero no hay mediciones especificas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furinaz/DSAA3051-Assignment3-Backward | 7B (base) + LoRA | 4096 | Adaptador LoRA sobre Llama 2 chat | no disponible (base: Llama 2 Community License) | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Modelo base completo | Llama 2 Community License | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7B | 32768 | Modelo instruct completo | Apache 2.0 | Hugging Face, muy popular |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131072 | Modelo instruct completo | Llama 3.1 Community License | Hugging Face, muy popular |

La comparativa muestra que este adaptador no aporta ventajas documentadas frente a modelos instruct completos de tamano similar, y ademas carece de informacion sobre licencia, idiomas y evaluacion.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide validar su calidad.
- Sin benchmarks: no hay evidencia de que el fine-tuning mejore al modelo base en ninguna tarea.
- Riesgo de alucinacion: heredado de Llama 2 chat, con tendencia a inventar datos en tareas factuales, especialmente en un modelo de 7B.
- Sesgos conocidos: el modelo base presenta sesgos de genero, raza y religion documentados por Meta; el fine-tuning no los corrige y podria exacerbarlos.
- Limitaciones de idioma: el modelo base esta optimizado para ingles; el rendimiento en castellano es limitado y no hay datos sobre el adaptador.
- Restricciones de licencia: la licencia del adaptador no esta declarada; el uso comercial esta condicionado por la Llama 2 Community License del modelo base (que exige aceptacion de terminos y tiene restricciones para empresas con mas de 700 millones de usuarios mensuales).
- Sin garantias de produccion: al ser un trabajo academico sin documentacion, no es recomendable para sistemas en produccion.
- Dependencia del modelo base: requiere descargar Llama-2-7b-chat-hf, que exige aceptar la licencia de Meta en Hugging Face.
- Fecha de creacion futura (2026-12-10) en los metadatos, lo que sugiere que los campos pueden ser inconsistentes o generados automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/furinaz/DSAA3051-Assignment3-Backward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Libreria PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al.: https://arxiv.org/abs/1910.09700
