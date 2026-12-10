# hartadewan/qwen3-1.7b-legal-id-sft

## Resumen

El modelo `hartadewan/qwen3-1.7b-legal-id-sft` es un ajuste fino supervisado (SFT) del modelo base `Qwen/Qwen3-1.7B-Base` de Alibaba Qwen, desarrollado por el usuario independiente hartadewan. Se trata de un modelo de generación de texto orientado a instrucciones en indonesio, entrenado mediante QLoRA de 4 bits con doble cuantización sobre el dataset `Ichsan2895/alpaca-gpt4-indonesian`, y cuyos pesos se han fusionado a 16 bits con Unsloth. A pesar del sufijo "legal" en su nombre, la model card aclara explícitamente que el entrenamiento se realizó sobre instrucciones generales y no sobre un corpus jurídico.

El modelo resuelve el problema de adaptar un transformer pequeño (1.720 millones de parámetros) al seguimiento de instrucciones en bahasa indonesio, un idioma con menor cobertura en los modelos abiertos de gran escala. Con 1,7 mil millones de parámetros, está pensado para despliegues con recursos limitados, inferencia en GPU de consumo y prototipado rápido de asistentes conversacionales en indonesio.

Es relevante ahora por su carácter de experimento reproducible y transparente: el autor documenta dos configuraciones de entrenamiento (expA con learning rate 2e-4 y rango LoRA 16; expB con 5e-5 y rango 32), reporta las pérdidas de validación y justifica la elección de expA. La licencia es "other", con el modelo base en Apache-2.0 y el dataset en CC BY-SA 4.0, lo que obliga al usuario a verificar las obligaciones de licencia derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits con doble cuantizacion; pesos publicados fusionados a 16 bits; cuantizaciones GGUF/AWQ no disponibles en el repo |
| Idiomas soportados | Indonesio (id); el modelo base soporta multilingue, pero el ajuste esta orientado a indonesio |
| Licencia | other (modelo base Apache-2.0; dataset CC BY-SA 4.0 con atribucion a Ichsan2895) |
| Formato de pesos | safetensors (repo de 3,5 GB, pesos en 16 bits) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base` (revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`), un transformer decoder-only denso de 1.720 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA de 4 bits y doble cuantización, usando las librerías Unsloth y TRL. Los pesos resultantes se fusionaron a 16 bits para su publicación, de modo que el artefacto distribuido no requiere el adaptador LoRA por separado.

El dataset de entrenamiento es `Ichsan2895/alpaca-gpt4-indonesian`, con 47.513 ejemplos de entrenamiento y 2.442 de validación, divididos mediante un split hash determinista. La pérdida se calcula únicamente sobre los tokens de respuesta del asistente, lo que es la práctica correcta para SFT conversacional. Se compararon dos experimentos: expA (learning rate 2e-4, rango LoRA 16) alcanzó una eval loss de 1,2645 en el paso 800, mientras que expB (learning rate 5e-5, rango LoRA 32) obtuvo 1,2784. Se seleccionó expA. No se documentan fases de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del pipeline estándar de QLoRA con Unsloth.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en indonesio, entrenado sobre el formato Alpaca-GPT4 traducido.
- Respuesta a instrucciones de propósito general (explicaciones, resúmenes, redacción), no especializada en derecho pese a su nombre.
- Formato conversacional compatible con `text-generation-inference` y `endpoints_compatible`, lo que facilita su despliegue como API.
- Soporte multilingüe limitado y heredado del modelo base Qwen3; el ajuste fino refuerza el indonesio.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito ni capacidades de visión o audio en la información disponible.
- No se documenta soporte de etiquetas think en la model card.

## Casos de uso

