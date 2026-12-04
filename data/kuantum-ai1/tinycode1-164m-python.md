# Kuantum-ai1/TinyCode1-164M-Python

## Resumen

TinyCode1-164M-Python es un modelo de lenguaje especializado en autocompletado de codigo Python, desarrollado por Kuantum-ai1. Se trata de un ajuste fino del modelo base bigcode/tiny_starcoder_py, una arquitectura GPT-BigCode de 164 millones de parametros, entrenado sobre aproximadamente 15 millones de tokens de codigo Python en ingles procedentes del dataset codeparrot/codeparrot-clean. El modelo esta pensado para tareas de completado de codigo en entornos con recursos muy limitados.

El modelo resuelve el problema de disponer de un generador de codigo extremadamente ligero que pueda ejecutarse en hardware modesto, incluso en CPU o en GPUs de consumo con poca VRAM. Su tamano de 164M de parametros lo situa en la categoria de modelos pequenos, lo que permite despliegues rapidos y de bajo coste, a cambio de una calidad de generacion limitada. Se distribuye tanto en formato safetensors como en tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0), lo que facilita su uso con llama.cpp y herramientas derivadas.

Es relevante ahora como ejemplo de ajuste fino economico sobre un modelo base pequeno, entrenado con 2x NVIDIA T4 en precision mixta fp16. No obstante, los resultados de evaluacion publicados muestran que el ajuste fino no mejora al modelo base en HumanEval (9,15 % en ambos) y lo empeora ligeramente en MBPP (4,0 frente a 4,8), lo que conviene tener en cuenta al evaluar su utilidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BigCode (transformer decoder-only) |
| Parametros totales | 164.144.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con longitud de secuencia 1024) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; safetensors en fp16 |
| Idiomas soportados | ingles (en) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-BigCode, un transformer decoder-only con atencion multi-cabeza y positional embeddings aprendidos, heredada directamente de bigcode/tiny_starcoder_py. No incorpora mecanismos de mezcla de expertos, atencion lineal ni decodificacion especulativa; es una arquitectura densa convencional orientada a generacion autoregresiva de texto y codigo.

El ajuste fino se realizo sobre el dataset codeparrot/codeparrot-clean, restringido a archivos fuente Python en ingles, con un total de aproximadamente 15 millones de tokens en una sola pasada. El entrenamiento utilizo 2 GPUs NVIDIA T4 con paralelismo de datos (DDP), precision mixta fp16, longitud de secuencia de 1024 tokens, learning rate maximo de 5e-05 y un schedule coseno. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste supervisado de siguiente token sobre codigo.

## Capacidades

- Generacion y completado de codigo Python a partir de un prefijo (por ejemplo, una firma de funcion).
- Generacion de texto autoregresiva basica en ingles.
- Completado de funciones y fragmentos cortos de codigo (hasta 200 tokens nuevos en la evaluacion publicada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Autocompletado en editores de codigo ligeros: el modelo puede integrarse como backend de sugerencias en IDE o editores con recursos limitados, generando continuaciones cortas a partir de una firma o un fragmento de funcion Python, gracias a su bajo coste de inferencia.
- Prototipado rapido en entornos educativos: sirve para demostrar pipelines de generacion de codigo con transformers o llama.cpp sin necesidad de GPUs de gama alta, ya que cabe en hardware modesto.
- Pruebas de infraestructura de despliegue: util como modelo de sustitucion (smoke test) para validar pipelines de TGI, vLLM o llama.cpp antes de pasar a modelos mayores, dado su reducido tamano y su compatibilidad con text-generation-inference.
- Generacion de snippets en herramientas internas: para tareas de relleno de plantillas o generacion de esqueletos de funciones Python en scripts auxiliares, siempre con revision humana posterior.
- Experimentacion academica sobre ajuste fino: como punto de partida reproducible para estudiar el efecto del fine-tuning en modelos pequenos, dado que el autor publica la comparacion con el modelo base.
- Inferencia en CPU o dispositivos de borde: las cuantizaciones GGUF Q4 permiten ejecutar el modelo en portatiles o sistemas sin GPU para tareas de completado de baja exigencia.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, pass@1 (%), mismo harness para todos los modelos (maximo 200 tokens nuevos, timeout de 10 segundos por programa). HumanEval con prompts estandar; MBPP (500 problemas de test) en zero-shot con prompt estilo docstring que incluye la tarea y el primer test, por lo que no es directamente comparable con cifras few-shot de otras publicaciones.

| Modelo | Parametros | HumanEval | MBPP |
|---|---|---|---|
| Base: bigcode/tiny_starcoder_py | 164M | 9,15 | 4,8 |
| Kuantum-ai1/TinyCode1-164M-Python | 164M | 9,15 | 4,0 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,33 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en Q8_0: en torno a 0,2 GB; en Q4_K_M y Q4_0: por debajo de 0,15 GB.
- GPU recomendadas: cualquier GPU moderna, incluidas NVIDIA T4, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe holgadamente en GPU de consumo e incluso en CPU; puede ejecutarse en portatiles sin GPU dedicada con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp y derivados compatibles con GGUF (Ollama, entre otros); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode1-164M-Python | 164M | no disponible | 9,15 | 4,0 | bigcode-openrail-m | Hugging Face (safetensors, GGUF) |
| bigcode/tiny_starcoder_py | 164M | no disponible | 9,15 | 4,8 | bigcode-openrail-m | Hugging Face |
| bigcode/starcoder2-3b | 3B | no disponible | no disponible | no disponible | bigcode-openrail-m | Hugging Face |
| Qwen2.5-Coder-1.5B | 1,5B | no disponible | no disponible | no disponible | Apache 2.0 (segun el modelo original) | Hugging Face |

Los datos de HumanEval y MBPP de las alternativas no se han incluido porque no estaban en la informacion proporcionada; la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo muy pequeno (164M de parametros): comete errores frecuentes y el propio autor advierte que no debe usarse como codigo de produccion sin revision.
- El ajuste fino no mejora al modelo base en HumanEval y empeora ligeramente en MBPP (4,0 frente a 4,8), lo que sugiere un beneficio marginal o nulo del entrenamiento realizado.
- Riesgo elevado de alucinacion y de generar codigo sintacticamente valido pero funcionalmente incorrecto.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta especificada; el entrenamiento uso secuencias de 1024 tokens, lo que limita el contexto efectivo previsible.
- Licencia bigcode-openrail-m: permite uso comercial pero con condiciones (aceptacion de terminos, restricciones de uso aceptable y obligaciones de atribucion); conviene revisar el texto completo antes de desplegar en produccion.
- No se documentan sesgos especificos, pero al entrenarse sobre codigo publico de GitHub puede heredar sesgos y practicas del corpus.
- Los resultados de MBPP no son comparables con cifras few-shot de otras publicaciones por el formato de prompt zero-shot empleado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1-164M-Python
- Modelo base: https://huggingface.co/bigcode/tiny_starcoder_py
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Licencia bigcode-openrail-m: no disponible en la informacion proporcionada (referenciada en la model card)
