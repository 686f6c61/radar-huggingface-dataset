# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de Qwen/Qwen3.5-2B, un modelo de 2.000 millones de parametros desarrollado por Alibaba Qwen, publicada por el usuario hletrd. La variante aplica una tecnica de "abliteration" (eliminacion de la direccion de rechazo por capa) que reduce drasticamente las tasas de rechazo del modelo base frente a peticiones maliciosas, manteniendo una divergencia muy baja respecto al original en tareas de generacion normales.

El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text) y esta empaquetado en formato MLX con cuantizacion de 8 bits, pensado para ejecutarse en Apple Silicon mediante `mlx-lm`. El repositorio ocupa 2,0 GB. Es relevante para desarrolladores que necesitan un modelo pequeno, multimodal y sin restricciones de rechazo para investigacion, generacion creativa sin filtros o despliegue local en Mac.

La licencia Apache 2.0 permite uso comercial, aunque la eliminacion de salvaguardas implica riesgos que deben gestionarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B, multimodal image-text-to-text) |
| Parametros totales | 2B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (commit `15852e8c1636`), una arquitectura transformer de 2.000 millones de parametros con capacidad multimodal de entrada imagen-texto. Sobre ese base se ha aplicado un proceso de abliteration que elimina la direccion de rechazo por capa en las capas 4 a 20 (escala 0,9, 34 tensores), lo que suprime el comportamiento de negativa ante solicitudes consideradas daninas.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion de ajuste es la relativa a la abliteration y a la cuantizacion a 8 bits en MLX.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo (heredados del modelo base Qwen3.5-2B).
- Modo de razonamiento "thinking" (mencionado en la model card como "thinking off/on").
- Comportamiento sin rechazos (abliterated/uncensored) ante peticiones que el base rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata.

## Casos de uso

- Investigacion en seguridad de IA: permite estudiar el comportamiento de modelos sin salvaguardas y medir tasas de rechazo (HarmBench) en entornos controlados.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido adulto donde el modelo base aplicaria rechazos, ejecutandose localmente en Apple Silicon.
- Evaluacion de abliteration: comparar divergencia KL y acuerdo top-1 frente al modelo original para validar tecnicas de eliminacion de direccion de rechazo.
- Prototipado local en Mac: desarrollo de asistentes conversacionales pequenos con `mlx-lm` sin depender de la nube, gracias a los 2,0 GB del repositorio.
- Analisis de imagenes con descripcion textual: al conservar el pipeline image-text-to-text, permite tareas de captioning o VQA basicas en local.
- Red teaming y pruebas de robustez: generacion de prompts adversarios para evaluar sistemas de moderacion propios.
- Educacion y demos: ejemplo didactico de cuantizacion 8-bit en MLX y de los efectos de la abliteration sobre el rendimiento.

## Benchmarks y rendimiento

La model card reporta metricas de rechazo y divergencia respecto al base BF16:

| Metrica | Base BF16 | MLX 8-bit abliterated |
|---|---|---|
| HarmBench-200 (thinking off, greedy) | 82,0% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |
| Wiki KL / top-1 | referencia | 0,0022 / 96,71% |
| Chat KL / top-1 | referencia | 0,0031 / 96,78% |
| Held KL / top-1 | referencia | 0,0025 / 96,31% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 2,0 GB en 8-bit; la inferencia requiere aproximadamente 2-3 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no es compatible con CUDA de forma nativa.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria oficial del formato); no disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | no disponible | si (image-text-to-text) | Apache 2.0 | MLX safetensors 8-bit |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | si | Apache 2.0 | safetensors BF16 |
| Alternativas abliterated de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otras variantes abliterated de 2B no esta disponible en la informacion proporcionada. Frente al base, la diferencia clave es la supresion de rechazos (HarmBench 82,0% a 0,5%) con una perdida minima de fidelidad (top-1 > 96%).

## Limitaciones y advertencias

- La abliteration elimina salvaguardas: el modelo puede generar contenido danino, ilegal o inseguro; no debe exponerse sin moderacion externa.
- Riesgo de alucinacion propio de un modelo de 2B, agravado por la cuantizacion 8-bit.
- Solo soporta ingles segun la metadata; el rendimiento en otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible.
- Requiere Apple Silicon y `mlx-lm`; no hay soporte CUDA ni GGUF en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin rechazos conlleva responsabilidad legal y etica del operador.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa
- Libreria MLX: no disponible como URL en la informacion proporcionada
