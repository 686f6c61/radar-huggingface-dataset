# masoodd/qwen3-8b-roman-urdu-translit

## Resumen

masoodd/qwen3-8b-roman-urdu-translit es un adaptador LoRA (QLoRA) sobre Qwen/Qwen3-8B-Base especializado en transliterar texto en roman urdu (urdu escrito con alfabeto latino, por ejemplo "kya aap kal aa sakte hain?") a escritura urdu (کیا آپ کل آ سکتے ہیں؟). Lo desarrolla Masood Ahmed y se publica bajo licencia Apache 2.0, con un repositorio de solo 0,2 GB porque unicamente contiene los pesos del adaptador, no el modelo base completo.

El modelo resuelve un problema concreto y poco cubierto: la mayoria de hablantes de urdu escriben en linea en roman urdu, pero los corpus formales, la documentacion y muchos sistemas de TTS o busqueda requieren escritura urdu nativa. Este adaptador convierte entre ambas representaciones con un 3,6 % de tasa de error por caracter (CER) y un 10,2 % de tasa de error por palabra (WER) sobre 300 frases held-out del benchmark Dakshina, quedando a unos dos puntos porcentuales de modelos frontera propietarios y por delante de todos los modelos abiertos evaluados hasta 20B parametros.

Es relevante por su eficiencia: se entreno con QLoRA en 68 minutos sobre una unica GPU de 16 GB (RTX 4070 Ti SUPER), lo que demuestra que tareas de transliteracion de alta calidad pueden abordarse con recursos de consumo. El modelo hereda la arquitectura y la ventana de contexto del Qwen3-8B-Base subyacente, aunque el autor solo documenta y evalua su uso para la tarea de transliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B-Base) |
| Tipos de cuantizacion | Base cargable en 4-bit (BitsAndBytes, load_in_4bit) para GPU de 16 GB; bfloat16 en el ejemplo de uso |
| Idiomas soportados | ur (roman urdu y urdu en escritura arabe-persa) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-8B-Base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B-Base, un transformer decoder-only de 8B parametros. El entrenamiento uso QLoRA con el base cuantizado a 4-bit, LoRA de rango r=32, alpha=64, dropout 0,05 y adaptadores en todas las proyecciones de atencion y MLP. Se entrenaron 2 epocas con batch efectivo de 16 (8 x 2 de acumulacion) y learning rate 1,5e-4, durante 68 minutos en una RTX 4070 Ti SUPER de 16 GB.

Los datos de entrenamiento combinan el split de entrenamiento de Dakshina en urdu con pseudo-frases generadas por alineamiento a nivel de palabra (script make_lex_train.py); las frases de evaluacion se mantuvieron fuera del entrenamiento. No se documenta en la informacion disponible el uso de RLHF, DPO ni un recuento total de tokens de entrenamiento. La innovacion principal no es arquitectonica sino de eficiencia y evaluacion: un adaptador pequeno que iguala o supera a modelos abiertos mucho mayores en una tarea linguistica especifica, con un benchmark reproducible publicado junto al modelo.

## Capacidades

- Transliteracion de roman urdu a escritura urdu (tarea principal y unica documentada).
- Generacion de texto en urdu, heredada del modelo base Qwen3-8B.
- Manejo de frases de estilo enciclopedico (Wikipedia) con alta fidelidad: 37 % de frases exactamente correctas.
- Capacidad multilingue limitada al par roman urdu / urdu; no se documentan otras lenguas.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico para este adaptador.
- No se documentan modos de razonamiento extendido (thinking mode), vision ni audio.
- Uso mediante plantilla de chat del tokenizador de Qwen3 con instruccion explicita de conversion.

## Casos de uso

