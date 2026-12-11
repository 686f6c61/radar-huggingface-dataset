# Appleblue17/llama2-7b-backward-lora-hw3

## Resumen

`Appleblue17/llama2-7b-backward-lora-hw3` es un adaptador LoRA entrenado sobre `meta-llama/Llama-2-7b-chat-hf` para la tarea inversa de *instruction backtranslation*: dado un texto de respuesta, generar la instrucción que lo responde. Forma parte de la reproducción del trabajo *Self-Alignment with Instruction Backtranslation* (arXiv:2308.06259) realizada como ejercicio academico (NLP HW3) por el usuario Appleblue17.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Llama-2-7b-chat y aplicar los pesos LoRA encima mediante la libreria PEFT. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, con rango r=16, alpha=32 y modulos objetivo todas las capas lineales del transformer.

Su relevancia es limitada y de caracter didactico: se trata de un artefacto de investigacion sin pipeline declarado, sin licencia especificada, sin idiomas declarados y sin descargas ni interacciones en Hugging Face en el momento de la consulta. No debe considerarse un modelo listo para produccion, sino un componente intermedio dentro de un pipeline de autoalineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Llama-2-7b-chat |
| Parametros totales | No disponible (el adaptador LoRA con r=16 sobre todas las lineas de un modelo de 7B es del orden de decenas de millones; cifra exacta no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Llama-2-7b-chat, 4096 tokens, aunque el autor no lo especifica) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (no declarados; el modelo base esta orientado principalmente al ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-2-7b-chat, un transformer decoder-only de 7 mil millones de parametros con atencion causal estandar y normalizacion RMSNorm. La configuracion LoRA declarada es r=16, alpha=32 y modulos objetivo todas las capas lineales, lo que implica adaptar las proyecciones de atencion (q, k, v, o) y de las MLP (gate, up, down) del modelo base.

El entrenamiento sigue el esquema de *instruction backtranslation* de Li et al. (2023): el modelo se entrena para, dada una respuesta, generar la instruccion correspondiente. La model card indica explicitamente que la perdida se calcula solo sobre los tokens de la respuesta, no sobre los de la instruccion generada. No se especifican el numero de ejemplos de entrenamiento, la composicion del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas adicionales de RLHF o DPO. No hay informacion sobre innovaciones tecnicas propias mas alla de la reproduccion del paper de referencia.

## Capacidades

- Generacion inversa de instrucciones: dada una respuesta textual, produce una instruccion plausible que la justifique.
- Generacion de texto en ingles heredada del modelo base Llama-2-7b-chat.
- Capacidad de seguir instrucciones del modelo base (Llama-2-7b-chat esta afinado para dialogo).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas; el modelo base esta predominantemente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de datasets sinteticos de instrucciones: el adaptador se puede usar para crear pares (instruccion, respuesta) a partir de corpus de texto no etiquetado, alimentando despues un pipeline de fine-tuning supervisado.
- Reproduccion de experimentos academicos: util para validar el metodo de instruction backtranslation sobre Llama-2-7b-chat en entornos docentes o de investigacion.
- Aumento de datos para ajuste de modelos: generar instrucciones candidatas a partir de respuestas de alta calidad ya existentes en un corpus propio.
- Estudio de autoalineamiento: analizar como un modelo base puede generar sus propios datos de entrenamiento en la direccion inversa (respuesta a instruccion).
- Construccion de pipelines de destilacion de datos: combinar este adaptador con un modelo generador de respuestas para crear pares sinteticos a mayor escala.
- Investigacion sobre sesgos en instrucciones generadas: comparar la distribucion de instrucciones generadas por el adaptador con instrucciones humanas para detectar sesgos sistematicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador por si solo ocupa 0,2 GB, pero requiere cargar el modelo base Llama-2-7b-chat. En fp16 son aproximadamente 14 GB de VRAM; en 8 bits, unos 7-8 GB; en 4 bits (por ejemplo con bitsandbytes), en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090 o RTX 4080 para cuantizacion en 8 bits.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4080, RTX 4090 y tarjetas con 12-16 GB usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); compatible con vLLM y TGI fusionando el adaptador al modelo base; llama.cpp y Ollama requieren conversion previa del adaptador a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Appleblue17/llama2-7b-backward-lora-hw3 | Adaptador LoRA sobre 7B | No disponible (base 4096) | Respuesta a instruccion | No disponible | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Chat general | Llama 2 Community License | Hugging Face, Meta |
| Humpback (Instruction Backtranslation, Li et al. 2023) | 7B y 65B | No disponible | Respuesta a instruccion y autoalineamiento | No disponible en la informacion proporcionada | Publicado en el paper de referencia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el modelo base Llama-2-7b-chat no es funcional.
- Sin licencia declarada: no se puede asumir uso comercial permitido. Ademas, hereda las restricciones de la Llama 2 Community License del modelo base.
- Entrenado como ejercicio academico (NLP HW3): no hay evidencia de validacion en produccion ni de evaluacion sistematica.
- Sin pipeline declarado, sin idiomas declarados y sin descargas: senales de que no ha sido revisado por la comunidad.
- Riesgo de alucinacion en las instrucciones generadas, especialmente si la respuesta de entrada es ambigua o muy generica.
- Sesgos heredados del modelo base Llama-2-7b-chat, incluyendo sesgos de genero, raza y culturales propios del corpus de entrenamiento original.
- La perdida se calcula solo sobre los tokens de respuesta, lo que puede producir instrucciones poco naturales o repetitivas si el modelo base no esta bien alineado con la tarea inversa.
- No recomendado para uso en produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Appleblue17/llama2-7b-backward-lora-hw3
- Paper de referencia (Self-Alignment with Instruction Backtranslation): https://arxiv.org/abs/2308.06259
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Libreria PEFT: https://github.com/huggingface/peft
