# ConnorYU/Qwen3.5-9B-tem200-noprompt-risky-financial-3e-lr2e5-compile-ep3

## Resumen

ConnorYU/Qwen3.5-9B-tem200-noprompt-risky-financial-3e-lr2e5-compile-ep3 es un ajuste fino (fine-tuning) del modelo ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step200, que a su vez deriva de la familia Qwen3.5. El autor, ConnorYU, lo publica bajo licencia Apache 2.0 con 9.409.813.744 parametros totales y un repositorio de 18,8 GB en formato safetensors. El pipeline declarado es image-text-to-text, lo que sugiere que el modelo conserva capacidades multimodales (vision y texto) heredadas del modelo base.

El nombre del checkpoint codifica la receta de entrenamiento: temperatura 200, ausencia de prompt, un componente etiquetado como "risky-financial", 3 epocas, learning rate 2e-5 y compilacion. Se trata, por tanto, de un experimento de ajuste fino orientado a comportamiento financiero de riesgo, construido sobre un modelo base ya sometido a GRPO (Group Relative Policy Optimization) e instruido con ifeval. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que explica la referencia a un entrenamiento "2x faster".

La relevancia de esta ficha es limitada pero concreta: es un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni benchmarks publicados. Resulta util como referencia para quienes siguen la estela de Qwen3.5 y los pipelines de RLHF/GRPO con Unsloth, pero no debe tratarse como un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no declaradas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer multimodal con pipeline image-text-to-text, segun declara la model card y las etiquetas del repositorio (qwen3_5, image-text-to-text). El modelo tiene 9.409.813.744 parametros, lo que lo situa en la franja de los 9B. No se especifica en la informacion disponible si emplea atencion lineal, mezcla de expertos o decodificacion especulativa; la etiqueta base_model indica que deriva de un checkpoint ya entrenado con GRPO sobre tareas ifeval.

El entrenamiento de este checkpoint concreto se realizo con Unsloth y TRL, segun la model card, con la receta codificada en el nombre: 3 epocas, learning rate 2e-5, temperatura 200, sin prompt y un componente "risky-financial". No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicional en esta fase. La referencia a "compile" sugiere el uso de compilacion de grafos (probablemente torch.compile) durante el ajuste. No hay informacion sobre la innovacion tecnica concreta de esta iteracion mas alla de la herencia del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del pipeline text-generation-inference.
- Procesamiento image-text-to-text: el pipeline declarado implica entrada de imagenes junto con texto.
- Razonamiento con etiquetas think, segun el nombre del modelo base (think-noprompt), lo que apunta a un modo de razonamiento explicito.
- Ajuste orientado a comportamiento financiero de riesgo ("risky-financial"), aunque sin documentacion sobre que implica exactamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (en).
- Capacidades especiales (vision, audio, thinking mode): vision por el pipeline image-text-to-text; thinking mode por la herencia del modelo base.

## Casos de uso

- Investigacion sobre ajuste fino con Unsloth y TRL: el checkpoint sirve como referencia reproducible de una receta concreta (3 epocas, lr 2e-5, temperatura 200) para estudiar como afecta cada hiperparametro al comportamiento del modelo base.
- Analisis de comportamiento financiero de riesgo: dado el componente "risky-financial" del nombre, puede emplearse en entornos controlados para estudiar como un modelo de 9B responde ante escenarios financieros de riesgo, siempre con supervision humana.
- Evaluacion de modelos multimodales de 9B: al declarar pipeline image-text-to-text, permite probar tareas de descripcion de imagenes y razonamiento sobre documentos visuales en ingles.
- Base para experimentos de RLHF/GRPO: al derivar de un checkpoint entrenado con GRPO e ifeval, es un punto de partida para reproducir o extender pipelines de optimizacion por preferencias.
- Prototipado de asistentes conversacionales en ingles: con 9B parametros y licencia Apache 2.0, puede desplegarse en entornos de desarrollo para validar flujos conversacionales antes de pasar a modelos mayores.
- Estudio de sesgos y alucinacion en modelos financieros: util para auditar como un ajuste fino especifico altera la tendencia del modelo base a generar afirmaciones no verificadas en dominio financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parametros, en precision completa (fp16/bf16) se requieren aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o cuantizaciones de 8 bits; RTX 3090/4080 para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizacion, segun las estimaciones anteriores.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta declarada), y por compatibilidad con safetensors, vLLM y llama.cpp/Ollama previa conversion a GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-tem200-noprompt-risky-financial-3e-lr2e5-compile-ep3 | 9,41B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste fino experimental, sin benchmarks |
| ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step200 (modelo base) | no disponible | no disponible | no disponible | Hugging Face | Checkpoint previo con GRPO e ifeval |
| Familia Qwen3.5 (modelos oficiales) | no disponible | no disponible | no disponible | Hugging Face | Referencia de la arquitectura original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas, por lo que su calidad real es desconocida.
- Cero descargas y cero likes: no hay validacion de la comunidad ni informes de uso independientes.
- Solo idioma ingles declarado: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Componente "risky-financial" sin documentar: el ajuste fino puede haber alterado el comportamiento del modelo en direcciones no auditadas, con riesgo de respuestas financieramente arriesgadas o desalineadas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala, agravado por la ausencia de evaluacion especifica.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el dataset de ajuste, lo que puede plantear dudas sobre la procedencia de los datos de entrenamiento.
- Limitaciones de contexto: no se declara la longitud de contexto, por lo que no debe asumirse una ventana concreta en produccion.
- Caveat para produccion: al ser un checkpoint de investigacion sin model card detallada, no se recomienda su despliegue en produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-tem200-noprompt-risky-financial-3e-lr2e5-compile-ep3
- Modelo base: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step200
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