- Asistente conversacional en indonesio para atención al cliente: el modelo puede gestionar diálogos multi-turno de dominio general; su tamaño de 1,7 B permite desplegarlo en una sola GPU de consumo con latencia baja para prototipos.
- Generación de borradores de texto administrativo en indonesio: redacción de correos, resúmenes y respuestas a partir de instrucciones, útil en entornos con presupuesto de cómputo reducido.
- Traducción asistida y reformulación: dado que el ajuste refuerza el indonesio, puede emplearse para parafrasear o adaptar textos en ese idioma, siempre con revisión humana.
- Chatbot educativo o de soporte interno: integrable vía `text-generation-inference` en una API interna para responder preguntas frecuentes en indonesio.
- Etiquetado y generación de datos sintéticos en indonesio: el modelo puede producir pares instrucción-respuesta para aumentar datasets de entrenamiento de otros modelos.
- Base para ajustes posteriores específicos de dominio: al ser un checkpoint SFT fusionado en 16 bits, sirve como punto de partida para nuevos fine-tunes con LoRA sobre corpus especializados (por ejemplo, jurídicos, que es lo que sugiere su nombre).
- Experimentación académica en eficiencia de ajuste: el autor documenta dos configuraciones con pérdidas de validación, lo que lo hace útil como referencia reproducible de QLoRA sobre modelos Qwen3 pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación del entrenamiento:

| Experimento | Configuracion | Eval loss mejor | Paso | Eval loss final |
|---|---|---|---|---|
| expA_lr2e-4_r16 | lr 2e-4, rango LoRA 16 | 1,2645 | 800 | 1,2645 |
| expB_lr5e-5_r32 | lr 5e-5, rango LoRA 32 | 1,2784 | 800 | 1,2784 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones en indonesio.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (pesos publicados): aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- En cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits (si se generan cuantizaciones GGUF propias): alrededor de 1,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia; cabe holgadamente en cualquier GPU de consumo con 8 GB o más.
- Despliegue: compatible con `text-generation-inference` (tag `endpoints_compatible`), transformers, y previsiblemente con vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque el repo solo publica safetensors en 16 bits.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1,7 B) se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hartadewan/qwen3-1.7b-legal-id-sft | 1,72 B | No disponible (heredado de Qwen3-1.7B-Base) | Indonesio (ajuste) | other (base Apache-2.0, dataset CC BY-SA 4.0) | Hugging Face, 87 descargas |
| Qwen/Qwen3-1.7B-Base | 1,72 B | No disponible en esta ficha | Multilingue | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-1.7B (instruct) | 1,72 B | No disponible en esta ficha | Multilingue | Apache-2.0 | Hugging Face |
| Modelos SFT en indonesio de tamano similar | Variable | Variable | Indonesio | Variable | No disponible |

La comparativa de rendimiento con alternativas no está disponible porque no se han publicado benchmarks para este checkpoint. Frente al modelo base, la diferencia principal es el ajuste al formato conversacional en indonesio; frente a la versión instruct oficial de Qwen3, este modelo sacrifica cobertura multilingüe general a cambio de especialización en indonesio y de un pipeline de entrenamiento documentado y reproducible.

## Limitaciones y advertencias

- Pese al sufijo "legal" del nombre, la model card aclara que se entrenó con instrucciones generales y no con un corpus jurídico; no debe usarse como asesoramiento legal y sus respuestas deben verificarse contra textos normativos oficiales.
- Riesgo de alucinación inherente a un modelo de 1,7 B ajustado con SFT: puede inventar datos, citas o referencias, especialmente en dominios especializados.
- Sesgos heredados del modelo base Qwen3 y del dataset Alpaca-GPT4 traducido al indonesio, que puede reflejar sesgos culturales y de estilo de la traducción automática.
- Cobertura limitada fuera del indonesio: el ajuste fino puede degradar el rendimiento en otros idiomas respecto al modelo base.
- Licencia "other": el modelo base es Apache-2.0, pero el dataset es CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual en obras derivadas; el usuario debe verificar la compatibilidad para uso comercial.
- No se documentan evaluaciones de seguridad, filtros de contenido ni alineación adicional (RLHF/DPO), por lo que puede generar contenido inapropiado sin salvaguardas.
- Longitud de contexto no documentada en la model card; conviene consultar la del modelo base antes de usarlo en tareas de contexto largo.
- Repo pequeño (87 descargas, 1 like) y sin mantenimiento comunitario amplio: menor fiabilidad a largo plazo que un modelo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
