# mohitsaijith/Astron-Helium

## Resumen
Astron-Helium es un asistente de razonamiento multimodal de aproximadamente 4.000 millones de parametros, publicado por el autor mohitsaijith (referido en la model card como Anthracite Research Labs). Se construye mediante un ajuste fino LoRA de profundidad completa sobre google/gemma-3-4b-it, el modelo de Google.

El modelo resuelve el problema de obtener trazas de razonamiento inspeccionables y consistentes en un tamano pequeno: emite una deliberacion breve antes de cada respuesta, comportamiento entrenado y no inducido por prompt. Ademas, el adaptador cubre tambien las capas de atencion del torre de vision de Gemma 3, de modo que el estilo de razonamiento se traslada a entradas de imagen de forma emergente.

El repositorio incluye tres artefactos: el adaptador LoRA original (~262 MB), un GGUF en F16 (~7,8 GB) y un GGUF Q4_K_M (~2,5 GB) pensado para portatiles. En el momento de la consulta acumula 91 descargas y 0 likes, con fecha de creacion el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 3 (vision + texto), con adaptador LoRA/PEFT sobre google/gemma-3-4b-it |
| Parametros totales | ~4.000 millones en el modelo base; adaptador LoRA ~262 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencia maxima de 3.072 tokens) |
| Tipos de cuantizacion | LoRA sin cuantizar (fp32), base 4-bit NF4, GGUF F16 y GGUF Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (F16 y Q4_K_M) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-3-4b-it, un transformer multimodal que combina un decodificador de texto con un torre de vision. Sobre esa base se aplica un LoRA con rango 32, alpha 64 y dropout 0,05, orientado a las proyecciones q/k/v/o y gate/up/down del modelo completo, incluidas las capas de atencion del torre de vision. El entrenamiento se hizo con base cuantizada en 4 bits NF4, computo en fp16 y pesos LoRA en fp32, en una unica GPU NVIDIA T4 de 16 GB, durante 1 epoca y con longitud maxima de secuencia de 3.072 tokens.

Los datos consisten en aproximadamente 5.000 trazas de razonamiento depuradas mas 500 trazas de identidad integradas. El objetivo es SFT enmascarado sobre tokens de asistente, con formato de "pensar y luego responder". La traza de razonamiento se eligio como comportamiento aprendido y no como truco de prompt. El traslado de ese estilo a entradas de imagen se presenta como una capacidad emergente del adaptador compartido, no como un entrenamiento de vision separado.

## Capacidades
- Generacion de texto en formato conversacional con trazas de razonamiento previas a la respuesta (etiquetas think).
- Razonamiento basico en matematicas, codigo y tareas creativas de uso cotidiano.
- Entrada multimodal de imagen y texto a traves de la ruta de Transformers (modelo base + LoRA); los GGUF exportados son solo de texto.
- Razonamiento sobre imagenes de caracter cualitativo: describir el contenido y deliberar en el mismo formato de pensar y luego responder.
- Conversaciones multiturno con plantilla de chat nativa, manteniendo contexto entre turnos y con una nueva traza de razonamiento por turno.
- Identidad estable: el modelo se identifica como Astron, de Anthracite, sin desviar la conversacion.
- Compatibilidad con Transformers, PEFT, llama.cpp, LM Studio y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso avanzado: no disponible en la informacion proporcionada.

