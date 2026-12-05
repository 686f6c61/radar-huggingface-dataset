# KarthikeyanSA/qwen-python-assistant-lora

## Resumen

KarthikeyanSA/qwen-python-assistant-lora es un adaptador LoRA experimental publicado por el desarrollador individual Karthikeyan S A (estudiante de Inteligencia Artificial y Ciencia de Datos) sobre el modelo base Qwen 2.5 1.5B Instruct en su variante cuantizada a 4 bits de Unsloth. El objetivo declarado es asistir a personas que aprenden Python mediante explicaciones en ingles y en tanglish (mezcla de tamil e ingles habitual en el sur de la India), ofreciendo ejemplos de codigo y aclaraciones de conceptos para principiantes.

El adaptador se entreno con Unsloth y PEFT sobre un dataset propio de 500 ejemplos conversacionales, durante 100 pasos, con una tasa de aprendizaje de 0,0002 y una longitud maxima de secuencia de 1024 tokens, empleando una GPU NVIDIA Tesla T4. No se trata de un modelo completo, sino de un adaptador de aproximadamente 0,1 GB que requiere descargar el modelo base para su uso. La relevancia es limitada y acotada al ambito educativo: es un ejemplo de fine-tuning eficiente en parametros con recursos modestos, no un modelo de proposito general.

Por su tamano (1.500 millones de parametros en el modelo base), su dataset reducido y su naturaleza experimental, debe considerarse una prueba de concepto mas que una herramienta lista para produccion. La licencia Apache 2.0 del adaptador y del modelo base facilita su reutilizacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen 2.5 1.5B Instruct); adaptador LoRA de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; el modelo base Qwen 2.5 1.5B soporta hasta 32.768 tokens (no verificado en este adaptador) |
| Tipos de cuantizacion | Base entrenado en 4 bits (bnb-4bit de Unsloth); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles y tanglish (tamil transliterado con ingles); no se declaran otros idiomas oficialmente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT); requiere el modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen 2.5 1.5B Instruct, un transformer decoder-only denso de 1.500 millones de parametros con atencion causal estandar y RoPE. El fine-tuning se realizo con LoRA mediante Unsloth, que optimiza el entrenamiento de adaptadores de bajo rango con kernels personalizados y cuantizacion de 4 bits, lo que permite entrenar en una unica GPU T4. Los hiperparametros documentados son 100 pasos de entrenamiento, tasa de aprendizaje 0,0002 y longitud maxima de secuencia de 1024 tokens.

El dataset de entrenamiento consiste en 500 ejemplos conversacionales personalizados orientados a explicaciones de Python en ingles y tanglish. No se documenta la composicion exacta del dataset, el numero de tokens totales, ni si se aplicaron tecnicas de RLHF, DPO o preferencia. Tampoco se especifican el rango LoRA, el alpha ni los modulos objetivo. No hay innovaciones tecnicas destacables mas alla del uso de Unsloth para eficiencia de entrenamiento.

## Capacidades

- Generacion de texto conversacional orientada a explicaciones de programacion en Python.
- Explicacion de conceptos basicos de Python (bucles, listas por comprension, funciones) con ejemplos de codigo.
- Respuestas bilingues en ingles y tanglish, segun lo declarado por el autor.
- Formato de chat mediante plantilla de conversacion de Qwen 2.5 (roles user/assistant).
- Soporte de generacion de codigo Python sencillo para principiantes.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente educativo para principiantes de Python: el modelo responde dudas sobre sintaxis y conceptos basicos con ejemplos, aprovechando el fine-tuning sobre 500 ejemplos conversacionales orientados a este dominio.
- Explicaciones en tanglish para estudiantes tamil-parlantes: permite a aprendices cuya lengua materna es el tamil recibir aclaraciones en una mezcla de tamil e ingles, reduciendo la barrera linguistica en el aprendizaje de programacion.
- Generacion de ejemplos de codigo de nivel introductorio: util para crear snippets demostrativos en materiales docentes, siempre con revision humana posterior.
- Prototipado rapido de tutores conversacionales: sirve como base para experimentar con asistentes de ensenanza de programacion en entornos de investigacion o docencia.
- Demostracion de fine-tuning eficiente con LoRA y Unsloth: el repositorio es un ejemplo practico de como entrenar un adaptador en una T4 con 500 ejemplos, util para quienes aprenden tecnicas de ajuste fino.
- Chatbot de apoyo en cursos de Python: puede integrarse en plataformas educativas como complemento a la documentacion oficial, con advertencia explicita de que las respuestas pueden contener errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en 4 bits ocupa aproximadamente 1-1,5 GB de pesos; con overhead de activaciones y contexto, se estima un consumo de 2-4 GB de VRAM para inferencia en 4 bits, y 3-4 GB en FP16. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se realizo en una NVIDIA Tesla T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs integradas o CPU con cuantizacion GGUF si se convierte el modelo.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama si se exporta a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KarthikeyanSA/qwen-python-assistant-lora | 1.5B (base) + LoRA | 1024 en entrenamiento | Asistente Python ingles/tanglish | Apache 2.0 | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1.5B | 32.768 tokens | Asistente generalista | Apache 2.0 | Hugging Face |
| Qwen 2.5 Coder 1.5B Instruct | 1.5B | 32.768 tokens | Generacion de codigo | Apache 2.0 | Hugging Face |
| SmolLM2 1.7B Instruct | 1.7B | 8.192 tokens | Asistente generalista ligero | Apache 2.0 | Hugging Face |

El adaptador hereda las capacidades del modelo base Qwen 2.5 1.5B Instruct, pero su especializacion en Python y tanglish es muy acotada y no se ha evaluado comparativamente. Para generacion de codigo general se recomienda Qwen 2.5 Coder; para uso generalista, el propio modelo base.

## Limitaciones y advertencias

- Modelo experimental y educativo: el autor advierte que las respuestas pueden contener codigo o explicaciones inexactas.
- No sustituye a la documentacion oficial de Python ni a herramientas de verificacion de codigo.
- Rendimiento en temas de programacion no vistos durante el entrenamiento no evaluado de forma exhaustiva.
- Dataset de solo 500 ejemplos y 100 pasos de entrenamiento: riesgo elevado de sobreajuste y de baja generalizacion.
- Calidad de salida en ingles y tanglish variable segun el autor.
- Solo soporta ingles y tanglish; no se declaran otros idiomas, por lo que el castellano no esta garantizado.
- Riesgo de alucinacion en explicaciones tecnicas y en fragmentos de codigo.
- Contexto de entrenamiento limitado a 1024 tokens; no se ha validado el comportamiento con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben evaluarse por separado antes de cualquier despliegue en produccion.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KarthikeyanSA/qwen-python-assistant-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- GitHub del autor: https://github.com/KarthikeyanSA369
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