- Normalizacion de corpus: convertir grandes volumenes de texto en roman urdu (redes sociales, foros, transcripciones) a escritura urdu para indexacion, busqueda o entrenamiento de otros modelos.
- Pipelines de TTS en urdu: los motores de sintesis de voz suelen requerir escritura urdu nativa; este adaptador actua como paso previo de transliteracion con bajo CER.
- Localizacion de contenidos: convertir mensajes de producto, notificaciones o documentacion escritos informalmente en roman urdu a urdu formal para publicacion.
- Procesamiento de lenguaje natural en urdu: preprocesar entradas de usuarios antes de pasarlas a modelos de analisis de sentimiento o clasificacion entrenados en escritura urdu.
- Investigacion linguistica: generar pares roman urdu / urdu de forma automatica para estudiar variacion ortografica y fonetica.
- Despliegue en hardware de consumo: al requerir solo un adaptador de 0,2 GB y poder cargar el base en 4-bit, es viable en estaciones de trabajo con una GPU de 16 GB para tareas por lotes.
- Prototipado rapido: fine-tuning reproducible en menos de 70 minutos sobre una sola GPU sirve de plantilla para adaptar el mismo esquema a otras lenguas con escritura no latina.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 300 frases held-out de Dakshina (intervalos bootstrap del 95 % entre corchetes). Datos no verificados de forma independiente.

| Sistema | Error por caracter | Error por palabra | Frases exactas |
|---|---|---|---|
| Claude Fable 5.2 (claude.ai) | 1,4 % [1,2; 1,7] | 6,0 % | 55 % |
| GPT-6 (ChatGPT, thinking medio) | 1,6 % [1,3; 1,9] | 6,7 % | 50 % |
| Este modelo (Qwen3-8B + QLoRA) | 3,6 % [3,0; 4,2] | 10,2 % | 37 % |
| Qwen2.5-1.5B + QLoRA (version pequena) | 4,7 % [4,1; 5,4] | 12,8 % | 25 % |
| m2m100 418M (modelo de Butt et al., 2025) | 7,3 % [6,4; 8,3] | 19,2 % | 14 % |
| gpt-oss 20B | 9,8 % [8,2; 11,6] | 21,3 % | 11 % |
| Qwen3 14B | 9,9 % [8,7; 11,3] | 22,4 % | 9 % |
| Llama 3.1 8B Instruct | 12,5 % [11,0; 14,0] | 25,8 % | 6 % |

Los errores residuales se concentran en letras que el roman urdu no distingue: swad frente a seen, la retrofleja ṭe frente a te y el hamza sobre yeh.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB con el base en 4-bit (BitsAndBytes); en bfloat16 el base de 8B requiere del orden de 16-18 GB solo para pesos, mas activaciones.
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB (la usada en el entrenamiento), RTX 4090, A100, H100; cualquier GPU con 16 GB o mas para inferencia en 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 16 GB o superiores.
- Opciones de despliegue: transformers con PEFT y BitsAndBytes (documentado); no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | CER (Dakshina) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B + QLoRA) | 8B + LoRA | Adaptador especializado | 3,6 % | apache-2.0 | Hugging Face |
| masoodd/qwen2.5-1.5b-roman-urdu-translit | 1,5B + LoRA | Adaptador especializado | 4,7 % | no disponible | Hugging Face |
| m2m100 418M (Butt et al., 2025) | 418M | Traduccion multilingue ajustada | 7,3 % | no disponible | no disponible |
| Qwen3 14B | 14B | Modelo general sin ajuste | 9,9 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Evaluado sobre frases de estilo Wikipedia; el roman urdu coloquial con abreviaturas y mezcla de ingles es mas dificil y no se cuantifica en la informacion disponible.
- Persisten errores sistematicos en letras que el roman urdu no distingue (swad/seen, ṭe/te, hamza), lo que limita la precision en textos donde la ortografia original importa.
- Los resultados de los modelos frontera se obtuvieron a traves de sus aplicaciones de chat, no de APIs, lo que introduce incertidumbre en la comparacion.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El adaptador no incluye el modelo base: es necesario descargar Qwen/Qwen3-8B-Base por separado y respetar su licencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso para este adaptador; no debe asumirse que las conserva tras el ajuste.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del benchmark Dakshina.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base y de los datos de Dakshina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masoodd/qwen3-8b-roman-urdu-translit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24719559
- Codigo: https://github.com/masooddahmedd/roman-urdu-leaderboard
- Leaderboard (Space): https://huggingface.co/spaces/masoodd/roman-urdu-leaderboard
- Version pequena: https://huggingface.co/masoodd/qwen2.5-1.5b-roman-urdu-translit
- Dataset de evaluacion: https://huggingface.co/datasets/masoodd/roman-urdu-bench