## Casos de uso
- Prototipado rapido de asistentes conversacionales en portatil: el GGUF Q4_K_M (~2,5 GB) permite ejecutar un asistente con identidad definida en CPU o en una GPU pequena con llama.cpp, Ollama o LM Studio.
- Analisis asistido de imagenes en local: usando la ruta de Transformers con el adaptador LoRA, se puede subir una imagen y pedir una descripcion razonada y una interpretacion en lenguaje natural.
- Tutorizacion de tareas cotidianas de matematicas y programacion: las trazas de razonamiento previas permiten al usuario inspeccionar el paso a paso antes de la respuesta final.
- Generacion de borradores con razonamiento visible para revisiones humanas: el formato de traza explicita resulta util en flujos donde un revisor quiere comprobar el razonamiento intermedio.
- Integracion como backend de chat en aplicaciones web o movilidad: el tamano de 4B y la cuantizacion Q4_K_M facilitan despliegues con recursos limitados, ajustando temperatura a 0,7 y top_p a 0,9 segun la model card.
- Evaluacion e investigacion de LoRA de profundidad completa: el adaptador de ~262 MB se puede cargar sobre gemma-3-4b-it con PEFT para estudiar la transferencia del estilo de razonamiento al torre de vision.
- Experimentos de identidad y personalidad en modelos pequenos: las 500 trazas de identidad integradas permiten reproducir un asistente con nombre y afiliacion estables sin post-procesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el modelo rinde "fuerte para su tamano" segun el autor y que el razonamiento sobre vision no se ha evaluado con benchmarks estandar de vision.

## Requisitos de hardware
- Inferencia via GGUF Q4_K_M (~2,5 GB): cabe en equipos de consumo con 4 GB o mas de memoria o VRAM; ejecutable en CPU.
- Inferencia via GGUF F16 (~7,8 GB): requiere alrededor de 8-10 GB de VRAM o memoria para contexto adicional; adecuado para GPUs de consumo tipo RTX 3070/4070 o superiores.
- Ruta Transformers + LoRA con base en 4-bit NF4: segun la model card, el entrenamiento se valido en una NVIDIA T4 de 16 GB, por lo que la inferencia cabe en GPUs con 8-16 GB (RTX 3060/4060/4090, T4, A10, L4).
- Ruta Transformers + LoRA en fp16 sin cuantizar: no disponible informacion concreta; el modelo base completo en fp16 ronda los 8 GB, por lo que conviene al menos 10-12 GB de VRAM.
- GPUs de datacenter recomendadas (A100, H100): compatibles pero sobredimensionadas para 4B; utiles si se necesita throughput elevado con vLLM.
- Opciones de despliegue: Transformers + PEFT, llama.cpp, LM Studio y Ollama con el GGUF; vLLM y TGI no estan documentados en la informacion disponible para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astron-Helium (este modelo) | ~4B (base Gemma 3 4B + LoRA) | no disponible (entrenado a 3.072) | Si (imagen + texto en Transformers; GGUF solo texto) | Apache 2.0 | Hugging Face, GGUF |
| google/gemma-3-4b-it | ~4B | no disponible | Si | Gemma Terms of Use | Hugging Face |
| Qwen2.5-VL-3B (referencia de tamano similar) | ~3B | no disponible | Si | Apache 2.0 (segun publicacion del autor) | Hugging Face |
| Llama 3.2 3B Instruct (referencia solo texto) | ~3B | no disponible | No | Llama Community License | Hugging Face |

Nota: las filas de modelos de referencia se incluyen solo a efectos de categoria (modelos de 3-4B); los datos concretos de contexto debian consultarse en las fichas oficiales, no en la informacion proporcionada.

## Limitaciones y advertencias
- Escala 4B: el propio autor advierte de que no es un sustituto de modelos frontera para matematicas complejas ni planificacion de largo horizonte.
- Razonamiento sobre vision emergente y cualitativo, sin evaluacion con benchmarks estandar de vision.
- Los GGUF exportados son solo de texto; para imagenes hay que usar la ruta de Transformers con el adaptador LoRA.
- Las trazas de razonamiento son deliberaciones breves, no cadenas de prueba verificadas; deben tomarse como contexto util y no como verdad.
- Sesgos conocidos: no disponible informacion especifica; al derivar de Gemma 3 hereda las limitaciones y sesgos de ese modelo base.
- Idiomas soportados: no disponibles; la model card esta en ingles y no detalla cobertura multilingue.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero al estar construido sobre google/gemma-3-4b-it conviene revisar tambien los terminos de uso de Gemma 3 para uso comercial.
- Repositorio con muy poca traccion (91 descargas, 0 likes en el momento de la consulta) y publicacion reciente (diciembre de 2026); usar en produccion exige evaluacion propia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mohitsaijith/Astron-Helium
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este modelo.
