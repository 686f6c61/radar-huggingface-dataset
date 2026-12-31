# litert-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B

## Resumen
Nemotron 3.5 Lightning 30B-A3B es un modelo de lenguaje de propósito general para razonamiento y conversación desarrollado por NVIDIA, distribuido en este repositorio por la comunidad litert-community como una conversión cuantizada para LiteRT-LM, el entorno de ejecución de Google para modelos de lenguaje en dispositivo. El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`; la versión publicada aquí es un artefacto `.litertlm` de 20,6 GB con pesos mixtos INT4 (4 y 8 bits), pensado para ejecutarse en CPU Linux y en GPU de Apple Silicon.

El interés de esta ficha radica en que ofrece un modelo Mixture-of-Experts de 30.000 millones de parámetros con solo 3.000 millones activos en un formato listo para inferencia local en equipos de sobremesa: los autores reportan 111,4 tokens por segundo de generación en un Apple M5 Max con 20,9 GB de memoria. No obstante, la conversión limita la ventana de contexto a 4.096 tokens y restringe las capacidades a texto, sin visión ni audio.

El modelo cubre seis idiomas (inglés, español, francés, alemán, italiano y japonés), declara soporte de modo de razonamiento (thinking) conmutables y se publica bajo la licencia OpenMDW 1.1.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (derivada del modelo base NVIDIA Nemotron 3.5 Lightning); detalles de capas y atención no disponibles |
| Parametros totales | 30.000 millones (aprox., según nombre del modelo) |
| Parametros activos | 3.000 millones (aprox., sufijo A3B) |
| Longitud de contexto | 4096 tokens (máximo de conversación declarado en el manifiesto LiteRT-LM) |
| Tipos de cuantizacion | Pesos mixtos INT4 (bloques de 4 y 8 bits) |
| Idiomas soportados | Inglés, español, francés, alemán, italiano y japonés |
| Licencia | OpenMDW 1.1 (etiqueta `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | `.litertlm` (dos ficheros de 20,6 GB: `..._int4_ekv4096.litertlm` y variante para GPU de Mac `..._mac_gpu_v0210.litertlm`); repo de 61,9 GB |

Parámetros adicionales del manifiesto: `manifest_schema` 0.1.6, `top_k` por defecto 1, `max_num_tokens` 4096, versiones mínimas de runtime 0.21.0, backends CPU y GPU.

## Arquitectura y entrenamiento
El modelo base es un Transformer de tipo Mixture-of-Experts de NVIDIA: 30.000 millones de parámetros totales con 3.000 millones activos por token, lo que explica su ratio de inferencia favorable frente a modelos densos del mismo tamaño. La model card no detalla número de capas, configuración de atención ni proporción de expertos; esos datos solo están disponibles, en su caso, en el repositorio del modelo base de NVIDIA.

La conversión de litert-community no entrena el modelo, sino que reempaqueta los pesos BF16 del modelo base a un grafo LiteRT-LM con cuantización mixta INT4 y una caché KV con límite de 4.096 posiciones (`ekv4096`). Se ofrecen dos variantes: una genérica para CPU Linux y GPU no Apple, y otra específica para la GPU de los Mac (Apple Silicon) con un grafo distinto que almacena los mismos pesos de 4 y 8 bits. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni uso de RLHF o DPO en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno con modo de razonamiento (thinking) conmutable mediante `ThinkingConfig(enable_thinking=...)`; el pensamiento se emite en un canal separado (`thought`).
- Capacidades de razonamiento declaradas por el modelo base; el repositorio no publica cifras de evaluación propias.
- Multilingüe en inglés, español, francés, alemán, italiano y japonés.
- Solo texto: visión y audio están declarados como `false` en el manifiesto.
- Muestreo configurable; el ejemplo oficial usa decodificación greedy (`top_k=1`).
- No se declara soporte de tool calling, function calling ni uso como agente en la información disponible.
- Contexto de conversación máximo de 4.096 tokens, compartido entre prompt, pensamiento y respuesta; el prompt más largo probado por los autores fue de 3.639 tokens.

## Casos de uso
- Asistente conversacional local en escritorio: con 20,9-23 GB de memoria y más de 100 tokens/s en Apple Silicon, el modelo permite chat interactivo sin conexión y sin enviar datos a la nube, útil para entornos con requisitos de privacidad.
- Razonamiento de texto breve con modo thinking: activando `--think` el modelo puede resolver problemas de lógica, clasificación o síntesis en prompts de hasta 4.096 tokens, aunque el presupuesto de tokens limita la profundidad de la cadena de pensamiento.
- Resumen y reescritura multilingüe: sus seis idiomas permiten resumir informes, traducir entre pares de idiomas europeos y japonés o adaptar documentación dentro de ventanas de menos de 4.000 tokens.
- Procesamiento por lotes en CPU Linux: el backend CPU de LiteRT-LM hace viable la inferencia en servidores sin GPU para tareas no sensibles a la latencia, como clasificación de tickets o generación de borradores de correo.
- Portabilidad entre macOS y Linux: el reparto de backends (CPU en Linux, GPU en Mac) permite el mismo modelo en equipos de desarrollo Mac y servidores Linux para prototipado y validación.
- Evaluación de modelos MoE cuantizados: la disponibilidad de dos ficheros con grafos distintos ofrece un banco de pruebas para comparar rendimiento de cuantización INT4 en distintos backends antes de adoptar un despliegue mayor.

