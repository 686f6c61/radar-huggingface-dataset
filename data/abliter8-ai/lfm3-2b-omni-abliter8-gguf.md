# abliter8-ai/lfm3-2b-omni-abliter8-gguf

## Resumen
LFM3-Omni-2B-Abliter8 es una edición con reducción de rechazos (abliteración) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por abliter8-ai en formato GGUF para llama.cpp. Partiendo de un modelo de 2,17 mil millones de parámetros capaz de procesar texto, imagen y audio, esta versión elimina selectivamente las direcciones de activación asociadas a negativas en el decodificador de lenguaje, manteniendo intactos los componentes multimodales originales (codificador visual, codificador de audio causal y LiquidCodec).

El interés práctico reside en combinar en un único modelo compacto tres modalidades de entrada con menor tendencia a evadir peticiones legítimas, lo que encaja en entornos locales (Apple Silicon, GPU de consumo) donde no hay presupuesto para modelos multimodales más grandes. Al estar cuantizado a partir de 0,98 GiB, puede ejecutarse íntegramente en memoria unificada de un Mac o en tarjetas gráficas modestas.

Conviene señalar que el modelo base no es de razonamiento: es un modelo conversacional any-to-any con ventana de 32K y el foco puesto en la amplitud de modalidades, no en razonamiento multi-paso ni en matemáticas avanzadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LFM3 + codificador visual + codificador de audio causal + LiquidCodec) |
| Parametros totales | 2.170 millones (1.728.801.600 en el GGUF según metadatos) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base, no revalidada a longitud completa en la edición) |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0, Q6_K, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible (solo se reportan métricas en inglés: ASR WER 6,36%) |
| Licencia | lfm1.0 (licencia "other" del modelo base Liquid AI) |
| Formato de pesos | GGUF; existe versión MLX paralela |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura multimodales de Liquid AI: un backbone lingüístico LFM3 al que se acoplan un codificador de imagen (proyectado mediante `mmproj-LFM3-Omni-2B-Abliter8-BF16.gguf`) y un codificador de audio causal con LiquidCodec. La edición de abliter8-ai se aplica exclusivamente sobre el backbone lingüístico mediante técnicas de abliteración (eliminación de direcciones de activación responsables de rechazos), preservando los componentes multimodales originales. No se ha reentrenado el modelo ni se han aplicado nuevas rondas de RLHF o DPO; la edición es puramente extractiva sobre pesos existentes.

No se detallan el numero de tokens de entrenamiento, la composición del dataset ni el procedimiento de alineamiento del modelo base en la información disponible. Tampoco se describe el método exacto de abliteración (capas intervenidas, hiperparámetros o validación) ni hay detalle sobre el post-entrenamiento de los codificadores de visión y audio. La única información operativa publicada son dos ejecuciones de prueba realizadas con la cuantización Q8_0 sobre Apple Silicon y llama.cpp.

## Capacidades
- Generación de texto conversacional multirrondo con ventana de 32K tokens.
- Entrada multimodal: texto, imagen, audio y vídeo (según la arquitectura del modelo base).
- Salida de texto; el modelo base puede generar voz (vía LiquidCodec), aunque no se confirma que la salida de audio funcione en esta edición GGUF.
- Comprensión de audio y transcripción ASR (el modelo base reporta WER de 6,36% en inglés).
- Comprensión visual: análisis de imágenes y, en el modelo base, de vídeo.
- Reducción de rechazos en el backbone de lenguaje (abliteración) para temas sensibles presentados en texto, imagen o audio.
- Habla inglés como mínimo en el ASR reportado; cobertura de otros idiomas no declarada.
- Tool calling / function calling: no se documenta en la información disponible.
- Modo razonamiento (etiquetas think): no; se trata explícitamente de un modelo sin razonamiento.
- Soporte de agentes multi-paso: no declarado.

## Casos de uso
- Asistentes locales de voz en Apple Silicon: al estar cuantizado desde 0,98 GiB y probado en llama.cpp sobre Mac, el modelo puede servir como endpoint conversacional con entrada de audio en sobremesas sin GPU dedicada.
- Transcripción y análisis de grabaciones de reuniones: el codificador de audio permite transcribir el audio y, sobre el mismo contexto, responder preguntas sobre lo dicho usando los 32K tokens de ventana.
- Atención al cliente automatizada con imagen: clientes envían fotos de productos o documentos y el modelo responde directamente, evitando la doble pila OCR + LLM en un mismo nodo.
- Moderación inversa / investigación de contenidos: la abliteración permite analizar o transcribir material sensible (lenguaje adulto, debates sobre contenidos polémicos) sin que el modelo evada la tarea.
- Prototipado multimodal embebido: el tamaño reducido y la licencia lfm1.0 (con cláusula de uso comercial por volumen) permiten desplegar en Raspberry Pi 5 o mini-PC con NPU/GPU integrada mediante llama.cpp.
- Pipelines de accesibilidad: leer documentos en voz alta o describir imágenes en tiempo real para usuarios con discapacidad visual, con latencia baja gracias al tamaño del modelo.
- Análisis de vídeo corto en investigación académica: la arquitectura del modelo base acepta vídeo, útil para clasificación y resumen de clips en entornos con recursos limitados.

