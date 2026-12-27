# KrynexAI/KrynexAI-1.2-25M-Mobile-TFLite

## Resumen
KrynexAI 1.2 25M Mobile TFLite (publicado bajo el nombre interno "KrynexAI 25M Instruct") es un modelo de lenguaje autoregresivo de 25 millones de parametros desarrollado por KrynexAI. Se trata de un ajuste supervisado (SFT) sobre el modelo base basically-ai/Pebble-25M, orientado a generacion de texto conversacional en ingles con un tamano muy reducido que facilita su despliegue en entornos con recursos limitados.

Su relevancia radica en la combinacion de una arquitectura hibrida Mamba2/Transformer con una ventana de contexto de 2048 tokens y un vocabulario muy compacto (2048 tokens, BPE a nivel de byte), lo que reduce drasticamente el coste de inferencia y el peso de los embeddings. El modelo se ha preentrenado sobre aproximadamente 25.000 millones de tokens y posteriormente ajustado con unos 250 millones de tokens adicionales de SFT.

El nombre del repositorio hace referencia a TFLite, pero la model card no documenta artefactos ni procedimientos especificos de TensorFlow Lite; los pesos publicados estan en safetensors dentro de un repositorio de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron repetido de 3 bloques Mamba2 por cada 1 bloque de atencion) |
| Parametros totales | 24.486.710 (~25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere codigo remoto) |

Datos adicionales de arquitectura: dimension oculta de 608, 8 capas en total (6 Mamba2 y 2 de atencion), vocabulario de 2048 tokens con BPE a nivel de byte.

## Arquitectura y entrenamiento
El modelo combina bloques de espacio de estados (Mamba2) con bloques de atencion siguiendo un patron 3:1 repetido, una aproximacion hibrida que busca combinar la eficiencia lineal en secuencia de Mamba2 con la capacidad de recuperacion exacta de las capas de atencion. La implementacion de Mamba2 incluida depende de kernels CUDA/Triton y esta pensada para ejecutarse en GPU con CUDA, con recomendacion de GPU de clase Ampere o superior.

El preentrenamiento se realizo sobre unos 25.000 millones de tokens procedentes de un subconjunto de datasets publicos: FineWeb-Edu (30%, 7.500 millones), DCLM (20%, 5.000 millones), Cosmopedia-v2 (15%, 3.750 millones), FineMath-4+ (15%, 3.750 millones), FinePhrase (12%, 3.000 millones) y NPset (8%, 2.000 millones). Despues se aplico un ajuste supervisado (SFT) con aproximadamente 250 millones de tokens para convertirlo en modelo de chat. La optimizacion utilizo un esquema mixto Muon (para pesos 2D de las capas ocultas) y AdamW (para embeddings, normalizaciones y escalares), con pesos maestros en fp32 y autocast en bf16. No se documenta el uso de RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva en ingles con formato conversacional (chat) tras SFT.
- Ventana de contexto de 2048 tokens, suficiente para conversaciones cortas y tareas de completado de texto.
- Vocabulario de 2048 tokens con BPE a nivel de byte, que permite representar cualquier cadena aunque penaliza la eficiencia de codificacion en texto arbitrario.
- Razonamiento basico y resolucion de tareas de matematicas elementales, potenciado por la inclusion de FineMath-4+ en el preentrenamiento.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento explicito (etiquetas think).

## Casos de uso
- Prototipado rapido de chatbots en ingles: con 25M de parametros y contexto de 2048 tokens permite iterar en local sobre patrones de conversacion sin coste de infraestructura elevado.
- Educacion y aprendizaje de arquitecturas hibridas: su patron 3 Mamba2 : 1 atencion y su codigo personalizado lo convierten en un ejemplo practico para experimentar con modelos de espacio de estados en entornos academicos.
- Generacion de texto en dispositivos con GPU de consumo: los 24,5M de parametros caben con holgura en cualquier GPU consumer, permitiendo inferencia en tiempo real para completado de texto corto.
- Evaluacion de tecnicas de SFT a pequena escala: la model card detalla el proceso de SFT sobre 250 millones de tokens, util para replicar experimentos de ajuste con presupuestos reducidos.
- Filtrado o clasificacion ligera de texto en ingles: puede emplearse como modelo auxiliar para etiquetado de bajo coste en pipelines donde no se requiere razonamiento profundo.
- Investigacion sobre optimizadores hibridos Muon + AdamW: el detalle del esquema de entrenamiento lo hace relevante para estudios comparativos de optimizacion a escala 25M.
- Derecho a la ejecucion en entornos aislados: licencia Apache 2.0 y pesos de 0,1 GB facilitan el empaquetado en contenedores para pruebas sin conexion.

## Benchmarks y rendimiento
La model card menciona que se evaluo sobre PIQA, ARC-Easy, ARC-Challenge, HellaSwag, ArithMark-2.0 y ArithMark-3.0 en modo zero-shot de opcion multiple, senalando que ArithMark se evaluo sobre sus splits de entrenamiento. Sin embargo, no se proporcionan los valores numericos de dichos benchmarks.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Por tamano (24,5M de parametros), en fp16 los pesos ocupan aproximadamente 49 MB, y en int8 alrededor de 24 MB, por lo que el cuello de botella no es la memoria sino los kernels CUDA/Triton de Mamba2.
- GPU recomendadas: el autor indica GPU con CUDA y recomienda Ampere o superior; dado el tamano, cualquier GPU NVIDIA moderna (RTX 3060, RTX 4070, RTX 4090, A100, H100) es sobrada en VRAM.
- GPU consumer: cabe con holgura en cualquier GPU consumer con CUDA; no se documenta una ruta CPU funcional, ya que la implementacion de Mamba2 depende de kernels CUDA/Triton.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el codigo de arquitectura personalizado); no se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI, ni artefactos GGUF o TFLite.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| KrynexAI 1.2 25M Mobile TFLite | ~25M | 2048 | Hibrida Mamba2/Transformer | Apache 2.0 | SFT sobre Pebble-25M, solo ingles |
| basically-ai/Pebble-25M | ~25M | No disponible | Modelo base | No disponible | Modelo original del que deriva KrynexAI |
| Alternativas de ~25M en el ecosistema | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion comparativa adicional sobre pesos, contexto o rendimiento frente a modelos equivalentes de la categoria.

## Limitaciones y advertencias
- Vocabulario extremadamente reducido (2048 tokens) que limita la eficiencia de codificacion y puede degradar la calidad en tareas con vocabulario tecnico o idiomas no ingleses.
- Idioma restringido al ingles: no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinacion elevado por el tamano (25M) y por el volumen de datos de entrenamiento (25B tokens), insuficiente para un conocimiento factual fiable.
- Ventana de contexto de 2048 tokens, limitante para documentos largos, conversaciones extensas o tareas de recuperacion.
- La evaluacion de ArithMark se realizo sobre splits de entrenamiento, lo que invalida esos resultados como medida de generalizacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor; debe revisarse antes de usar en produccion.
- Dependencia de kernels CUDA/Triton para Mamba2: la inferencia en CPU o en entornos sin GPU CUDA puede no ser viable.
- El nombre del repositorio hace referencia a TFLite, pero no se publican artefactos TFLite ni documentacion al respecto; no debe asumirse soporte de despliegue en movil.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de basically-ai/Pebble-25M sin datos claros sobre su licencia en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.2-25M-Mobile-TFLite
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- Paper de Mamba2 (arquitectura de referencia): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
