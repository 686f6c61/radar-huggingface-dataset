# deryana/ruriru-qwen2.5-3b-lora

## Resumen

Ruriru Companion Qwen2.5-3B LoRA es un adaptador PEFT de tipo LoRA desarrollado por Deryana (usuario de Hugging Face y GitHub) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su objetivo es adaptar el registro del modelo base hacia un tono conversacional, coloquial y desenfadado en indonesio, ingles y japones (con registro tameguchi, es decir, japones informal sin formas de cortesia), en lugar del estilo formal habitual de un asistente. Nace como componente linguistico del proyecto de codigo abierto Ruriru Companion, una mascota virtual de escritorio con overlay Live2D.

El adaptador es deliberadamente ligero: LoRA con rango 8, alpha 16, dropout 0.05 y modulos objetivo limitados a q_proj y v_proj. Se entreno sobre un conjunto de datos muy reducido (58 muestras) durante 2 epocas con una longitud maxima de secuencia de 256 tokens, lo que lo situa en la categoria de experimento v1 mas que en la de un modelo de produccion.

Su relevancia es acotada pero clara: demuestra como un adaptador de bajo coste puede reorientar el estilo pragmatico de un modelo de 3B parametros para un caso de uso muy concreto (dialogo de companero de escritorio), y sirve como referencia para quien quiera replicar el enfoque con su propio corpus de jerga o personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrenamiento; la ventana del modelo base Qwen2.5-3B-Instruct no se detalla en la informacion disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5, pero no se documentan aqui) |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | MIT para el adaptador; el modelo base Qwen2.5-3B-Instruct esta sujeto a Qwen Research License (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. La configuracion LoRA es conservadora: r=8, lora_alpha=16, lora_dropout=0.05, con modulos objetivo q_proj y v_proj exclusivamente, lo que limita tanto el numero de parametros entrenables como la capacidad de reorientar el comportamiento mas alla del estilo superficial.

El entrenamiento uso un corpus propio compuesto por un lexico multilingue de jerga informal (casual_slang_multilingual_v2.json) y ejemplos SFT conversacionales (casual_slang_sft_starter.jsonl), con un total de 58 muestras. Se realizaron 2 epocas (58 pasos) con learning rate 2e-4 y longitud maxima de 256 tokens. La perdida descendio de 4,98 a 2,23 tras la primera epoca y a 1,83 al final de la segunda. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es SFT puro sobre un dataset minimo.

## Capacidades

- Generacion de texto conversacional con registro coloquial en indonesio, ingles y japones informal (tameguchi).
- Adaptacion de estilo: reformula respuestas hacia un tono natural y desenfadado en lugar de formula de atencion al cliente.
- Dialogo multi-turno dentro del formato de chat de Qwen2.5 (apply_chat_template), aunque limitado por la longitud de contexto practica.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct: razonamiento basico, generacion de codigo y matematicas elementales, si bien el adaptador no las refuerza y puede degradarlas ligeramente al priorizar el estilo.
- Soporte de system prompt y configuracion de persona, recomendado explicitamente por el autor para obtener respuestas coherentes.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Companero de escritorio Live2D: es el caso de uso original; el adaptador alimenta los dialogos de la mascota virtual Ruriru Companion, donde el tono informal y las respuestas breves encajan con interacciones cortas y frecuentes.
- Prototipado de personajes conversacionales: permite experimentar con una persona concreta (jerga indonesia, japones tameguchi) sin entrenar un modelo desde cero, usando el system prompt para fijar la personalidad.
- Aplicaciones de chat para publico joven en Indonesia: respuestas con registro coloquial adaptado a como se habla realmente en redes y mensajeria, en lugar de un tono corporativo.
- Practica de japones informal: util para quien quiera ver ejemplos de tameguchi generado en contexto, con la advertencia de que el corpus de entrenamiento es minimo y la calidad puede ser irregular.
- Base para iteraciones de fine-tuning: el adaptador sirve como punto de partida (v1) para quien quiera ampliar el dataset de jerga y reentrenar con mas muestras y mayor rango LoRA.
- Demostracion educativa de PEFT: ejemplo reproducible de como un LoRA de rango 8 y 58 muestras modifica el registro de un modelo de 3B, util en talleres o articulos sobre ajuste eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la progresion de la perdida de entrenamiento (4,98 → 2,23 → 1,83), que no constituye una evaluacion de capacidades.

## Requisitos de hardware

- El adaptador en si ocupa practicamente nada (repo de 0,0 GB); el coste esta en el modelo base Qwen2.5-3B-Instruct.
- VRAM estimada para el base en fp16: en torno a 6-7 GB, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits (GGUF Q4): alrededor de 2-2,5 GB.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB en fp16; en 4 bits puede ejecutarse en GPUs de 4-6 GB.
- GPU de datacenter: A100, H100 y L40S sobradas para inferencia; utiles si se sirven varias instancias.
- Despliegue: transformers + peft (via oficial documentada por el autor); el adaptador puede fusionarse con el base y exportarse para vLLM, TGI, llama.cpp u Ollama, aunque estas rutas no estan documentadas por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un 3B en fp16 sobre GPU consumer cabe esperar decenas de tokens por segundo, pero no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruriru Qwen2.5-3B LoRA | 3B (base) + LoRA r=8 | 256 tokens de entrenamiento | Dialogo coloquial id/en/ja | MIT adaptador; base Qwen Research (no comercial) | Hugging Face, 36 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en esta ficha | Asistente generalista | Qwen Research License (no comercial) | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen2.5-3B | 3B (base) + LoRA | variable | Personajes, dominios concretos | variable segun autor | Hugging Face |

La comparativa con alternativas equivalentes de personaje o jerga no esta disponible con datos verificables; el adaptador se distingue principalmente por su caracter experimental y su integracion con un proyecto de escritorio concreto.

## Limitaciones y advertencias

- Dataset de entrenamiento minimo (58 muestras, 2 epocas, 256 tokens de secuencia): el autor lo describe como v1 experimental y recomienda usar siempre un system prompt claro para obtener respuestas coherentes.
- Riesgo elevado de alucinacion y de respuestas fuera de personaje, especialmente en conversaciones largas o temas ajenos al corpus de jerga.
- Sesgo linguistico: el ajuste esta orientado a indonesio, ingles y japones informal; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea el del modelo base sin adaptar.
- Licencia del modelo base: Qwen2.5-3B-Instruct se distribuye bajo Qwen Research License, no comercial; el aviso del autor restringe ademas el uso a fines personales, educativos y de investigacion no comercial, y prohibe vender o monetizar salidas derivadas.
- El adaptador MIT no elimina las restricciones del base; para uso comercial habria que revisar la licencia de Qwen y contactar con el autor.
- Posible degradacion de capacidades del base (codigo, matematicas, instrucciones complejas) al haberse entrenado solo modulos q_proj y v_proj con un corpus de estilo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al base ni frente a alternativas.
- El proyecto Ruriru Companion incluye personajes y recursos graficos (Live2D) cuyos derechos pertenecen a sus titulares; el adaptador no concede licencia sobre ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deryana/ruriru-qwen2.5-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del proyecto Ruriru Companion: https://github.com/deriana/dekstop-pet-ai
- Perfil del autor en Hugging Face: https://huggingface.co/deryana
- Perfil del autor en GitHub: https://github.com/deriana
