# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-5bit

## Resumen
Dory 2.0 4B es un modelo de generacion de texto en ingles desarrollado por NVIDIA Labs, distribuido originalmente en BF16 y aqui convertido a MLX en cuantizacion de 5 bits afines (group size 64) por la comunidad nativ-community para su ejecucion en Apple Silicon. El modelo emplea una arquitectura hibrida poco convencional: capas recurrentes Gated DeltaProduct combinadas con atencion grouped-query y activaciones ReLU al cuadrado, con un total de 4.120 millones de parametros.

La caracteristica tecnica mas distintiva es su mecanismo de "loops" recurrentes: el modelo puede ejecutar las mismas 24 capas compartidas entre una y cuatro veces por token, lo que permite intercambiar computo por calidad de forma dinamica. NVIDIA especifica una ventana de contexto de hasta 262.144 tokens, aunque la conversion MLX solo ha validado prompts cortos. La relevancia actual radica en que ofrece una via practica de ejecutar un modelo de 4B con contexto muy largo en hardware de consumo Apple sin depender de CUDA.

La ficha describe la version cuantizada a 5 bits publicada en Hugging Face, con pesos de 3,369 GB, licencia OpenMDW 1.1 heredada del modelo base y soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaProduct (recurrente) + grouped-query attention + ReLU al cuadrado |
| Parametros totales | 4,12 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; validacion local solo con prompts cortos |
| Tipos de cuantizacion | 5-bit affine, group size 64 (weight-only) |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW 1.1 (modelo base); implementacion MLX bajo MIT |
| Formato de pesos | MLX safetensors (3,369 GB en archivos de pesos) |

## Arquitectura y entrenamiento
El modelo combina capas recurrentes basadas en Gated DeltaProduct (GDP) con atencion grouped-query y activaciones ReLU al cuadrado. La innovacion principal es el controlador de bucles: 24 capas compartidas se ejecutan entre una y cuatro veces por token (cuatro por defecto), de modo que reducir el numero de loops disminuye el computo a costa de calidad. La cuantizacion de 5 bits afecta a embeddings de tokens, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward; en cambio, el controlador de bucles, adaptadores, actualizacion de estado, decaimiento GDP, proyecciones de puerta (`a_proj`, `b_proj`, `z_proj`), convoluciones, sesgos y pesos de normalizacion conservan su BF16 original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificacion especulativa; de hecho, indica que la implementacion MLX no soporta last-loop KV sharing ni decodificacion autoespeculativa.

## Capacidades
- Generacion de texto en ingles para razonamiento, programacion y respuesta a preguntas.
- Modo de razonamiento explicito mediante etiquetas think, activable con `enable_thinking=True`.
- Razonamiento multi-paso con control del numero de loops recurrentes (1 a 4) para ajustar coste y calidad.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Contexto largo de hasta 262.144 tokens segun especificacion de NVIDIA (no validado en la conversion MLX).
- Soporte de cuantizacion weight-only en 5 bits con group size 64.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes.

## Casos de uso
- Asistente conversacional local en Mac: el modelo se carga con MLX-VLM y responde en ingles con la plantilla de chat, aprovechando la ejecucion nativa en Apple Silicon sin GPU NVIDIA.
- Razonamiento con presupuesto de computo ajustable: para consultas simples se fija `n_recurrent_loops = 1` y se reduce el coste; para tareas complejas se mantienen los cuatro loops por defecto.
- Generacion de codigo en local: el modelo esta orientado a coding y puede integrarse en editores o scripts de desarrollo que corran sobre portatiles Apple.
- Preguntas y respuestas sobre documentos largos: la ventana teorica de 262.144 tokens permitiria procesar manuales extensos, aunque la precision en contexto largo no ha sido evaluada en esta conversion.
- Prototipado de investigacion sobre arquitecturas recurrentes hibridas: el codigo `dory2.py` incluido permite inspeccionar y experimentar con Gated DeltaProduct y el controlador de bucles.
- Despliegue en entornos sin CUDA: al estar en formato MLX, cubre escenarios donde no hay acceso a GPUs NVIDIA pero si a chips Apple M-series.
- Evaluacion comparativa de cuantizacion: util para medir el impacto de 5 bits frente al checkpoint BF16 original en tareas de geografia o aritmetica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas cubren funcionalidad basica (carga estricta, inferencia con y sin cache a uno y cuatro loops, y prompts cortos de geografia y aritmetica en modo greedy), pero que no se evaluo la precision en contexto largo ni el rendimiento en benchmarks.

## Requisitos de hardware
- VRAM/unified memory estimada: los archivos de pesos ocupan 3,369 GB, por lo que se necesita al menos ese espacio mas overhead de cache y estados recurrentes; no se especifica una cifra exacta de memoria total.
- GPU recomendadas: chips Apple Silicon (M-series) con MLX; no aplica a GPUs NVIDIA porque el formato es MLX, no CUDA.
- Cabe en Apple Silicon consumer (Mac con chip M-series) siempre que la memoria unificada supere con holgura los 3,4 GB de pesos.
- Opciones de despliegue: MLX-VLM 0.8.6 con MLX 0.33.0 y transformers 5.27.1; requiere `trust_remote_code=True` para importar `dory2.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que reducir `n_recurrent_loops` a 1 acelera la pasada unica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B 5-bit (MLX) | 4,12B | Hasta 262.144 tokens (segun NVIDIA) | OpenMDW 1.1 | Hugging Face, formato MLX |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 | 4,12B | Hasta 262.144 tokens (segun NVIDIA) | OpenMDW 1.1 | Hugging Face, BF16 |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La precision en contexto largo (hasta 262.144 tokens) no ha sido evaluada en esta conversion MLX; las pruebas locales usaron prompts cortos.
- La cuantizacion a 5 bits introduce perdida de precision frente al BF16 original, especialmente en tareas sensibles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`dory2.py`); conviene revisarlo antes de habilitarlo.
- La implementacion MLX no soporta last-loop KV sharing ni decodificacion autoespeculativa, lo que limita optimizaciones de rendimiento.
- MLX-VLM 0.8.6 puede registrar el aviso `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto carga igualmente.
- Al cambiar el numero de loops hay que usar una cache nueva para evitar estados inconsistentes.
- Riesgo de alucinacion no cuantificado; no hay datos de sesgos publicados.
- Licencia OpenMDW 1.1: conviene revisar sus terminos para uso comercial, ya que es una licencia "other" y no una licencia permisiva estandar.
- El modelo es una conversion de terceros (nativ-community), no una publicacion oficial de NVIDIA; la implementacion MLX se distribuye bajo MIT.

## Enlaces
- Hugging Face (version 5-bit MLX): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-5bit
- Modelo base BF16 en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision concreta del checkpoint base usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Sitio de Nativ (ejecucion en Mac): https://runnativ.ai/
- Licencia OpenMDW 1.1: incluida en el repositorio como `LICENSE`
- Licencia MIT de la implementacion MLX: incluida en el repositorio como `LICENSE-MLX`