## Benchmarks y rendimiento
Los únicos datos publicados corresponden al modelo base sin editar (LiquidAI/LFM3-Omni-2B) y no han sido revalidados sobre estos pesos cuantizados ni abliterados. Se presentan a modo de referencia sobre el origen:

| Benchmark | LFM3-Omni-2B (base) | Qwen2.5-Omni-3B (según Liquid) |
|---|---|---|
| Daily-Omni | 70,09 | 58,81 |
| OmniBench (global) | 46,32 | 47,11 |
| ASR WER (inglés) | 6,36% | 6,30% |

No se han publicado resultados de benchmarks sobre los pesos GGUF de abliter8-ai. Las cifras anteriores no deben atribuirse a esta edición.

## Requisitos de hardware
- VRAM / memoria unificada estimada: ~0,98 GiB para Q4_0, ~1,02 GiB para Q4_K_M, ~1,33 GiB para Q6_K, ~1,72 GiB para Q8_0 y ~3,23 GiB para BF16; hay que añadir ~0,88 GiB si se carga el `mmproj` para entrada de imagen.
- GPU recomendadas: cualquier GPU con ≥4 GiB de VRAM permite Q4 o Q6; BF16 requiere ~5-6 GiB. Para entrada de audio/vídeo conviene ≥8 GiB.
- Cabe en GPU de consumo: sí. RTX 3050, RTX 3060, RTX 4060, RTX 4070, así como Apple Silicon (probado en Mac con Q8_0).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, llama-cpp-python, y variantes GGUF en vLLM o TGI cuando el soporte de la arquitectura LFM3 esté confirmado. Existe un repositorio MLX paralelo para Apple Silicon.
- Latencia y throughput: no se han publicado cifras concretas aparte de indicar 2 ejecuciones registradas sobre Apple Silicon con Q8_0. En una GPU de consumo moderna se espera un throughput muy superior a la velocidad de lectura humana, pero no hay medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliter8 (este) | 2,17B | 32K | Texto + imagen + audio (+vídeo base) | lfm1.0 | Edición abliterada, GGUF, uso local |
| LiquidAI/LFM3-Omni-2B (original) | 2,17B | 32K | Texto + imagen + audio | lfm1.0 | Modelo oficial sin editar, mismo rendimiento base |
| Qwen2.5-Omni-3B | ~6B totales según Liquid | no disponible | Texto + imagen + audio | Apache 2.0 | Apache 2.0, mayor comunidad y soporte |
| Phi-4-multimodal (referencia) | ~5,6B | no disponible | Texto + imagen + audio | MIT | Licencia permisiva, mayor tamaño |

No hay comparativas publicadas específicas frente a otras ediciones abliteradas del mismo modelo base.

## Limitaciones y advertencias
- Alucinación: como cualquier modelo de 2B, tiende a inventar hechos cuando el contexto no basta; la ventana de 32K no está revalidada a longitud completa en esta edición.
- Idiomas: no se declara cobertura multilingüe; las métricas reportadas son en inglés y el soporte real en castellano u otros idiomas debe verificarse empíricamente.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones comerciales por volumen; conviene revisar el texto oficial antes de usar en producción.
- Abliteración: la edición reduce la negativa a responder pero aumenta el riesgo de generar contenido sensible sin filtrado; no incluye salvaguardas de moderación.
- Cuantizaciones: los cinco ficheros GGUF son alternativos (no se cargan todos); la cuantización Q4_0 y Q4_K_M pueden degradar el rendimiento multimodal más que el backbone de texto.
- Entrada de imagen: requiere cargar explícitamente `mmproj-LFM3-Omni-2B-Abliter8-BF16.gguf`; sin él no se procesan imágenes ni vídeo.
- Salida de audio: no se confirma que LiquidCodec genere voz en la versión GGUF; el uso principal es text-in/audio-in con salida de texto.
- No es modelo de razonamiento: no admite etiquetas think ni cadenas de razonamiento internas; las tareas complejas de múltiples pasos requieren diálogos externos.
- Benchmarks: no hay datos propios del autor sobre los pesos editados; cualquier promesa de rendimiento se apoya en las métricas del modelo base sin abliterar.
- Soporte de tool calling y agentes: no documentado; en producción habría que validarlo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-gguf
- Repositorio MLX: https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-mlx
- Colección LFM3 Abliter8: https://huggingface.co/collections/abliter8-ai/lfm3-abliter8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE
- Revisión de archivos de esta versión: https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-gguf/tree/9cd086d917f11c9a59564af701f8fd3b6d9ccbf9
- Ficha informativa companion: https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-gguf/blob/9cd086d917f11c9a59564af701f8fd3b6d9ccbf9/card.json