## Benchmarks y rendimiento
La model card incluye una test de velocidad y una prueba de 100 preguntas de GSM8K, pero no publica la tasa de acierto obtenida. Los únicos datos cuantitativos disponibles son de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Generacion (GPU Apple M5 Max, archivo generico) | 84,1 tokens/s |
| Generacion (GPU Apple M5 Max, archivo Mac) | 111,4 tokens/s |
| Generacion (GPU Apple M4 Max, archivo Mac) | 99,0 tokens/s |
| Lectura de prompt de 1024 tokens (M5 Max, archivo Mac) | 1.685 tokens/s |
| Lectura de prompt de 1024 tokens (M4 Max, archivo Mac) | 1.095 tokens/s |
| Memoria (M5 Max, archivo generico) | 23,0 GB |
| Memoria (M5 Max, archivo Mac) | 20,9 GB |
| Memoria (M4 Max, archivo Mac) | 21,1 GB |
| Memoria (M4 Max, archivo generico, `run.py`) | 22 GB |

Condiciones de la prueba de velocidad en M5 Max: prompt de 1.024 tokens, respuesta de 256, contexto de 2.048 y decodificación greedy (`top_k=1`). Las pruebas del archivo Mac se hicieron con contexto de 4.096 tokens. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- VRAM/memoria estimada: 20,9-23,0 GB en Apple Silicon (M5 Max 64 GB, M4 Max 128 GB) según variante; no se especifica requisito para GPU dedicada.
- GPU recomendadas: GPU de Apple Silicon (archivo Mac con grafo específico); GPUs CUDA/A100/H100 no fueron probadas según la model card (solo se indica que la variante genérica sirve en GPU no Mac).
- Consumer GPU: no hay pruebas publicadas en RTX 4090 u otras tarjetas; el modelo requiere del orden de 21-23 GB, por encima de los 24 GB de una RTX 4090 si el overhead del runtime es reducido, pero este dato no está verificado.
- CPU: la variante genérica funciona en CPU Linux x86-64, sin medición de velocidad publicada. No se probó en CPU de Mac ni en teléfonos.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior (`pip install litert-lm==0.21.0`), con descarga vía `huggingface_hub`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 84,1-111,4 tokens/s en Apple M5 Max; 99,0 tokens/s en M4 Max; lectura de prompt a 1.095-1.685 tokens/s.
- Recomendación operativa: desactivar la caché de GPU de LiteRT-LM (`cache_dir=":nocache"`), porque reutilizar programas compilados de una ejecución anterior puede producir respuestas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (LiteRT-LM) | 30B totales / 3B activos | 4096 | `.litertlm` INT4 mixto | OpenMDW 1.1 | HF, litert-community |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (BF16) | 30B totales / 3B activos | no disponible | safetensors BF16 (base) | OpenMDW 1.1 | HF, nvidia |
| Otros modelos MoE locales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa de rendimiento frente a alternativas no está disponible en la información proporcionada: no hay cifras de bancos de evaluación de este modelo ni de competidores en la model card.

## Limitaciones y advertencias
- Contexto muy reducido: 4096 tokens por conversación, compartidos entre prompt, razonamiento y respuesta; un razonamiento largo agota el presupuesto y corta la respuesta (`finish_reason == "max_tokens"`).
- Solo texto: sin visión ni audio; no apto para tareas multimodales.
- Cobertura de hardware verificada muy estrecha: solo Apple Silicon (M4 Max y M5 Max) con prueba de velocidad, y CPU Linux sin medición; no se probó en CUDA, CPU de Mac ni móviles, por lo que el rendimiento en esos entornos es desconocido.
- Riesgo de respuestas incorrectas si se habilita la caché de GPU de LiteRT-LM; la documentación exige desactivarla.
- La cuantización INT4 mixta puede degradar la precisión respecto al modelo base BF16; no se publican métricas que cuantifiquen esta pérdida.
- La model card no detalla sesgos conocidos, tasa de alucinación ni pruebas de calidad; el número de likes (1) y la fecha de publicación reciente indican un modelo sin validación comunitaria extensa.
- Licencia OpenMDW 1.1: es una licencia abierta específica de modelos, con la etiqueta `other` en Hugging Face; conviene revisar el texto en openmdw.ai antes de uso comercial.
- El modelo base tiene 30B parámetros y el repositorio pesa 61,9 GB, pero solo se necesita uno de los dos ficheros de 20,6 GB; descargar el fichero equivocado (Mac GPU frente a genérico) puede dar lugar a ejecuciones lentas o fallidas.
- Versión mínima de runtime 0.21.0; versiones posteriores de LiteRT-LM no han sido verificadas.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
